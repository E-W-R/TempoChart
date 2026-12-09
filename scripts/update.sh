#!/usr/bin/env bash
# Move TempoChart to the newest Statistics Canada data. No model is called and no chart or question changes:
# the frozen chart code is re-run on the new data and every answer is recomputed.
#
#   scripts/update.sh              # download, rebuild the evaluation set, refresh the docs
#   scripts/update.sh --offline    # same, from the tables already downloaded (arguments go to phase1)
#   JOBS=16 scripts/update.sh      # charts rendered and validated at once (default 8)
#
# Steps:
#   1. tempochart.phase1  downloads the 25 tables (a few GB) and parses them to parquet. Each test set is cut
#                         relative to each table's newest period, so all three move forward with the data.
#                         The prompt schemas stay frozen. Report: docs/reports/phase1_sanity.md
#   2. tempochart.build   renders every chart at every test set, runs every question's answer code, and
#                         writes build/eval/<test_set>/{questions,answers}.jsonl and manifest.json.
#                         A question that no longer passes validation at every test set is left out.
#   3. tempochart.docs    rewrites the gallery (docs/gallery/) and the prompt pages (docs/prompts/).
set -euo pipefail
cd "$(dirname "$0")/.."

uv run python -m tempochart.phase1 "$@"
uv run python -m tempochart.build --jobs "${JOBS:-8}"
uv run python -m tempochart.docs
