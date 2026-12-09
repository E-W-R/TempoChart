"""Test-set truncation: each table minus its own most recent N months.

    latest       offset 0   current data
    post_cutoff  offset 8   ~ 2026-04-01
    pre_cutoff   offset 20  ~ 2025-04-01

Rule: with L = start of the table's latest period, a test set with offset N keeps period p
iff start(p) <= L - N months. For monthly tables this drops exactly the last N periods; for
coarser frequencies it keeps the latest period starting at or before that date.

The anchor L is the table's latest period in the downloaded data (meta.json), never the
latest period of a filtered frame, so every series of a table is cut at the same point.
"""

from __future__ import annotations

import calendar
import datetime as dt
from typing import Any

import pandas as pd

from tempochart.config import load_config
from tempochart.periods import Period


def test_sets() -> dict[str, int]:
    """name -> offset_months, in config order."""
    return {name: int(spec["offset_months"]) for name, spec in load_config()["test_sets"].items()}


def offset_months(test_set: str | int) -> int:
    if isinstance(test_set, int):
        return test_set
    sets = test_sets()
    if test_set not in sets:
        raise KeyError(f"Unknown test set {test_set!r}; configured: {list(sets)}")
    return sets[test_set]


def shift_months(d: dt.date, n: int) -> dt.date:
    """d + n months, clamping the day to the target month's length."""
    m = d.month - 1 + n
    y, m = d.year + m // 12, m % 12 + 1
    return dt.date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def anchor(table_meta: dict) -> dt.date:
    """Start of the table's latest period."""
    return dt.date.fromisoformat(table_meta["data"]["latest_period"]["start"])


def limit(table_meta: dict, test_set: str | int) -> dt.date:
    """Latest period start kept in `test_set`."""
    return shift_months(anchor(table_meta), -offset_months(test_set))


def truncate(df: pd.DataFrame, table_meta: dict, test_set: str | int) -> pd.DataFrame:
    """Rows of `df` belonging to `test_set` (needs a `period_start` column)."""
    return df[df["period_start"] <= pd.Timestamp(limit(table_meta, test_set))]


def latest_period(df: pd.DataFrame) -> dict[str, Any] | None:
    """The most recent reference period present in a (possibly truncated) frame."""
    if df.empty:
        return None
    row = df.loc[df["period_start"].idxmax()]
    return {
        "ref_date": str(row["REF_DATE"]),
        "start": row["period_start"].date().isoformat(),
        "end": row["period_end"].date().isoformat(),
    }


def latest_on_grid(periods: list[tuple[str, Period]], table_meta: dict, test_set: str | int) -> str | None:
    """REF_DATE of the latest period in `test_set`, from the table's period list (no data load)."""
    lim = limit(table_meta, test_set)
    kept = [ref for ref, p in periods if p.start <= lim]
    return kept[-1] if kept else None
