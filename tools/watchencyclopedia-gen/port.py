# One-time port of the three big apps into domain-sites/watchencyclopedia.org/x/<slug>/.
# Usage: python3 port.py /path/to/protomota-com/public/experiments /path/to/five-thousand-years-dist
# Strips the old site's header, footer, credits, social tags and video links, and points assets at this site.
import os, re, sys, shutil
SITE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "domain-sites", "watchencyclopedia.org"))
SRC = sys.argv[1]
URL = "https://watchencyclopedia.org"

def clean(s, slug, src_slug):
    s = re.sub(r'<meta (?:property="og:|name="twitter:)[^>]*>\n?', '', s)
    s = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="{URL}/{slug}/">', s)
    s = re.sub(r'<meta name="robots"[^>]*>\n?', '', s)
    s = re.sub(r'<meta name="author"[^>]*>\n?', '', s)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    s = re.sub(r'<!-- no-orphans -->.*?<!-- /no-orphans -->', '', s, flags=re.S)
    s = re.sub(r'<header class="site-top">.*?</header>\n?', '', s, flags=re.S)
    s = re.sub(r'<footer class="site-foot">.*?</footer>\n?', '', s, flags=re.S)
    s = re.sub(r'<a class="doc-link".*?</a>\n?', '', s, flags=re.S)
    s = s.replace('<p class="kicker">Project ATOM experiment</p>', '<p class="kicker">Watch Encyclopedia</p>')
    s = s.replace('"A Protomota experiment"', '"Watch Encyclopedia"')
    s = s.replace('Protomota header and footer', 'header and footer')
    s = re.sub(r' \(Brad, [^)]*\)', '', s)
    s = s.replace(f'/experiments/{src_slug}/', f'/x/{slug}/')
    s = s.replace('https://media.protomota.com/everything-launched/', '/media/everything-launched/')
    s = s.replace('--site-top: 52px', '--site-top: 0px')
    s = s.replace('</head>', '<meta name="robots" content="noindex"></head>', 1)
    # inside the entry page's frame: keep scrolling, hide the scroll bar (Brad 2026-12-02)
    s = s.replace('</head>', '<style id="framed-noscroll">html.framed,html.framed body{scrollbar-width:none;-ms-overflow-style:none}html.framed::-webkit-scrollbar,html.framed body::-webkit-scrollbar{display:none;width:0;height:0}</style><script>if(self!==top)document.documentElement.classList.add("framed")</script></head>', 1)
    return s

for slug, src_slug, extra in (("everything-launched", "everything-launched", ["models", "search.txt"]), ("phone-teardown", "iphone-duo-teardown", [])):
    out = os.path.join(SITE, "x", slug); os.makedirs(out, exist_ok=True)
    s = clean(open(os.path.join(SRC, src_slug, "index.html"), encoding="utf-8").read(), slug, src_slug)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(s)
    for x in extra:
        a, b = os.path.join(SRC, src_slug, x), os.path.join(out, x)
        if os.path.isdir(a): shutil.copytree(a, b, dirs_exist_ok=True)
        else: shutil.copyfile(a, b)
    left = [m.group(0) for m in re.finditer(r'(?i)protomota|project ?atom|dunlap|\bbrad\b', s)]
    print(slug, len(s), "leftover brand words:", left)
