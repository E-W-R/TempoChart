"""Download StatCan tables, parse them into tidy parquet + metadata JSON.

    uv run python -m tempochart.ingest                 # all tables in urls.txt
    uv run python -m tempochart.ingest --tables 18100004 14100017
    uv run python -m tempochart.ingest --offline       # reuse downloaded zips
    uv run python -m tempochart.ingest --force         # re-parse even if zip unchanged

Nothing table-specific is hardcoded: dimension columns come from each CSV header
(cross-checked against the metadata file), periods are parsed from REF_DATE +
frequency, and the zip is streamed so tables of any size work. Re-running after
StatCan adds new periods regenerates the same schema with more rows.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import io
import sys
import zipfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.csv as pacsv
import pyarrow.parquet as pq
import requests

from tempochart import wds
from tempochart.config import as_date, load_config, table_override, table_urls
from tempochart.periods import normalize_frequency, parse_ref_date
from tempochart.tables import (
    DROPPED_COLUMNS,
    SCALAR_MULTIPLIERS,
    STANDARD_COLUMNS,
    load_meta,
    meta_path,
    parquet_path,
    raw_dir,
    save_meta,
    write_atomic,
)

# ----------------------------------------------------------------------------- download


def zip_path(table_id: str) -> Path:
    return raw_dir(table_id) / f"{table_id}-eng.zip"


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def download(table_id: str, url: str, prev: dict | None = None) -> dict[str, Any]:
    """Download the table zip (conditional GET when we have ETag/Last-Modified)."""
    zp = zip_path(table_id)
    zp.parent.mkdir(parents=True, exist_ok=True)
    headers = {"User-Agent": "tempochart-benchmark/0.1"}
    if prev and zp.exists():
        if prev.get("etag"):
            headers["If-None-Match"] = prev["etag"]
        if prev.get("last_modified"):
            headers["If-Modified-Since"] = prev["last_modified"]
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    with requests.get(url, headers=headers, stream=True, timeout=(30, 600)) as r:
        if r.status_code == 304:
            return {**prev, "checked_at": now, "changed": False}
        r.raise_for_status()
        tmp = zp.with_suffix(".zip.part")
        with open(tmp, "wb") as f:
            for chunk in r.iter_content(1 << 20):
                f.write(chunk)
        if not zipfile.is_zipfile(tmp):
            tmp.unlink()
            raise RuntimeError(f"{table_id}: download from {url} is not a zip")
        tmp.replace(zp)
        info = {
            "url": url,
            "downloaded_at": now,
            "checked_at": now,
            "etag": r.headers.get("ETag"),
            "last_modified": r.headers.get("Last-Modified"),
            "bytes": zp.stat().st_size,
            "sha256": sha256(zp),
        }
    info["changed"] = not prev or prev.get("sha256") != info["sha256"]
    return info


# ----------------------------------------------------------------------------- metadata CSV


def _csv_blocks(text: str) -> list[list[list[str]]]:
    """Split a StatCan _MetaData.csv into blocks of rows separated by blank lines."""
    blocks, cur = [], []
    for row in csv.reader(io.StringIO(text)):
        if not row or all(not c.strip() for c in row):
            if cur:
                blocks.append(cur)
                cur = []
            continue
        cur.append(row)
    if cur:
        blocks.append(cur)
    return blocks


def _records(header: list[str], rows: list[list[str]]) -> list[dict[str, str]]:
    header = [h.strip() for h in header]
    return [{h: (r[i].strip() if i < len(r) else "") for i, h in enumerate(header) if h} for r in rows]


def parse_metadata_csv(text: str) -> dict[str, Any]:
    out: dict[str, Any] = {"other_blocks": {}}
    for block in _csv_blocks(text):
        title = None
        if len(block[0]) == 1 and len(block) > 1:  # e.g. "Symbol Legend" title line
            title, block = block[0][0].strip(), block[1:]
        header, rows = block[0], block[1:]
        h0 = header[0].strip()
        recs = _records(header, rows)
        if h0 == "Cube Title":
            c = recs[0]
            out["cube"] = {
                "title": c["Cube Title"],
                "product_id": c["Product Id"],
                "cansim_id": c.get("CANSIM Id") or None,
                "url": c.get("URL"),
                "cube_notes": [n for n in c.get("Cube Notes", "").split(";") if n],
                "archive_status": c.get("Archive Status"),
                "frequency": c.get("Frequency"),
                "start_ref_period": c.get("Start Reference Period"),
                "end_ref_period": c.get("End Reference Period"),
                "n_dimensions": int(c["Total number of dimensions"]),
            }
        elif h0 == "Dimension ID" and "Dimension name" in [h.strip() for h in header]:
            out["dimensions"] = [
                {"id": int(r["Dimension ID"]), "name": r["Dimension name"], "notes": r.get("Dimension Notes", ""), "members": []}
                for r in recs
            ]
        elif h0 == "Dimension ID" and "Member Name" in [h.strip() for h in header]:
            by_id = {d["id"]: d for d in out.get("dimensions", [])}
            for r in recs:
                did = int(r["Dimension ID"])
                by_id.setdefault(did, {"id": did, "name": None, "notes": "", "members": []})
                by_id[did]["members"].append(
                    {
                        "member_id": int(r["Member ID"]),
                        "name": r["Member Name"],
                        "classification_code": r.get("Classification Code") or None,
                        "parent_member_id": int(r["Parent Member ID"]) if r.get("Parent Member ID") else None,
                        "terminated": bool(r.get("Terminated")),
                        "notes": [n for n in r.get("Member Notes", "").split(";") if n],
                    }
                )
            out["dimensions"] = [by_id[k] for k in sorted(by_id)]
        elif title == "Symbol Legend" or h0 == "Description":
            out["symbol_legend"] = {r.get("Symbol", ""): r.get("Description", "") for r in recs}
        elif h0 == "Survey Code":
            out["surveys"] = [{"code": r["Survey Code"], "name": r["Survey Name"]} for r in recs]
        elif h0 == "Subject Code":
            out["subjects"] = [{"code": r["Subject Code"], "name": r["Subject Name"]} for r in recs]
        elif h0 == "Note ID":
            out["notes"] = {r["Note ID"]: r.get("Note", "") for r in recs}
        elif h0 == "Correction ID":
            out["corrections"] = recs
        else:
            out["other_blocks"][title or h0] = recs
    if "cube" not in out:
        raise ValueError("Metadata CSV has no 'Cube Title' block")
    return out


def extract_metadata(table_id: str) -> dict[str, Any]:
    zp = zip_path(table_id)
    member = f"{table_id}_MetaData.csv"
    with zipfile.ZipFile(zp) as zf:
        raw = zf.read(member)
    write_atomic(raw_dir(table_id) / member, raw)
    return parse_metadata_csv(raw.decode("utf-8-sig"))


# ----------------------------------------------------------------------------- data CSV


def _data_header(zf: zipfile.ZipFile, member: str) -> list[str]:
    with zf.open(member) as f:
        line = io.TextIOWrapper(f, encoding="utf-8-sig", newline="").readline()
    return [h.strip() for h in next(csv.reader([line]))]


def dimension_columns(header: list[str], csv_meta: dict) -> dict[str, str]:
    """CSV column -> metadata dimension name. GEO is dimension 1 ('Geography' or similar)."""
    std = set(STANDARD_COLUMNS)
    extra = [h for h in header if h not in std]
    dims = [d["name"] for d in csv_meta.get("dimensions", [])]
    cols = (["GEO"] if "GEO" in header else []) + extra
    n_expected = csv_meta["cube"]["n_dimensions"]
    if len(cols) != n_expected:
        raise ValueError(f"Found {len(cols)} dimension columns {cols} but metadata says {n_expected} dimensions")
    if dims and len(dims) == len(cols):
        # Non-GEO columns are named exactly after their dimension; check that.
        for col, name in zip(cols[1:] if "GEO" in cols else cols, dims[1:] if "GEO" in cols else dims):
            if col != name:
                raise ValueError(f"Dimension column {col!r} does not match metadata dimension {name!r}")
        return dict(zip(cols, dims))
    return {c: c for c in cols}


def parse_data(table_id: str, freq: str, suppressed_status: list[str], min_period_start: dt.date | None) -> dict[str, Any]:
    """Stream <id>.csv out of the zip into data/tables/<id>.parquet. Returns summary stats."""
    zp = zip_path(table_id)
    member = f"{table_id}.csv"
    fy_month = int(table_override(table_id, "fiscal_year_start_month", 4))
    week_anchor = table_override(table_id, "week_anchor", "end")

    with zipfile.ZipFile(zp) as zf:
        header = _data_header(zf, member)
        missing = {"REF_DATE", "VALUE", "STATUS", "UOM", "SCALAR_FACTOR"} - set(header)
        if missing:
            raise ValueError(f"{table_id}: CSV missing standard columns {missing}")
        keep = [h for h in header if h not in DROPPED_COLUMNS]
        types = {h: pa.string() for h in header}
        types["VALUE"] = pa.float64()
        if "DECIMALS" in types:
            types["DECIMALS"] = pa.int16()
        read_opts = pacsv.ReadOptions(column_names=header, skip_rows=1, block_size=64 << 20)
        conv_opts = pacsv.ConvertOptions(
            column_types=types,
            include_columns=keep,
            null_values=[""],
            strings_can_be_null=True,
            quoted_strings_can_be_null=True,
        )
        period_cache: dict[str, tuple[dt.date, dt.date]] = {}
        stats = {"n_rows": 0, "n_suppressed": 0, "n_value_null": 0, "n_terminated_rows": 0}
        status_counts: Counter = Counter()
        symbol_counts: Counter = Counter()
        uom_scalar: Counter = Counter()
        pmin, pmax = None, None
        suppressed_set = pa.array(suppressed_status, pa.string())

        out_p = parquet_path(table_id)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        tmp_p = out_p.with_suffix(".parquet.tmp")
        writer = None
        try:
            with zf.open(member) as f:
                reader = pacsv.open_csv(f, read_options=read_opts, convert_options=conv_opts)
                for batch in reader:
                    tbl = pa.Table.from_batches([batch])
                    # --- periods: parse each distinct REF_DATE once
                    uniq = pc.unique(tbl["REF_DATE"]).to_pylist()
                    for ref in uniq:
                        if ref is None:
                            raise ValueError(f"{table_id}: null REF_DATE")
                        if ref not in period_cache:
                            p = parse_ref_date(ref, freq, fiscal_start_month=fy_month, week_anchor=week_anchor)
                            period_cache[ref] = (p.start, p.end)
                    keys = pa.array(uniq, pa.string())
                    idx = pc.index_in(tbl["REF_DATE"], value_set=keys)
                    starts = pc.take(pa.array([period_cache[k][0] for k in uniq], pa.date32()), idx)
                    ends = pc.take(pa.array([period_cache[k][1] for k in uniq], pa.date32()), idx)
                    tbl = tbl.add_column(1, "period_start", starts).add_column(2, "period_end", ends)
                    if min_period_start:
                        tbl = tbl.filter(pc.greater_equal(tbl["period_start"], pa.scalar(min_period_start, pa.date32())))
                        if tbl.num_rows == 0:
                            continue
                    # --- clean / flag
                    tbl = tbl.set_column(
                        tbl.schema.get_field_index("SCALAR_FACTOR"),
                        "SCALAR_FACTOR",
                        pc.utf8_trim_whitespace(tbl["SCALAR_FACTOR"]),
                    )
                    supp = pc.fill_null(pc.is_in(tbl["STATUS"], value_set=suppressed_set), False)
                    tbl = tbl.append_column("suppressed", supp)
                    # --- stats
                    stats["n_rows"] += tbl.num_rows
                    stats["n_suppressed"] += pc.sum(supp).as_py() or 0
                    stats["n_value_null"] += tbl["VALUE"].null_count
                    if "TERMINATED" in tbl.column_names:
                        stats["n_terminated_rows"] += tbl.num_rows - tbl["TERMINATED"].null_count
                    for col, counter in (("STATUS", status_counts), ("SYMBOL", symbol_counts)):
                        if col in tbl.column_names:
                            for vc in pc.value_counts(tbl[col]).to_pylist():
                                counter[vc["values"]] += vc["counts"]
                    combos = tbl.group_by(["UOM", "SCALAR_FACTOR"]).aggregate([([], "count_all")])
                    for r in combos.to_pylist():
                        uom_scalar[(r["UOM"], r["SCALAR_FACTOR"])] += r["count_all"]
                    bmin, bmax = pc.min(tbl["period_start"]).as_py(), pc.max(tbl["period_start"]).as_py()
                    pmin = bmin if pmin is None else min(pmin, bmin)
                    pmax = bmax if pmax is None else max(pmax, bmax)
                    if writer is None:
                        writer = pq.ParquetWriter(tmp_p, tbl.schema, compression="zstd")
                    writer.write_table(tbl.cast(writer.schema))
        finally:
            if writer is not None:
                writer.close()
        if writer is None:
            raise ValueError(f"{table_id}: no rows parsed")
        tmp_p.replace(out_p)

    ref_by_start = {v[0]: k for k, v in period_cache.items()}
    unknown_scalars = {s for (_, s) in uom_scalar if s not in SCALAR_MULTIPLIERS}
    if unknown_scalars:
        raise ValueError(f"{table_id}: unknown SCALAR_FACTOR values {unknown_scalars}")
    return {
        **stats,
        "first_period": {"ref_date": ref_by_start[pmin], "start": pmin.isoformat()},
        "latest_period": {
            "ref_date": ref_by_start[pmax],
            "start": pmax.isoformat(),
            "end": period_cache[ref_by_start[pmax]][1].isoformat(),
        },
        "n_periods": len({v for v in period_cache.values() if not min_period_start or v[0] >= min_period_start}),
        "status_counts": {k if k is not None else "": v for k, v in status_counts.most_common()},
        "symbol_counts": {k if k is not None else "": v for k, v in symbol_counts.most_common()},
        "uom_scalar": [
            {"uom": u, "scalar_factor": s, "multiplier": SCALAR_MULTIPLIERS[s], "n_rows": n}
            for (u, s), n in uom_scalar.most_common()
        ],
        "columns": [c for c in pq.read_schema(out_p).names],
        "header": header,
    }


def members_in_data(table_id: str, dim_cols: list[str]) -> dict[str, list[str]]:
    tbl = pq.read_table(parquet_path(table_id), columns=dim_cols, read_dictionary=dim_cols)
    out = {}
    for c in dim_cols:
        col = tbl[c].unify_dictionaries() if hasattr(tbl[c], "unify_dictionaries") else tbl[c]
        out[c] = sorted({v for ch in col.chunks for v in ch.dictionary.to_pylist() if v is not None})
    return out


# ----------------------------------------------------------------------------- orchestration

_WDS_KEEP = [
    "productId", "cansimId", "cubeTitleEn", "cubeStartDate", "cubeEndDate", "frequencyCode",
    "nbSeriesCube", "nbDatapointsCube", "releaseTime", "archiveStatusCode", "archiveStatusEn",
    "subjectCode", "surveyCode", "issueDate",
]


def offline_download_info(table_id: str, url: str, prev: dict | None) -> dict[str, Any]:
    """Download info for an already-present zip (no network)."""
    zp = zip_path(table_id)
    if not zp.exists():
        raise FileNotFoundError(f"{table_id}: --offline but {zp} missing")
    digest = sha256(zp)
    if prev and prev.get("sha256") == digest:
        return {**prev, "changed": False}
    mtime = dt.datetime.fromtimestamp(zp.stat().st_mtime, dt.timezone.utc)
    return {
        "url": url,
        "downloaded_at": mtime.isoformat(timespec="seconds"),
        "checked_at": mtime.isoformat(timespec="seconds"),
        "bytes": zp.stat().st_size,
        "sha256": digest,
        "changed": True,
    }


def ingest_table(
    table_id: str, wds_meta: dict | None, dl: dict[str, Any], *, force: bool = False, fresh: bool = False
) -> dict[str, Any]:
    """Parse one downloaded table into parquet + meta.json (skipped if the zip is unchanged).
    `fresh` ignores the previous meta.json (e.g. when local files were lost or are unreadable)."""
    cfg = load_config()
    prev = load_meta(table_id) if meta_path(table_id).exists() and not fresh else {}
    wds_keep = {k: wds_meta.get(k) for k in _WDS_KEEP} if wds_meta else prev.get("wds")

    if not force and not dl.get("changed", True) and parquet_path(table_id).exists() and prev.get("table_id"):
        prev.update(download=dl, wds=wds_keep)
        save_meta(table_id, prev)
        return prev

    csv_meta = extract_metadata(table_id)
    freq_csv = normalize_frequency(csv_meta["cube"]["frequency"])
    freq = normalize_frequency(wds_meta["frequencyCode"]) if wds_meta else freq_csv
    if freq != freq_csv:
        print(f"  [warn] {table_id}: WDS frequency {freq!r} != metadata CSV {freq_csv!r}; using WDS", file=sys.stderr)

    with zipfile.ZipFile(zip_path(table_id)) as zf:
        header = _data_header(zf, f"{table_id}.csv")
    dims = dimension_columns(header, csv_meta)
    min_start = cfg["ingest"].get("min_period_start")
    stats = parse_data(table_id, freq, cfg["quality"]["suppressed_status"], as_date(min_start) if min_start else None)
    meta = {
        "table_id": table_id,
        "title": csv_meta["cube"]["title"],
        "frequency": freq,
        "frequency_source": "wds" if wds_meta else "metadata_csv",
        "dimension_columns": dims,  # CSV column -> metadata dimension name
        "value_column": "VALUE",
        "ingested_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "download": dl,
        "wds": wds_keep,
        "data": stats,
        "members_in_data": members_in_data(table_id, list(dims)),
        "metadata_csv": csv_meta,
    }
    save_meta(table_id, meta)
    return meta


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tables", nargs="*", help="subset of table ids (default: all in urls.txt)")
    ap.add_argument("--offline", action="store_true", help="don't download; use existing zips")
    ap.add_argument("--force", action="store_true", help="re-parse even if the zip is unchanged")
    ap.add_argument("--no-wds", action="store_true", help="skip WDS getCubeMetadata (frequency from metadata CSV)")
    ap.add_argument("--refetch", action="store_true",
                    help="unconditional download + re-parse, ignoring local zips and meta.json (for lost/corrupt files)")
    args = ap.parse_args(argv)

    urls = table_urls()
    if args.tables:
        wanted = set(args.tables)
        urls = [(t, u) for t, u in urls if t in wanted]
        if missing := wanted - {t for t, _ in urls}:
            print(f"Not in urls.txt: {sorted(missing)}", file=sys.stderr)
            return 2

    wds_meta: dict[str, dict] = {}
    if not args.no_wds:
        print(f"WDS getCubeMetadata for {len(urls)} tables ...")
        wds_meta = wds.get_cube_metadata([t for t, _ in urls])

    def prev_dl(t: str) -> dict | None:
        if args.refetch:
            return None
        return load_meta(t).get("download") if meta_path(t).exists() else None

    if args.offline:
        dls = {t: offline_download_info(t, u, prev_dl(t)) for t, u in urls}
    else:
        print(f"Downloading {len(urls)} zips ...")
        with ThreadPoolExecutor(max_workers=6) as ex:
            dls = dict(zip([t for t, _ in urls], ex.map(lambda tu: download(tu[0], tu[1], prev_dl(tu[0])), urls)))

    failures = []
    for tid, _ in urls:
        try:
            meta = ingest_table(tid, wds_meta.get(tid), dls[tid], force=args.force or args.refetch, fresh=args.refetch)
            d = meta["data"]
            tag = "parsed" if dls[tid].get("changed", True) or args.force else "unchanged"
            print(
                f"  {tid} {tag:<9} {meta['frequency']:<9} {d['n_rows']:>11,} rows  "
                f"{d['first_period']['ref_date']} .. {d['latest_period']['ref_date']}  "
                f"suppressed={d['n_suppressed']:,}  {meta['title'][:55]}"
            )
        except Exception as e:  # noqa: BLE001 - report every table, then fail
            failures.append(tid)
            print(f"  [FAIL] {tid}: {type(e).__name__}: {e}", file=sys.stderr)
    if failures:
        print(f"{len(failures)} table(s) failed: {failures}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
