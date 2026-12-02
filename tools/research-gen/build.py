#!/usr/bin/env python3
"""Build /research/ pages for every domain site from data.py, reusing each site's own look.

Template: the site's careers/index.html (or privacy/index.html when there is no careers page).
Its <main> is swapped for the research list, and a "Research" link is added to the footer of the
home page, careers page and research page. Idempotent: safe to re-run after any site generator.

Run: python3 tools/research-gen/build.py   (from the repo root or anywhere)
"""
import html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data import SITES  # noqa: E402
from plan_render import plan_html  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, '..', '..', 'domain-sites'))
UPDATED = 'December 2026'
CSS = open(os.path.join(HERE, 'research.css')).read()

e = lambda s: html.escape(s, quote=True)


def brand_name(page):
    m = re.search(r'&copy;\s*([^<·]+?)\s*(?:<|·)', page) or re.search(r'©\s*([^<·]+?)\s*(?:<|·)', page)
    return html.unescape(m.group(1).strip()) if m else None


def add_footer_link(page, prefix=''):
    """Put a Research link just before the Careers (or Privacy) link in the footer."""
    if re.search(r'href="(\.{0,2})/research/"', page):
        return page
    foot = page.rfind('<footer')
    if foot < 0:
        return page
    head, tail = page[:foot], page[foot:]
    for pat, new in [
        (r'<a href="\./careers/">', '<a href="./research/">Research</a><a href="./careers/">'),
        (r'<a href="\.\./careers/">', '<a href="../research/">Research</a><a href="../careers/">'),
        (r'<a href="/careers/?">', None),
        (r'<a href="/privacy/">', None),
    ]:
        m = re.search(pat, tail)
        if not m:
            continue
        if new is None:
            seps = re.findall(r'</a>(\s*(?:<span aria-hidden="true">·</span>|&middot;|·)\s*)<a', tail)
            sep = seps[0] if seps else ' <span aria-hidden="true">·</span> '
            if not seps and (re.search(r'<span>[^<]*</span><a', tail) or re.search(r'</a>\s*<a', tail)):
                sep = ''  # flex/nav footer with bare links (clearwake and app-site style)
            new = f'<a href="/research/">Research</a>{sep}' + m.group(0)
        tail = tail[:m.start()] + new + tail[m.end():]
        return head + tail
    return page


def research_main(domain, name, site):
    out = [f'<main class="cr rs" id="main">',
           f'<a class="cr-home" href="/">&larr; {e(name)}</a>',
           '<h1>Research</h1>',
           f'<p class="rs-intro">{e(site["intro"])}</p>',
           '<p class="rs-note">We summarize public research in our own words and link every original source so you can read it yourself. Our summaries are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>): copy and share them freely. Each original source belongs to its authors. Nothing here is medical, legal or financial advice.</p>',
           plan_html(domain, name),
           '<ol class="rs-list">']
    for i, (title, source, year, url, summary) in enumerate(site['items'], 1):
        meta = e(source) + (f' · {e(year)}' if year else '')
        out.append(f'<li class="rs-item" id="s{i}"><h2><a href="{e(url)}" rel="noopener" target="_blank">{e(title)}</a></h2>'
                   f'<p class="rs-src">{meta}</p><p>{e(summary)}</p></li>')
    out += ['</ol>', f'<p class="rs-updated">Updated {UPDATED}.</p>', '</main>']
    return '\n'.join(out)


def build(domain, site, d=None, name=None):
    d = d or os.path.join(ROOT, domain)
    if not os.path.isdir(d):
        print('skip (no folder)', domain); return
    tpl_path = next((p for p in [os.path.join(d, 'careers', 'index.html'), os.path.join(d, 'privacy', 'index.html')] if os.path.exists(p)), None)
    if not tpl_path:
        print('skip (no template)', domain); return
    tpl = open(tpl_path).read()
    name = name or brand_name(tpl) or domain
    body = research_main(domain, name, site)
    if re.search(r'<main\b', tpl):
        page = re.sub(r'<main\b.*?</main>', lambda _: body, tpl, count=1, flags=re.S)
    else:  # no <main>: replace everything between the header and the footer
        page = re.sub(r'(</header>).*?(<footer)', lambda m: m.group(1) + '\n' + body + '\n' + m.group(2), tpl, count=1, flags=re.S)
    if 'class="rs-list"' not in page:
        raise SystemExit(f'research page for {domain} did not get its content')
    # drop the careers form script, fix head
    page = re.sub(r'\s*<script[^>]*careers[^>]*>\s*</script>', '', page)
    page = re.sub(r'<title>.*?</title>', f'<title>Research · {e(name)}</title>', page, count=1, flags=re.S)
    desc = f'How {name} works, how it is organized and how anyone can start their own, plus the public research behind it, with links to every source.'
    if re.search(r'<meta name="description"[^>]*>', page):
        page = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{e(desc)}">', page, count=1)
    else:
        page = page.replace('</title>', f'</title>\n<meta name="description" content="{e(desc)}">', 1)
    title = f'Research · {name}'
    for prop, val in [('og:title', title), ('og:description', desc), ('og:url', f'https://{domain}/research/'),
                      ('twitter:title', title), ('twitter:description', desc)]:
        page = re.sub(r'<meta (property|name)="%s" content="[^"]*"\s*/?>' % re.escape(prop),
                      lambda m: f'<meta {m.group(1)}="{prop}" content="{e(val)}">', page)
    page = re.sub(r'\s*<script type="application/ld\+json">.*?</script>', '', page, flags=re.S)
    page = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="https://{domain}/research/">', page)
    if 'careers/careers.css' not in page:
        page = page.replace('</head>', '<link rel="stylesheet" href="/careers/careers.css">\n</head>', 1) if os.path.exists(os.path.join(d, 'careers', 'careers.css')) else page
    page = page.replace('</head>', '<link rel="stylesheet" href="/research/research.css">\n</head>', 1)
    page = add_footer_link(page)
    os.makedirs(os.path.join(d, 'research'), exist_ok=True)
    open(os.path.join(d, 'research', 'index.html'), 'w').write(page)
    open(os.path.join(d, 'research', 'research.css'), 'w').write(CSS)
    # footer links on home and careers
    for rel in ['index.html', 'careers/index.html']:
        p = os.path.join(d, rel)
        if os.path.exists(p):
            s = open(p).read(); n = add_footer_link(s)
            if n != s: open(p, 'w').write(n)
    # sitemap
    sm = os.path.join(d, 'sitemap.xml')
    if os.path.exists(sm):
        s = open(sm).read()
        if '/research/' not in s and '</urlset>' in s:
            s = s.replace('</urlset>', f'  <url><loc>https://{domain}/research/</loc></url>\n</urlset>')
            open(sm, 'w').write(s)
    print('built', domain, len(site['items']), 'sources')


if __name__ == '__main__':
    only = set(sys.argv[1:])
    for domain, site in SITES.items():
        if only and domain not in only: continue
        if domain == 'moontrace.ai':
            continue  # separate Pages project, built on the Mac (see README)
        build(domain, site)
    # keep the "open your own branch" note on every home page (tools/branch-gen)
    import subprocess
    subprocess.run([sys.executable, os.path.join(HERE, '..', 'branch-gen', 'build.py'), *sorted(only)], check=False)
