#!/usr/bin/env python3
"""Add the 'Start your own' note to each site's home page, just above the footer.

Idempotent (replaces the block between the branch-note markers). Re-run after any site generator,
like research-gen. research-gen/build.py calls this at the end.

Run: python3 tools/branch-gen/build.py [domain ...]
Also usable on any page: build.inject(page_html, heading, body, licensed) -> html
"""
import html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data import SITES, LICENSE  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, '..', '..', 'domain-sites'))
START, END = '<!-- branch-note -->', '<!-- /branch-note -->'
CSS = ('.branch-note{box-sizing:border-box;max-width:1180px;margin:48px auto;padding:0 20px;color:inherit;text-align:left}'
       '.branch-note .bn-box{border:2px solid currentColor;border-radius:24px;padding:32px 28px;'
       'background:color-mix(in srgb,currentColor 6%,transparent)}'
       '.branch-note .bn-eye{margin:0 0 6px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;opacity:.8}'
       '.branch-note h2{margin:0 0 12px;font-size:clamp(26px,3.8vw,40px);line-height:1.12}'
       '.branch-note p{margin:0 0 10px;max-width:760px;font-size:18px;line-height:1.55}.branch-note p:last-child{margin-bottom:0}'
       '.branch-note .bn-lic{opacity:.8;font-size:16px}'
       '.branch-note .bn-go{display:inline-block;margin-top:14px;padding:12px 24px;border-radius:999px;border:2px solid currentColor;color:inherit;font-weight:700;text-decoration:none}'
       '.branch-note .bn-go:hover{background:color-mix(in srgb,currentColor 12%,transparent)}')
GUIDE_TEXT = 'See every step'
GUIDE_HREF = '/start/'  # tools/start-gen builds it (commongrocer.ai: its own generator); button shows only once the page exists


def no_widow(s):
    s = html.escape(s, quote=False)
    i = s.rfind(' ')
    return s if i < 0 else s[:i] + '&nbsp;' + s[i + 1:]


def block(heading, body, licensed, css_href=None, guide=None):
    style = f'<link rel="stylesheet" href="{css_href}">' if css_href else f'<style>{CSS}</style>'
    lic = f'<p class="bn-lic">{no_widow(LICENSE)}</p>' if licensed else ''
    go = f'<a class="bn-go" href="{guide}">{GUIDE_TEXT}</a>' if guide else ''
    return (f'{START}{style}<section class="branch-note" id="branch" aria-labelledby="branch-h"><div class="bn-box">'
            f'<p class="bn-eye">Organization model</p>'
            f'<h2 id="branch-h">{no_widow(heading)}</h2><p>{no_widow(body)}</p>{lic}{go}</div></section>{END}\n')


def inject(page, heading, body, licensed, css_href=None, guide=None):
    page = re.sub(re.escape(START) + r'.*?' + re.escape(END) + r'\n?', '', page, flags=re.S)
    foot = page.find('<!--ct-home-->')  # sit right above the "Join our team" band
    if foot < 0:
        foot = page.rfind('<footer')
    if foot < 0:
        foot = page.rfind('</body>')
    return page[:foot] + block(heading, body, licensed, css_href, guide) + page[foot:]


def main(domains):
    for domain in domains or sorted(SITES):
        p = os.path.join(ROOT, domain, 'index.html')
        if domain not in SITES or not os.path.exists(p):
            print('skip', domain); continue
        page = open(p).read()
        has_guide = os.path.exists(os.path.join(ROOT, domain, 'start', 'index.html'))
        new = inject(page, *SITES[domain], guide=GUIDE_HREF if has_guide else None)
        if new != page:
            open(p, 'w').write(new)
        print('ok', domain)


if __name__ == '__main__':
    main(sys.argv[1:])


ST = dict(sec='box-sizing:border-box;max-width:1180px;margin:48px auto;padding:0 20px;color:inherit;text-align:left',
          box='border:2px solid currentColor;border-radius:24px;padding:32px 28px;background:color-mix(in srgb,currentColor 6%,transparent)',
          eye='margin:0 0 6px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;opacity:.8',
          h2='margin:0 0 12px;font-size:clamp(26px,3.8vw,40px);line-height:1.12',
          p='margin:0 0 10px;max-width:760px;font-size:18px;line-height:1.55',
          lic='margin:0;max-width:760px;opacity:.8;font-size:16px;line-height:1.55')


def block_inline(heading, body, licensed, guide=None):
    """Same band with style attributes only (for pages without a stylesheet hook)."""
    lic = f'<p style="{ST["lic"]}">{no_widow(LICENSE)}</p>' if licensed else ''
    last = ST['p'] if licensed else ST['p'].replace('margin:0 0 10px', 'margin:0')
    return (f'{START}<section class="branch-note" id="branch" aria-labelledby="branch-h" style="{ST["sec"]}"><div style="{ST["box"]}">'
            f'<p style="{ST["eye"]}">Organization model</p><h2 id="branch-h" style="{ST["h2"]}">{no_widow(heading)}</h2>'
            f'<p style="{last}">{no_widow(body)}</p>{lic}'
            + (f'<a href="{guide}" style="display:inline-block;margin-top:14px;padding:12px 24px;border-radius:999px;border:2px solid currentColor;color:inherit;font-weight:700;text-decoration:none">{GUIDE_TEXT}</a>' if guide else '')
            + f'</div></section>{END}\n')
