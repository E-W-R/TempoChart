"""Generate questions + answer code with Claude, one request per chart.

    uv run python -m tempochart.qa.gen --dry-run --tables 18100205      # write prompts only
    uv run python -m tempochart.qa.gen --tables 18100205 --backend cli  # isolated `claude -p` sessions
    uv run python -m tempochart.qa.gen --charts 18100205_1 --force

Backends are those of charts.gen: `api` (Anthropic SDK) or `cli` (a fresh Claude Code print-mode
session per request, from an empty temp directory, with no tools, MCP servers, settings, slash
commands, memory or saved session, and our system prompt replacing Claude Code's).

Outputs (committed):

    artifacts/qa/<chart_id>.json          plan + parsed questions (type, answer type, unit, text, options, code)
    artifacts/qa/prompts/system.md        the system prompt (identical for every chart)
    artifacts/qa/prompts/<chart_id>.md    the per-chart message
    artifacts/qa/raw/<chart_id>.json      request params, response text, usage (provenance)
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from tempochart.charts.gen import call, request_params
from tempochart.config import path
from tempochart.qa.prompts import ANSWER_TYPES, chart_info, chart_modules, chart_prompt, current_plan, system_prompt
from tempochart.tables import write_atomic, write_json_atomic

QUESTION_RE = re.compile(r'<question n="(\d+)">(.*?)</question>', re.S)
QTYPE_RE = re.compile(r"<question_type>(.*?)</question_type>", re.S)
ATYPE_RE = re.compile(r"<answer_type([^>]*)>(.*?)</answer_type>", re.S)
ATTR_RE = re.compile(r'(\w+)="([^"]*)"')
TEXT_RE = re.compile(r"<text>(.*?)</text>", re.S)
CODE_RE = re.compile(r"```python\s*\n(.*?)```", re.S)
OPTION_RE = re.compile(r"^\s*([A-H])\)\s*(.+?)\s*$")


def qa_dir() -> Path:
    return path("qa")


def qa_path(chart_id: str) -> Path:
    return qa_dir() / f"{chart_id}.json"


# ----------------------------------------------------------------------------- parsing


def split_options(text: str) -> tuple[str, dict[str, str] | None]:
    """Question text -> (stem, {letter: option}) for trailing `A) ...` lines, else (text, None)."""
    lines = text.strip().splitlines()
    opts: list[tuple[str, str]] = []
    while lines and (m := OPTION_RE.match(lines[-1])):
        opts.insert(0, (m.group(1), m.group(2)))
        lines.pop()
    if not opts:
        return text.strip(), None
    return " ".join(ln.strip() for ln in lines).strip(), dict(opts)


def parse_response(text: str, chart_id: str, plan: list[str]) -> tuple[list[dict], list[str]]:
    questions, problems = [], []
    seen = set()
    for m in QUESTION_RE.finditer(text):
        n, body = int(m.group(1)), m.group(2)
        if n in seen:
            problems.append(f"question {n}: duplicated, keeping the first")
            continue
        seen.add(n)
        qt, at, tx, code = QTYPE_RE.search(body), ATYPE_RE.search(body), TEXT_RE.search(body), CODE_RE.search(body)
        missing = [name for name, x in (("question_type", qt), ("answer_type", at), ("text", tx), ("python code", code)) if not x]
        if missing:
            problems.append(f"question {n}: missing {', '.join(missing)}")
            continue
        attrs = dict(ATTR_RE.findall(at.group(1)))
        q_text = "\n".join(ln.rstrip() for ln in tx.group(1).strip().splitlines())
        stem, options = split_options(q_text)
        q = {
            "id": f"{chart_id}_q{n:02d}",
            "n": n,
            "planned_type": plan[n - 1] if 1 <= n <= len(plan) else None,
            "question_type": qt.group(1).strip(),
            "answer_type": at.group(2).strip(),
            "unit": (attrs.get("unit") or "").strip() or None,
            "scoring": attrs.get("scoring", "relative").strip() if at.group(2).strip() == "numeric" else None,
            "text": q_text,
            "stem": stem,
            "options": options,
            "code": code.group(1).strip() + "\n",
        }
        if q["planned_type"] and q["question_type"] != q["planned_type"]:
            problems.append(f"question {n}: type {q['question_type']!r}, plan says {q['planned_type']!r}")
        if q["answer_type"] not in ANSWER_TYPES:
            problems.append(f"question {n}: unknown answer type {q['answer_type']!r}")
        questions.append(q)
    if missing_n := sorted(set(range(1, len(plan) + 1)) - seen):
        problems.append(f"missing questions {missing_n}")
    if extra := sorted(seen - set(range(1, len(plan) + 1))):
        problems.append(f"unexpected questions {extra}")
        questions = [q for q in questions if q["n"] not in extra]
    return sorted(questions, key=lambda q: q["n"]), problems


# ----------------------------------------------------------------------------- per chart


def generate_chart(chart_id: str, plan: list[str], dry_run: bool = False, backend: str = "api") -> dict:
    info = chart_info(chart_modules()[chart_id])
    system, user = system_prompt(), chart_prompt(info, plan)
    write_atomic(qa_dir() / "prompts" / f"{chart_id}.md", user)
    params = request_params(system, user)
    if dry_run:
        return {"chart_id": chart_id, "dry_run": True, "approx_input_tokens": (len(system) + len(user)) // 4}
    response = call(params, backend)
    write_json_atomic(qa_dir() / "raw" / f"{chart_id}.json", {
        "chart_id": chart_id,
        "created": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "plan": plan,
        "request": {
            **{k: v for k, v in params.items() if k not in ("system", "messages")},
            "system_sha256": hashlib.sha256(system.encode()).hexdigest(),
            "user": user,
        },
        "response": response,
    })
    questions, problems = parse_response(response["text"], chart_id, plan)
    chart_src = chart_modules()[chart_id].read_text()
    write_json_atomic(qa_path(chart_id), {
        "chart_id": chart_id,
        "table_id": info["table_id"],
        "chart_type": info["chart_type"],
        "time_mode": info["time_mode"],
        "chart_sha256": hashlib.sha256(chart_src.encode()).hexdigest(),
        "generated_by": response["model"],
        "plan": plan,
        "parse_problems": problems,
        "questions": questions,
    })
    return {"chart_id": chart_id, "n_questions": len(questions), "problems": problems,
            "usage": response["usage"], "cost_usd": response.get("cost_usd")}


# ----------------------------------------------------------------------------- CLI


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tables", nargs="*")
    ap.add_argument("--charts", nargs="*")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true", help="regenerate charts that already have questions")
    ap.add_argument("--backend", choices=["api", "cli"], default="api")
    ap.add_argument("--jobs", type=int, default=1, help="parallel requests")
    args = ap.parse_args(argv)
    plans = current_plan()
    ids = sorted(plans)
    if args.tables:
        ids = [c for c in ids if c.split("_")[0] in args.tables]
    if args.charts:
        ids = [c for c in ids if c in args.charts]
    todo = []
    for cid in ids:
        if not args.dry_run and not args.force and qa_path(cid).exists():
            print(f"  {cid}: questions exist, skipping (--force to regenerate)")
        else:
            todo.append(cid)
    write_json_atomic(qa_dir() / "plan.json", plans)
    # Shared files are written once, before any parallel request.
    (qa_dir() / "prompts").mkdir(parents=True, exist_ok=True)
    write_atomic(qa_dir() / "prompts" / "system.md", system_prompt())

    def run(cid: str) -> tuple[str, dict | Exception]:
        try:
            return cid, generate_chart(cid, plans[cid], dry_run=args.dry_run, backend=args.backend)
        except Exception as ex:  # noqa: BLE001
            return cid, ex

    rc = 0
    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        for cid, res in pool.map(run, todo):
            if isinstance(res, Exception):
                print(f"  [FAIL] {cid}: {type(res).__name__}: {res}", file=sys.stderr)
                rc = 1
            else:
                print(json.dumps(res))
    return rc


if __name__ == "__main__":
    sys.exit(main())
