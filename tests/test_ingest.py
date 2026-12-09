import datetime as dt
import json

import pandas as pd
import pytest

from tempochart import ingest
from tempochart.tables import load_meta, load_table

from .conftest import make_table_zip

DIMS = {"Sales": ["Total sales", "Online sales"], "Adjustments": ["Unadjusted", "Seasonally adjusted"]}
MONTHS = [f"{y}-{m:02d}" for y in (2023, 2024, 2025) for m in range(1, 13)]


def _ingest(tid):
    dl = ingest.offline_download_info(tid, "https://example.invalid", None)
    return ingest.ingest_table(tid, None, dl, force=True)


def test_monthly_end_to_end(data_dir):
    make_table_zip(data_dir["raw"], "99000001", "Monthly", MONTHS, DIMS, suppress_every=7)
    meta = _ingest("99000001")
    df = load_table("99000001")

    assert meta["frequency"] == "monthly"
    assert meta["dimension_columns"] == {"GEO": "Geography", "Sales": "Sales", "Adjustments": "Adjustments"}
    assert len(df) == len(MONTHS) * 2 * 2 * 2
    assert meta["data"]["latest_period"] == {"ref_date": "2025-12", "start": "2025-12-01", "end": "2025-12-31"}
    assert meta["data"]["uom_scalar"][0]["scalar_factor"] == "thousands"  # trailing space stripped
    assert meta["data"]["uom_scalar"][0]["multiplier"] == 1000
    assert df["suppressed"].sum() == meta["data"]["n_suppressed"] > 0
    assert df.loc[df["suppressed"], "VALUE"].isna().all()
    assert set(meta["members_in_data"]["Sales"]) == set(DIMS["Sales"])
    feb = df[df["REF_DATE"] == "2024-02"].iloc[0]
    assert feb["period_end"] == pd.Timestamp("2024-02-29")
    assert isinstance(df["GEO"].dtype, pd.CategoricalDtype)
    # metadata CSV parsed into blocks
    md = meta["metadata_csv"]
    assert [d["name"] for d in md["dimensions"]] == ["Geography", "Sales", "Adjustments"]
    assert md["symbol_legend"]["x"] == "suppressed"
    assert md["notes"] == {"1": "A note."}


def test_new_periods_parse_identically(data_dir):
    """Generalization: a later vintage with more periods (and a new dimension member) must give the
    same rows for the shared periods, plus the new ones - nothing about the table is hardcoded."""
    tid = "99000002"
    make_table_zip(data_dir["raw"], tid, "Monthly", MONTHS[:20], DIMS)
    _ingest(tid)
    old = load_table(tid)

    dims_new = {**DIMS, "Sales": [*DIMS["Sales"], "In-store sales"]}
    make_table_zip(data_dir["raw"], tid, "Monthly", MONTHS, dims_new)
    meta = _ingest(tid)
    new = load_table(tid)

    assert meta["data"]["latest_period"]["ref_date"] == MONTHS[-1]
    assert "In-store sales" in meta["members_in_data"]["Sales"]
    key = ["REF_DATE", "GEO", "Sales", "Adjustments"]
    cols = ["period_start", "period_end", "UOM", "SCALAR_FACTOR"]
    shared = new[new["Sales"].isin(DIMS["Sales"]) & new["REF_DATE"].isin(MONTHS[:20])]
    a = old[key + cols].astype(str).sort_values(key).reset_index(drop=True)
    b = shared[key + cols].astype(str).sort_values(key).reset_index(drop=True)
    pd.testing.assert_frame_equal(a, b)


@pytest.mark.parametrize(
    "freq,refs,latest_end",
    [
        ("Quarterly", ["2024-01", "2024-04", "2024-07", "2024-10"], "2024-12-31"),
        ("Annual", ["2022/2023", "2023/2024", "2024/2025"], "2025-03-31"),
        ("Annual", ["2022", "2023", "2024"], "2024-12-31"),
        ("Weekly", ["2024-11-02", "2024-11-09", "2024-11-16"], "2024-11-16"),
    ],
)
def test_other_frequencies(data_dir, freq, refs, latest_end):
    tid = "99000003"
    make_table_zip(data_dir["raw"], tid, freq, refs, {"Sales": ["Total sales"]})
    meta = _ingest(tid)
    assert meta["data"]["latest_period"]["end"] == latest_end
    assert meta["data"]["n_periods"] == len(refs)


def test_min_period_start(data_dir, monkeypatch):
    from tempochart.config import load_config

    cfg = load_config()
    monkeypatch.setitem(cfg["ingest"], "min_period_start", "2025-01-01")
    make_table_zip(data_dir["raw"], "99000004", "Monthly", MONTHS, DIMS)
    meta = _ingest("99000004")
    assert meta["data"]["first_period"]["ref_date"] == "2025-01"
    assert load_table("99000004")["period_start"].min() == pd.Timestamp("2025-01-01")


def test_unchanged_zip_is_skipped(data_dir):
    tid = "99000005"
    make_table_zip(data_dir["raw"], tid, "Monthly", MONTHS[:3], DIMS)
    first = _ingest(tid)
    dl = ingest.offline_download_info(tid, "https://example.invalid", first["download"])
    assert dl["changed"] is False
    again = ingest.ingest_table(tid, None, dl)
    assert again["ingested_at"] == first["ingested_at"]


def test_dimension_mismatch_raises(data_dir):
    tid = "99000006"
    zp = make_table_zip(data_dir["raw"], tid, "Monthly", MONTHS[:3], DIMS)
    meta = ingest.extract_metadata(tid)
    header = ["REF_DATE", "GEO", "DGUID", "Sales", "UOM", "SCALAR_FACTOR", "VALUE", "STATUS"]
    with pytest.raises(ValueError, match="dimension columns"):
        ingest.dimension_columns(header, meta)
    assert zp.exists()
