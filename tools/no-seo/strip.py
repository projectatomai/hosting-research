#!/usr/bin/env python3
"""NO SEO on any site (Brad, 2026-12-02): "Nothing in our sites should be trying to optimize for some search engine."

Strips search-engine optimization from built sites, whatever generator made them:
  - <link rel="canonical">, <link rel="alternate" hreflang=...>
  - <script type="application/ld+json"> (schema.org structured data)
  - <meta name="keywords">, search-console verification tags (google, bing, yandex, ...)
  - <meta name="robots"/"googlebot"> unless it only keeps a page out (noindex), which is privacy, not SEO
  - sitemap.xml files, llms.txt files, and "Sitemap:" lines in robots.txt
Keeps plain titles, descriptions, Open Graph link previews, alt text and accessibility (those serve people).

Usage: strip.py [DIR ...]   (default: every folder in domain-sites/)
Run it after any generator. tools/site-shell/apply.py and tools/careers-template/apply.py call it for you,
and domain-sites/functions/_middleware.js strips the same things at serve time as a backstop.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITES = os.path.normpath(os.path.join(HERE, "..", "..", "domain-sites"))

TAG_RES = [
    re.compile(r'[ \t]*<link\b[^>]*\brel=["\']?canonical["\']?[^>]*>[ \t]*\n?', re.I),
    re.compile(r'[ \t]*<link\b[^>]*\bhreflang=[^>]*>[ \t]*\n?', re.I),
    re.compile(r'[ \t]*<link\b[^>]*\brel=["\']?sitemap["\']?[^>]*>[ \t]*\n?', re.I),
    re.compile(r'[ \t]*<script\b[^>]*type=["\']?application/ld\+json["\']?[^>]*>.*?</script>[ \t]*\n?', re.I | re.S),
    re.compile(r'[ \t]*<meta\b[^>]*\bname=["\']?(?:keywords|news_keywords|google-site-verification|msvalidate\.01|yandex-verification|baidu-site-verification|p:domain_verify|naver-site-verification)["\']?[^>]*>[ \t]*\n?', re.I),
]
ROBOTS_META = re.compile(r'[ \t]*<meta\b[^>]*\bname=["\']?(?:robots|googlebot|bingbot)["\']?[^>]*>[ \t]*\n?', re.I)
ITEMPROP = re.compile(r'\s(?:itemscope|itemtype="https?://schema\.org/[^"]*"|itemprop="[^"]*")', re.I)


def strip_html(s):
    for r in TAG_RES:
        s = r.sub("", s)
    # keep "noindex" (keeps a private page out of search: privacy, not optimization); drop index/follow/snippet tuning
    s = ROBOTS_META.sub(lambda m: m.group(0) if re.search(r'content=["\'][^"\']*noindex', m.group(0), re.I) and not re.search(r'max-(?:snippet|image-preview|video-preview)', m.group(0), re.I) else "", s)
    s = ITEMPROP.sub("", s)
    return s


def strip_robots(s):
    lines = [l for l in s.split("\n") if not re.match(r'\s*sitemap\s*:', l, re.I)]
    return "\n".join(lines).rstrip("\n") + "\n"


def strip_tree(root):
    changed = 0
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in ("node_modules", ".git", "functions")]
        for f in fn:
            p = os.path.join(dp, f)
            low = f.lower()
            if low in ("llms.txt", "llms-full.txt") or re.fullmatch(r'sitemap[\w-]*\.xml(\.gz)?', low):
                os.remove(p); changed += 1; continue
            if low == "robots.txt":
                s = open(p, encoding="utf-8").read(); t = strip_robots(s)
            elif low.endswith((".html", ".htm")):
                s = open(p, encoding="utf-8", errors="surrogateescape").read(); t = strip_html(s)
            else:
                continue
            if t != s:
                open(p, "w", encoding="utf-8", errors="surrogateescape").write(t); changed += 1
    return changed


if __name__ == "__main__":
    roots = sys.argv[1:] or [os.path.join(SITES, d) for d in sorted(os.listdir(SITES)) if os.path.isdir(os.path.join(SITES, d)) and d != "functions"]
    total = 0
    for r in roots:
        n = strip_tree(r); total += n
        if n: print(f"no-seo: {os.path.basename(r.rstrip('/'))}: {n} files")
    print(f"no-seo: {total} files changed")
