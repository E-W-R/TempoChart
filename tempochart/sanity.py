"""Sanity report: latest period per table per test set, eligible series, flags.

    uv run python -m tempochart.sanity        # writes docs/reports/phase1_sanity.{md,csv}

Each test set is checked by actually loading the chart frame (eligible series, truncated),
so the report doubles as an end-to-end test of what chart code will receive.

Flags
-----
SHORT_HISTORY     the table has fewer periods than the eligibility window (max offset + lookback)
FEW_SERIES        fewer than 3 eligible series
INCOMPLETE@set    some eligible series lack a value at that test set's latest period
UNCHANGED@a→b     same latest period in test sets a and b (offsets too close for this frequency)
STALE_DATA        the table's latest period is more than 6 months older than the newest table's
SCHEMA_OUTDATED   the frozen schema was built from older data than is now downloaded
"""

from __future__ import annotations

import argparse
import datetime as dt
import sys

import pandas as pd

from tempochart.config import load_config, path, table_ids
from tempochart.schema import load_chart_frame, load_schema, render_schema_text, window_months
from tempochart.tables import load_meta, write_atomic
from tempochart.testsets import latest_period, test_sets, truncate


def table_row(tid: str) -> dict:
    meta = load_meta(tid)
    art = load_schema(tid)
    e = art["eligibility"]
    d = meta["data"]
    row = {
        "table_id": tid,
        "title": meta["title"],
        "frequency": meta["frequency"],
        "first_period": d["first_period"]["ref_date"],
        "latest_period": d["latest_period"]["ref_date"],
        "schema_latest_period": art["data_latest_period"],
        "series_total": e["n_series_total"],
        "series_eligible": e["n_series_eligible"],
        "schema_tokens": len(render_schema_text(art["schema"])) // 4,
        "suppressed_share": round(d["n_suppressed"] / d["n_rows"], 3) if d["n_rows"] else 0.0,
        "scalar_factors": ";".join(sorted({u["scalar_factor"] for u in d["uom_scalar"]})),
    }
    flags = []
    if e["history_too_short"]:
        flags.append("SHORT_HISTORY")
    if e["n_series_eligible"] < 3:
        flags.append("FEW_SERIES")
    if art["data_latest_period"] != d["latest_period"]["ref_date"]:
        flags.append("SCHEMA_OUTDATED")
    prev = None
    full = load_chart_frame(tid, 0)  # load once, truncate per test set in memory
    for name in test_sets():
        df = truncate(full, meta, name)
        lp = latest_period(df)
        ref = lp["ref_date"] if lp else None
        row[f"latest@{name}"] = ref
        n_latest = int((df["REF_DATE"] == ref).sum()) if ref else 0
        row[f"series_at_latest@{name}"] = n_latest
        if n_latest < e["n_series_eligible"]:
            flags.append(f"INCOMPLETE@{name}")
        if prev and prev[1] == ref:
            flags.append(f"UNCHANGED@{prev[0]}→{name}")
        prev = (name, ref)
    row["flags"] = " ".join(flags)
    return row


def build_report() -> pd.DataFrame:
    df = pd.DataFrame([table_row(t) for t in table_ids()])
    months = df["latest_period"].map(lambda p: pd.Period(p[:7], "M"))
    newest = months.max()
    for i, m in months.items():
        if (newest - m).n > 6:
            df.loc[i, "flags"] = (df.loc[i, "flags"] + " STALE_DATA").strip()
    return df


def to_markdown(df: pd.DataFrame, today: dt.date) -> str:
    cfg = load_config()
    sets = test_sets()
    lines = [
        "# Phase 1 sanity report",
        "",
        f"Generated {today.isoformat()} by `python -m tempochart.sanity`.",
        "",
        "Test sets drop each table's own most recent N months: "
        + ", ".join(f"`{k}` = {v}" for k, v in sets.items())
        + f". Eligible series are clean (non-null, non-suppressed, not terminated) in every period of the last "
        f"{window_months()} months (max offset {max(sets.values())} + lookback {cfg['eligibility']['lookback_months']}). "
        "Latest periods come from loading the actual chart frame.",
        "",
        "## Latest period per test set",
        "",
        "| table | title | " + " | ".join(sets) + " | eligible / all series | schema tokens | flags |",
        "|---|---|" + "---|" * len(sets) + "---|---|---|",
    ]
    for _, r in df.iterrows():
        cells = [r["table_id"], r["title"][:55], *[str(r[f"latest@{s}"]) for s in sets],
                 f"{r['series_eligible']:,} / {r['series_total']:,}", str(r["schema_tokens"]), r["flags"]]
        lines.append("| " + " | ".join(cells) + " |")
    lines += [
        "",
        f"Total schema prompt tokens across tables: ~{df['schema_tokens'].sum():,}.",
        "",
        "## Data quality",
        "",
        "| table | first period | suppressed rows (all history) | scalar factors |",
        "|---|---|---|---|",
    ]
    for _, r in df.iterrows():
        lines.append(f"| {r['table_id']} | {r['first_period']} | {r['suppressed_share']:.1%} | {r['scalar_factors']} |")
    flagged = df[df["flags"] != ""]
    lines += ["", "## Flags", ""]
    lines += [f"- **{r['table_id']}**: {r['flags']}" for _, r in flagged.iterrows()] or ["No flags."]
    lines += ["", "Flag legend: `tempochart/sanity.py` docstring.", ""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.parse_args(argv)
    df = build_report()
    out = path("reports")
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "phase1_sanity.csv", index=False)
    md = to_markdown(df, dt.date.today())
    write_atomic(out / "phase1_sanity.md", md)
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
