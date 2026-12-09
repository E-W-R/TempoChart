"""Prepare the data: ingest -> eligible-series schemas -> sanity report.

    uv run python -m tempochart.phase1            # download + parse + schemas + report
    uv run python -m tempochart.phase1 --offline  # reuse downloaded zips
    uv run python -m tempochart.phase1 --refresh-schemas   # rebuild frozen schemas (only before generating charts!)
"""

from __future__ import annotations

import argparse
import sys

from tempochart import ingest, sanity, schema


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--force", action="store_true", help="re-parse tables even if the zip is unchanged")
    ap.add_argument("--refresh-schemas", action="store_true")
    args = ap.parse_args(argv)
    rc = ingest.main((["--offline"] if args.offline else []) + (["--force"] if args.force else []))
    if rc:
        return rc
    rc = schema.main(["--refresh"] if args.refresh_schemas else [])
    if rc:
        return rc
    return sanity.main([])


if __name__ == "__main__":
    sys.exit(main())
