#!/usr/bin/env python3
"""Refresh the research page of a site that lives in its own repo, keeping that page's own shell and head.

python3 tools/research-gen/into_main.py DOMAIN PAGE.html [NAME] [--css PATH]
Swaps the page's <main> for research_main() (our own summaries only: no titles, credits or outbound links,
plus the organization model with the cash pay text), writes research.css next to it (or to --css),
then runs the no-brands sweep on the page. Data: data.py SITES, apps.py APPS or extra.py EXTRA.
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'no-brands'))
import build as B  # noqa: E402
import sweep as S  # noqa: E402


def data_for(domain):
    if domain in B.SITES: return B.SITES[domain]
    from apps import APPS
    if domain in APPS: return APPS[domain][2]
    from extra import EXTRA
    if domain in EXTRA: return EXTRA[domain]
    return None  # research only in more/<domain>.py: intro comes from the page


def intro_from(page):
    m = re.search(r'class="rs-intro">([^<]+)<', page) or re.search(r'<h1>Research</h1>\s*<p>([^<]+)<', page)
    t = (m.group(1) if m else 'Public research that shapes our work.')
    return re.split(r'(?<=\.) We summarize', t)[0].strip()


def main():
    args = sys.argv[1:]
    css = None
    if '--css' in args:
        i = args.index('--css'); css = args[i + 1]; del args[i:i + 2]
    partial = '--partial' in args
    args = [a for a in args if a != '--partial']
    domain, page_path, *rest = args
    s = open(page_path, encoding='utf-8').read()
    name = rest[0] if rest else (B.brand_name(s) or domain)
    site_dir = os.path.dirname(os.path.dirname(os.path.abspath(page_path))) if os.path.basename(page_path) == 'index.html' else os.path.dirname(os.path.abspath(page_path))
    import html as H
    data = data_for(domain) or {'intro': H.unescape(intro_from(s)), 'items': []}
    body = B.research_main(domain, name, data, B.research_imgs(site_dir, domain))
    if re.search(r'<main\b', s):
        s = re.sub(r'<main\b.*?</main>', lambda _: body, s, count=1, flags=re.S)
    elif partial or not re.search(r'<html\b', s):  # page partial without <main>: keep any leading comment/front matter
        m = re.match(r'\s*(<!--.*?-->)?', s, re.S)
        s = (m.group(1) or '') + '\n' + body + '\n'
    else:
        raise SystemExit(f'{page_path}: no <main> to replace')
    s = s.replace('with links to every source', 'in our own words')
    s, _ = S.clean(s)
    open(page_path, 'w', encoding='utf-8').write(s)
    css = css or os.path.join(os.path.dirname(os.path.abspath(page_path)), 'research.css')
    if os.path.exists(css) or os.path.basename(page_path) == 'index.html':
        open(css, 'w', encoding='utf-8').write(B.CSS)
    print('research', domain, '->', page_path)


if __name__ == '__main__':
    main()
