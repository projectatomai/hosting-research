#!/usr/bin/env python3
"""Start-your-own guide (and build guide) for a site that lives outside atom-domain-sites.

Run: python3 tools/start-gen/external.py DOMAIN SITE_DIR [TEMPLATE]
  SITE_DIR  = the site's public folder (repo root, public/ or Mac mirror)
  TEMPLATE  = one of the site's own pages with header + <main> + footer (default SITE_DIR/research/index.html,
              then privacy/index.html). Its <main> is swapped for the guide, so the page keeps the site shell.
Writes SITE_DIR/start/index.html and, for brands with products, SITE_DIR/build/index.html.
Also adds a "See every step" button to the site's "Start your own" band (id="branch") and fixes "Open model".
"""
import os, re, sys, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build as B  # noqa: E402


def wrap(tpl, bare, title, desc, url):
    main = re.search(r'<main\b.*?</main>', bare, re.S).group(0)
    m = re.search(r'<main\b[^>]*>.*</main>', tpl, re.S)
    page = tpl[:m.start()] + main + tpl[m.end():]
    page = re.sub(r'<title>[^<]*</title>', f'<title>{html.escape(title)}</title>', page, count=1)
    page = re.sub(r'(<meta (?:name|property)="(?:og:|twitter:)?description" content=")[^"]*', lambda x: x.group(1) + html.escape(desc), page)
    page = re.sub(r'(<meta (?:property|name)="(?:og|twitter):title" content=")[^"]*', lambda x: x.group(1) + html.escape(title), page)
    page = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda x: x.group(1) + url, page)
    page = re.sub(r'\s*aria-current="page"', '', page)
    return page


def band(site_dir):
    p = os.path.join(site_dir, 'index.html')
    if not os.path.exists(p): return False
    s = open(p, encoding='utf-8').read()
    o = s
    s = s.replace('<p class="bn-eye">Open model</p>', '<p class="bn-eye">Organization model</p>').replace('>Open model<', '>Organization model<')
    if 'id="branch"' in s and 'href="/start/"' not in s:
        s = re.sub(r'(<section[^>]*id="branch".*?)(</div>\s*</section>)',
                   lambda m: m.group(1) + '<a class="bn-go" href="/start/" style="display:inline-block;margin-top:14px;padding:12px 24px;border-radius:999px;border:2px solid currentColor;color:inherit;font-weight:700;text-decoration:none">See every step</a>' + m.group(2),
                   s, count=1, flags=re.S)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s)
    if 'href="/start/"' in s: return True
    # no band on the home page: link from the research page's own "Start your own" section
    r = os.path.join(site_dir, 'research', 'index.html')
    if os.path.exists(r):
        t = open(r, encoding='utf-8').read()
        if 'href="/start/"' not in t and 'id="copy"' in t:
            t = re.sub(r'(id="copy".*?</ol>)', lambda m: m.group(1) + '<p><a href="/start/">See every step in our step-by-step guide</a></p>', t, count=1, flags=re.S)
            open(r, 'w', encoding='utf-8').write(t)
        return 'href="/start/"' in t
    return False


def main(domain, site_dir, tpl=None):
    g = B.GUIDES[domain]
    B.EXTERNAL_ROOT[domain] = site_dir
    tpl = tpl or next(p for p in [os.path.join(site_dir, 'research', 'index.html'), os.path.join(site_dir, 'privacy', 'index.html')] if os.path.exists(p))
    T = open(tpl, encoding='utf-8').read()
    for slug, bare, title in [('start', B.page(domain, g), f'Start your own · {g["name"]}')] + \
            ([('build', B.build_page(domain, g), f'Build it from scratch · {g["name"]}')] if B.PRODUCTS.get(domain) else []):
        if slug == 'build':  # drop images the site doesn't have
            for x in B.PRODUCTS[domain]:
                if x.get('img') and not os.path.exists(os.path.join(site_dir, x['img'].lstrip('/'))): x['img'] = None
            bare = B.build_page(domain, g)
        if not os.path.exists(os.path.join(site_dir, 'research', 'index.html')):  # no research page here: point at the research files
            rl = next((u for l, u in g.get('code', []) if u.endswith('/research')), 'https://branchwell.ai')
            bare = bare.replace('<a href="/research/">our research page</a>', f'<a href="{rl}" rel="noopener">our research files</a>')
        desc = re.search(r'name="description" content="([^"]*)', bare).group(1)
        os.makedirs(os.path.join(site_dir, slug), exist_ok=True)
        open(os.path.join(site_dir, slug, 'index.html'), 'w', encoding='utf-8').write(wrap(T, bare, title, html.unescape(desc), f'https://{domain}/{slug}/'))
        print('wrote', os.path.join(site_dir, slug, 'index.html'))
    print('band link:', band(site_dir))


def inner(bare):
    """Inner HTML wrapped in the guide's own class, so the numbered-step CSS still applies inside another layout."""
    m = re.search(r'<main\b([^>]*)>(.*)</main>', bare, re.S)
    cls = re.search(r'class="([^"]*)"', m.group(1))
    return f'<div class="{cls.group(1) if cls else "sg"}">{m.group(2)}</div>'


def ts_module(domain, out):
    """For React/Next/Hono sites: a TS module with the guide's inner HTML (style included), to render inside the site's own layout."""
    import json
    g = B.GUIDES[domain]
    lines = ['// Generated by projectatomai/hosting-research tools/start-gen/external.py --ts. Do not edit by hand.',
             f'export const START_HTML = {json.dumps(inner(B.page(domain, g)))};']
    if B.PRODUCTS.get(domain):
        lines.append(f'export const BUILD_HTML = {json.dumps(inner(B.build_page(domain, g)))};')
    open(out, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('wrote', out)


if __name__ == '__main__':
    if sys.argv[1] == '--ts':
        ts_module(*sys.argv[2:4])
    else:
        main(*sys.argv[1:])
