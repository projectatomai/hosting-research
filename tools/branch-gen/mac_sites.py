#!/usr/bin/env python3
"""Inject the 'open your own branch' note into a Mac-hosted site's home page HTML.
Usage: python3 mac_sites.py <domain> <path/to/index.html>     (prints block only with --block)
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import inject, block
from data import SITES, PD
SITES.update({
 'moontrace.ai': ('Make your own branch', 'Anyone can make their own branch of Moontrace without asking us, and can give it a different name. ' + PD, False),
 'sunlaid.com': ('Open your own branch', 'Anyone can open their own branch of Sunlaid in their own town, without asking us. Keep our name or choose your own. ' + PD, True),
 'hellolightwell.com': ('Start your own branch', 'Anyone can start their own branch of Lightwell without asking us, and can give it a different name. ' + PD, False),
 'skillfarm.ai': ('Start your own branch', 'Anyone can start their own branch of Skillfarm without asking us, and can give it a different name. ' + PD, False),
})
if __name__ == '__main__':
    d = sys.argv[1]
    if sys.argv[2] == '--block':
        print(block(*SITES[d])); sys.exit()
    p = sys.argv[2]; s = open(p).read(); open(p, 'w').write(inject(s, *SITES[d])); print('ok', d, p)
