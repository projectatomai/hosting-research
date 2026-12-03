#!/bin/sh
# Deploy branchwell.ai from Branchwell itself (https://branchwell.ai/branchwell/source).
# Anyone can push to that repo, so this shows every change since the last deploy and
# waits for a maintainer to read it and type "yes" before anything goes live.
set -eu
SRC="${BRANCHWELL_SRC:-https://branchwell.ai/branchwell/source.git}"
WORK="${BRANCHWELL_WORK:-$HOME/.branchwell-deploy}"
LAST="$WORK/last-deployed"
if [ -d "$WORK/src/.git" ]; then git -C "$WORK/src" fetch -q origin main && git -C "$WORK/src" checkout -q -B main FETCH_HEAD
else mkdir -p "$WORK" && git clone -q --branch main "$SRC" "$WORK/src"; fi
cd "$WORK/src"
HEAD_SHA=$(git rev-parse HEAD)
PREV=$(cat "$LAST" 2>/dev/null || true)
if [ "$PREV" = "$HEAD_SHA" ]; then echo "Already live: $HEAD_SHA"; exit 0; fi
if [ -n "$PREV" ] && git cat-file -e "$PREV" 2>/dev/null; then
  echo "Changes since the last deploy ($PREV):"; git log --format='%h %an: %s' "$PREV..HEAD"; git diff --stat "$PREV" HEAD
  [ "${1:-}" = "--diff" ] && git diff "$PREV" HEAD
else echo "First deploy from Branchwell, at $HEAD_SHA"; fi
printf 'Read every change above. Deploy %s? Type yes: ' "$HEAD_SHA"; read -r ok
[ "$ok" = "yes" ] || { echo "Not deployed."; exit 1; }
npm ci --silent && npx tsc --noEmit && npm run deploy
echo "$HEAD_SHA" > "$LAST"; echo "Deployed $HEAD_SHA"
