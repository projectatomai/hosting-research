#!/usr/bin/env python3
"""Inject the 'open your own branch' note into a Mac-hosted site's home page HTML.
Usage: python3 mac_sites.py <domain> <path/to/index.html>     (prints block only with --block)
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import inject, block
from data import SITES, PD, LICENSE
SITES.update({
 'moontrace.ai': ('Make your own branch', 'Anyone can make their own branch of Moontrace without asking us, and can give it a different name. ' + PD, False),
 'sunlaid.com': ('Open your own branch', 'Anyone can open their own branch of Sunlaid in their own town, without asking us. Keep our name or choose your own. ' + PD, True),
 'hellolightwell.com': ('Start your own branch', 'Anyone can start their own branch of Lightwell without asking us, and can give it a different name. ' + PD, False),
 'skillfarm.ai': ('Start your own branch', 'Anyone can start their own branch of Skillfarm without asking us, and can give it a different name. ' + PD, False),

 # App sites in their own repos (static sites use css_href='/branch-note.css' for strict CSPs)
 'bucksley.ai': ('Make your own branch', 'Anyone can make their own branch of Bucksley without asking us, and can ship it under a different name. ' + PD, False),
 'graphley.ai': ('Make your own branch', 'Anyone can make their own branch of Graphley without asking us, and can ship it under a different name. ' + PD, False),
 'textley.ai': ('Make your own branch', 'Anyone can make their own branch of Textley without asking us, and can ship it under a different name. ' + PD, False),
 'jobley.ai': ('Start your own branch', 'Anyone can start their own branch of Jobley for their own community, without asking us, and can give it a different name. ' + PD, False),
 'voxley.si': ('Make your own branch', 'Anyone can make their own branch of Voxley without asking us, and can ship it under a different name. ' + PD, False),
 'pulsecanvas.ai': ('Make your own branch', 'Anyone can make their own branch of PulseCanvas without asking us, and can ship it under a different name. ' + PD, False),
 'jotley.ai': ('Make your own branch', 'Anyone can make their own branch of Jotley without asking us, and can ship it under a different name. ' + PD, False),
 'inkspring.ai': ('Make your own branch', 'Anyone can make their own branch of Inkspring without asking us, and can ship it under a different name. ' + PD, False),
 'opentalon.ai': ('Make your own branch', 'Anyone can make their own branch of OpenTalon without asking us, and can ship it under a different name. ' + PD, False),
 'glimmertoday.ai': ('Make your own branch', 'Anyone can make their own branch of Glimmer without asking us, and can run it under a different name. ' + PD, False),
 'lumengesso.com': ('Open your own studio', 'Anyone can open their own branch of Lumen & Gesso, in their own town, without asking us, and can give it a different name. ' + PD, False),
 'airesourcepro.com': ('Start your own branch', 'Anyone can start their own branch of AI Resource Pro without asking us, and can give it a different name. ' + PD, False),
})
if __name__ == '__main__':
    d = sys.argv[1]
    if sys.argv[2] == '--block':
        print(block(*SITES[d])); sys.exit()
    if sys.argv[2] == '--text':
        h, b, l = SITES[d]; print(h); print(b); print(LICENSE if l else ''); sys.exit()
    css = sys.argv[3] if len(sys.argv) > 3 else None
    p = sys.argv[2]; s = open(p).read(); open(p, 'w').write(inject(s, *SITES[d], css_href=css)); print('ok', d, p)
