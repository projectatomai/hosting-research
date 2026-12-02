# Pureloo concept images. Run on the Mac: OPENAI_API_KEY=... python3 gen.py OUTDIR
# gpt-image-2.6, writes OUTDIR/<id>.webp (1600px) and og.jpg from hero. Skips files that exist.
import json, os, sys, base64, io, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); out = sys.argv[1]; os.makedirs(out, exist_ok=True)
model = os.environ.get("IMG_MODEL", "gpt-image-2.6-sunburst"); key = os.environ["OPENAI_API_KEY"]
items = json.load(open(os.path.join(here, "prompts.json")))
def one(it):
    dst = os.path.join(out, it["id"] + ".webp")
    if os.path.exists(dst): return "skip " + it["id"]
    body = json.dumps({"model": model, "prompt": it["prompt"], "n": 1, "size": it["size"], "quality": "high"}).encode()
    req = urllib.request.Request("https://api.openai.com/v1/images/generations", data=body, headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    for attempt in range(3):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=900))
            im = Image.open(io.BytesIO(base64.b64decode(r["data"][0]["b64_json"]))).convert("RGB")
            im.thumbnail((1600, 1600)); im.save(dst, quality=82)
            if it["id"] == "hero":
                og = im.copy(); w, h = og.size; t = int(w / 1.905); og = og.crop((0, (h - t) // 2, w, (h - t) // 2 + t)).resize((1200, 630))
                og.save(os.path.join(out, "og.jpg"), quality=85)
            return "ok " + it["id"]
        except urllib.error.HTTPError as e:
            err = f"FAIL {it['id']} {e.code} {e.read()[:300]}"
        except Exception as e:
            err = f"FAIL {it['id']} {e}"
    return err
with ThreadPoolExecutor(4) as ex:
    for line in ex.map(one, items): print(line, flush=True)
