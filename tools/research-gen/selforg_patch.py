#!/usr/bin/env python3
"""Patch the self-organized 'How we organize ourselves' section into already-built research pages in place,
without a full rebuild (a full build.py run can undo direct edits other tools made to pages).
Run: python3 tools/research-gen/selforg_patch.py [domain-sites dir or single research/index.html files]
"""
import os, re, sys, glob, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from plans import PLANS, copy_steps  # noqa: E402
from plan_render import org_html  # noqa: E402

CSS = open(os.path.join(HERE, 'research.css')).read()
OLD_SEC = re.compile(r'<h3 class="rs-h3" id="team">How we(?:&#x27;|\')re organized</h3>.*?<p class="rs-small">Everyone (?:on the team )?grows.*?</p>(?:\s*<p class="rs-small"><strong>Roles the law requires.*?</p>)?', re.S)
NEW_SEC = re.compile(r'<h3 class="rs-h3" id="team">How we organize ourselves</h3>.*?<p class="rs-small">Everyone grows.*?</p>(?:\s*<p class="rs-small"><strong>Roles the law requires.*?</p>)?', re.S)
OLD_STEP = 'Start with the roles in the chart above. One person can hold several roles at first.'


def strip_team(s):
    """Remove the team section, its photo, jump link, glance items and 'Build the team' step (non-hiring sites)."""
    s = re.sub(r'<h3 class="rs-h3" id="team">.*?<p class="rs-small">Everyone (?:on the team )?grows.*?</p>(?:\s*<p class="rs-small"><strong>Roles the law requires.*?</p>)?(?:\s*<figure class="rs-fig rs-wide-fig">.*?</figure>)?', '', s, count=1, flags=re.S)
    s = re.sub(r'<a href="#team">[^<]*</a>', '', s)
    s = re.sub(r'<div><b>\d+</b><span>(?:equal circles of work|teams)</span></div>(?:<div><b>0</b><span>managers</span></div>)?', '', s)
    s = s.replace('the steps, the team, what we have decided', 'the steps, what we have decided')
    s = re.sub(r'<li><b>Build the team</b><span>Start with the (?:circles|roles).*?</span></li>', '', s, flags=re.S)
    return s


def patch_html(s, domain, name):
    p = PLANS.get(domain)
    if p and not p.get('org'):
        return strip_team(s)
    if not p:
        return s
    sec = org_html(name, p)
    s2 = OLD_SEC.sub(lambda _: sec, s, count=1)
    if s2 == s:
        s2 = NEW_SEC.sub(lambda _: sec, s, count=1)
    s = s2
    s = s.replace('>How we&#x27;re organized</a>', '>How we organize ourselves</a>').replace(">How we're organized</a>", '>How we organize ourselves</a>')
    s = re.sub(r'<div><b>(\d+)</b><span>teams</span></div>', lambda m: f'<div><b>{m.group(1)}</b><span>equal circles of work</span></div><div><b>0</b><span>managers</span></div>', s)
    new_step = [b for a, b in copy_steps(name, p) if a == 'Build the team'][0]
    s = s.replace(html.escape(OLD_STEP, quote=True), html.escape(new_step, quote=True)).replace(OLD_STEP, new_step)
    return s


def site_name(s):
    m = re.search(r'<title>Research · (.*?)</title>', s)
    return html.unescape(m.group(1)) if m else None


def main(args):
    root = args[0] if args else os.path.join(HERE, '..', '..', 'domain-sites')
    files = sorted(glob.glob(os.path.join(root, '*', 'research', 'index.html')))
    for f in files:
        domain = f.split(os.sep)[-3]
        s = open(f).read(); name = site_name(s)
        if not name:
            print('no name', f); continue
        n = patch_html(s, domain, name)
        if n != s:
            open(f, 'w').write(n)
            css = os.path.join(os.path.dirname(f), 'research.css')
            if os.path.exists(css):
                open(css, 'w').write(CSS)
            print('patched', domain)
        elif PLANS.get(domain, {}).get('org'):
            print('NO MATCH', domain)


if __name__ == '__main__':
    main(sys.argv[1:])
