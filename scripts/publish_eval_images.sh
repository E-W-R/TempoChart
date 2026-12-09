#!/usr/bin/env bash
# Publish the eval PNGs of the frozen charts as an orphan branch `eval-images` (no history shared with the code),
# so the OpenRouter Batch API can fetch them by public URL (it rejects base64 images).
#
#   scripts/publish_eval_images.sh            # build the branch in build/eval-images-repo and push it
#   scripts/publish_eval_images.sh --no-push  # build only
#
# Prints the image base URL, pinned to the commit SHA so a batch reads exactly these bytes:
#   https://raw.githubusercontent.com/E-W-R/TempoChart/<sha>   (+ /<test_set>/<chart_id>.png)
# The repository must be public while a batch is open. Delete the branch afterwards if you like:
#   git push origin --delete eval-images
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT=$PWD
DST=build/eval-images-repo
REMOTE=${REMOTE:-git@github.com:E-W-R/TempoChart.git}
SETS=(latest post_cutoff pre_cutoff)

rm -rf "$DST"
mkdir -p "$DST"
ids=$(python3 -c "import json; print('\n'.join(c['chart_id'] for c in json.load(open('artifacts/charts/index.json'))['charts']))")
n=0
for ts in "${SETS[@]}"; do
  mkdir -p "$DST/$ts"
  for cid in $ids; do
    cp "build/renders/$ts/$cid.png" "$DST/$ts/$cid.png"
    n=$((n + 1))
  done
done
cat > "$DST/README.md" <<EOF
# TempoChart evaluation images

Chart images for the TempoChart evaluation, built $(date -u +%Y-%m-%d) from Statistics Canada tables.
\`<test_set>/<chart_id>.png\`, 640×480. No questions or answers are stored here. Code: the main branch.
EOF
cd "$DST"
git init -q
git checkout -q -b eval-images
git add .
git -c user.name="$(git -C "$ROOT" config user.name)" -c user.email="$(git -C "$ROOT" config user.email)" \
  commit -q -m "Evaluation images: $n PNGs for $(echo "$ids" | wc -l) frozen charts at ${#SETS[@]} test sets

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
SHA=$(git rev-parse HEAD)
echo "built $n images at commit $SHA"
if [[ "${1:-}" != "--no-push" ]]; then
  git push --force "$REMOTE" eval-images
  echo "IMAGE_BASE_URL=https://raw.githubusercontent.com/E-W-R/TempoChart/$SHA"
fi
