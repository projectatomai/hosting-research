#!/usr/bin/env python3
"""Put the daily Bitcoin bonus diagram on every site's careers page.

Source of the diagram: tools/paygrove-gen/bonus_diagram.html (the same one the
fair-pay pages use). Run after any site generator. Safe to re-run: it replaces
its own marked block.  Usage: python3 tools/bonus-diagram/apply.py [domain ...]
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
SITES = os.path.join(REPO, "domain-sites")
DIAGRAM = open(os.path.join(REPO, "tools", "paygrove-gen", "bonus_diagram.html"), encoding="utf-8").read().strip()
BLOCK = ('<!--bonus-diagram--><section class="bonus-how" style="max-width:1200px;margin:40px auto;padding:0 20px">'
         '<h2>How bonuses are worked out</h2>'
         '<p>Everyone gets a bonus every day, paid out automatically. Its size comes from what customers and teammates say about someone\'s work, and from their tier. There are three tiers.</p>'
         + DIAGRAM + '</section><!--/bonus-diagram-->')
PAT = re.compile(r'<!--bonus-diagram-->.*?<!--/bonus-diagram-->', re.S)

def apply(path):
    s = open(path, encoding="utf-8").read()
    if PAT.search(s):
        t = PAT.sub(lambda m: BLOCK, s)
    else:
        for anchor in ("</main>", "<footer", "</body>"):
            i = s.rfind(anchor)
            if i != -1:
                t = s[:i] + BLOCK + s[i:]
                break
        else:
            return False
    if t != s:
        open(path, "w", encoding="utf-8").write(t)
        return True
    return False

doms = sys.argv[1:] or sorted(os.listdir(SITES))
n = 0
for d in doms:
    p = os.path.join(SITES, d, "careers", "index.html")
    if os.path.isfile(p) and apply(p):
        n += 1
print(f"bonus diagram: {n} careers pages updated")
