"""Shared fixtures: an isolated data directory and a builder for StatCan-format table zips."""

from __future__ import annotations

import csv
import io
import itertools
import zipfile
from pathlib import Path

import pytest

import tempochart.schema as schema
import tempochart.tables as tables


@pytest.fixture
def data_dir(tmp_path, monkeypatch):
    """Point every path("...") lookup at a temp dir so tests never touch data/ or artifacts/."""
    mapping = {
        "raw": tmp_path / "raw",
        "tables": tmp_path / "tables",
        "schemas": tmp_path / "schemas",
        "reports": tmp_path / "reports",
    }
    fake = lambda key: mapping[key]  # noqa: E731
    monkeypatch.setattr(tables, "path", fake)
    monkeypatch.setattr(schema, "path", fake)
    return mapping


DATA_HEADER = [
    "REF_DATE", "GEO", "DGUID", "{dims}", "UOM", "UOM_ID", "SCALAR_FACTOR", "SCALAR_ID",
    "VECTOR", "COORDINATE", "VALUE", "STATUS", "SYMBOL", "TERMINATED", "DECIMALS",
]


def make_table_zip(
    raw_dir: Path,
    table_id: str,
    frequency: str,
    ref_dates: list[str],
    dims: dict[str, list[str]],
    geos: tuple[str, ...] = ("Canada", "Ontario"),
    suppress_every: int = 0,
    empty_months: tuple[str, ...] = (),
) -> Path:
    """Write <raw_dir>/<id>/<id>-eng.zip in the StatCan full-table CSV layout (UTF-8 BOM, quoted)."""
    dim_names = list(dims)
    header = []
    for h in DATA_HEADER:
        header.extend(dim_names if h == "{dims}" else [h])
    buf = io.StringIO()
    w = csv.writer(buf, quoting=csv.QUOTE_ALL, lineterminator="\n")
    w.writerow(header)
    combos = list(itertools.product(geos, *dims.values()))
    n = 0
    for ref in ref_dates:
        for ci, combo in enumerate(combos):
            n += 1
            geo, *members = combo
            coord = ".".join(str(i + 1) for i in [geos.index(geo), *[dims[d].index(m) for d, m in zip(dim_names, members)]])
            suppressed = suppress_every and n % suppress_every == 0
            empty = ref[5:7] in empty_months  # not published at all (e.g. summer months of a school survey)
            status = ".." if empty else ("x" if suppressed else "")
            row = [ref, geo, "2021A000011124", *members, "Dollars", "81", "thousands ", "3",
                   f"v{1000 + ci}", coord, "" if (suppressed or empty) else f"{n * 1.5:.1f}", status, "", "", "1"]
            w.writerow(row)
    data_csv = "﻿" + buf.getvalue()

    mbuf = io.StringIO()
    mw = csv.writer(mbuf, lineterminator="\n")
    mw.writerow(["Cube Title", "Product Id", "CANSIM Id", "URL", "Cube Notes", "Archive Status", "Frequency",
                 "Start Reference Period", "End Reference Period", "Total number of dimensions"])
    mw.writerow([f"Synthetic {frequency} table", table_id, "", "https://example.invalid", "1", "CURRENT", frequency,
                 "2000-01-01", "2000-01-01", str(1 + len(dims)), ""])
    mw.writerow([])
    mw.writerow(["Dimension ID", "Dimension name", "Dimension Notes", "Dimension Definitions"])
    mw.writerow(["1", "Geography", "", ""])
    for i, d in enumerate(dim_names, start=2):
        mw.writerow([str(i), d, "", ""])
    mw.writerow([])
    mw.writerow(["Dimension ID", "Member Name", "Classification Code", "Member ID", "Parent Member ID", "Terminated",
                 "Member Notes", "Member Definitions"])
    for j, g in enumerate(geos, start=1):
        mw.writerow(["1", g, "", str(j), "" if j == 1 else "1", "", "", ""])
    for i, d in enumerate(dim_names, start=2):
        for j, m in enumerate(dims[d], start=1):
            mw.writerow([str(i), m, "", str(j), "", "", "", ""])
    mw.writerow([])
    mw.writerow(["Symbol Legend"])
    mw.writerow(["Description", "Symbol"])
    mw.writerow(["suppressed", "x", ""])
    mw.writerow([])
    mw.writerow(["Note ID", "Note"])
    mw.writerow(["1", "A note."])
    meta_csv = "﻿" + mbuf.getvalue()

    d = raw_dir / table_id
    d.mkdir(parents=True, exist_ok=True)
    zp = d / f"{table_id}-eng.zip"
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr(f"{table_id}.csv", data_csv.encode())
        zf.writestr(f"{table_id}_MetaData.csv", meta_csv.encode())
    return zp
