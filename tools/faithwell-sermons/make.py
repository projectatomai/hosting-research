#!/usr/bin/env python3
"""Faithwell daily sermon: one chapter of the Bible a day -> 15-minute sermon -> voice -> video -> R2 -> site.

Runs on the Mac (keys come from Bitwarden Secrets Manager via `bws`), scheduled daily by launchd
(see README.md). Work files live on /Volumes/Expand/Projects/Faithwell/sermons/<date>/ (never the internal drive).

Steps
  1. Next chapter from the reading plan (New Testament, then Old Testament, then repeat).
  2. World English Bible text (public domain), downloaded once and cached.
  3. Sermon script (~2,100 words) written by the text model, then checked against the chapter by a second pass.
     If the check fails twice, the run stops and nothing is published.
  4. One continuous ElevenLabs narration (request stitching, never spliced takes) with word timestamps.
     Gaps between words are set to digital silence (no breaths).
  5. Calm stills for the chapter (image model), slow pans, crossfades -> 720p H.264 MP4 + MP3 + VTT captions.
     VIDEO_MODEL hook: when our own video model is ready, set FAITHWELL_VIDEO_CMD and its clips replace the stills.
  6. Upload to R2 (bucket protomota-media, prefix faithwell/sermons/<date>/); served as faithwell.ai/media/...
  7. Append sermons.json, rebuild the site (tools/sites-gen/faithwell.py), commit and push main.

Usage: make.py [--date YYYY-MM-DD] [--dry-run] [--no-publish]
"""
import argparse, base64, datetime as dt, io, json, math, os, re, shutil, struct, subprocess, sys, time, urllib.request, wave, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
LIST = os.path.join(HERE, "sermons.json")
WORK = os.environ.get("FAITHWELL_WORK", "/Volumes/Expand/Projects/Faithwell/sermons")
CACHE = os.environ.get("FAITHWELL_CACHE", "/Volumes/Expand/Projects/Faithwell/cache")

TEXT_MODEL = os.environ.get("FAITHWELL_TEXT_MODEL", "gpt-5.1")
IMAGE_MODEL = os.environ.get("FAITHWELL_IMAGE_MODEL", "gpt-image-1")
VOICE_ID = os.environ.get("FAITHWELL_VOICE_ID", "nPczCjzI2devNBz1zQrb")  # ElevenLabs "Brian": warm, deep, calm
VOICE_MODEL = os.environ.get("FAITHWELL_VOICE_MODEL", "eleven_multilingual_v2")
BUCKET = os.environ.get("FAITHWELL_BUCKET", "protomota-media")
PUBLIC = "https://faithwell.ai/media/sermons"
STILLS = 8
WORDS = 2100  # about 15 minutes at a calm pace

# ---------------------------------------------------------------- reading plan
NT = [("Matthew", 28), ("Mark", 16), ("Luke", 24), ("John", 21), ("Acts", 28), ("Romans", 16), ("1 Corinthians", 16), ("2 Corinthians", 13),
      ("Galatians", 6), ("Ephesians", 6), ("Philippians", 4), ("Colossians", 4), ("1 Thessalonians", 5), ("2 Thessalonians", 3), ("1 Timothy", 6),
      ("2 Timothy", 4), ("Titus", 3), ("Philemon", 1), ("Hebrews", 13), ("James", 5), ("1 Peter", 5), ("2 Peter", 3), ("1 John", 5), ("2 John", 1),
      ("3 John", 1), ("Jude", 1), ("Revelation", 22)]
OT = [("Genesis", 50), ("Exodus", 40), ("Leviticus", 27), ("Numbers", 36), ("Deuteronomy", 34), ("Joshua", 24), ("Judges", 21), ("Ruth", 4),
      ("1 Samuel", 31), ("2 Samuel", 24), ("1 Kings", 22), ("2 Kings", 25), ("1 Chronicles", 29), ("2 Chronicles", 36), ("Ezra", 10), ("Nehemiah", 13),
      ("Esther", 10), ("Job", 42), ("Psalms", 150), ("Proverbs", 31), ("Ecclesiastes", 12), ("Song of Solomon", 8), ("Isaiah", 66), ("Jeremiah", 52),
      ("Lamentations", 5), ("Ezekiel", 48), ("Daniel", 12), ("Hosea", 14), ("Joel", 3), ("Amos", 9), ("Obadiah", 1), ("Jonah", 4), ("Micah", 7),
      ("Nahum", 3), ("Habakkuk", 3), ("Zephaniah", 3), ("Haggai", 2), ("Zechariah", 14), ("Malachi", 4)]
PLAN = [(b, c) for b, n in NT + OT for c in range(1, n + 1)]
# USFM book codes in the eBible.org WEB download
CODES = dict(zip([b for b, _ in OT + NT], "GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL "
                 "MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV".split()))


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def secret(name):
    v = os.environ.get(name)
    if v:
        return v
    out = subprocess.run(["bws", "secret", "list", "-o", "json"], capture_output=True, text=True, check=True).stdout
    for s in json.loads(out):
        if s.get("key") == name:
            return s["value"]
    raise SystemExit(f"missing secret {name}")


def http(url, data=None, headers=None, method=None, timeout=600, raw=False):
    body = json.dumps(data).encode() if isinstance(data, (dict, list)) else data
    req = urllib.request.Request(url, data=body, headers=headers or {}, method=method)
    for i in range(4):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                b = r.read()
                return (b, dict(r.headers)) if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:500]
            if e.code in (429, 500, 502, 503, 504) and i < 3:
                time.sleep(10 * (i + 1)); continue
            raise SystemExit(f"HTTP {e.code} from {url}: {msg}")
        except (urllib.error.URLError, TimeoutError):
            if i < 3:
                time.sleep(10 * (i + 1)); continue
            raise


# ---------------------------------------------------------------- Bible text (WEB, public domain)
def chapter_text(book, ch):
    os.makedirs(CACHE, exist_ok=True)
    z = os.path.join(CACHE, "engwebp_usfm.zip")
    if not os.path.exists(z):
        log("downloading World English Bible")
        b, _ = http("https://ebible.org/Scriptures/engwebp_usfm.zip", raw=True)
        open(z, "wb").write(b)
    code = CODES[book]
    with zipfile.ZipFile(z) as zf:
        name = next(n for n in zf.namelist() if re.search(rf"\d*-?{code}engwebp\.usfm$", n) or n.endswith(f"{code}engwebp.usfm"))
        src = zf.read(name).decode("utf-8")
    part = re.split(r"\\c\s+(\d+)", src)
    body = next(part[i + 1] for i in range(1, len(part), 2) if int(part[i]) == ch)
    body = re.sub(r"\\f .*?\\f\*|\\x .*?\\x\*", "", body, flags=re.S)       # footnotes, cross refs
    body = re.sub(r"\\w ([^|\\]*)\|[^\\]*\\w\*", r"\1", body)                 # word attributes
    verses = []
    for m in re.finditer(r"\\v\s+(\d+)\s+(.*?)(?=\\v\s+\d+|\Z)", body, flags=re.S):
        t = re.sub(r"\\[a-z0-9]+\*?", " ", m.group(2))
        t = re.sub(r"\s+", " ", t).strip()
        verses.append(f"{m.group(1)} {t}")
    return "\n".join(verses)


# ---------------------------------------------------------------- sermon script
RULES = f"""You write the daily sermon for an online faith community for Christians of every background.
Write a spoken sermon of about {WORDS} words (15 minutes read calmly) on the chapter given.
- Plain, warm, simple English. Short sentences. Speak to one listener, often someone rural, alone or far from a congregation.
- Start with a one-line welcome, then read the key verses aloud word for word from the text given (World English Bible), explain what they meant then and what they mean for daily life now, with one or two simple everyday examples.
- Stay on the Gospel and the text: who God is, what Jesus did, how to love God and neighbor, care for the poor, the sick, animals and the earth, and peace.
- Conservation and kindness to animals are core teachings. Whenever the passage allows, connect it to caring for creation (waste nothing; care for water, soil, land and wild places) or to treating animals with care, and give one simple, practical step the listener can take today.
- God loves every person. Where it fits, say plainly that everyone is welcome, including LGBTQ and trans people. Never condemn anyone for who they are or who they love.
- Teach generosity where it fits: never hoard wealth or possessions, and give what you don't need to the poor, as much as you can.
- Encourage honest questions: invite the listener to read the passage for themselves, in context, and to test what they have been taught (1 Thessalonians 5:21), including what this sermon says.
- Now and then, teach facing fear: invite the listener to look inward, name what they are truly afraid of, ask whether that fear is rational, and not trust the first answer that pops into their head (it is usually wrong): try another reason and pressure-test the answer until it holds (1 John 4:18, Psalm 139:23). Then work to overcome it: there is little to truly fear, we are free people and need far less than society says; simple self-reliance skills shrink fear. Never encourage reckless risks.
- Never: party politics, candidates, voting, asking for money or tithes, fear or shame, criticism of other Christians or other faiths, made-up quotes, invented history or claims about the text that are not in it.
- No stage directions, headings, lists, emoji or markdown. Write only the words to be spoken.
- End with a short prayer the listener can pray along with, then "Amen."
Return JSON: {{"title": "...", "summary": "one sentence", "key_verse": "Book c:v", "script": "...", "image_scenes": ["{STILLS} short descriptions of calm, beautiful places or objects that fit the chapter, no people, no text"]}}"""

CHECK = """You are checking a sermon before it is published. Compare it with the chapter text.
Answer JSON {"ok": true|false, "problems": ["..."]}. Mark ok=false only for real problems: a quote that is not word for word from the text,
a claim the text does not support, factual errors about the Bible, party politics or voting, asking for money, unkindness to any group, or length under 1,700 words."""


def llm(system, user, key):
    r = http("https://api.openai.com/v1/chat/completions",
             {"model": TEXT_MODEL, "response_format": {"type": "json_object"},
              "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]},
             {"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    return json.loads(r["choices"][0]["message"]["content"])


def write_sermon(book, ch, text, key):
    for attempt in range(3):
        s = llm(RULES, f"{book} {ch} (World English Bible):\n\n{text}", key)
        words = len(s.get("script", "").split())
        chk = llm(CHECK, f"CHAPTER {book} {ch}:\n{text}\n\nSERMON:\n{s.get('script', '')}", key)
        log(f"draft {attempt + 1}: {words} words, check ok={chk.get('ok')} {chk.get('problems')}")
        if chk.get("ok") and words >= 1700:
            return s
    raise SystemExit("sermon failed its check three times; nothing published")


# ---------------------------------------------------------------- voice (one continuous pass)
def chunks(script, size=2400):
    paras, out, cur = [p.strip() for p in script.split("\n") if p.strip()], [], ""
    for p in paras:
        if cur and len(cur) + len(p) > size:
            out.append(cur); cur = p
        else:
            cur = (cur + "\n\n" + p).strip()
    return out + ([cur] if cur else [])


def narrate(script, key, out_dir):
    parts, prev_ids, pcm, words, t0 = chunks(script), [], bytearray(), [], 0.0
    for i, part in enumerate(parts):
        body = {"text": part, "model_id": VOICE_MODEL,
                "voice_settings": {"stability": 0.6, "similarity_boost": 0.8, "style": 0.1, "use_speaker_boost": True},
                "previous_request_ids": prev_ids[-3:]}
        if i + 1 < len(parts):
            body["next_text"] = parts[i + 1][:600]
        b, h = http(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps?output_format=pcm_44100",
                    body, {"xi-api-key": key, "Content-Type": "application/json"}, raw=True)
        j = json.loads(b)
        rid = h.get("request-id") or h.get("Request-Id")
        if rid:
            prev_ids.append(rid)
        audio = base64.b64decode(j["audio_base64"])
        al = j.get("alignment") or j.get("normalized_alignment") or {}
        # characters -> words with times
        w, ws = "", None
        for c, s, e in zip(al.get("characters", []), al.get("character_start_times_seconds", []), al.get("character_end_times_seconds", [])):
            if c.isspace():
                if w: words.append((w, t0 + ws, t0 + we)); w = ""
                continue
            if not w: ws = s
            w += c; we = e
        if w: words.append((w, t0 + ws, t0 + we))
        pcm += audio
        t0 += len(audio) / 2 / 44100
        log(f"voice part {i + 1}/{len(parts)} done ({t0 / 60:.1f} min)")
    silence_gaps(pcm, words)
    wav = os.path.join(out_dir, "voice.wav")
    with wave.open(wav, "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(44100); f.writeframes(bytes(pcm))
    return wav, words, t0


def silence_gaps(pcm, words, min_gap=0.12, fade=0.018):
    """Digital silence between words (no breaths or clicks). Voice itself is never cut or moved."""
    sr, n = 44100, len(pcm) // 2
    samples = memoryview(pcm).cast("h")
    gaps = [(0.0, words[0][1])] if words else []
    gaps += [(a[2], b[1]) for a, b in zip(words, words[1:])]
    for s, e in gaps:
        if e - s < min_gap:
            continue
        i0, i1, f = int((s + fade) * sr), int((e - fade) * sr), int(fade * sr)
        for k in range(max(0, i0 - f), min(n, i0)):
            samples[k] = int(samples[k] * (i0 - k) / f)
        for k in range(max(0, i0), min(n, i1)):
            samples[k] = 0
        for k in range(max(0, i1), min(n, i1 + f)):
            samples[k] = int(samples[k] * (k - i1) / f)


def vtt(words, path):
    def ts(t):
        return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{t % 60:06.3f}"
    lines, cue = ["WEBVTT", ""], []
    for w in words:
        cue.append(w)
        if len(cue) >= 12 or w[0].endswith((".", "?", "!")) and len(cue) >= 5:
            lines += [f"{ts(cue[0][1])} --> {ts(cue[-1][2])}", " ".join(x[0] for x in cue), ""]; cue = []
    if cue:
        lines += [f"{ts(cue[0][1])} --> {ts(cue[-1][2])}", " ".join(x[0] for x in cue), ""]
    open(path, "w").write("\n".join(lines))


# ---------------------------------------------------------------- pictures and video
def stills(scenes, key, out_dir):
    paths = []
    for i, sc in enumerate(scenes[:STILLS]):
        p = os.path.join(out_dir, f"still-{i}.png")
        if not os.path.exists(p):
            prompt = (f"{sc}. Photorealistic, calm, natural light, gentle colors, wide landscape composition, peaceful and reverent. "
                      "No people, no text, no letters, no logos, nothing impossible or distorted.")
            r = http("https://api.openai.com/v1/images/generations",
                     {"model": IMAGE_MODEL, "prompt": prompt, "size": "1536x1024", "n": 1},
                     {"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
            d = r["data"][0]
            img = base64.b64decode(d["b64_json"]) if d.get("b64_json") else http(d["url"], raw=True)[0]
            open(p, "wb").write(img)
        paths.append(p)
        log(f"still {i + 1}/{len(scenes[:STILLS])}")
    return paths


def video(paths, wav, seconds, out_dir, title, ref):
    seg = seconds / len(paths)
    fr = 30
    inputs, filt = [], []
    for i, p in enumerate(paths):
        inputs += ["-loop", "1", "-t", f"{seg + 2:.2f}", "-i", p]
        z = "zoom+0.00012" if i % 2 == 0 else "if(eq(on,1),1.12,zoom-0.00012)"
        filt.append(f"[{i}:v]scale=2560:-2,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int((seg + 2) * fr)}:s=1280x720:fps={fr},format=yuv420p[v{i}]")
    chain, last = "", "v0"
    for i in range(1, len(paths)):
        off = seg * i - 1
        chain += f";[{last}][v{i}]xfade=transition=fade:duration=2:offset={off:.2f}[x{i}]"
        last = f"x{i}"
    mp4 = os.path.join(out_dir, "sermon-720p.mp4")
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs, "-i", wav,
           "-filter_complex", ";".join(filt) + chain, "-map", f"[{last}]", "-map", f"{len(paths)}:a",
           "-c:v", "libx264", "-preset", "medium", "-crf", "28", "-tune", "stillimage", "-r", str(fr),
           "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", "-shortest",
           "-metadata", f"title={title}", "-metadata", f"comment={ref}", mp4]
    subprocess.run(cmd, check=True)
    mp3 = os.path.join(out_dir, "sermon.mp3")
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", wav, "-c:a", "libmp3lame", "-b:a", "96k", mp3], check=True)
    poster = os.path.join(out_dir, "poster.jpg")
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", paths[0], "-vf", "scale=1280:-2", "-q:v", "4", poster], check=True)
    return mp4, mp3, poster


# ---------------------------------------------------------------- publish
def upload(files, date):
    import boto3  # pip3 install boto3
    s3 = boto3.client("s3", endpoint_url=f"https://{secret('CLOUDFLARE_ACCOUNT_ID')}.r2.cloudflarestorage.com",
                      aws_access_key_id=secret("CLOUDFLARE_R2_ACCESS_KEY_ID"), aws_secret_access_key=secret("CLOUDFLARE_R2_SECRET_ACCESS_KEY"),
                      region_name="auto")
    types = {".mp4": "video/mp4", ".mp3": "audio/mpeg", ".jpg": "image/jpeg", ".vtt": "text/vtt"}
    urls = {}
    for f in files:
        key = f"faithwell/sermons/{date}/{os.path.basename(f)}"
        s3.upload_file(f, BUCKET, key, ExtraArgs={"ContentType": types[os.path.splitext(f)[1]], "CacheControl": "public, max-age=31536000"})
        urls[os.path.splitext(f)[1]] = f"{PUBLIC}/{date}/{os.path.basename(f)}"
        log("uploaded", key)
    return urls


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--dry-run", action="store_true", help="script only, no voice/video/publish")
    ap.add_argument("--no-publish", action="store_true")
    a = ap.parse_args()
    lst = json.load(open(LIST)) if os.path.exists(LIST) else []
    if any(s["id"] == a.date for s in lst):
        log("already published", a.date); return
    book, ch = PLAN[len(lst) % len(PLAN)]
    out = os.path.join(WORK, a.date); os.makedirs(out, exist_ok=True)
    log("chapter:", book, ch)
    text = chapter_text(book, ch)
    okey = secret("AGENT_OPENAI_API_KEY")
    sp = os.path.join(out, "sermon.json")
    s = json.load(open(sp)) if os.path.exists(sp) else write_sermon(book, ch, text, okey)
    json.dump(s, open(sp, "w"), indent=1)
    open(os.path.join(out, "script.txt"), "w").write(s["script"])
    if a.dry_run:
        log("dry run: script at", sp); return
    wav, words, secs = narrate(s["script"], secret("ELEVENLABS_API_KEY"), out)
    vtt(words, os.path.join(out, "captions.vtt"))
    pics = stills(s.get("image_scenes") or [f"a quiet sunrise over open country, inspired by {book} {ch}"] * STILLS, okey, out)
    mp4, mp3, poster = video(pics, wav, secs, out, s["title"], f"{book} {ch}")
    if a.no_publish:
        log("built, not published:", out); return
    urls = upload([mp4, mp3, poster, os.path.join(out, "captions.vtt")], a.date)
    d = dt.date.fromisoformat(a.date)
    lst.insert(0, dict(id=a.date, date_label=d.strftime("%A, %B ") + str(d.day) + d.strftime(", %Y"), title=s["title"],
                       scripture=f"{book} {ch}", summary=s.get("summary", ""), minutes=str(round(secs / 60)),
                       video=urls[".mp4"], audio=urls[".mp3"], poster=urls[".jpg"], captions=urls[".vtt"]))
    json.dump(lst, open(LIST, "w"), indent=1)
    subprocess.run([sys.executable, os.path.join(REPO, "tools", "sites-gen", "faithwell.py")], check=True)
    g = ["git", "-C", REPO]
    subprocess.run(g + ["pull", "--rebase", "--autostash", "-q", "origin", "main"], check=True)
    subprocess.run(g + ["add", "tools/faithwell-sermons/sermons.json", "domain-sites/faithwell.ai"], check=True)
    subprocess.run(g + ["commit", "-qm", f"Faithwell daily sermon {a.date}: {book} {ch}"], check=True)
    subprocess.run(g + ["push", "-q", "origin", "HEAD:main"], check=True)
    log("published", a.date, s["title"])


if __name__ == "__main__":
    main()
