#!/usr/bin/env python3
"""Check every domain site's /research/ page really is a research page (run after any site generator)."""
import glob, os, sys
bad = []
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), '..', '..', 'domain-sites', '*', 'research', 'index.html'))):
    s = open(f).read()
    if 'class="rs-findings"' not in s or '<title>Research' not in s:
        bad.append(f.split('domain-sites/')[1])
print('\n'.join('NOT A RESEARCH PAGE: ' + b for b in bad) or 'all research pages ok')
sys.exit(1 if bad else 0)
