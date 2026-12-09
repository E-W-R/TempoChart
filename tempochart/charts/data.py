"""The DataFrame chart code receives: the full history of the eligible series, truncated to a test set.

Only rows with a usable value are present (no NaN, no suppressed values). Eligibility
(tempochart.schema) guarantees every eligible series has a value in each of the most recent
`clean_periods_guaranteed` published periods of every test set; earlier periods can have gaps and
series can start at different times, so chart code chooses its window from the data (see the
selection checks in charts.contract).
"""

from __future__ import annotations

import pandas as pd
import pyarrow.parquet as pq

from tempochart.schema import load_schema
from tempochart.tables import load_meta, parquet_path
from tempochart.testsets import truncate


def load_full_input(table_id: str) -> pd.DataFrame:
    """All periods of every eligible series (valid rows only), sorted by period then dimensions."""
    art = load_schema(table_id)
    cols = art["schema"]["columns"]
    vecs = [f"v{v}" for v in art["eligible_vectors"]]
    tbl = pq.read_table(
        parquet_path(table_id), columns=[*cols, "suppressed", "VECTOR"], filters=[("VECTOR", "in", vecs)]
    )
    df = tbl.to_pandas(date_as_object=False)
    df = df[df["VALUE"].notna() & ~df["suppressed"]][cols]
    return df.sort_values(["period_start", *cols[3:-3]], kind="stable").reset_index(drop=True)


def for_test_set(full: pd.DataFrame, table_id: str, test_set: str | int, meta: dict | None = None) -> pd.DataFrame:
    df = truncate(full, meta or load_meta(table_id), test_set).reset_index(drop=True)
    if df.empty:
        raise ValueError(f"{table_id}: no periods in test set {test_set!r}")
    return df


def load_chart_input(table_id: str, test_set: str | int) -> pd.DataFrame:
    """What select(df) receives at `test_set`."""
    return for_test_set(load_full_input(table_id), table_id, test_set)
