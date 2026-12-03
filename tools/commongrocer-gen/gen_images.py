#!/usr/bin/env python3
"""Run on the Mac: OPENAI_API_KEY=$(bws ...) python3 tools/commongrocer-gen/gen_images.py [id ...]
Writes domain-sites/commongrocer.ai/img/<line|scene>/<id>.webp and a PNG master under CG_MASTERS
(default /Volumes/Expand/Projects/CommonGrocer/images). Skips files that exist; pass ids with FORCE=1 to redo them.
Model gpt-image-2.6 (override IMG_MODEL). gpt-image only, and every image is checked by eye before it ships.
"""
import base64, io, json, os, sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from prompts import items  # noqa: E402
SITE = os.path.normpath(os.path.join(HERE, '..', '..', 'domain-sites', 'commongrocer.ai', 'img'))
MASTERS = os.environ.get('CG_MASTERS', '/Volumes/Expand/Projects/CommonGrocer/images')
model = os.environ.get('IMG_MODEL', 'gpt-image-2.6-sunburst'); key = os.environ['OPENAI_API_KEY']
FORCE = os.environ.get('FORCE') == '1'


def one(it):
    d = os.path.join(SITE, it['dir']); os.makedirs(d, exist_ok=True)
    m = os.path.join(MASTERS, it['dir']); os.makedirs(m, exist_ok=True)
    dst = os.path.join(d, it['id'] + '.webp')
    if os.path.exists(dst) and not FORCE: return 'skip ' + dst
    body = json.dumps({'model': model, 'prompt': it['prompt'], 'n': 1, 'size': it['size'], 'quality': 'high'}).encode()
    req = urllib.request.Request('https://api.openai.com/v1/images/generations', data=body,
                                 headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=900))
        raw = base64.b64decode(r['data'][0]['b64_json'])
        open(os.path.join(m, it['id'] + '.png'), 'wb').write(raw)
        im = Image.open(io.BytesIO(raw)).convert('RGB')
        im.thumbnail((1200, 1200) if it['dir'] == 'line' else (1600, 1600)); im.save(dst, quality=82)
        return 'ok ' + dst
    except urllib.error.HTTPError as e:
        return f"FAIL {it['id']} {e.code} {e.read()[:300]}"
    except Exception as e:
        return f"FAIL {it['id']} {e!r}"


if __name__ == '__main__':
    want = set(sys.argv[1:])
    todo = [it for it in items() if not want or it['id'] in want]
    with ThreadPoolExecutor(int(os.environ.get('RS_THREADS', '6'))) as ex:
        for line in ex.map(one, todo): print(line, flush=True)
