"""Render + validate chart modules at every test set, write the contact sheet for review, and freeze.

    uv run python -m tempochart.charts.render                 # render all artifacts/charts/*.py
    uv run python -m tempochart.charts.render --charts 18100004_1 --repair   # one repair request on failure (table charts)
    uv run python -m tempochart.charts.render --freeze        # write artifacts/charts/index.json

Each chart runs in its own subprocess (charts.runner) with a timeout. Outputs:

    build/renders/<test_set>/<chart_id>.png          eval-resolution PNGs (not committed)
    build/renders/reports/<chart_id>.json            full runner result per chart
    build/renders/contact_sheet.html                 every chart at every test set, for the manual review
    docs/reports/phase2_render.md                    pass/fail summary (committed)
    artifacts/charts/review.yaml                     manual review decisions: accept | reject | pending
    artifacts/charts/index.json                      frozen, accepted charts (committed)
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

import yaml

from tempochart.config import ROOT, load_config, path
from tempochart.tables import write_atomic, write_json_atomic
from tempochart.testsets import test_sets


def chart_files(charts_dir: Path, ids: list[str] | None = None, tables: list[str] | None = None) -> list[Path]:
    files = sorted(p for p in charts_dir.glob("*_*.py"))
    if ids:
        files = [p for p in files if p.stem in ids]
    if tables:
        files = [p for p in files if p.stem.split("_")[0] in tables]
    return files


def render_one(chart: Path, out_dir: Path) -> dict:
    result_path = out_dir / "reports" / f"{chart.stem}.json"
    timeout = int(load_config()["charts"]["render_timeout_s"])
    cmd = [sys.executable, "-m", "tempochart.charts.runner", str(chart), "--out-dir", str(out_dir), "--result", str(result_path)]
    try:
        proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"chart_id": chart.stem, "ok": False, "errors": [f"timed out after {timeout}s"]}
    if not result_path.exists():
        return {"chart_id": chart.stem, "ok": False, "harness_error": proc.stderr[-2000:],
                "errors": [f"runner crashed: {proc.stderr[-2000:]}"]}
    return json.loads(result_path.read_text())


def render_all(files: list[Path], out_dir: Path, repair: bool = False, backend: str = "api") -> list[dict]:
    if repair:  # gen pulls in the planner (scipy); a plain render doesn't need it
        from tempochart.charts.gen import has_repair, repair_chart

    results = []
    for f in files:
        r = render_one(f, out_dir)
        # Repair only chart failures: a harness error (unreadable data, crashed runner) says nothing about the code.
        if not r["ok"] and repair and "harness_error" not in r and not has_repair(f.stem):
            print(f"  {f.stem}: FAIL, asking Claude for one repair")
            try:
                rep = repair_chart(f.stem, r["errors"], backend=backend)
            except Exception as ex:  # noqa: BLE001 - e.g. usage limit reached; keep rendering the rest
                print(f"  {f.stem}: repair call failed: {type(ex).__name__}: {str(ex)[:200]}")
                rep = {}
            if rep.get("repaired"):
                r = render_one(f, out_dir)
                r["repaired"] = True
        results.append(r)
        status = "ok  " if r["ok"] else ("HARN" if "harness_error" in r else "FAIL")
        print(f"  {status} {f.stem:<12} {r.get('library') or '':<10} {r.get('chart_type') or '':<12} "
              + ("" if r["ok"] else r["errors"][0].splitlines()[0][:100]))
    return results


# ----------------------------------------------------------------------------- reports


def write_summary(results: list[dict]) -> Path:
    p = path("reports") / "phase2_render.md"
    ok = [r for r in results if r["ok"]]
    by = lambda key: Counter(r.get(key) for r in ok)  # noqa: E731
    lines = [
        "# Render report",
        "",
        f"Generated {dt.date.today().isoformat()} by `python -m tempochart.charts.render`. Each chart runs at every test set "
        f"({', '.join(test_sets())}); it passes if the contract checks, the render and the cross-test-set stability checks all pass.",
        "",
        f"**{len(ok)} / {len(results)} charts pass.**",
        "",
        "| library | " + " | ".join(load_config()["charts"]["libraries"]) + " |",
        "|---|" + "---|" * len(load_config()["charts"]["libraries"]),
        "| passing | " + " | ".join(str(by("library").get(l, 0)) for l in load_config()["charts"]["libraries"]) + " |",
        "",
        "Chart types (passing): " + ", ".join(f"{k} {v}" for k, v in sorted(by("chart_type").items())),
        "",
        "| chart | library | style | type | time | result |",
        "|---|---|---|---|---|---|",
    ]
    for r in results:
        res = "ok" + (" (repaired)" if r.get("repaired") else "") if r["ok"] else "FAIL: " + r["errors"][0].splitlines()[0][:120].replace("|", "/")
        style = ", ".join(f"{v}" for v in (r.get("style") or {}).values())
        lines.append(f"| {r['chart_id']} | {r.get('library', '')} | {style} | {r.get('chart_type', '')} | {r.get('time_mode', '')} | {res} |")
    p.parent.mkdir(parents=True, exist_ok=True)
    write_atomic(p, "\n".join(lines) + "\n")
    return p


def write_contact_sheet(results: list[dict], out_dir: Path) -> Path:
    sets = list(test_sets())
    review = load_review()
    rows = []
    for r in results:
        cells = []
        for ts in sets:
            t = r.get("test_sets", {}).get(ts, {})
            png = t.get("png")
            rel = Path(png).relative_to(out_dir) if png else None
            latest = (t.get("summary") or {}).get("latest_period", "")
            cells.append(f'<td><img src="{rel}" loading="lazy"><div class="cap">{ts} · latest {latest}</div></td>'
                         if rel else f'<td class="missing">{ts}: no image</td>')
        spec = r.get("chart_spec") or {}
        errs = "".join(f"<li>{html.escape(e)}</li>" for e in r.get("errors", []))
        warns = "".join(f"<li>{html.escape(w)}</li>" for w in r.get("warnings", []))
        status = review.get(r["chart_id"], {}).get("status", "pending")
        rows.append(
            f'<tr class="{"ok" if r["ok"] else "fail"}"><th><b>{r["chart_id"]}</b><br>{r.get("library")} · '
            f'{html.escape(json.dumps(r.get("style")))}<br>{r.get("chart_type")} / {r.get("time_mode")}<br>'
            f'review: <b>{status}</b><br><small>{html.escape(spec.get("title", ""))}</small>'
            f'<ul class="err">{errs}</ul><ul class="warn">{warns}</ul></th>{"".join(cells)}</tr>'
        )
    doc = f"""<!doctype html><meta charset="utf-8"><title>TempoChart contact sheet</title>
<style>
body{{font:13px system-ui,sans-serif;margin:16px;background:#fafafa;color:#222}}
table{{border-collapse:collapse}} td,th{{border:1px solid #ddd;padding:6px;vertical-align:top;background:#fff}}
th{{text-align:left;width:220px;font-weight:normal}} img{{width:400px;height:300px;display:block}}
tr.fail th{{background:#fde8e8}} .cap{{color:#666;font-size:11px}} .err{{color:#b00020}} .warn{{color:#8a6d00}}
ul{{padding-left:16px;margin:4px 0}} .missing{{color:#b00020;width:400px}}
</style>
<h1>TempoChart contact sheet</h1>
<p>Review each chart at every test set, then set <code>accept</code> or <code>reject</code> in
<code>artifacts/charts/review.yaml</code>. Reject charts that are unreadable or overplotted, that show the wrong latest
period, or that write data values on marks.</p>
<table><tr><th>chart</th>{"".join(f"<th>{ts}</th>" for ts in sets)}</tr>{"".join(rows)}</table>"""
    p = out_dir / "contact_sheet.html"
    write_atomic(p, doc)
    return p


# ----------------------------------------------------------------------------- review + freeze


def review_path() -> Path:
    return path("charts") / "review.yaml"


def load_review() -> dict:
    p = review_path()
    return (yaml.safe_load(p.read_text()) or {}) if p.exists() else {}


def update_review(results: list[dict]) -> None:
    """Add a `pending` entry for every passing chart not yet reviewed (never overwrites decisions)."""
    review = load_review()
    for r in results:
        if r["ok"]:
            review.setdefault(r["chart_id"], {"status": "pending", "note": ""})
    review_path().parent.mkdir(parents=True, exist_ok=True)
    write_atomic(
        review_path(),
        "# Manual visual review: status is accept | reject | pending.\n"
        + yaml.safe_dump(dict(sorted(review.items())), sort_keys=False, allow_unicode=True)
    )


def freeze(out_dir: Path) -> int:
    review = load_review()
    reports = {p.stem: json.loads(p.read_text()) for p in (out_dir / "reports").glob("*.json")}
    entries, problems = [], []
    for cid, rv in sorted(review.items()):
        if rv.get("status") != "accept":
            continue
        r = reports.get(cid)
        src = path("charts") / f"{cid}.py"
        if not r or not r["ok"]:
            problems.append(f"{cid}: accepted but its last render did not pass")
            continue
        if hashlib.sha256(src.read_bytes()).hexdigest() != r["source_sha256"]:
            problems.append(f"{cid}: source changed since its last render; re-render first")
            continue
        entries.append({
            "chart_id": cid,
            "table_id": r["table_id"],
            "file": str(src.relative_to(ROOT)),
            "source_sha256": r["source_sha256"],
            "chart_spec": r["chart_spec"],
            "review_note": rv.get("note", ""),
        })
    pending = [c for c, rv in review.items() if rv.get("status") == "pending"]
    if problems or pending:
        for p in problems:
            print(f"  [FAIL] {p}", file=sys.stderr)
        if pending:
            print(f"  [FAIL] {len(pending)} charts still pending review: {pending[:10]}", file=sys.stderr)
        return 1
    count = lambda k: dict(Counter(e["chart_spec"][k] for e in entries))  # noqa: E731
    index = {
        "frozen_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "n_charts": len(entries),
        "by_library": count("library"),
        "by_chart_type": count("chart_type"),
        "by_table": dict(Counter(e["table_id"] for e in entries)),
        "charts": entries,
    }
    write_json_atomic(path("charts") / "index.json", index)
    print(f"  froze {len(entries)} charts -> artifacts/charts/index.json")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--charts", nargs="*", help="chart ids (default: all)")
    ap.add_argument("--tables", nargs="*")
    ap.add_argument("--charts-dir", type=Path, default=None, help="default: paths.charts")
    ap.add_argument("--repair", action="store_true", help="on failure, ask Claude once for a fix (table charts)")
    ap.add_argument("--backend", choices=["api", "cli"], default="api", help="for --repair (see charts.gen)")
    ap.add_argument("--freeze", action="store_true", help="write index.json from review.yaml")
    args = ap.parse_args(argv)
    out_dir = path("renders")
    if args.freeze:
        return freeze(out_dir)
    files = chart_files(args.charts_dir or path("charts"), args.charts, args.tables)
    if not files:
        print("no chart modules found")
        return 1
    results = render_all(files, out_dir, repair=args.repair, backend=args.backend)
    write_json_atomic(out_dir / "summary.json", results)
    if (args.charts_dir or path("charts")) == path("charts"):
        update_review(results)
        print(f"  summary: {write_summary(results).relative_to(ROOT)}")
    print(f"  contact sheet: {write_contact_sheet(results, out_dir)}")
    return 0 if all(r["ok"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
