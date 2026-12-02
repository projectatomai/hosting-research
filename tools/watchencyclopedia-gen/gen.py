import json, os, sys, base64, io, urllib.request
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1] if len(sys.argv) > 1 else here
model = os.environ.get("IMG_MODEL", "gpt-image-2.6-sunburst")
key = os.environ["OPENAI_API_KEY"]
cfg = json.load(open(os.path.join(here, "prompts.json")))
os.makedirs(out, exist_ok=True)
only = set(sys.argv[2:])
for it in cfg["items"]:
    if only and it["id"] not in only: continue
    dst = os.path.join(out, it["id"] + ".webp")
    if os.path.exists(dst): print("skip", dst); continue
    body = json.dumps({"model": model, "prompt": it["prompt"] + " " + cfg["common"], "n": 1, "size": it["size"], "quality": "high"}).encode()
    req = urllib.request.Request("https://api.openai.com/v1/images/generations", data=body, headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=600))
        im = Image.open(io.BytesIO(base64.b64decode(r["data"][0]["b64_json"]))).convert("RGB")
        hi = im.copy(); hi.thumbnail((1600, 1600)); os.makedirs(os.path.join(out, "hi"), exist_ok=True)
        hi.save(os.path.join(out, "hi", it["id"] + ".webp"), quality=88)
        im.thumbnail((1200, 1200)); im.save(dst, quality=82)  # PNG never touches disk
        print("ok", dst)
    except urllib.error.HTTPError as e:
        print("FAIL", it["id"], e.code, e.read()[:400])
