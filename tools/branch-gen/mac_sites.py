#!/usr/bin/env python3
"""Inject the 'Start your own' note into a Mac-hosted site's home page HTML.
Usage: python3 mac_sites.py <domain> <path/to/index.html>     (prints block only with --block)
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import inject, block
from data import SITES, PD, LICENSE
SITES.update({
 'moontrace.ai': ('Start your own', 'Anyone can start their own Moontrace without asking us, and can give it a different name. ' + PD, False),
 'sunlaid.com': ('Start your own', 'Anyone can start their own Sunlaid in their own town, without asking us. Keep our name or choose your own. ' + PD, True),
 'hellolightwell.com': ('Start your own', 'Anyone can start their own Lightwell without asking us, and can give it a different name. ' + PD, False),
 'skillfarm.ai': ('Start your own', 'Anyone can start their own Skillfarm without asking us, and can give it a different name. ' + PD, False),

 # App sites in their own repos (static sites use css_href='/branch-note.css' for strict CSPs)
 'bucksley.ai': ('Start your own', 'Anyone can start their own Bucksley without asking us, and can ship it under a different name. ' + PD, False),
 'graphley.ai': ('Start your own', 'Anyone can start their own Graphley without asking us, and can ship it under a different name. ' + PD, False),
 'textley.ai': ('Start your own', 'Anyone can start their own Textley without asking us, and can ship it under a different name. ' + PD, False),
 'jobley.ai': ('Start your own', 'Anyone can start their own Jobley for their own community, without asking us, and can give it a different name. ' + PD, False),
 'voxley.si': ('Start your own', 'Anyone can start their own Voxley without asking us, and can ship it under a different name. ' + PD, False),
 'pulsecanvas.ai': ('Start your own', 'Anyone can start their own PulseCanvas without asking us, and can ship it under a different name. ' + PD, False),
 'jotley.ai': ('Start your own', 'Anyone can start their own Jotley without asking us, and can ship it under a different name. ' + PD, False),
 'inkspring.ai': ('Start your own', 'Anyone can start their own Inkspring without asking us, and can ship it under a different name. ' + PD, False),
 'opentalon.ai': ('Start your own', 'Anyone can start their own OpenTalon without asking us, and can ship it under a different name. ' + PD, False),
 'glimmertoday.ai': ('Start your own', 'Anyone can start their own Glimmer without asking us, and can run it under a different name. ' + PD, False),
 'lumengesso.com': ('Open your own studio', 'Anyone can start their own Lumen & Gesso, in their own town, without asking us, and can give it a different name. ' + PD, False),
 'airesourcepro.com': ('Start your own', 'Anyone can start their own AI Resource Pro without asking us, and can give it a different name. ' + PD, False),
})
if __name__ == '__main__':
    d = sys.argv[1]
    if sys.argv[2] == '--block':
        print(block(*SITES[d])); sys.exit()
    if sys.argv[2] == '--text':
        h, b, l = SITES[d]; print(h); print(b); print(LICENSE if l else ''); sys.exit()
    css = sys.argv[3] if len(sys.argv) > 3 else None
    p = sys.argv[2]; s = open(p).read(); open(p, 'w').write(inject(s, *SITES[d], css_href=css)); print('ok', d, p)
