# Run on Brad's Mac (needs OPENAI_API_KEY): python3 tools/sites-gen/gen.py [site ...]
# Writes domain-sites/<site>/img/<id>.webp (1600px) and og.jpg from hero. Model gpt-image-2.6.
import json, os, sys, base64, io, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, "..", "..", "domain-sites")
model = os.environ.get("IMG_MODEL", "gpt-image-2.6-sunburst"); key = os.environ["OPENAI_API_KEY"]
cfg = json.load(open(os.path.join(here, "prompts.json"))); want = set(sys.argv[1:])
def one(it):
    d = os.path.join(root, it["site"], "img"); os.makedirs(d, exist_ok=True)
    dst = os.path.join(d, it["id"] + ".webp")
    if os.path.exists(dst): return "skip " + dst
    body = json.dumps({"model": model, "prompt": it["prompt"] + ". " + it.get("common", cfg["common"]), "n": 1, "size": it["size"], "quality": "high"}).encode()
    req = urllib.request.Request("https://api.openai.com/v1/images/generations", data=body, headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=900))
        im = Image.open(io.BytesIO(base64.b64decode(r["data"][0]["b64_json"]))).convert("RGB")
        im.thumbnail((1600, 1600)); im.save(dst, quality=82)
        if it["id"] == "hero":
            og = im.copy(); w, h = og.size; t = int(w / 1.905); og = og.crop((0, (h - t) // 2, w, (h - t) // 2 + t)).resize((1200, 630))
            og.save(os.path.join(d, "og.jpg"), quality=85)
        return "ok " + dst
    except urllib.error.HTTPError as e:
        return f"FAIL {it['site']} {it['id']} {e.code} {e.read()[:300]}"
items = [i for i in cfg["items"] if not want or i["site"] in want]
with ThreadPoolExecutor(4) as ex:
    for line in ex.map(one, items): print(line, flush=True)
