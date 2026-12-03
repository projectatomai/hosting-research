#!/usr/bin/env python3
"""Step-by-step "Start your own" guide on every organization's site: <domain>/start/.

Brad 2026-12-03: "All of our businesses are clonable" - anyone, anywhere in the world, can start their own.
Writes a bare page (head + <main>); tools/site-shell/apply.py then wraps it in the site's own header, nav and footer.
The home page "Start your own" band (tools/branch-gen) links here.

Run: python3 tools/start-gen/build.py [domain ...]   then   python3 tools/site-shell/apply.py
"""
import html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.append(os.path.join(HERE, '..', 'research-gen'))
from data import GUIDES, NO_SOURCE_YET  # noqa: E402
import plans  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, '..', '..', 'domain-sites'))
SKIP_DIRS = {'assets', 'img', 'careers', 'privacy', 'research', 'start', 'app', 'functions'}
# Subpages worth pointing to from the guide (designs, specs, how-it-works pages), in this order.
USEFUL = ['designs', 'open-specs', 'open', 'how-it-works', 'how-we-work', 'how-we-plan', 'how-we-design', 'our-plan',
          'concepts', 'materials', 'factory', 'systems', 'platform', 'fair-pay', 'codes']
SOURCE_ORG = {}  # domain -> Branchwell company, read from the site middleware so it never drifts
_mw = open(os.path.join(ROOT, 'functions', '_middleware.js'), encoding='utf-8').read()
for d, o in re.findall(r"'([a-z0-9.-]+)':\s*'([a-z0-9-]+)'", _mw.split('const SOURCE')[1].split('};')[0]):
    SOURCE_ORG[d] = o

CSS = '''<style id="start-guide">
.sg{max-width:820px;margin:0 auto;padding:8px 20px 72px;box-sizing:border-box}
.sg h1{font-size:clamp(34px,5.5vw,52px);line-height:1.08;margin:0 0 16px}
.sg .lede{font-size:20px;line-height:1.6;opacity:.9;margin:0 0 12px}
.sg .now{font-size:16px;opacity:.75;margin:0 0 28px}
.sg ol.sg-steps{list-style:none;counter-reset:s;margin:0;padding:0}
.sg ol.sg-steps>li{counter-increment:s;position:relative;padding:28px 0 28px 64px;border-top:1px solid color-mix(in srgb,currentColor 18%,transparent)}
.sg ol.sg-steps>li::before{content:counter(s);position:absolute;left:0;top:26px;width:44px;height:44px;border-radius:50%;border:2px solid currentColor;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:18px}
.sg h2{font-size:clamp(22px,3vw,28px);line-height:1.2;margin:0 0 10px}
.sg p,.sg li li{font-size:18px;line-height:1.6}.sg p{margin:0 0 12px}
.sg ul{margin:0 0 12px;padding-left:22px}.sg ul li{margin:0 0 6px}
.sg a{color:inherit;text-decoration:underline;text-underline-offset:3px}
.sg .note{font-size:16px;opacity:.75}
@media(max-width:600px){.sg ol.sg-steps>li{padding-left:0;padding-top:76px}.sg ol.sg-steps>li::before{top:22px}}
</style>'''


def e(s):
    return html.escape(s, quote=False)


def ul(items):
    return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


def title_of(path):
    try:
        t = re.search(r'<title>([^<]*)', open(path, encoding='utf-8').read()).group(1)
    except Exception:
        return None
    t = html.unescape(re.split(r'\s[|·]\s', t)[0]).strip()
    return t or None


def site_pages(domain):
    out = []
    for slug in USEFUL:
        p = os.path.join(ROOT, domain, slug, 'index.html')
        if os.path.exists(p):
            t = title_of(p)
            if t: out.append(f'<a href="/{slug}/">{e(t)}</a>')
    return out


def code_links(domain):
    org = SOURCE_ORG.get(domain)
    if domain in NO_SOURCE_YET or not org:
        return None
    return (f'<a href="https://branchwell.ai/{org}/website" rel="noopener">The website code</a>',
            f'<a href="https://branchwell.ai/{org}/research" rel="noopener">The research files</a>',
            f'<a href="https://branchwell.ai/{org}" rel="noopener">Everything else we publish</a>')


PAY = ('Hire people part-time and pay by the hour, at least your local minimum wage. Let them work as much or as little '
       'as they want, up to 39 hours a week, and take days off whenever they want. Pay a bonus every day, automatically, '
       'that grows with how well each person does, based on customer ratings. No tipping.')
SELF = ('No managers. The people doing the work decide together, rate each other openly, and grow through three levels: '
        'Explorer, Builder and Guide. Levels show experience, not rank. Everyone jumps in wherever the work is.')
SHARED = ('Shared services you can use, or replace with your own: <a href="https://paywell.site" rel="noopener">Paywell</a> '
          'for hourly pay, daily bonuses and ratings, <a href="https://freeshift.ai" rel="noopener">Freeshift</a> to find '
          'people, <a href="https://clearmeadow.ai" rel="noopener">Clearmeadow</a> for team health care, and '
          '<a href="https://biolock.dev" rel="noopener">BioLock</a> for fingerprint or face sign-in.')


def steps_place(d, g, p):
    name = g['name']
    pages = site_pages(d)
    code = code_links(d)
    s = []
    learn = [f'Start with <a href="/research/">our research page</a>: how {e(name)} works, our organization model, and every public source we used.']
    if pages:
        learn.append('Then read these pages on this site:')
    s.append(('Learn how we work', ''.join(f'<p>{x}</p>' for x in learn) + (ul(pages) if pages else '')))
    s.append(('Pick your name and your place',
              f'<p>You don\'t need to ask us, and you don\'t need to call it {e(name)}. Anywhere in the world works.</p>'
              f'<p>{e(g["place"])}</p>'))
    s.append(('Set it up under your local rules',
              '<p>Form your own organization the way your country and city require. Rules change from place to place, '
              'so check with your local authorities before you open. What it usually takes:</p>' + ul([e(x) for x in g['rules']])))
    if code:
        got = ('<p>Everything we make is public domain: free to use, copy and change. Take what you need:</p>'
               + ul(list(code)))
    else:
        got = ('<p>Everything we make is public domain: free to use, copy and change. Our designs, specs and research are on '
               '<a href="/research/">our research page</a>' + (f' and {", ".join(pages)}' if pages else '') +
               '. Our code goes up on <a href="https://branchwell.ai" rel="noopener">Branchwell</a> as soon as it is ready.</p>')
    s.append(('Get the designs, code and research', got))
    s.append(('Set up your space and equipment', ul([e(x) for x in g['equip']])))
    s.append(('Make it yourselves', f'<p>{e(g["make"])}</p><p>Make or do what you sell yourselves instead of reselling other brands. '
              'That keeps quality in your own hands and every step open to improve.</p>'))
    s.append(('Build your team', f'<p>{e(PAY)}</p><p>{e(SELF)}</p><p class="note">{SHARED}</p>'))
    how = p.get('how') or []
    if how:
        s.append(('Run it day to day', '<p>Here is how we run it. Start here, then improve on it:</p>'
                  + ul([f'<b>{e(a)}.</b> {e(b)}' for a, b in how])))
    s.append(('Open small, then grow', f'<p>{e(g["first"])}</p><p>Measure what works, fix what doesn\'t, and only grow once the first one runs well.</p>'))
    s.append(('Share back', '<p>Publish what you learn, your own designs and your own research, in the public domain. '
              'Put your code on <a href="https://branchwell.ai" rel="noopener">Branchwell</a> so anyone can build on it. '
              f'Then anyone can start their own from yours, the same way you started from ours.</p>'))
    return s


def steps_software(d, g, p):
    name = g['name']
    code = code_links(d)
    where = (ul(list(code)) if code else
             '<p>Our code goes up on <a href="https://branchwell.ai" rel="noopener">Branchwell</a> as soon as it is ready.</p>')
    s = [('Learn how it works', f'<p>Read <a href="/research/">our research page</a>: how {e(name)} works and every public source behind it.</p>'),
         ('Get the code', '<p>All of our code is public domain: free to use, copy and change, with no sign-up.</p>' + where),
         ('Build and run it', '<p>Follow the build notes in the code. Run it on your own computer first, then test it on every device you plan to support.</p>'),
         ('Pick your name and put it online', f'<p>You don\'t need to ask us, and you don\'t need to call it {e(name)}. '
          'Host it anywhere, on any domain, in any country. Change anything you like.</p>'),
         ('Keep it honest', '<p>Keep it free of ads and tracking, keep people\'s data private, and say plainly what works and what doesn\'t yet.</p>'),
         ('Share back', '<p>Put your changes on <a href="https://branchwell.ai" rel="noopener">Branchwell</a> so anyone can build on them, '
          'the same way you built on ours.</p>')]
    return s


def steps_guide(d, g, p):
    name = g['name']
    code = code_links(d)
    s = [('Read our research', f'<p>Start with <a href="/research/">our research page</a>. Every source {e(name)} uses is linked there.</p>'),
         ('Take everything', '<p>Our summaries, drawings and pages are public domain (CC0): free to copy, change and translate.'
          + (' The files are here:</p>' + ul(list(code)) if code else '</p>')),
         ('Make it yours', f'<p>You don\'t need to ask us, and you don\'t need to call it {e(name)}. Translate it, add your own '
          'local sources, and fit it to the people you serve.</p>'),
         ('Check every claim', '<p>Link every claim to a strong source. Say plainly when the evidence is weak, and update pages when research changes.</p>'),
         ('Put it online', '<p>Host it anywhere, on any domain, in any country. No ads, no tracking.</p>'),
         ('Share back', '<p>Publish what you add in the public domain, and put your files on '
          '<a href="https://branchwell.ai" rel="noopener">Branchwell</a> so the next person can start further ahead.</p>')]
    return s


def page(d, g):
    p = plans.PLANS.get(d, {})
    name = g['name']
    steps = {'place': steps_place, 'software': steps_software, 'guide': steps_guide}[g['kind']](d, g, p)
    lede = (f'Anyone, anywhere in the world, can start their own {name}. You don\'t need to ask us, and you can give it '
            'a different name. Our organization model is open: our designs, research and specs are public domain. '
            'This guide walks through every step, in order.')
    now = p.get('status')
    lis = ''.join(f'<li><h2>{e(t)}</h2>{body}</li>' for t, body in steps)
    t = f'Start your own · {name}'
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{e(t)}</title><meta name="description" content="{html.escape(lede)}">'
            f'<meta property="og:title" content="{html.escape(t)}"><meta property="og:description" content="{html.escape(lede)}">'
            f'<meta property="og:url" content="https://{d}/start/"></head><body>'
            f'<main class="sg" data-start-guide="1">{CSS}<h1>Start your own</h1><p class="lede">{e(lede)}</p>'
            + (f'<p class="now">Where we are today: {e(now)}</p>' if now else '') +
            f'<ol class="sg-steps">{lis}</ol></main></body></html>\n')


def main(domains):
    for d in domains or sorted(GUIDES):
        if d not in GUIDES or not os.path.exists(os.path.join(ROOT, d, 'index.html')):
            print('skip', d); continue
        os.makedirs(os.path.join(ROOT, d, 'start'), exist_ok=True)
        open(os.path.join(ROOT, d, 'start', 'index.html'), 'w', encoding='utf-8').write(page(d, GUIDES[d]))
        print('built', d)


if __name__ == '__main__':
    main(sys.argv[1:])
