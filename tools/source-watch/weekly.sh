#!/bin/bash
# Research refresh step (Brad 2026-12-03). The monitoring itself now runs in the cloud: the atom-source-watch
# Cloudflare Worker (tools/source-watch/worker, cron Sundays 03:00-05:50 UTC) hashes every source and writes
# changes.json to R2. Run this afterwards from any hosting-research checkout (REPO env, default this one):
# 1) git pull  2) fetch changes.json from the Worker  3) when sources changed,
# claude -p re-reads them and updates our own-words summaries (facts only, no copying, no credits, no brands)
# 4) build.py, revert careers/privacy churn, push to main. Dead links are listed in the log.
set -u
REPO="${REPO:-$(cd "$(dirname "$0")/../.." && pwd)}"
BASE="${SOURCE_WATCH_HOME:-$HOME/.cache/atom-source-watch}"
LOGS="$BASE/logs"
export PATH="/opt/homebrew/bin:$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin"
export TMPDIR="$BASE/tmp"
mkdir -p "$LOGS" "$TMPDIR" || exit 1
LOG="$LOGS/$(date +%F).log"
exec >>"$LOG" 2>&1
echo "== $(date) source-watch start"
cd "$REPO" || exit 1
git checkout -q main && git pull -q --ff-only origin main || { echo "git pull failed"; exit 1; }
curl -fsS https://atom-source-watch.braddunlap.workers.dev/changes.json -o tools/source-watch/changes.json || { echo "could not fetch changes.json"; exit 1; }

python3 - <<'PY'
import json
c = json.load(open('tools/source-watch/changes.json'))
print(f"checked {c['checked']}, changed {len(c['changed'])}, dead {len(c['dead'])}")
for d in c['dead']:
    print(f"DEAD {d['status']} {d['url']}  used on: {', '.join(sorted({u[0] for u in d['used_on']}))}")
for d in c['changed']:
    print(f"CHANGED {d['url']}  used on: {', '.join(sorted({u[0] for u in d['used_on']}))}")
PY

CHANGED=$(python3 -c "import json;print(len(json.load(open('tools/source-watch/changes.json'))['changed']))")
if [ "$CHANGED" = "0" ]; then echo "no changed sources, done"; exit 0; fi

read -r -d '' PROMPT <<'TXT'
You are updating Project ATOM research summaries. tools/source-watch/changes.json lists research sources whose pages changed since last week ("changed": url and the domains and titles that use it).
For each changed source: fetch the page, find the item with that exact URL in tools/research-gen/data.py, tools/research-gen/apps.py, tools/research-gen/extra.py or tools/research-gen/more/*.py, and update only its summary (the last string of the tuple) if the facts changed. Rules: facts only, in our own plain words, never copy sentences verbatim, no credits or source names in the summary text, no outside brand or product names (say "a phone", "a browser", "an electric carmaker"), no prices or money advice, no medical/legal/financial advice, and never the word AI for moontrace.ai. Keep the URL, title and source fields as they are (they stay in code only). If nothing material changed, leave the item alone. Do not edit any other file, do not run git, do not build. When done, print one line per source: updated or unchanged.
TXT
echo "running claude on $CHANGED changed source(s)"
claude -p "$PROMPT" --permission-mode acceptEdits \
  --allowedTools "Read" "Edit" "Glob" "Grep" "WebFetch" "Bash(python3 -c:*)" || echo "claude run failed"

python3 tools/research-gen/build.py >/dev/null || { echo "build.py failed"; git checkout -q -- domain-sites; exit 1; }
git checkout -q -- 'domain-sites/*/careers/*' 'domain-sites/*/privacy/*' 2>/dev/null || true
git add -A tools/research-gen domain-sites
if git diff --cached --quiet; then echo "nothing to commit"; exit 0; fi
git commit -q -m "[source-watch] weekly research refresh $(date +%F)" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
for i in 1 2 3 4; do
  git pull -q --rebase origin main && git push -q origin HEAD:main && { echo "pushed $(git rev-parse --short HEAD)"; exit 0; }
  sleep $((i * 15))
done
echo "push failed"; exit 1
