#!/usr/bin/env python3
"""Add the no-orphans snippet to every .html file under the given folders (idempotent; replaces an older copy).
Usage: inject.py <folder> [<folder> ...]"""
import pathlib, re, sys
snippet = (pathlib.Path(__file__).resolve().parents[2] / 'assets' / 'no-orphans' / 'snippet.html').read_text().strip()
old = re.compile(r'<!-- no-orphans -->.*?<!-- /no-orphans -->', re.S)
changed = 0
for folder in sys.argv[1:]:
    for f in pathlib.Path(folder).rglob('*.html'):
        if any(p in ('node_modules', '.git', '.next', '.wrangler') for p in f.parts):
            continue
        s = f.read_text(errors='ignore')
        if old.search(s):
            n = old.sub(lambda m: snippet, s)
        elif re.search(r'</head>', s, re.I):
            n = re.sub(r'</head>', lambda m: snippet + '</head>', s, count=1, flags=re.I)
        else:
            continue
        if n != s:
            f.write_text(n); changed += 1
print('updated', changed, 'files')
