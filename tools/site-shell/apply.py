#!/usr/bin/env python3
"""Site shell: every subpage keeps its own site's header, nav, theme and footer.

Rule (hard): no subpage may be a standalone page that drops the site's navigation or
switches to a different look (e.g. a dark page on a light site). This tool rebuilds the
shared pages (careers, research, privacy, and any page with no header at all) on top of
the site's own home page: home <head> styles, home header + nav, home footer. Only the
page's own content (<main>) and its own stylesheets are kept.

Run it LAST, after any generator (research-gen, designs-gen, sites-gen, sidestreet-gen, ...):
    python3 tools/site-shell/apply.py            # all sites
    python3 tools/site-shell/apply.py a.ai b.com # some sites
    python3 tools/site-shell/apply.py --check    # list pages that break the rule, change nothing
Safe to re-run (idempotent).
"""
import copy, os, re, sys, glob
from bs4 import BeautifulSoup, NavigableString, Comment

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'domain-sites')
GENERIC = re.compile(r'^(careers|privacy|research)(/.*)?$')
# Full-screen tools or immersive films that are meant to fill the window on their own.
SKIP = {('clearwake.ai', 'app'), ('rootwardgardens.ai', 'designer/app'), ('roofwell.ai', 'roofing'), ('roofwell.ai', 'powerwall')}  # roofwell ones are redirect stubs
SKIP_PREFIX = {('watchencyclopedia.org', 'x/')}  # full-window interactive experiences (globe, atlas)
MARK = 'data-site-shell'

CSS = '''<style id="site-shell">
.sp{max-width:760px;margin:0 auto;padding:48px 20px 72px;box-sizing:border-box}
.sp h1{font-size:clamp(34px,5.5vw,52px);line-height:1.08;margin:0 0 18px}
.sp h2{font-size:clamp(22px,3vw,28px);line-height:1.2;margin:36px 0 10px}
.sp p,.sp li{font-size:18px;line-height:1.65}.sp p{margin:0 0 14px}.sp a{color:inherit;text-decoration:underline;text-underline-offset:3px}
.sp .lede{font-size:20px;opacity:.85}
main.cr,main.rs{padding-top:48px}.cr-home{display:none!important}
header.top.solid{position:relative}
</style>'''

def load(p):
    return BeautifulSoup(open(p, encoding='utf-8').read(), 'html.parser')

def site_header(soup):
    for h in soup.find_all('header'):
        if h.find('a', href=re.compile(r'^(/|\./|\.\./|index\.html)$')) or h.find('nav'):
            return h
    return None

def nav_sig(h):
    if not h: return None
    return [(re.sub(r'^(\.\./|\./|/)+', '', a.get('href', '')).rstrip('/'), a.get_text(' ', strip=True)) for a in h.find_all('a')]

def ancestors(el):
    out = [el]
    while out[-1].parent is not None: out.append(out[-1].parent)
    return out

def absolutize(soup_or_tag):
    for el in soup_or_tag.find_all(True):
        for attr in ('href', 'src'):
            v = el.get(attr)
            if not v or re.match(r'^(/|https?:|data:|mailto:|tel:|javascript:|//)', v): continue
            if v.startswith('#'):
                if el.name == 'a': el[attr] = '/' + v
                continue
            v = re.sub(r'^(\./|\.\./)+', '', v)
            el[attr] = '/' + ('' if v in ('', 'index.html') else v)

def shell_from_home(home_path):
    """Home page with everything between header and footer removed; returns (soup, slot)."""
    soup = load(home_path)
    hdr, foot = site_header(soup), (soup.find_all('footer') or [None])[-1]
    if not hdr or not foot: return None, None
    ha, fa = ancestors(hdr), ancestors(foot)
    lca = next(a for a in ha if a in fa)
    hc = ha[ha.index(lca) - 1] if ha.index(lca) else hdr
    fc = fa[fa.index(lca) - 1] if fa.index(lca) else foot
    # inside the header's branch: drop what follows the header (hero etc.)
    node = hdr
    while node is not hc and node is not lca:
        for sib in list(node.next_siblings): sib.extract()
        node = node.parent
    node = foot
    while node is not fc and node is not lca:
        for sib in list(node.previous_siblings): sib.extract()
        node = node.parent
    kids = list(lca.children)
    i, j = kids.index(hc), kids.index(fc)
    for k in kids[i + 1:j]: k.extract()
    slot = soup.new_tag('main')
    hc.insert_after(slot)
    if hc is hdr or hc.name == 'header': pass
    # a header that floats over the home hero needs a solid bar on plain pages
    cls = hdr.get('class') or []
    if 'solid' not in cls and ('top' in cls or 'overlay' in cls):
        hdr['class'] = cls + ['solid']
    for s in soup.find_all('script', type='application/ld+json'): s.decompose()
    for l in soup.find_all('link', rel='preload'): l.decompose()
    absolutize(hdr); absolutize(foot)
    for l in soup.head.find_all(['link', 'script']): absolutize(l.parent) if False else None
    for el in soup.head.find_all(['link', 'script']):
        for attr in ('href', 'src'):
            v = el.get(attr)
            if v and not re.match(r'^(/|https?:|data:|//)', v): el[attr] = '/' + re.sub(r'^(\./|\.\./)+', '', v)
    return soup, slot

def page_content(soup):
    main = soup.find('main')
    if main is not None:
        return main
    body = soup.body or soup
    hdr = site_header(soup)
    for t in body.find_all(['header', 'footer', 'script', 'noscript']): t.extract()
    for a in body.find_all('a', class_='brand'): a.extract()
    for a in body.find_all('a'):
        if a.get_text(strip=True).lower() == 'back home' and a.parent and a.parent.name == 'p' and len(a.parent.get_text(strip=True)) < 12:
            a.parent.extract()
    main = soup.new_tag('main', attrs={'class': 'sp'})
    nodes = list(body.children)
    # unwrap one plain wrapper div if it holds everything
    real = [n for n in nodes if not (isinstance(n, NavigableString) and not n.strip())]
    if len(real) == 1 and getattr(real[0], 'name', None) == 'div':
        nodes = list(real[0].children)
    for n in nodes: main.append(n.extract() if hasattr(n, 'extract') else n)
    for sec in main.find_all('section', class_='priv'): sec.unwrap()
    return main

HDR_SEL = re.compile(r'(^|[\s,>+~(])(header|nav|\.brand|\.top|\.site-header)\b')

def header_css(home):
    """The home page's own CSS rules for its header, nav and brand (incl. inside @media)."""
    text = '\n'.join(st.get_text() for st in home.find_all('style'))
    out = []
    def rules(block):
        res, i = [], 0
        for m in re.finditer(r'([^{}]+)\{([^{}]*)\}', block):
            sel = m.group(1).strip()
            if sel.startswith('@'): continue
            parts = [x.strip() for x in sel.split(',')]
            keep = [x for x in parts if HDR_SEL.search(x) and not x.startswith(':root') and 'body' not in x]
            if keep: res.append(','.join(keep) + '{' + m.group(2) + '}')
        return res
    depth, start, i, top = 0, 0, 0, []
    # split top level into plain text and @media blocks
    pos = 0
    for m in re.finditer(r'@media[^{]+\{', text):
        if m.start() < pos: continue
        out += rules(text[pos:m.start()])
        j, d = m.end(), 1
        while j < len(text) and d:
            d += {'{': 1, '}': -1}.get(text[j], 0); j += 1
        inner = rules(text[m.end():j - 1])
        if inner: out.append(m.group(0) + ''.join(inner) + '}')
        pos = j
    out += rules(text[pos:])
    return '\n'.join(out)

def swap_header(home_path, page_path):
    """Page already has its site's header, but an old nav: swap in the home header, keep the rest."""
    home, page = load(home_path), load(page_path)
    hh, ph = site_header(home), site_header(page)
    absolutize(hh)
    for a in hh.find_all(attrs={'aria-current': True}): del a['aria-current']
    ph.replace_with(hh)
    old = page.find('style', id='site-shell-header')
    if old: old.decompose()
    css = header_css(home)
    if css and page.head:
        st = page.new_tag('style', id='site-shell-header'); st.string = css; page.head.append(st)
    html = str(page)
    if not html.lstrip().lower().startswith('<!doctype'): html = '<!doctype html>' + html
    open(page_path, 'w', encoding='utf-8').write(html)
    return True

def rebuild(site, rel, home_path, page_path):
    if not GENERIC.match(rel.split("/")[0]) or rel.count("/"):
      if site_header(load(page_path)) is not None and not load(page_path).find(attrs={MARK: True}):
          return swap_header(home_path, page_path)
    shell, slot = shell_from_home(home_path)
    if shell is None: return False
    page = load(page_path)
    content = page_content(page)
    for a in content.find_all('a', class_='cr-home'): a.decompose()
    content.name = 'main'
    content[MARK] = '1'
    slot.replace_with(content)
    # head: page's own title / meta / own stylesheets
    H, P = shell.head, page.head
    for tag in ['title']:
        if P and P.find(tag) and H.find(tag): H.find(tag).replace_with(copy.copy(P.find(tag)))
    def swap(sel_attr, sel_val):
        src = P.find('meta', attrs={sel_attr: sel_val}) if P else None
        dst = H.find('meta', attrs={sel_attr: sel_val})
        if dst is not None:
            if src is not None: dst['content'] = src.get('content', '')
            else: dst.decompose()
    for n in ['description', 'twitter:title', 'twitter:description']: swap('name', n)
    for n in ['og:title', 'og:description', 'og:url']: swap('property', n)
    have = {l.get('href') for l in H.find_all('link', rel='stylesheet')}
    for l in (P.find_all('link', rel='stylesheet') if P else []):
        if l.get('href') not in have and not l.get('href', '').startswith('https://fonts'):
            H.append(copy.copy(l))
    old = H.find('style', id='site-shell')
    if old: old.decompose()
    H.append(BeautifulSoup(CSS, 'html.parser'))
    # page's own scripts (e.g. careers form) that the home page doesn't have
    have_js = {s.get('src') for s in shell.find_all('script') if s.get('src')}
    for s in page.find_all('script'):
        if s.get('src') and s.get('src') not in have_js and s.find_parent('head') is None:
            shell.body.append(copy.copy(s))
    for a in shell.find_all(attrs={'aria-current': True}): del a['aria-current']
    html = str(shell)
    if not html.lstrip().lower().startswith('<!doctype'): html = '<!doctype html>' + html
    open(page_path, 'w', encoding='utf-8').write(html)
    return True

def pages(site_dir):
    for p in sorted(glob.glob(os.path.join(site_dir, '**', 'index.html'), recursive=True)):
        rel = os.path.relpath(os.path.dirname(p), site_dir).replace(os.sep, '/')
        if rel != '.': yield rel, p

# Open tools: the apps build their own screen in the browser; never wrap them in the site shell.
OPEN_TOOLS = {'calendarley.ai', 'rosterley.ai', 'tillwell.ai'}

def needs(site, rel, home_sig, page_path):
    if site in OPEN_TOOLS and (rel in ('app', 'book') or rel.endswith('/app')): return False
    if (site, rel) in SKIP or any(site == s and rel.startswith(p) for s, p in SKIP_PREFIX): return False
    page = load(page_path)
    h = site_header(page)
    if h is None: return True
    if GENERIC.match(rel) and nav_sig(h) != home_sig and not page.find(attrs={MARK: True}): return True
    return False

def main(argv):
    check = '--check' in argv
    sites = [a for a in argv if not a.startswith('--')] or sorted(d for d in os.listdir(ROOT) if os.path.isfile(os.path.join(ROOT, d, 'index.html')))
    bad = 0
    for site in sites:
        sd = os.path.join(ROOT, site); home = os.path.join(sd, 'index.html')
        hs = load(home); hh = site_header(hs)
        if hh is None or not hs.find('footer'):
            print(f'{site}: home has no header/footer, skipped'); continue
        sig = nav_sig(hh)
        for rel, p in pages(sd):
            if site in OPEN_TOOLS and (rel in ('app', 'book') or rel.endswith('/app')): continue
            if not needs(site, rel, sig, p) and not (GENERIC.match(rel) and load(p).find(attrs={MARK: True})): continue
            if check:
                if needs(site, rel, sig, p): print(f'{site}/{rel}'); bad += 1
                continue
            if rebuild(site, rel, home, p): print('shelled', f'{site}/{rel}')
    # footers: no doubled or dangling separator dots (tools/footer-seps)
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'footer-seps'))
    import fix as footer_seps
    roots = [os.path.join(ROOT, s) for s in sites]
    if check:
        nb = footer_seps.run(roots, check=True)
        if nb: print(f'{nb} page(s) with broken footer dots'); bad += nb
    else:
        nf = footer_seps.run(roots)
        if nf: print(f'footer dots tidied: {nf} file(s)')
    # NO SEO on any site (tools/no-seo): no canonical, JSON-LD, sitemaps, llms.txt or keyword/verification tags
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'no-seo'))
    import strip as no_seo
    if not check:
        ns = sum(no_seo.strip_tree(r) for r in roots)
        if ns: print(f'no-seo: {ns} file(s) cleaned')
    # never the word "business" (tools/no-business): rewrite visible text; --check fails on any left
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'no-business'))
    import clean as no_business
    if check:
        nb2 = no_business.run(roots, check=True)
        if nb2: print(f'{nb2} page(s) say "business"'); bad += nb2
    else:
        nc = no_business.run(roots)
        if nc: print(f'no-business: {nc} file(s) cleaned')
    if check and bad: sys.exit(1)

if __name__ == '__main__':
    main(sys.argv[1:])
