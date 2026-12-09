"""Build the evaluation set: render every chart, validate every question, export per test set.

    uv run python -m tempochart.build --jobs 8                 # render + validate + export
    uv run python -m tempochart.build --skip-render --skip-validate   # re-export only
    uv run python -m tempochart.build --accept-all ...         # mark every passing chart accepted, then freeze

Render and validation reuse tempochart.charts.render and tempochart.qa.validate (one subprocess per chart),
run --jobs charts at a time, and write their shared reports once at the end.

Outputs (not committed), for each test set <ts>:

    build/eval/<ts>/questions.jsonl   what the model sees: qid, chart, question text as shown, unit, image
    build/eval/<ts>/answers.jsonl     what the scorer reads: unrounded gold value, display string, unit,
                                      scoring, span, options as shown, member -> label map
    build/eval/manifest.json          data download times, latest period per table, code hashes, counts

A question is exported only if its chart is frozen (artifacts/charts/index.json) and it passed validation
at every test set, so every test set has the same question ids.
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import contextlib
import datetime as dt
import hashlib
import json
import sys
import threading
from collections import Counter
from pathlib import Path

import yaml

from tempochart.charts import render
from tempochart.config import ROOT, path
from tempochart.qa import validate
from tempochart.tables import write_atomic, write_json_atomic
from tempochart.testsets import test_sets


def eval_dir() -> Path:
    return path("qa_build").parent / "eval"


class Gate:
    """Limit how many charts of big tables run at once: each needs GBs of RAM for its table."""

    def __init__(self):
        self.big = threading.Semaphore(2)     # parquet > 15 MB
        self.huge = threading.Semaphore(1)    # parquet > 40 MB (14100036: 10.7M rows)

    @contextlib.contextmanager
    def __call__(self, table_id: str):
        size = (path("tables") / f"{table_id}.parquet").stat().st_size
        with contextlib.ExitStack() as st:
            if size > 15e6:
                st.enter_context(self.big)
            if size > 40e6:
                st.enter_context(self.huge)
            yield


def table_size(chart_id: str) -> int:
    return (path("tables") / f"{chart_id.split('_')[0]}.parquet").stat().st_size


def up_to_date(f: Path) -> dict | None:
    """The chart's last render report, if it passed on the current data and source."""
    rp = path("renders") / "reports" / f"{f.stem}.json"
    if not rp.exists():
        return None
    r = json.loads(rp.read_text())
    parquet = path("tables") / f"{f.stem.split('_')[0]}.parquet"
    if r.get("ok") and r.get("source_sha256") == sha256(f) and rp.stat().st_mtime > parquet.stat().st_mtime:
        return r
    return None


def run_render(jobs: int) -> list[dict]:
    files = render.chart_files(path("charts"))
    out_dir = path("renders")
    gate = Gate()
    results: dict[str, dict] = {}
    todo = []
    for f in files:
        r = up_to_date(f)
        if r:
            results[f.stem] = r
        else:
            todo.append(f)
    todo.sort(key=lambda f: table_size(f.stem))  # small tables first, so gated big-table charts don't idle the pool
    print(f"render: {len(results)} charts already rendered on the current data, {len(todo)} to render", flush=True)

    def one(f: Path) -> dict:
        with gate(f.stem.split("_")[0]):
            return render.render_one(f, out_dir)

    with cf.ThreadPoolExecutor(jobs) as ex:
        futs = {ex.submit(one, f): f for f in todo}
        for i, fut in enumerate(cf.as_completed(futs), 1):
            f = futs[fut]
            try:
                r = fut.result()
            except Exception as e:  # noqa: BLE001
                r = {"chart_id": f.stem, "ok": False, "errors": [f"driver: {type(e).__name__}: {e}"]}
            results[f.stem] = r
            status = "ok  " if r["ok"] else ("HARN" if "harness_error" in r else "FAIL")
            print(f"  [{i}/{len(todo)}] {status} {f.stem:<12} " + ("" if r["ok"] else r["errors"][0].splitlines()[0][:120]), flush=True)
    ordered = [results[f.stem] for f in files]
    write_json_atomic(out_dir / "summary.json", ordered)
    render.update_review(ordered)
    render.write_summary(ordered)
    render.write_contact_sheet(ordered, out_dir)
    ok = sum(r["ok"] for r in ordered)
    print(f"render: {ok}/{len(ordered)} charts pass", flush=True)
    return ordered


def accept_all() -> None:
    """Accept every chart whose latest render passed (user decision, 2026-12-06). Charts whose module is gone
    leave the review; charts whose latest render failed are marked `reject`."""
    review = {cid: rv for cid, rv in render.load_review().items() if (path("charts") / f"{cid}.py").exists()}
    reports = path("renders") / "reports"
    for cid, rv in review.items():
        rp = reports / f"{cid}.json"
        ok = rp.exists() and json.loads(rp.read_text()).get("ok")
        if rv.get("status") in ("pending", "accept") and not ok:
            rv["status"] = "reject"
            rv["note"] = ((rv.get("note") or "") + " fails render on the 2026-12-06 data").strip()
        elif rv.get("status") == "pending":
            rv["status"] = "accept"
            rv["note"] = ((rv.get("note") or "") + " accepted in bulk for evaluation (2026-12-06)").strip()
    write_atomic(
        render.review_path(),
        "# Manual visual review: status is accept | reject | pending.\n"
        + yaml.safe_dump(dict(sorted(review.items())), sort_keys=False, allow_unicode=True),
    )


def run_validate(chart_ids: list[str], jobs: int) -> list[dict]:
    results: dict[str, dict] = {}
    chart_ids = sorted(chart_ids, key=table_size)
    gate = Gate()

    def one(cid: str) -> dict:
        with gate(cid.split("_")[0]):
            return validate.validate_chart(cid)

    with cf.ThreadPoolExecutor(jobs) as ex:
        futs = {ex.submit(one, cid): cid for cid in chart_ids}
        for i, fut in enumerate(cf.as_completed(futs), 1):
            cid = futs[fut]
            res = fut.result()
            results[cid] = res
            qs = res["questions"]
            ok = sum(q["status"] == "ok" for q in qs)
            print(f"  [{i}/{len(chart_ids)}] {cid}: {ok}/{len(qs)} pass{'  HARNESS ERROR' if res.get('harness_error') else ''}", flush=True)
    ordered = [results[c] for c in chart_ids]
    write_json_atomic(path("qa_build") / "summary.json", [
        {"chart_id": r["chart_id"], "n": len(r["questions"]), "ok": sum(q["status"] == "ok" for q in r["questions"])} for r in ordered
    ])
    validate.write_review(ordered)
    n = sum(len(r["questions"]) for r in ordered)
    ok = sum(q["status"] == "ok" for r in ordered for q in r["questions"])
    print(f"validate: {ok}/{n} questions pass", flush=True)
    return ordered


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def export() -> dict:
    index = json.loads((path("charts") / "index.json").read_text())
    frozen = {c["chart_id"]: c for c in index["charts"]}
    sets = list(test_sets())
    rows = {ts: ([], []) for ts in sets}
    counts: Counter = Counter()
    latest: dict[str, dict] = {}
    for cid in sorted(frozen):
        qp = path("qa_build") / f"{cid}.json"
        if not qp.exists():
            counts["chart_not_validated"] += 1
            continue
        res = json.loads(qp.read_text())
        rep = json.loads((path("renders") / "reports" / f"{cid}.json").read_text())
        spec = frozen[cid]["chart_spec"]
        for ts in sets:
            latest.setdefault(res["table_id"], {})[ts] = ((rep.get("test_sets", {}).get(ts) or {}).get("summary") or {}).get("latest_period")
        for q in res["questions"]:
            if q["status"] != "ok":
                counts["dropped"] += 1
                continue
            if any(ts not in q["answers"] for ts in sets):
                counts["missing_test_set"] += 1
                continue
            counts["ok"] += 1
            for ts in sets:
                png = path("renders") / ts / f"{cid}.png"
                text = q["texts"].get(ts) or q["text"]
                rows[ts][0].append({
                    "qid": q["id"], "chart_id": cid, "table_id": res["table_id"], "test_set": ts,
                    "chart_type": res["chart_type"], "library": spec.get("library"), "time_mode": res["time_mode"],
                    "question_type": q["question_type"], "answer_type": q["answer_type"],
                    "text": text, "unit": q.get("unit"),
                    "image": str(png.relative_to(ROOT)), "image_sha256": sha256(png),
                })
                rows[ts][1].append({
                    "qid": q["id"], "test_set": ts, "answer_type": q["answer_type"], "question_type": q["question_type"],
                    "gold": q["canon"].get(ts), "display": q["answers"][ts], "unit": q.get("unit"),
                    "scoring": q.get("scoring"), "span": q["spans"].get(ts),
                    "options": q["options_shown"].get(ts) or q.get("options"),
                    "binary_form": validate.binary_form(text) if q["answer_type"] == "binary" else None,
                    "labels": (res.get("labels") or {}).get(ts, {}),
                })
    out = eval_dir()
    for ts in sets:
        (out / ts).mkdir(parents=True, exist_ok=True)
        for name, data in zip(("questions", "answers"), rows[ts]):
            write_atomic(out / ts / f"{name}.jsonl", "".join(json.dumps(r, default=str) + "\n" for r in data))
    meta_dir = path("tables")
    manifest = {
        "built_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "n_charts": len(frozen), "counts": dict(counts), "n_questions_per_test_set": counts["ok"],
        "latest_period": latest,
        "downloads": {p.name.split(".")[0]: json.loads(p.read_text()).get("download") for p in sorted(meta_dir.glob("*.meta.json"))},
        "chart_sources": {cid: c["source_sha256"] for cid, c in frozen.items()},
        "qa_sources": {p.stem: sha256(p) for p in sorted(path("qa").glob("*_*.json"))},
    }
    write_json_atomic(out / "manifest.json", manifest)
    print(f"export: {counts['ok']} questions per test set ({dict(counts)}) -> {out.relative_to(ROOT)}", flush=True)
    return manifest


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--skip-render", action="store_true")
    ap.add_argument("--skip-validate", action="store_true")
    ap.add_argument("--accept-all", action="store_true", help="accept every pending chart in review.yaml before freezing")
    args = ap.parse_args(argv)
    if not args.skip_render:
        run_render(args.jobs)
    if args.accept_all:
        accept_all()
    if render.freeze(path("renders")):
        print("freeze failed; see above", file=sys.stderr)
        return 1
    if not args.skip_validate:
        index = json.loads((path("charts") / "index.json").read_text())
        run_validate([c["chart_id"] for c in index["charts"]], args.jobs)
    export()
    return 0


if __name__ == "__main__":
    sys.exit(main())
