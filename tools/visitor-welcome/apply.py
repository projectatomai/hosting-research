#!/usr/bin/env python3
"""Put the shared visitor welcome at the top of every domain-sites homepage.

Idempotent. Every generator in tools/ and domain-sites/gen.py runs this at the end, so a
rebuild keeps the counter. The two assets are unchanged copies of the canonical files in
projectatomai/protomota-com public/assets/; refresh them here when the canonical ones change.
Also removes the retired per-page counter (/api/count) from these sites."""
import re, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITES_DIR = HERE.parents[1] / 'domain-sites'
ASSETS = ('visitor-odometer.v1.css', 'visitor-odometer.v1.js')
# domain folder -> site ID registered in protomota-com app/api/visits/route.ts
SITES = {
    'brightiris.ai': 'brightiris', 'brightpatchstories.com': 'brightpatchstories', 'calendarley.ai': 'calendarley',
    'carryspan.ai': 'carryspan', 'cypressinbloom.com': 'cypress', 'champagnedamage.com': 'champagnedamage', 'chewandrinse.com': 'chewandrinse',
    'clearmeadow.ai': 'clearmeadow', 'clearwake.ai': 'clearwake', 'clothworks.ai': 'clothworks', 'commongrocer.ai': 'commongrocer',
    'commonwakemarine.org': 'commonwakemarine', 'cyclical.systems': 'cyclical', 'evenharbor.ai': 'evenharbor',
    'fieldofwhy.ai': 'fieldofwhy', 'groundroom.ai': 'groundroom', 'homeandroad.ai': 'homeandroad',
    'homegrove.ai': 'homegrove', 'swapwell.ai': 'swapwell', 'jotkey.ai': 'jotkey', 'stridewell.ai': 'stridewell', 'rollwell.ai': 'rollwell', 'lenswell.ai': 'lenswell', 'roofwell.ai': 'roofwell', 'stormwell.ai': 'stormwell', 'freeshift.ai': 'freeshift', 'platewell.ai': 'platewell', 'everbuilt.ai': 'everbuilt', 'pureloo.ai': 'pureloo', 'kindpaw.ai': 'kindpaw', 'laceless.ai': 'laceless',
    'makeaclip.ai': 'makeaclip', 'neverwastv.com': 'neverwastv', 'noctvrne.ai': 'noctvrne',
    'otherworldvision.com': 'otherworldvision', 'paywell.site': 'paywell', 'petgrove.ai': 'petgrove',
    'quillflow.ai': 'quillflow', 'rootwardgardens.ai': 'rootwardgardens', 'tradenook.ai': 'tradenook',
    'trendii.ai': 'trendii', 'vexley.ai': 'vexley', 'watchencyclopedia.org': 'watchencyclopedia',
}
HEAD = '<link rel="stylesheet" href="/assets/visitor-odometer.v1.css"><script defer src="/assets/visitor-odometer.v1.js"></script>'
OLD_SCRIPTS = re.compile(r'<script src="/(?:site|count|counter|assets/count)\.js" defer(?:="")?></script>')
OLD_ELEMENTS = re.compile(r'<(span|p|div)[^>]*(?:\sdata-count\b|\sid="pc")[^>]*>[^<]*</\1>')


def strip_old_counter(site: Path):
    for name in ('site.js', 'count.js', 'counter.js', 'assets/count.js'):
        f = site / name
        if f.exists() and '/api/count' in f.read_text(encoding='utf-8', errors='ignore'):
            f.unlink()
    for page in site.rglob('*.html'):
        s = page.read_text(encoding='utf-8')
        t = OLD_ELEMENTS.sub('', OLD_SCRIPTS.sub('', s))
        if t != s:
            page.write_text(t, encoding='utf-8')


def add_welcome(site: Path, site_id: str):
    (site / 'assets').mkdir(exist_ok=True)
    for name in ASSETS:
        shutil.copyfile(HERE / name, site / 'assets' / name)
    home = site / 'index.html'
    s = home.read_text(encoding='utf-8')
    s = re.sub(r'<link[^>]*visitor-odometer\.v1\.css[^>]*>', '', s)
    s = re.sub(r'<script[^>]*visitor-odometer\.v1\.js[^>]*></script>', '', s)
    s = re.sub(r'(<section class="home-visitor-welcome"[^>]*>.*?</section>|<div[^>]*data-visitor-odometer[^>]*></div>)', '', s, flags=re.S)
    s = s.replace('</head>', HEAD + '</head>', 1)
    m = re.search(r'<h[1-6][\s>]', s)
    s = s[:m.start()] + f'<div class="visitor-welcome" data-visitor-odometer data-visitor-site="{site_id}"></div>' + s[m.start():]
    home.write_text(s, encoding='utf-8')


if __name__ == '__main__':
    for folder, site_id in SITES.items():
        site = SITES_DIR / folder
        if (site / 'index.html').exists():
            strip_old_counter(site)
            add_welcome(site, site_id)
    print('visitor welcome applied to', len(SITES), 'sites')
