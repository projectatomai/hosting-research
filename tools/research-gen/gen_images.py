#!/usr/bin/env python3
"""Run on the Mac: OPENAI_API_KEY=$(bws ...) python3 tools/research-gen/gen_images.py [site ...]
Writes domain-sites/<site>/research/img/<id>.webp (1600px) for each prompt in image_prompts.py. Skips existing files.
Model gpt-image-2.6 (override IMG_MODEL). Then run build.py to put them on the pages.
"""
import base64, io, json, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from image_prompts import COMMON, items  # noqa: E402
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', 'domain-sites'))
OUT = os.environ.get('RS_IMG_ROOT', ROOT)
model = os.environ.get('IMG_MODEL', 'gpt-image-2.6-sunburst'); key = os.environ['OPENAI_API_KEY']


def one(it):
    d = os.path.join(OUT, it['site'], 'research', 'img'); os.makedirs(d, exist_ok=True)
    dst = os.path.join(d, it['id'] + '.webp')
    if os.path.exists(dst): return 'skip ' + dst
    body = json.dumps({'model': model, 'prompt': it['prompt'] + '. ' + COMMON, 'n': 1, 'size': it['size'], 'quality': 'high'}).encode()
    req = urllib.request.Request('https://api.openai.com/v1/images/generations', data=body,
                                 headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=900))
        im = Image.open(io.BytesIO(base64.b64decode(r['data'][0]['b64_json']))).convert('RGB')
        im.thumbnail((1600, 1600)); im.save(dst, quality=80)
        return 'ok ' + dst
    except urllib.error.HTTPError as e:
        return f"FAIL {it['site']} {it['id']} {e.code} {e.read()[:300]}"
    except Exception as e:
        return f"FAIL {it['site']} {it['id']} {e!r}"


if __name__ == '__main__':
    with ThreadPoolExecutor(int(os.environ.get('RS_THREADS', '6'))) as ex:
        for line in ex.map(one, list(items(set(sys.argv[1:])))): print(line, flush=True)
