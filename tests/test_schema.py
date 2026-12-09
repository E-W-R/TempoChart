import pandas as pd

from tempochart import ingest, schema
from tempochart.tables import load_table, write_json_atomic

from .conftest import make_table_zip

MONTHS = [f"{y}-{m:02d}" for y in (2023, 2024, 2025, 2026) for m in range(1, 13)][:44]  # .. 2026-08
DIMS = {"Products": ["All products", "Food", "Energy"], "Adjustments": ["Unadjusted", "Seasonally adjusted"]}


def _setup(data_dir, tid="99100001", suppress_every=0):
    make_table_zip(data_dir["raw"], tid, "Monthly", MONTHS, DIMS, suppress_every=suppress_every)
    dl = ingest.offline_download_info(tid, "https://example.invalid", None)
    ingest.ingest_table(tid, None, dl, force=True)
    art = schema.build_schema(tid)
    write_json_atomic(schema.schema_path(tid), art)
    return tid, art


def test_all_clean_series_eligible(data_dir):
    tid, art = _setup(data_dir)
    assert art["eligibility"]["n_series_eligible"] == 2 * 3 * 2
    assert art["eligibility"]["periods_in_window"] == schema.window_months() == 32
    s = art["schema"]
    assert s["n_series"] == s["n_combinations"] == 12
    assert [d["column"] for d in s["dimensions"]] == ["GEO", "Products", "Adjustments"]
    text = schema.render_schema_text(s)
    assert "Every combination" in text and "Food" in text and "2026" not in text  # no dates leak into prompts


def test_suppressed_series_excluded(data_dir):
    tid, art = _setup(data_dir, suppress_every=97)
    df = load_table(tid)
    window = df[df["period_start"] >= pd.Timestamp(art["eligibility"]["window_start"])]
    bad = set(window.loc[window["suppressed"] | window["VALUE"].isna(), "VECTOR"].astype(str))
    expected = sorted(int(v[1:]) for v in set(df["VECTOR"].astype(str)) - bad)
    assert bad and art["eligible_vectors"] == expected


def test_chart_frame_per_test_set(data_dir):
    tid, art = _setup(data_dir, suppress_every=97)
    latest = {name: schema.load_chart_frame(tid, name)["REF_DATE"].astype(str).max()
              for name in ("latest", "post_cutoff", "pre_cutoff")}
    assert latest == {"latest": "2026-08", "post_cutoff": "2025-12", "pre_cutoff": "2024-12"}
    f = schema.load_chart_frame(tid, "pre_cutoff")
    assert list(f.columns) == art["schema"]["columns"]
    assert f["VALUE"].notna().all()
    assert set(f["VECTOR"] if "VECTOR" in f else []) == set()  # VECTOR is not exposed to chart code
    n_elig = len(art["eligible_vectors"])
    assert (f["REF_DATE"] == "2024-12").sum() == n_elig


def test_unpublished_months_do_not_block_eligibility(data_dir):
    tid = "99100002"
    make_table_zip(data_dir["raw"], tid, "Monthly", MONTHS, DIMS, empty_months=("06", "07", "08"))
    ingest.ingest_table(tid, None, ingest.offline_download_info(tid, "https://example.invalid", None), force=True)
    art = schema.build_schema(tid)
    assert art["eligibility"]["n_series_eligible"] == 12
    assert art["eligibility"]["unpublished_periods_in_window"] == 9
    s = art["schema"]
    assert s["history"]["unpublished_months"] == ["June", "July", "August"]
    assert s["clean_periods_guaranteed"] == 9  # 12 months minus 3 summer months
    text = schema.render_schema_text(s)
    assert "Not published in June, July, August" in text and "2026" not in text


def test_history_stats(data_dir):
    tid, art = _setup(data_dir)
    h = art["schema"]["history"]
    assert h["series_periods"]["min"] == h["series_periods"]["max"] == len(MONTHS)
    assert h["table_years"] == round(len(MONTHS) / 12, 1)
    assert "goes back about 3.7 years" in schema.render_schema_text(art["schema"])


def test_unit_marker_cannot_be_read_as_part_of_a_member_name(data_dir):
    # Member names can end in bracketed codes ("Construction [23]"), so units must not use brackets.
    _, art = _setup(data_dir)
    s = art["schema"]
    s["unit_dimension"] = "Products"
    next(m for d in s["dimensions"] for m in d["members"] if m["name"] == "Energy")["unit"] = "Dollars"
    text = schema.render_schema_text(s)
    assert "- Energy {unit: Dollars}" in text and "[Dollars]" not in text
