#!/usr/bin/env python3
"""Never the word "business" on any site (Brad, 2026-12-03: "Remove any mentions of business anywhere in our site.
In fact, never use those words again."). We say "organization model" instead of "business model" (Brad 2026-12-03: not open model, not company model).

Rewrites visible text in built pages (text between tags, plus title/alt/aria-label/content attributes that people
see or hear). URLs (href/src) are left alone: they are addresses, not our words.
Usage: clean.py [--check] [DIR ...]   (default: every folder in domain-sites/)
tools/site-shell/apply.py calls it last for you. --check exits 1 if any page still says it.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITES = os.path.normpath(os.path.join(HERE, '..', '..', 'domain-sites'))

# Most specific first. Case is matched, then restored on the first letter.
SWAPS = [
    (r'certain business models involving', 'certain models involving'),
    (r'business[- ]models?', 'organization model'),
    (r'company[- ]models?', 'organization model'),
    (r'business and occupation \((?:B&amp;O|B&O)\) tax', 'B&O tax'),
    (r'business and occupation tax', 'B&O tax'),
    (r'Harvard Business School', 'Harvard HBS'),
    (r'Harvard Business Review', 'Harvard HBR'),
    (r'Google Business Profile', 'Google local profile'),
    (r'business and finance', 'finance and operations'),
    (r'business teachers', 'commerce teachers'),
    (r'business property', 'commercial property'),
    (r'business operations', 'operations'),
    (r'business managers', 'managers'),
    (r'business cards?', 'contact card'),
    (r'side business', 'side gig'),
    (r'unfinished business', 'unfinished work'),
    (r'money services businesses', 'money services providers'),
    (r'money services business', 'money services provider'),
    (r'small[- ]businesses', 'small shops'),
    (r'small[- ]business', 'small shop'),
    (r'business days', 'working days'),
    (r'business day', 'working day'),
    (r'business hours', 'opening hours'),
    (r'business owners?', 'shop owners'),
    (r'businesses', 'firms'),
    (r'business', 'commerce'),
]
WORD = re.compile(r'business', re.I)
SWAP_RES = [(re.compile(r'\b' + a + r'\b', re.I), b) for a, b in SWAPS]


def fix_text(s):
    if not WORD.search(s):
        return s
    for r, b in SWAP_RES:
        s = r.sub(lambda m: (b[0].upper() + b[1:]) if m.group(0)[0].isupper() else b, s)
    return s


TAG = re.compile(r'(<(script|style)\b.*?</\2\s*>)|(<[^>]+>)|([^<]+)', re.S | re.I)
ATTR = re.compile(r'(\s(?:title|alt|aria-label|content|placeholder|value)\s*=\s*)("([^"]*)"|\'([^\']*)\')', re.I)


def fix_tag(t):
    return ATTR.sub(lambda m: m.group(1) + ('"' + fix_text(m.group(3)) + '"' if m.group(3) is not None else "'" + fix_text(m.group(4) or '') + "'"), t)


def fix_html(s):
    out = []
    for m in TAG.finditer(s):
        if m.group(1):
            blk = m.group(1)
            # JSON/inline data in scripts can carry visible strings; only touch ld+json-free plain text strings
            out.append(blk)
        elif m.group(3):
            out.append(fix_tag(m.group(3)))
        else:
            out.append(fix_text(m.group(4)))
    return ''.join(out)


def visible_hits(s):
    t = re.sub(r'<(script|style)\b.*?</\1\s*>', ' ', s, flags=re.S | re.I)
    t = re.sub(r'\s(?:href|src|srcset|action|data-[\w-]+)\s*=\s*("[^"]*"|\'[^\']*\')', ' ', t, flags=re.I)
    return len(WORD.findall(t))


def run(roots, check=False):
    n = 0
    for root in roots:
        for dp, dn, fn in os.walk(root):
            dn[:] = [d for d in dn if d not in ('node_modules', '.git', 'functions')]
            for f in fn:
                if not f.lower().endswith(('.html', '.htm', '.txt', '.md')):
                    continue
                p = os.path.join(dp, f)
                s = open(p, encoding='utf-8', errors='surrogateescape').read()
                if not WORD.search(s):
                    continue
                if check:
                    if visible_hits(s):
                        print('says "business":', os.path.relpath(p, SITES)); n += 1
                    continue
                t = fix_html(s) if f.lower().endswith(('.html', '.htm')) else fix_text(s)
                if t != s:
                    open(p, 'w', encoding='utf-8', errors='surrogateescape').write(t); n += 1
    return n


if __name__ == '__main__':
    args = sys.argv[1:]
    check = '--check' in args
    dirs = [a for a in args if a != '--check'] or [os.path.join(SITES, d) for d in sorted(os.listdir(SITES)) if os.path.isdir(os.path.join(SITES, d)) and d != 'functions']
    n = run(dirs, check)
    print(('%d page(s) still say it' if check else 'no-business: %d file(s) cleaned') % n)
    if check and n:
        sys.exit(1)
