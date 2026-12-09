"""Validate generated questions and build a review page.

    uv run python -m tempochart.qa.validate --tables 18100205
    uv run python -m tempochart.qa.validate                       # every chart with questions

Each chart's questions run in a fresh subprocess: the chart module's select(df) at every test set,
then every answer(data) with the network blocked and a time limit. A question is DROPPED if

  - its text breaks a hard rule: a year or month name, a mention of code/data internals, malformed
    multiple-choice options, an answer type that doesn't match its form;
  - its code isn't one `answer(data)` function, imports anything but pandas/numpy/math, or writes
    years / month names;
  - on a treemap or bump chart, its answer changes when every value is multiplied by a constant (such
    charts show only shares or ranks);
  - fill()/answer()/span() fail, answer() returns None (no answer: exact tie, empty set) or a value
    of the wrong form, or filled multiple-choice options collide, at any test set.

Questions may contain `{placeholders}` filled per test set by the block's fill(data); numeric
answers with scoring="span" also define span(data), recorded per test set for scoring.

It is FLAGGED (kept, but worth a look) if its answer is the same at every test set (not_applicable
is constant by design), if its answer never changes when the latest period's values are perturbed,
if its text doesn't visibly anchor at the latest period, or if a chart misses the answer-type mix
(>= 3 numeric, >= 2 of each other type, about half of binary/multiple-choice using numbers).

Outputs (not committed): build/qa/<chart_id>.json, summary.json, review.html.
"""

from __future__ import annotations

import argparse
import ast
import base64
import contextlib
import datetime
import html
import io
import json
import math
import numbers
import re
import signal
import string
import subprocess
import sys
import traceback
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from tempochart.charts.runner import no_network
from tempochart.config import ROOT, load_config, path
from tempochart.qa.gen import split_options
from tempochart.tables import write_atomic, write_json_atomic
from tempochart.testsets import test_sets

ALLOWED_IMPORTS = {"pandas", "numpy", "math"}
BANNED_CALLS = {"open", "exec", "eval", "compile", "__import__", "input", "globals", "locals", "vars", "breakpoint"}
MONTHS = ("January", "February", "March", "April", "June", "July", "August", "September", "October", "November", "December")
YEAR_RE = re.compile(r"\b(1[89]|20)\d{2}\b")
MONTH_RE = re.compile(r"\b(" + "|".join(MONTHS) + r")\b|\bMay\s+\d|\b(Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.?\s+\d")
INTERNALS_RE = re.compile(r"\b(code|dataframe|data frame|snapshot|schema|python)\b|select\(|draw\(|period_start|ref_date", re.I)
COLUMN_RE = re.compile(r"\b(VALUE|GEO|UOM|SCALAR_FACTOR)\b")  # column names, case-sensitive ("value" is a normal word)
LATEST_RE = re.compile(r"most recent|latest|last (\d+|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\b|up to and including", re.I)
# Charts that show only shares or ranks: multiplying every value by a constant must change nothing.
SCALE_FREE_TYPES = ("treemap", "bump")
BINARY = {"yes_no": ("Yes", "No"), "true_false": ("True", "False")}


# ----------------------------------------------------------------------------- static checks


def check_text(q: dict, time_mode: str) -> tuple[list[str], list[str]]:
    errs, warns = [], []
    text, stem, opts, at = q["text"], q["stem"], q["options"], q["answer_type"]
    if m := YEAR_RE.search(text):
        errs.append(f"text contains a year ({m.group(0)!r})")
    if m := MONTH_RE.search(text):
        errs.append(f"text contains a month or date ({m.group(0)!r})")
    if m := INTERNALS_RE.search(text) or COLUMN_RE.search(text):
        errs.append(f"text mentions internals ({m.group(0)!r})")
    if at == "multiple_choice":
        if not opts:
            errs.append("multiple_choice without A)/B)/C) options")
        else:
            letters = list(opts)
            if not 3 <= len(letters) <= 5:
                errs.append(f"multiple_choice has {len(letters)} options (3-5 expected)")
            if letters != [chr(ord("A") + i) for i in range(len(letters))]:
                errs.append(f"options are not labelled A, B, C... in order ({letters})")
            if len(set(opts.values())) != len(opts):
                errs.append("duplicate options")
    elif opts:
        errs.append(f"{at} question ends with lettered options")
    if at == "numeric" and not q.get("unit"):
        warns.append("numeric answer without a unit")
    if at == "numeric" and q.get("scoring") not in ("relative", "span"):
        errs.append(f"unknown scoring {q.get('scoring')!r}")
    if time_mode != "latest_period" and q["question_type"] != "not_applicable" and not LATEST_RE.search(stem):
        warns.append("text doesn't name the most recent period or a last-N window")
    return errs, warns


def check_code(code: str) -> list[str]:
    try:
        tree = ast.parse(code)
    except SyntaxError as ex:
        return [f"syntax error: {ex}"]
    errs = []
    funcs = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
    if not any(f.name == "answer" for f in funcs):
        errs.append("no top-level def answer(data)")
    for f in funcs:
        if f.name == "answer" and len(f.args.args) != 1:
            errs.append("answer() must take exactly one argument")
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
            for m in mods:
                if m.split(".")[0] not in ALLOWED_IMPORTS:
                    errs.append(f"import of {m!r} (only pandas, numpy, math)")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in BANNED_CALLS:
            errs.append(f"call to {node.func.id}()")
        elif isinstance(node, ast.Constant):
            v = node.value
            if isinstance(v, int) and not isinstance(v, bool) and 1900 <= v <= 2100:
                errs.append(f"year-like constant {v}")
            elif isinstance(v, str) and (YEAR_RE.search(v) or MONTH_RE.search(v)):
                errs.append(f"date-like string {v!r}")
    return errs


# ----------------------------------------------------------------------------- answer normalisation


def binary_form(text: str) -> str:
    return "true_false" if re.search(r"\btrue or false\b", text, re.I) else "yes_no"


def dimension_columns(data: pd.DataFrame) -> list[str]:
    from tempochart.charts.contract import NON_DIM_COLUMNS

    return [c for c in data.columns if c not in NON_DIM_COLUMNS]


def normalize(q: dict, value: Any, data: pd.DataFrame, labels: dict[str, str]) -> tuple[Any, str]:
    """answer() output -> (canonical value, display string). Raises ValueError for a wrong form."""
    at, qt = q["answer_type"], q["question_type"]
    if value is None:
        raise ValueError("returned None (no single answer)")
    if qt == "not_applicable" and value != "Not Applicable":
        raise ValueError(f"not_applicable question returned {value!r}")
    if at == "numeric":
        if isinstance(value, (bool, np.bool_)) or not isinstance(value, numbers.Real):
            raise ValueError(f"numeric answer is {type(value).__name__} {value!r}")
        v = float(value)
        if not math.isfinite(v):
            raise ValueError(f"numeric answer is {v}")
        return v, f"{v:,.4g}" + (f" {q['unit']}" if q.get("unit") else "")
    if at == "binary":
        form = BINARY[binary_form(q["text"])]
        if isinstance(value, (bool, np.bool_)):
            value = form[0] if value else form[1]
        if value not in form:
            raise ValueError(f"binary answer {value!r}, expected one of {form}")
        return value, value
    if at == "multiple_choice":
        if not isinstance(value, str) or value not in (q["options"] or {}):
            raise ValueError(f"multiple_choice answer {value!r} is not one of {list(q['options'] or {})}")
        return value, f"{value}) {q['options'][value]}"
    if at == "categorical":
        if isinstance(value, (pd.Timestamp, np.datetime64, datetime.datetime)):
            ts = pd.Timestamp(value)
            rows = data[data["period_start"].eq(ts)]
            if rows.empty:
                raise ValueError(f"period {ts.date()} is not shown in the chart")
            return ts.isoformat(), str(rows["REF_DATE"].iloc[0])
        if not isinstance(value, str):
            raise ValueError(f"categorical answer is {type(value).__name__} {value!r}")
        if value == "Not Applicable":
            if qt != "not_applicable":
                raise ValueError("'Not Applicable' answer to a question that isn't not_applicable")
            return value, value
        members = {str(m) for c in dimension_columns(data) for m in data[c].unique()}
        if value in members:
            return value, labels.get(value, value)
        if value in labels.values():
            return value, value
        if value.lower() in q["stem"].lower():
            return value, value
        raise ValueError(f"categorical answer {value!r} is not a member shown, a period, or an option in the question")
    raise ValueError(f"unknown answer type {at!r}")


# ----------------------------------------------------------------------------- worker (subprocess)


class AnswerTimeout(Exception):
    pass


@contextlib.contextmanager
def time_limit(seconds: int):
    def handler(*_):
        raise AnswerTimeout(f"answer() took longer than {seconds}s")

    old = signal.signal(signal.SIGALRM, handler)
    signal.alarm(seconds)
    try:
        yield
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old)


def chart_labels(chart_id: str, ts: str, mod, data: pd.DataFrame) -> dict[str, str]:
    """Member name -> label shown on the chart (spec["labels"]), from the render report or draw()."""
    rep = path("renders") / "reports" / f"{chart_id}.json"
    if rep.exists():
        spec = json.loads(rep.read_text()).get("test_sets", {}).get(ts, {}).get("spec")
        if spec is not None:
            return {str(k): str(v) for k, v in (spec.get("labels") or {}).items()}
    with contextlib.redirect_stdout(io.StringIO()):
        _, spec = mod.draw(data.copy())
    return {str(k): str(v) for k, v in (spec.get("labels") or {}).items()}


def same(a: Any, b: Any) -> bool:
    if isinstance(a, float) and isinstance(b, float):
        return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)
    return a == b


def compile_block(code: str, qid: str) -> dict[str, Any]:
    """Run a question's code block in a namespace with pandas, numpy, math and the qa helpers."""
    from tempochart.qa.helpers import for_question

    ns: dict[str, Any] = {"pd": pd, "np": np, "math": math, **for_question(qid)}
    exec(compile(code, "<question>", "exec"), ns)  # noqa: S102 - checked by check_code, run sandboxed
    return ns


def placeholders(text: str) -> list[str]:
    return [f for _, f, _, _ in string.Formatter().parse(text) if f is not None]


def instantiate(q: dict, ns: dict, data: pd.DataFrame) -> dict:
    """The question as the reader sees it for `data`: placeholders filled, options re-split."""
    names = placeholders(q["text"])
    if not names:
        return q
    vals = ns["fill"](data.copy())
    if not isinstance(vals, dict):
        raise ValueError(f"fill() returned {type(vals).__name__}, expected a dict")
    for k in names:
        if k not in vals:
            raise ValueError(f"fill() has no value for placeholder {{{k}}}")
        v = vals[k]
        if isinstance(v, (bool, np.bool_)) or not isinstance(v, numbers.Real) or not math.isfinite(float(v)):
            raise ValueError(f"fill() value for {{{k}}} is {v!r}, expected a finite number")
    text = q["text"].format(**{k: (float(v) if isinstance(v, np.floating) else v) for k, v in vals.items()})
    stem, opts = split_options(text)
    if q["answer_type"] == "multiple_choice" and opts and len(set(opts.values())) != len(opts):
        raise ValueError(f"filled options are not distinct: {list(opts.values())}")
    if MONTH_RE.search(text):
        raise ValueError("filled text contains a month or date")
    return {**q, "text": text, "stem": stem, "options": opts}


def evaluate(q: dict, ns: dict, data: pd.DataFrame, labels: dict, limit: int) -> tuple[dict, Any, str]:
    """(question as shown, canonical answer, displayed answer) for one snapshot's data."""
    with no_network(), time_limit(limit), contextlib.redirect_stdout(io.StringIO()):
        shown = instantiate(q, ns, data)
        value = ns["answer"](data.copy())
    c, disp = normalize(shown, value, data, labels)
    return shown, c, disp


def run_worker(chart_id: str) -> dict:
    from tempochart.charts.data import for_test_set, load_full_input
    from tempochart.charts.runner import load_module
    from tempochart.qa.prompts import chart_modules

    cfg = load_config()["qa"]
    limit = int(cfg["answer_timeout_s"])
    qa = json.loads((path("qa") / f"{chart_id}.json").read_text())
    chart_file = chart_modules()[chart_id]
    with no_network(), contextlib.redirect_stdout(io.StringIO()):
        mod = load_module(chart_file)
    full = load_full_input(qa["table_id"])
    sets = list(test_sets())
    data_by_ts, labels_by_ts = {}, {}
    for ts in sets:
        with no_network(), contextlib.redirect_stdout(io.StringIO()):
            data_by_ts[ts] = mod.select(for_test_set(full, qa["table_id"], ts).copy())
        labels_by_ts[ts] = chart_labels(chart_id, ts, mod, data_by_ts[ts])

    out = {"chart_id": chart_id, "labels": labels_by_ts, "questions": {}}
    for q in qa["questions"]:
        r: dict[str, Any] = {"errors": [], "warnings": [], "answers": {}, "texts": {}, "spans": {}, "canon": {}, "options_shown": {}}
        out["questions"][q["id"]] = r
        te, tw = check_text(q, qa["time_mode"])
        r["errors"] += te
        r["warnings"] += tw
        ce = check_code(q["code"])
        r["errors"] += [f"code: {e}" for e in ce]
        if ce:
            continue
        try:
            ns = compile_block(q["code"], q["id"])
        except Exception as ex:  # noqa: BLE001
            r["errors"].append(f"code: {type(ex).__name__}: {ex}")
            continue
        names = placeholders(q["text"])
        if names and not callable(ns.get("fill")):
            r["errors"].append(f"text has placeholders {names} but the code defines no fill(data)")
        if not names and callable(ns.get("fill")):
            r["warnings"].append("fill(data) defined but the text has no placeholders")
        span_scored = q.get("scoring") == "span"
        if span_scored and not callable(ns.get("span")):
            r["errors"].append('scoring="span" but the code defines no span(data)')
        if r["errors"]:
            continue
        canon = {}
        for ts in sets:
            try:
                shown, c, disp = evaluate(q, ns, data_by_ts[ts], labels_by_ts[ts], limit)
                canon[ts] = c
                r["answers"][ts] = disp
                r["canon"][ts] = c  # unrounded gold value, for the scorer
                if shown.get("options"):
                    r["options_shown"][ts] = shown["options"]
                if names:
                    r["texts"][ts] = shown["text"]
                if span_scored:
                    with no_network(), time_limit(limit), contextlib.redirect_stdout(io.StringIO()):
                        s = ns["span"](data_by_ts[ts].copy())
                    if isinstance(s, (bool, np.bool_)) or not isinstance(s, numbers.Real) or not (math.isfinite(s) and s > 0):
                        raise ValueError(f"span() returned {s!r}, expected a positive number")
                    r["spans"][ts] = float(s)
            except Exception as ex:  # noqa: BLE001
                msg = str(ex) if isinstance(ex, (ValueError, KeyError, AnswerTimeout)) else f"{type(ex).__name__}: {ex}"
                r["errors"].append(f"[{ts}] {msg}"[:400])
                r["answers"].setdefault(ts, None)
        if r["errors"] or q["question_type"] == "not_applicable":
            continue
        if qa["chart_type"] in SCALE_FREE_TYPES:
            err = scale_dependence(q, ns, data_by_ts[sets[0]], (r["texts"].get(sets[0], q["text"]), canon[sets[0]]), labels_by_ts[sets[0]], limit)
            r["errors"] += err
            if err:
                continue
        if len({json.dumps(v, default=str) for v in canon.values()}) == 1:
            r["warnings"].append("same answer at every test set" + (" (the numbers in the text differ)" if names and len(set(r["texts"].values())) > 1 else ""))
        base = (r["texts"].get(sets[0], q["text"]), canon[sets[0]])
        r["warnings"] += latest_dependence(q, ns, data_by_ts[sets[0]], base, labels_by_ts[sets[0]], limit)
    return out


def latest_dependence(q: dict, ns: dict, data: pd.DataFrame, base: tuple, labels: dict, limit: int, trials: int = 8) -> list[str]:
    """Rule 1: the question must depend on the latest period. Perturb only its values and see if
    the question as shown or its answer moves."""
    rng = np.random.default_rng(0)
    mask = data["period_start"].eq(data["period_start"].max()).to_numpy()
    for _ in range(trials):
        d = data.copy()
        d.loc[mask, "VALUE"] = d.loc[mask, "VALUE"].to_numpy() * rng.uniform(0.5, 1.5, mask.sum())
        try:
            shown, c, _ = evaluate(q, ns, d, labels, limit)
        except Exception:  # noqa: BLE001 - a tie / empty set under perturbation is fine
            continue
        if shown["text"] != base[0] or not same(c, base[1]):
            return []
    return ["neither the question nor its answer changed when the latest period's values were perturbed"]


def scale_dependence(q: dict, ns: dict, data: pd.DataFrame, base: tuple, labels: dict, limit: int) -> list[str]:
    d = data.copy()
    d["VALUE"] = d["VALUE"] * 2.0  # exact in binary, so ties and roundings are kept
    try:
        shown, c, _ = evaluate(q, ns, d, labels, limit)
    except Exception as ex:  # noqa: BLE001
        return [f"fails when every value is doubled: {type(ex).__name__}: {str(ex)[:200]}"]
    if shown["text"] != base[0] or not same(c, base[1]):
        return ["depends on values the chart doesn't show (it changes when every value is doubled)"]
    return []


# ----------------------------------------------------------------------------- driver


def validate_chart(chart_id: str) -> dict:
    out_dir = path("qa_build")
    res_file = out_dir / "worker" / f"{chart_id}.json"
    res_file.parent.mkdir(parents=True, exist_ok=True)
    res_file.unlink(missing_ok=True)
    timeout = int(load_config()["qa"]["validate_timeout_s"])
    try:
        proc = subprocess.run([sys.executable, "-m", "tempochart.qa.validate", "--worker", chart_id, "--result", str(res_file)],
                              cwd=ROOT, capture_output=True, text=True, timeout=timeout)
        worker = json.loads(res_file.read_text()) if res_file.exists() else {"harness_error": proc.stderr[-3000:]}
    except subprocess.TimeoutExpired:
        worker = {"harness_error": f"validation timed out after {timeout}s"}
    qa = json.loads((path("qa") / f"{chart_id}.json").read_text())
    result = {"chart_id": chart_id, "table_id": qa["table_id"], "chart_type": qa["chart_type"],
              "time_mode": qa["time_mode"], "parse_problems": qa["parse_problems"], "chart_warnings": [], "questions": []}
    if "harness_error" in worker:
        result["harness_error"] = worker["harness_error"]
    result["labels"] = worker.get("labels", {})  # member -> chart label, per test set
    for q in qa["questions"]:
        r = worker.get("questions", {}).get(q["id"], {"errors": ["not run (harness error)"], "warnings": [], "answers": {}, "texts": {}, "spans": {}})
        result["questions"].append({**q, **r, "status": "dropped" if r["errors"] else "ok"})
    counts = Counter(q["answer_type"] for q in qa["questions"])
    need = {"numeric": 3, "binary": 2, "multiple_choice": 2, "categorical": 2}
    if low := [f"{a} {counts[a]}<{k}" for a, k in need.items() if counts[a] < k]:
        result["chart_warnings"].append(f"answer-type mix: {', '.join(low)}")
    bm = [q for q in qa["questions"] if q["answer_type"] in ("binary", "multiple_choice")]
    with_numbers = sum(bool(placeholders(q["text"])) for q in bm)
    if bm and with_numbers * 2 < len(bm):
        result["chart_warnings"].append(f"only {with_numbers} of {len(bm)} binary/multiple-choice questions use numbers")
    write_json_atomic(out_dir / f"{chart_id}.json", result)
    return result


def _img(p: Path) -> str:
    if not p.exists():
        return "<div class=missing>no image</div>"
    return f'<img src="data:image/png;base64,{base64.b64encode(p.read_bytes()).decode()}">'


def _answer_cell(q: dict, ts: str) -> str:
    a = q["answers"].get(ts)
    cell = f"<b>{html.escape(str(a))}</b>" if a is not None else "—"
    if ts in q.get("spans", {}):
        cell += f"<br><small>± {0.05 * q['spans'][ts]:,.3g} (5% of span {q['spans'][ts]:,.4g})</small>"
    if ts in q.get("texts", {}):
        cell = f"<div class=filled>{html.escape(q['texts'][ts])}</div>" + cell
    return f"<td>{cell}</td>"


def write_review(results: list[dict]) -> Path:
    order = list(test_sets())[::-1]  # oldest snapshot first
    parts = []
    for res in results:
        cid = res["chart_id"]
        imgs = "".join(f"<figure>{_img(path('renders') / ts / f'{cid}.png')}<figcaption>{ts}</figcaption></figure>" for ts in order)
        notes = "".join(f"<li class=warn>{html.escape(w)}</li>" for w in res["chart_warnings"] + res["parse_problems"])
        if res.get("harness_error"):
            notes += f"<li class=err>{html.escape(res['harness_error'][:1000])}</li>"
        rows = []
        for q in res["questions"]:
            ans = "".join(_answer_cell(q, ts) for ts in order)
            st = "".join(f"<div class=err>✗ {html.escape(e)}</div>" for e in q["errors"])
            st += "".join(f"<div class=warn>⚠ {html.escape(w)}</div>" for w in q["warnings"])
            st = st or "<div class=ok>✓</div>"
            rows.append(
                f"<tr class={q['status']}><td>{q['n']}</td><td>{q['question_type']}<br><small>{q['answer_type']}</small></td>"
                f"<td><div class=q>{html.escape(q['text'])}</div><details><summary>code</summary><pre>{html.escape(q['code'])}</pre></details></td>"
                f"{ans}<td>{st}</td></tr>"
            )
        head = "".join(f"<th>{ts}</th>" for ts in order)
        parts.append(
            f"<section><h2>{cid} <small>{res['chart_type']} · {res['time_mode']}</small></h2><div class=imgs>{imgs}</div>"
            f"<ul>{notes}</ul><table><tr><th>#</th><th>type</th><th>question</th>{head}<th>checks</th></tr>{''.join(rows)}</table></section>"
        )
    n = sum(len(r["questions"]) for r in results)
    ok = sum(q["status"] == "ok" for r in results for q in r["questions"])
    flagged = sum(q["status"] == "ok" and bool(q["warnings"]) for r in results for q in r["questions"])
    doc = f"""<!doctype html><meta charset="utf-8"><title>TempoChart Q/A review</title>
<style>
body{{font:14px/1.4 system-ui,sans-serif;margin:16px;background:#fff;color:#111}}
.imgs{{display:flex;gap:8px;flex-wrap:wrap}} figure{{margin:0}} img{{width:420px;border:1px solid #ccc}}
figcaption{{text-align:center;color:#555}} table{{border-collapse:collapse;width:100%;margin:8px 0 32px}}
td,th{{border:1px solid #ddd;padding:4px 6px;vertical-align:top;text-align:left}}
.q{{white-space:pre-wrap}} .filled{{white-space:pre-wrap;font-size:12px;color:#333;border-left:3px solid #9ab;padding-left:4px;margin-bottom:4px}} tr.dropped{{background:#fdecec}} .err{{color:#b00020}} .warn{{color:#8a5a00}} .ok{{color:#1b7f3b}}
pre{{font-size:12px;background:#f6f6f6;padding:6px;overflow-x:auto}} small{{color:#666;font-weight:normal}}
</style>
<h1>TempoChart Q/A review</h1>
<p>{len(results)} charts, {n} questions: {ok} pass ({flagged} flagged), {n - ok} dropped. Answers are shown oldest snapshot first.</p>
{''.join(parts)}"""
    p = path("qa_build") / "review.html"
    write_atomic(p, doc)
    return p


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tables", nargs="*")
    ap.add_argument("--charts", nargs="*")
    ap.add_argument("--worker", help=argparse.SUPPRESS)
    ap.add_argument("--result", type=Path, help=argparse.SUPPRESS)
    args = ap.parse_args(argv)
    if args.worker:
        try:
            res = run_worker(args.worker)
        except Exception:  # noqa: BLE001
            res = {"chart_id": args.worker, "harness_error": traceback.format_exc()[-3000:]}
        write_json_atomic(args.result, json.loads(json.dumps(res, default=str)))
        return 0
    ids = sorted(p.stem for p in path("qa").glob("*_*.json"))
    if args.tables:
        ids = [c for c in ids if c.split("_")[0] in args.tables]
    if args.charts:
        ids = [c for c in ids if c in args.charts]
    results = []
    for cid in ids:
        res = validate_chart(cid)
        qs = res["questions"]
        ok = sum(q["status"] == "ok" for q in qs)
        flagged = sum(q["status"] == "ok" and bool(q["warnings"]) for q in qs)
        print(f"  {cid}: {ok}/{len(qs)} pass ({flagged} flagged){'  HARNESS ERROR' if res.get('harness_error') else ''}")
        results.append(res)
    write_json_atomic(path("qa_build") / "summary.json", [
        {"chart_id": r["chart_id"], "n": len(r["questions"]), "ok": sum(q["status"] == "ok" for q in r["questions"])} for r in results
    ])
    print(f"  review page: {write_review(results)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
