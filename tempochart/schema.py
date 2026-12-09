"""Eligible series + compact data schema per table (input to chart and Q/A generation).

    uv run python -m tempochart.schema             # build missing schemas
    uv run python -m tempochart.schema --refresh   # rebuild all (changes the frozen artifacts!)

Eligible series: not terminated, and a non-null, non-suppressed VALUE in every published period
of the last (max test-set offset + eligibility.lookback_months) months, so the most recent
`lookback_months` are clean in every test set. (A period is published if any series of the
table has a value in it; a school-months-only survey has no May-August periods.) Chart code
receives the full history of the eligible series; older periods may have gaps, and the schema
describes how far back series go (`history`).

Each artifacts/schemas/<id>.json is frozen once written: chart code is generated against it,
so later data updates must not silently change which series exist. It holds
  - `schema`: what the generation prompts see (no data values, no dates)
  - `eligible_vectors`: the StatCan VECTOR ids chart code is allowed to read
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from collections import Counter
from typing import Any

import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

from tempochart.config import load_config, path, table_ids
from tempochart.tables import load_meta, parquet_path, table_periods, write_json_atomic
from tempochart.testsets import anchor, shift_months, test_sets, truncate

# Columns chart code receives (dimension columns are added per table).
FRAME_COLUMNS = ["REF_DATE", "period_start", "period_end", "UOM", "SCALAR_FACTOR", "VALUE"]


def schema_path(table_id: str):
    return path("schemas") / f"{table_id}.json"


def window_months() -> int:
    return max(test_sets().values()) + int(load_config()["eligibility"]["lookback_months"])


# ----------------------------------------------------------------------------- eligibility


def eligible_series(table_id: str, meta: dict) -> tuple[pd.DataFrame, dict[str, Any]]:
    """One row per eligible series (VECTOR + dimension members + UOM/SCALAR_FACTOR).

    Periods in which the table publishes no value at all (e.g. a school-months-only survey has no
    May-August data) are not part of the grid: a series must be clean in every *published* period
    of the window.
    """
    dims = list(meta["dimension_columns"])
    win_start = shift_months(anchor(meta), -window_months() + 1)

    tbl = pq.read_table(
        parquet_path(table_id),
        columns=["VECTOR", "period_start", "VALUE", "suppressed", "TERMINATED", "UOM", "SCALAR_FACTOR", *dims],
        filters=[("period_start", ">=", win_start)],
    )
    valid = pc.and_(
        pc.and_(pc.is_valid(tbl["VALUE"]), pc.invert(tbl["suppressed"])),
        pc.is_null(tbl["TERMINATED"]),
    )
    tbl = tbl.append_column("valid", pc.cast(valid, pa.int32()))
    per_period = tbl.group_by("period_start").aggregate([("valid", "max")])
    n_periods = per_period.num_rows
    n_win = pc.sum(per_period["valid_max"]).as_py() or 0  # published periods in the window
    if not n_win:
        raise ValueError(f"{table_id}: no published values in the eligibility window")
    # Published periods in the first `lookback_months` of the window = what the oldest test set keeps.
    guard_end = shift_months(win_start, int(load_config()["eligibility"]["lookback_months"]))
    pub = per_period.filter(pc.equal(per_period["valid_max"], 1))
    n_guaranteed = pc.sum(pc.less(pub["period_start"], pa.scalar(guard_end, pa.date32()))).as_py()
    agg = tbl.group_by("VECTOR").aggregate([("valid", "sum"), ("valid", "count")])
    ok = agg.filter(pc.equal(agg["valid_sum"], n_win))
    n_total = agg.num_rows
    ok_vectors = ok["VECTOR"]

    latest = tbl.filter(pc.equal(tbl["period_start"], pa.scalar(anchor(meta), pa.date32())))
    latest = latest.filter(pc.is_in(latest["VECTOR"], value_set=ok_vectors))
    df = latest.select(["VECTOR", *dims, "UOM", "SCALAR_FACTOR"]).to_pandas()
    if df["VECTOR"].duplicated().any():
        raise ValueError(f"{table_id}: a VECTOR has several rows in one period")
    stats = {
        "window_months": window_months(),
        "window_start": win_start.isoformat(),
        "periods_in_window": n_win,
        "unpublished_periods_in_window": n_periods - n_win,
        "clean_periods_guaranteed": n_guaranteed,
        "n_series_total": n_total,
        "n_series_eligible": len(df),
        "history_too_short": n_periods < window_months(),
    }
    return df.sort_values("VECTOR", key=lambda s: s.str.lstrip("v").astype(int)).reset_index(drop=True), stats


MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
               "October", "November", "December"]


def history_stats(table_id: str, meta: dict, vectors: list[str]) -> dict[str, Any]:
    """How far back the eligible series go (prompt-facing; lengths only, no dates).

    The grid is the table's published periods (those with at least one valid value). A series'
    history is its run of consecutive grid periods with a valid value, ending at the latest period.
    """
    tbl = pq.read_table(
        parquet_path(table_id), columns=["VECTOR", "period_start", "VALUE", "suppressed"],
        filters=[("VECTOR", "in", vectors)],
    )
    valid = pc.and_(pc.is_valid(tbl["VALUE"]), pc.invert(tbl["suppressed"]))
    df = tbl.filter(valid).select(["VECTOR", "period_start"]).to_pandas(date_as_object=False)
    grid = pd.Index(sorted(df["period_start"].unique()))
    g = grid.get_indexer(df["period_start"])
    df = df.assign(g=g).sort_values(["VECTOR", "g"], ascending=[True, False])
    rank = df.groupby("VECTOR", sort=False).cumcount()
    run = (df["g"] + rank == len(grid) - 1).groupby(df["VECTOR"], sort=False).sum()
    latest = grid[-1]
    years = lambda n: round((latest - grid[len(grid) - int(n)]).days / 365.25 + 1 / 12, 1) if n else 0.0
    q = run.quantile([0, 0.25, 0.5, 0.75, 1.0], interpolation="lower")
    out: dict[str, Any] = {
        "table_years": years(len(grid)),
        "series_years": {k: years(v) for k, v in zip(("min", "p25", "median", "p75", "max"), q)},
        "series_periods": {k: int(v) for k, v in zip(("min", "p25", "median", "p75", "max"), q)},
        "unpublished_months": [],
    }
    if meta["frequency"] == "monthly":
        recent = grid[grid > latest - pd.DateOffset(years=5)]
        published = {d.month for d in recent}
        out["unpublished_months"] = [MONTH_NAMES[m - 1] for m in range(1, 13) if m not in published]
    out["_run"] = run  # per-VECTOR run lengths, used for member annotations (not serialised)
    out["_years"] = years
    return out


# ----------------------------------------------------------------------------- schema


def _member_tree(meta: dict, dim_name: str) -> list[dict]:
    """Metadata members of a dimension in metadata order, with hierarchy depth."""
    dims = {d["name"]: d for d in meta["metadata_csv"].get("dimensions", [])}
    members = dims.get(dim_name, {}).get("members", [])
    by_id = {m["member_id"]: m for m in members}

    def depth(m, seen=()):
        p = m.get("parent_member_id")
        if p is None or p not in by_id or p in seen:
            return 0
        return 1 + depth(by_id[p], (*seen, m["member_id"]))

    return [{"name": m["name"], "depth": depth(m)} for m in members]


def _determines(df: pd.DataFrame, col: str, target: str) -> bool:
    return bool((df.groupby(col, observed=True)[target].nunique() <= 1).all())


def build_schema(table_id: str) -> dict[str, Any]:
    meta = load_meta(table_id)
    cap = int(load_config()["eligibility"].get("max_members_per_dimension", 60))
    elig, stats = eligible_series(table_id, meta)
    dim_cols = list(meta["dimension_columns"])
    hist = history_stats(table_id, meta, list(elig["VECTOR"]))
    run_years = elig["VECTOR"].map(hist.pop("_run")).map(hist.pop("_years"))
    short = 0.75 * hist["series_years"]["p75"]  # members typically shorter than this get annotated

    # Which dimension (if any) determines the unit? e.g. LFS "Unemployment rate" -> Percentage.
    unit_cols = [c for c in ("UOM", "SCALAR_FACTOR") if elig[c].nunique() > 1]
    unit_dim = None
    if unit_cols:
        cands = [c for c in dim_cols if all(_determines(elig, c, u) for u in unit_cols)]
        unit_dim = min(cands, key=lambda c: elig[c].nunique()) if cands else None

    dimensions = []
    for col in dim_cols:
        present = set(elig[col].astype(str))
        tree = [m for m in _member_tree(meta, meta["dimension_columns"][col]) if m["name"] in present]
        known = {m["name"] for m in tree}
        tree += [{"name": n, "depth": 0} for n in sorted(present - known)]  # members missing from metadata
        # Depth-prune to the cap: keep the shallowest levels that fit.
        depth_counts = Counter(m["depth"] for m in tree)
        keep_depth, running = 0, 0
        for d in sorted(depth_counts):
            if running + depth_counts[d] > cap and running > 0:
                break
            running += depth_counts[d]
            keep_depth = d
        shown = [m for m in tree if m["depth"] <= keep_depth][:cap]
        if col == unit_dim:
            units = elig.groupby(col, observed=True)[["UOM", "SCALAR_FACTOR"]].first()
            for m in shown:
                u = units.loc[m["name"]]
                m["unit"] = _unit_label(u.UOM, u.SCALAR_FACTOR)
        member_years = run_years.groupby(elig[col].astype(str)).median()
        for m in shown:
            y = float(member_years.get(m["name"], 0.0))
            if y < short:
                m["history_years"] = round(y) if y >= 2 else round(y, 1)
        dimensions.append({
            "column": col,
            "n_members": len(tree),
            "members": shown,
            "n_omitted": len(tree) - len(shown),
        })

    units = sorted({(r.UOM, r.SCALAR_FACTOR) for r in elig[["UOM", "SCALAR_FACTOR"]].drop_duplicates().itertuples()})
    unit_counts = Counter(_unit_label(u, f) for u, f in zip(elig["UOM"], elig["SCALAR_FACTOR"]))
    n_cross = 1
    for d in dimensions:
        n_cross *= d["n_members"]
    schema = {
        "table_id": table_id,
        "title": meta["title"],
        "frequency": meta["frequency"],
        "columns": [*FRAME_COLUMNS[:3], *dim_cols, *FRAME_COLUMNS[3:]],
        "units": [{"uom": u, "scalar_factor": s} for u, s in units],
        "unit_dimension": unit_dim,
        "default_unit": unit_counts.most_common(1)[0][0],
        "n_series": len(elig),
        "n_combinations": n_cross,
        "clean_periods_guaranteed": stats["clean_periods_guaranteed"],
        "history": hist,
        "dimensions": dimensions,
    }
    return {
        "table_id": table_id,
        "built_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "data_latest_period": meta["data"]["latest_period"]["ref_date"],
        "eligibility": stats,
        "schema": schema,
        "eligible_vectors": [int(v.lstrip("v")) for v in elig["VECTOR"]],
    }


def _unit_label(uom: str, scalar: str) -> str:
    if scalar == "units" or scalar.lower() in uom.lower():
        return uom
    return f"{uom} ({scalar})"


def render_schema_text(schema: dict[str, Any]) -> str:
    """Compact prompt text for one table's schema."""
    lines = [
        f"Table {schema['table_id']}: {schema['title']}",
        f"Frequency: {schema['frequency']}",
        "DataFrame columns: " + ", ".join(schema["columns"]),
        "  REF_DATE: StatCan period label (str); period_start/period_end: datetime64; VALUE: float",
    ]
    default = schema["default_unit"]
    if schema["unit_dimension"]:
        lines.append(
            f"Units: {default} unless a '{schema['unit_dimension']}' member is marked {{unit: ...}} (the marker is not part "
            "of the member name); never mix units on one axis."
        )
    else:
        lines.append(f"Units: {default}")
    if schema["n_series"] == schema["n_combinations"]:
        lines.append("Every combination of the members below is available.")
    else:
        lines.append(
            f"{schema['n_series']} of {schema['n_combinations']} member combinations are available (the rest are not "
            "published, suppressed or have gaps); prefer totals and broad groups. A selection with no rows is an error."
        )
    h = schema.get("history")
    if h:
        y = h["series_years"]
        lines.append(
            f"History (current data): the table goes back about {h['table_years']:g} years. Available series have "
            f"{y['min']:g}-{y['max']:g} years of unbroken data up to the latest period (median {y['median']:g}, middle "
            f"half {y['p25']:g}-{y['p75']:g}). Older periods can have gaps or start later for some series; "
            "rows without a value are absent."
        )
        if h["unpublished_months"]:
            lines.append(
                "Not published in " + ", ".join(h["unpublished_months"]) + ": these months have no rows, so "
                "consecutive periods in df skip them."
            )
    lines.append(
        f"Every available series has a value in each of the last {schema['clean_periods_guaranteed']} "
        "published periods of every snapshot."
    )
    if h and any(m.get("history_years") is not None for d in schema["dimensions"] for m in d["members"]):
        lines.append("Members marked {~N y} typically have only about N years of unbroken history.")
    for d in schema["dimensions"]:
        extra = f", {d['n_omitted']} deeper members omitted" if d["n_omitted"] else ""
        lines.append(f"\nDimension '{d['column']}' ({d['n_members']} members{extra}):")
        for m in d["members"]:
            unit = f" {{unit: {m['unit']}}}" if m.get("unit") not in (None, default) else ""
            hy = f" {{~{m['history_years']:g} y}}" if m.get("history_years") is not None else ""
            lines.append(f"{'  ' * (m['depth'] + 1)}- {m['name']}{unit}{hy}")
    return "\n".join(lines)


def load_schema(table_id: str) -> dict[str, Any]:
    return json.loads(schema_path(table_id).read_text())


def load_chart_frame(table_id: str, test_set: str | int) -> pd.DataFrame:
    """The frame chart/answer code receives: eligible series only, rows with a usable VALUE,
    truncated to `test_set`."""
    meta = load_meta(table_id)
    art = load_schema(table_id)
    cols = art["schema"]["columns"]
    vecs = [f"v{v}" for v in art["eligible_vectors"]]
    tbl = pq.read_table(parquet_path(table_id), columns=[*cols, "suppressed", "VECTOR"], filters=[("VECTOR", "in", vecs)])
    df = tbl.to_pandas(date_as_object=False)
    df = df[df["VALUE"].notna() & ~df["suppressed"]][cols]
    for c in cols:
        if df[c].dtype == object:
            df[c] = df[c].astype("category")
    return truncate(df, meta, test_set).reset_index(drop=True)


# ----------------------------------------------------------------------------- CLI


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tables", nargs="*")
    ap.add_argument("--refresh", action="store_true", help="rebuild even if a frozen schema exists")
    args = ap.parse_args(argv)
    failures = []
    for tid in args.tables or table_ids():
        p = schema_path(tid)
        try:
            if p.exists() and not args.refresh:
                art = load_schema(tid)
                tag = "frozen"
            else:
                art = build_schema(tid)
                write_json_atomic(p, art)
                tag = "built"
            e = art["eligibility"]
            text = render_schema_text(art["schema"])
            print(
                f"  {tid} {tag:<6} eligible {e['n_series_eligible']:>5}/{e['n_series_total']:<6} series  "
                f"~{len(text) // 4:>5} prompt tokens  {art['schema']['title'][:50]}"
            )
        except Exception as ex:  # noqa: BLE001
            failures.append(tid)
            print(f"  [FAIL] {tid}: {type(ex).__name__}: {ex}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
