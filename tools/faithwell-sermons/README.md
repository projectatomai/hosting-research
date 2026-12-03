# Faithwell daily sermon

`make.py` makes and publishes one 15-minute sermon a day for faithwell.ai (see its docstring for every step).

- Runs on the Mac: needs `bws` (keys AGENT_OPENAI_API_KEY, ELEVENLABS_API_KEY, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_R2_ACCESS_KEY_ID, CLOUDFLARE_R2_SECRET_ACCESS_KEY), `ffmpeg`, `python3` with `boto3`, and git push access to this repo.
- Work files: /Volumes/Expand/Projects/Faithwell/sermons/<date>/. Media: R2 bucket protomota-media, prefix faithwell/sermons/<date>/, served at https://faithwell.ai/media/sermons/<date>/... by domain-sites/functions/_middleware.js.
- Schedule: launchd agent `ai.faithwell.sermon` runs daily at 4:00 AM local time (plist in ~/Library/LaunchAgents/ai.faithwell.sermon.plist, log /Volumes/Expand/Projects/Faithwell/logs/).
- Voice: one continuous ElevenLabs narration with request stitching (never spliced), gaps between words set to silence.
- Video: calm stills with slow pans for now. When our own video model is ready, swap the `stills()`/`video()` step to use its clips.
- `sermons.json` (newest first) is read by tools/sites-gen/faithwell.py to build /sermons/ and the home page card.

Test without publishing: `python3 make.py --dry-run` (script only) or `--no-publish` (full build, no upload).
