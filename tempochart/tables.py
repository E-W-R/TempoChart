"""Read/write helpers for the processed table store (data/tables/<id>.parquet + .meta.json)."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import pandas as pd
import pyarrow.parquet as pq

from tempochart.config import path

# Columns StatCan puts in every data CSV; everything else is a dimension column.
STANDARD_COLUMNS = [
    "REF_DATE", "GEO", "DGUID", "UOM", "UOM_ID", "SCALAR_FACTOR", "SCALAR_ID",
    "VECTOR", "COORDINATE", "VALUE", "STATUS", "SYMBOL", "TERMINATED", "DECIMALS",
]
# Standard columns we drop from the tidy table (ids duplicated by their text labels).
DROPPED_COLUMNS = ["DGUID", "UOM_ID", "SCALAR_ID"]

SCALAR_MULTIPLIERS = {
    "units": 1,
    "tens": 10,
    "hundreds": 100,
    "thousands": 1_000,
    "tens of thousands": 10_000,
    "hundreds of thousands": 100_000,
    "millions": 1_000_000,
    "tens of millions": 10_000_000,
    "hundreds of millions": 100_000_000,
    "billions": 1_000_000_000,
}


def parquet_path(table_id: str) -> Path:
    return path("tables") / f"{table_id}.parquet"


def meta_path(table_id: str) -> Path:
    return path("tables") / f"{table_id}.meta.json"


def raw_dir(table_id: str) -> Path:
    return path("raw") / table_id


def load_meta(table_id: str) -> dict[str, Any]:
    return json.loads(meta_path(table_id).read_text())


def save_meta(table_id: str, meta: dict[str, Any]) -> None:
    write_json_atomic(meta_path(table_id), meta)


def update_meta(table_id: str, **sections: Any) -> dict[str, Any]:
    meta = load_meta(table_id)
    meta.update(sections)
    save_meta(table_id, meta)
    return meta


def write_atomic(p: Path, data: str | bytes) -> None:
    """Write to a temp file, then rename over `p`, so an interrupted write never leaves a truncated file."""
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    if isinstance(data, bytes):
        tmp.write_bytes(data)
    else:
        tmp.write_text(data)
    os.replace(tmp, p)


def write_json_atomic(p: Path, obj: Any) -> None:
    write_atomic(p, json.dumps(obj, indent=2, ensure_ascii=False, default=str))


def string_columns(table_id: str) -> list[str]:
    schema = pq.read_schema(parquet_path(table_id))
    return [f.name for f in schema if str(f.type) in ("string", "large_string")]


def load_table(
    table_id: str,
    columns: list[str] | None = None,
    filters: list | None = None,
    drop_suppressed: bool = False,
) -> pd.DataFrame:
    """Load a tidy table. String columns come back as pandas categoricals (memory-cheap);
    period_start / period_end come back as datetime64.

    `filters` uses pyarrow syntax, e.g. [("GEO", "==", "Canada")] or [("GEO", "in", [...])].
    """
    p = parquet_path(table_id)
    str_cols = string_columns(table_id)
    if columns is not None and drop_suppressed and "suppressed" not in columns:
        columns = [*columns, "suppressed"]
    tbl = pq.read_table(
        p,
        columns=columns,
        filters=filters,
        read_dictionary=[c for c in str_cols if columns is None or c in columns],
    )
    df = tbl.to_pandas(date_as_object=False)
    if drop_suppressed:
        df = df[~df["suppressed"]].reset_index(drop=True)
    return df


def table_periods(table_id: str) -> list[tuple[str, "Period"]]:
    """Distinct (REF_DATE, Period) in the table, sorted by start."""
    from tempochart.periods import Period

    tbl = pq.read_table(parquet_path(table_id), columns=["REF_DATE", "period_start", "period_end"])
    g = tbl.group_by(["REF_DATE", "period_start", "period_end"]).aggregate([])
    rows = sorted(g.to_pylist(), key=lambda r: r["period_start"])
    return [(r["REF_DATE"], Period(r["period_start"], r["period_end"])) for r in rows]
