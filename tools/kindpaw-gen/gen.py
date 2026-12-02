import json, os, sys, base64, io, urllib.request, concurrent.futures as cf
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "out")
model = os.environ.get("IMG_MODEL", "gpt-image-2.6-sunburst")
key = os.environ["OPENAI_API_KEY"]
cfg = json.load(open(os.path.join(here, "prompts.json")))
os.makedirs(os.path.join(out, "hi"), exist_ok=True)
only = set(sys.argv[2:])
def run(it):
    dst = os.path.join(out, it["id"] + ".webp")
    if os.path.exists(dst): return "skip " + it["id"]
    body = json.dumps({"model": model, "prompt": it["prompt"] + " " + (cfg["common_" + it["common"]] if "common" in it else cfg["common"]), "n": 1, "size": it["size"], "quality": "high"}).encode()
    req = urllib.request.Request("https://api.openai.com/v1/images/generations", data=body, headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=900))
        im = Image.open(io.BytesIO(base64.b64decode(r["data"][0]["b64_json"]))).convert("RGB")
        hi = im.copy(); hi.thumbnail((1600, 1600)); hi.save(os.path.join(out, "hi", it["id"] + ".webp"), quality=86)
        im.thumbnail((1000, 1000)); im.save(dst, quality=80)
        return "ok " + it["id"]
    except urllib.error.HTTPError as e:
        return "FAIL %s %s %s" % (it["id"], e.code, e.read()[:300])
    except Exception as e:
        return "FAIL %s %r" % (it["id"], e)
items = [i for i in cfg["items"] if not only or i["id"] in only]
with cf.ThreadPoolExecutor(4) as ex:
    for r in ex.map(run, items): print(r, flush=True)
