#!/usr/bin/env python3
"""Footer separators: no doubled dots and no dangling dot at the start or end of a link row.

When a link (Careers, copyright, ...) is removed from a footer, the separator next to it can
be left behind: "About · Research · · Privacy". This tool tidies every <footer> on every site.

    python3 tools/footer-seps/fix.py            # all sites in domain-sites/
    python3 tools/footer-seps/fix.py a.ai b.com # some sites
    python3 tools/footer-seps/fix.py --check    # list broken pages, change nothing
    python3 tools/footer-seps/fix.py --dir PATH # any folder of HTML (other repos)

Runs automatically at the end of tools/site-shell/apply.py and careers-template strip.
Safe to re-run (idempotent).
"""
import os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'domain-sites')
S = r'(?:&middot;|&#183;|&bull;|&#8226;|·|•)'
SPAN = r'<span\b[^>]*>\s*(?:' + S + r'|\|)\s*</span>'
CODE = re.compile(r'(<(script|style)\b.*?</\2>)', re.S | re.I)
FOOTER = re.compile(r'<footer\b.*?</footer>', re.S | re.I)
TEXT_DOUBLE = re.compile(r'(' + S + r')(?:\s*' + S + r')+')
SPAN_DOUBLE = re.compile(r'(' + SPAN + r')(?:\s*' + SPAN + r')+')
SPAN_TEXT = re.compile(r'(' + SPAN + r')\s*' + S + r'|' + S + r'\s*(' + SPAN + r')')
OPEN = r'(<(?:span|p|div|nav|ul|small)\b[^>]*>)'
CLOSE = r'(</(?:span|p|div|nav|ul|small)>)'
LEAD = re.compile(OPEN + r'\s*(?:' + SPAN + r'|' + S + r')\s*(?=<a\b)')
TRAIL = re.compile(r'(</a>)\s*(?:' + SPAN + r'|' + S + r')\s*' + CLOSE)

def tidy_footer(f):
    if CODE.search(f):  # never touch inline code
        parts = CODE.split(f)
        out = []
        i = 0
        while i < len(parts):
            out.append(tidy_footer(parts[i]))
            if i + 1 < len(parts): out.append(parts[i + 1])
            i += 3
        return ''.join(out)
    prev = None
    while prev != f:
        prev = f
        f = SPAN_DOUBLE.sub(r'\1', f)
        f = SPAN_TEXT.sub(lambda m: m.group(1) or m.group(2), f)
        f = TEXT_DOUBLE.sub(r'\1', f)
        f = LEAD.sub(r'\1', f)
        f = TRAIL.sub(r'\1\2', f)
    return f

def tidy(html):
    return FOOTER.sub(lambda m: tidy_footer(m.group(0)), html)

def walk(root):
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in ('node_modules', '.git')]
        for f in fn:
            if f.endswith('.html'): yield os.path.join(dp, f)

def run(roots, check=False):
    bad = 0
    for r in roots:
        for p in walk(r):
            s = open(p, encoding='utf-8', errors='surrogateescape').read()
            t = tidy(s)
            if t != s:
                bad += 1
                if check: print(os.path.relpath(p))
                else: open(p, 'w', encoding='utf-8', errors='surrogateescape').write(t)
    return bad

def main(argv):
    check = '--check' in argv
    if '--dir' in argv:
        roots = [argv[argv.index('--dir') + 1]]
    else:
        sites = [a for a in argv if not a.startswith('--')] or sorted(os.listdir(ROOT))
        roots = [os.path.join(ROOT, s) for s in sites if os.path.isdir(os.path.join(ROOT, s))]
    n = run(roots, check)
    print(('broken: ' if check else 'fixed: ') + f'{n} file(s)')
    if check and n: sys.exit(1)

if __name__ == '__main__':
    main(sys.argv[1:])
