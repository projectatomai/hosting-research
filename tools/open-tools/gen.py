#!/usr/bin/env python3
"""Open tools generator: writes each open tool's site into domain-sites/<domain>/.

Each tool = homepage + /app/ (the tool, runs in the browser, data stays in the browser)
+ /start/ + /research/ + /privacy/ + 404 (new sites only; existing pages are kept).
Run from the repo root: python3 tools/open-tools/gen.py   Public domain (Unlicense).
"""
import html, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))
SITES = os.path.join(ROOT, 'domain-sites')
ODO = os.path.join(SITES, 'calendarley.ai', 'assets')
E = html.escape

TOOLS = [{'slug': 'calendarley',
  'domain': 'calendarley.ai',
  'name': 'Calendarley',
  'accent': '#3b6fb6',
  'keep_pages': True,
  'title': 'A calm calendar with booking pages',
  'lede': 'Plan your days and let people book open times with one link. Free, private, and it works in your browser.',
  'open': 'Open Calendarley',
  'note': 'Booking requests come straight into your Requests tab, sealed so only you can read them. No email involved.',
  'what': 'a calendar',
  'cards': [('Month and agenda',
             'See the month at a glance or the next 60 days as a list. Repeat events daily, weekly, monthly or yearly.'),
            ('Booking pages', 'Set your open hours and what people can book. Share one link; people pick a time and send you a request.'),
            ('Its own private calendar',
             'Start a fresh calendar here. It never connects to or copies from any other calendar, and your data stays in your browser.'),
            ('No sign-up', 'Open it and start. No ads, no tracking, nothing to pay.')],
  'extra': ['book'],
  'how': ['Add events on the month view or the agenda.',
          'Turn on a booking page: pick your hours and what people can book.',
          'Share the link. Requests land in your Requests tab; accept one and it goes on your calendar, and the visitor sees your answer.'],
  'findings': [('Fewer tools, fewer misses',
                'Small teams lose time when a calendar and a booking tool disagree. Keeping both in one place removes double bookings.'),
               ('Buffers matter', 'A few minutes between visits keeps the day on time; our booking page builds that in.'),
               ('Private by design', 'A calendar that connects to nothing else cannot leak your days to anyone else.')]},
 {'slug': 'rosterley',
  'domain': 'rosterley.ai',
  'name': 'Rosterley',
  'accent': '#7a4fb3',
  'title': 'Shifts, days off and a time clock',
  'lede': 'Plan the week, let people take days off when they need them, and clock in at the counter. Free, and it works in your browser.',
  'open': 'Open Rosterley',
  'what': 'a shift planner',
  'cards': [('Week planner', 'Add shifts by person and day, copy last week, and fill open shifts.'),
            ('Days off any time', 'Anyone can mark a day off; their shift opens up for someone else.'),
            ('Time clock', 'Clock in and out at a shared screen. Hours add up on their own.'),
            ('Hours that fit', 'Warnings when anyone goes past 39 hours a week, and a timesheet file for pay.')],
  'how': ['Add your team and the hours each person wants.',
          'Plan the week, or copy last week and adjust.',
          'Clock in and out at the counter, then save the timesheet for pay.'],
  'findings': [('Flexible time keeps people', 'People stay longer where they can take time off without a fight.'),
               ('Part-time hours', 'Keeping weeks under 40 hours protects rest and family time.'),
               ('Clocks beat memory', 'Hours written down at the end of the week are often wrong; a clock fixes that.')]}]

# Tools that live on tillwell.ai, our tools website, each at tillwell.ai/<base>/ with the app at /<base>/app/.
HUB_TOOLS = [{'slug': 'checkout',
  'domain': 'tillwell.ai',
  'name': 'Tillwell Checkout',
  'accent': '#1f7a3d',
  'title': 'Counter and checkout for any shop',
  'lede': 'Ring up sales at the counter, take cash, card, Bitcoin or gold, and see the day at a glance. Free, and it works in your '
          'browser.',
  'open': 'Open Checkout',
  'note': 'Today Tillwell records how each sale was paid. Card readers and Bitcoin payments connect through Paywell next.',
  'what': 'a counter and checkout',
  'cards': [('Fast counter screen', 'Tap items or scan a code, change amounts, and finish a sale in seconds.'),
            ('Every way to pay', 'Cash with change due, card, Bitcoin and gold, recorded on every sale. No tip screens.'),
            ('No printed receipts', 'The receipt shows on screen. Nothing to print, nothing to throw away.'),
            ('End of day', 'Totals by payment type and by item, a cash count, and a file you can keep.')],
  'how': ['Add what you sell, with prices and tax.',
          'Open the counter screen and ring up a sale.',
          'Close the day: count the cash drawer and save the day file.'],
  'findings': [('Speed at the counter',
                'A sale that takes fewer taps keeps lines short; big buttons and a search box do most of the work.'),
               ('Paper receipts', 'Most printed receipts are thrown away within minutes. An on-screen receipt does the same job.'),
               ('Cash still matters', 'Many people still pay with cash, so change due and a drawer count are built in.')],
  'label': 'Checkout',
  'base': '/checkout'},
 {'slug': 'stock',
  'domain': 'tillwell.ai',
  'name': 'Tillwell Stock',
  'accent': '#1f7a3d',
  'title': 'Know what you have and what to order',
  'lede': 'Count stock, track lots and use-by dates, and make an order list when things run low. Free, and it works in your browser.',
  'open': 'Open Stock',
  'what': 'an inventory tool',
  'cards': [('Everything you stock', 'Items with units, places, counts, reorder points and lots.'),
            ('Every change logged', 'Receive, sell, waste and count, each with a reason and the time.'),
            ('Use-by dates', 'See what expires this week before it goes to waste.'),
            ('Order lists', 'One click lists everything below its reorder point, ready to print or save.')],
  'how': ['Add your items or bring them in from a spreadsheet file.',
          'Log what comes in and goes out as it happens.',
          'Check low stock and use-by dates, then make your order list.'],
  'findings': [('Waste is mostly timing', 'Food and plant waste often comes from older stock left behind; first in, first out cuts it.'),
               ('Counts drift', 'Regular small counts keep numbers honest better than one big count a year.'),
               ('Reorder points', 'A simple minimum per item prevents most empty shelves.')],
  'label': 'Stock',
  'base': '/stock'},
 {'slug': 'books',
  'domain': 'tillwell.ai',
  'name': 'Tillwell Books',
  'accent': '#1f7a3d',
  'title': 'Simple books for every organization',
  'lede': 'Keep a ledger for each organization, bring in bank files, and see profit and balance in plain words. Free, and it works in your '
          'browser.',
  'open': 'Open Books',
  'what': 'a bookkeeping tool',
  'cards': [('Many organizations', 'Keep separate books for each one in the same place.'),
            ('Bank files', 'Bring in a bank spreadsheet file; rules sort the lines for you.'),
            ('Plain reports', 'Money in, money out, profit and what you own and owe, by month or year.'),
            ('Double entry inside', 'Every line balances, so the numbers add up for tax time.')],
  'how': ['Add an organization; a starter list of accounts is ready.',
          'Bring in bank lines or type them in, and sort each one.',
          'Read the reports, and save a file for tax time.'],
  'findings': [('Books fall behind', 'Most small groups do their books in a rush at tax time. Sorting lines weekly takes minutes.'),
               ('Rules save time', 'Most bank lines repeat; a rule per payee sorts nearly all of them.'),
               ('Plain words', 'Reports in plain words help everyone understand where the money goes.')],
  'label': 'Books',
  'base': '/books'},
 {'slug': 'work-orders',
  'domain': 'tillwell.ai',
  'name': 'Tillwell Work orders',
  'accent': '#1f7a3d',
  'title': 'Work orders for crews',
  'lede': 'Write estimates, schedule jobs, take photos, get a signature and send the bill. Free, and it works in your browser.',
  'open': 'Open Work orders',
  'what': 'a work order tool',
  'cards': [('Estimates', 'Labor and materials, with totals and tax, ready to show on screen.'),
            ('Job board', 'Every job from estimate to scheduled, in progress, done and paid.'),
            ('Photos and sign-off', 'Before and after photos, and a signature drawn with a finger.'),
            ('Schedule', "See every crew's jobs day by day.")],
  'how': ['Add the people you serve and write an estimate.',
          'Schedule it and assign a crew.',
          'On the job, add photos, get a signature, and mark it done and paid.'],
  'findings': [('Photos settle questions', 'Before and after photos answer most questions about a job.'),
               ('Clear estimates', 'Estimates that list labor and materials apart build trust.'),
               ('One board', 'Seeing every job on one board keeps crews from double booking.')],
  'label': 'Work orders',
  'base': '/work-orders'},
 {'slug': 'store-builder',
  'domain': 'tillwell.ai',
  'name': 'Tillwell Store builder',
  'accent': '#1f7a3d',
  'title': 'Build your own store website',
  'lede': 'Add your products, pick a color, and download a ready store site you can put online anywhere. Free, and it works in your '
          'browser.',
  'open': 'Open Store builder',
  'note': 'Orders arrive by email today. Paying online through Paywell comes next.',
  'what': 'a store builder',
  'cards': [('Products and photos', 'Names, prices, photos and short descriptions.'),
            ('Live preview', 'See your store as you build it, on a phone or a computer.'),
            ('A cart that works', 'Shoppers fill a cart and send their order to you.'),
            ('One file, yours', 'Download one file and host it anywhere, on any domain.')],
  'how': ['Name your store and pick a color.', 'Add products with photos and prices.', 'Download your store file and put it online.'],
  'findings': [('Simple stores sell', 'Small stores with clear photos and few steps to order do well.'),
               ('Own your site', 'A store you host yourself cannot be shut off or repriced by someone else.'),
               ('Fast pages', 'One small file loads quickly even on a slow phone connection.')],
  'label': 'Store builder',
  'base': '/store-builder'}]


def head(t, title, desc, extra=''):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="https://{t['domain']}/">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='14' fill='%23{t['accent'][1:]}'/%3E%3C/svg%3E">{extra}'''


SITE_CSS = '''<style>*{box-sizing:border-box}:root{--a:ACC;--bg:#fbfaf7;--fg:#1c1b19;--mut:#5f5b54;--card:#fff;--line:#e7e3db}
@media (prefers-color-scheme:dark){:root{--bg:#121211;--fg:#f2efe9;--mut:#aaa59b;--card:#1b1b19;--line:#2c2b28}}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif}
.wrap{max-width:960px;margin:0 auto;padding:0 20px}header{display:flex;align-items:center;justify-content:space-between;padding:22px 0}
.brand{display:flex;gap:10px;align-items:center;font-weight:700;font-size:19px;color:var(--fg);text-decoration:none}
.dot{width:26px;height:26px;border-radius:50%;background:var(--a);box-shadow:0 0 18px color-mix(in srgb,var(--a) 55%,transparent)}
.hero{padding:64px 0 40px}h1{font-size:clamp(36px,6vw,60px);line-height:1.08;margin:0 0 18px;letter-spacing:-.02em}
.lede{font-size:20px;color:var(--mut);max-width:640px;margin:0 0 28px}.btn{display:inline-block;padding:14px 26px;border-radius:999px;background:var(--a);color:#fff;text-decoration:none;font-weight:700;font-size:18px}
.btn.ghost{background:none;color:var(--fg);border:2px solid var(--line);margin-left:8px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;padding:8px 0 40px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px}.card h2{font-size:19px;margin:0 0 6px}.card p{margin:0;color:var(--mut)}
.steps{padding:8px 0 24px}.steps h2{font-size:28px;margin:0 0 12px}.steps ol{margin:0;padding-left:22px;font-size:18px}.steps li{margin:0 0 8px}
.page{max-width:760px;padding:20px 0 48px}.page h1{font-size:clamp(32px,5vw,48px)}.page h2{font-size:24px;margin:28px 0 8px}.page p{font-size:18px}
footer{border-top:1px solid var(--line);padding:24px 0 40px;color:var(--mut);font-size:14px;display:flex;flex-wrap:wrap;gap:18px;justify-content:space-between}
footer a{color:var(--mut)}</style>
<link rel="stylesheet" href="/assets/visitor-odometer.v1.css"><script defer src="/assets/visitor-odometer.v1.js"></script>'''

BRANCH = '''<!-- branch-note --><style>.branch-note{box-sizing:border-box;max-width:1180px;margin:48px auto;padding:0 20px;color:inherit;text-align:left}.branch-note .bn-box{border:2px solid currentColor;border-radius:24px;padding:32px 28px;background:color-mix(in srgb,currentColor 6%,transparent)}.branch-note .bn-eye{margin:0 0 6px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;opacity:.8}.branch-note h2{margin:0 0 12px;font-size:clamp(26px,3.8vw,40px);line-height:1.12}.branch-note p{margin:0 0 10px;max-width:760px;font-size:18px;line-height:1.55}.branch-note p:last-child{margin-bottom:0}.branch-note .bn-go{display:inline-block;margin-top:14px;padding:12px 24px;border-radius:999px;border:2px solid currentColor;color:inherit;font-weight:700;text-decoration:none}.branch-note .bn-go:hover{background:color-mix(in srgb,currentColor 12%,transparent)}</style><section class="branch-note" id="branch" aria-labelledby="branch-h"><div class="bn-box"><p class="bn-eye">Organization model</p><h2 id="branch-h">Start your&nbsp;own</h2><p>Anyone can start their own NAME without asking us, and can give it a different name. Our organization model is open: our designs, research and specs are public domain, free for anyone to use, copy and&nbsp;change.</p><a class="bn-go" href="/start/">See every step</a></div></section><!-- /branch-note -->'''


def shell(t, title, desc, body, odo=False):
    top = f'<header><a class="brand" href="/"><span class="dot"></span>{E(t["name"])}</a><nav class="ct-nav" style="margin-left:auto"><a class="btn" style="font-size:15px;padding:9px 18px" href="/app/">Open</a></nav></header>'
    return (head(t, title, desc) + SITE_CSS.replace('ACC', t['accent']) + '</head><body><div class="wrap">' + top + body
            + '<footer><span><a href="/research/">Research</a></span></footer></div></body></html>\n')


def home(t):
    cards = ''.join(f'<div class="card"><h2>{E(a)}</h2><p>{E(b)}</p></div>' for a, b in t['cards'])
    steps = ''.join(f'<li>{E(s)}</li>' for s in t['how'])
    body = (f'<section class="hero"><div class="visitor-welcome" data-visitor-odometer data-visitor-site="{t["slug"]}"></div>'
            f'<h1>{E(t["title"])}.</h1><p class="lede">{E(t["lede"])}</p><a class="btn" href="/app/">{E(t["open"])}</a></section>'
            f'<section class="grid">{cards}</section>'
            f'<section class="steps"><h2>How it works</h2><ol>{steps}</ol></section>'
            + BRANCH.replace('NAME', E(t['name'])))
    return shell(t, f'{t["name"]} | {t["title"]}', t['lede'], body)


def app_page(t, script='app.js', title=None):
    css = os.path.join(HERE, t['slug'], 'app.css')
    extra = f'<style>{open(css).read()}</style>' if os.path.exists(css) else ''
    title = title or f'{t["name"]} | {t["open"]}'
    return (head(t, title, t['lede'], f'<link rel="stylesheet" href="/app/kit.css"><style>:root{{--a:{t["accent"]}}}</style>{extra}<meta name="robots" content="noindex">')
            + f'</head><body><script src="/app/kit.js"></script>{seal_tag(t)}<script src="/app/{script}" defer></script></body></html>\n')


def seal_tag(t):
    return '<script src="/app/seal.js"></script>' if os.path.exists(os.path.join(HERE, t['slug'], 'seal.js')) else ''


def book_page(t):
    css = os.path.join(HERE, t['slug'], 'app.css')
    extra = f'<style>{open(css).read()}</style>' if os.path.exists(css) else ''
    return (head(t, f'Book a time | {t["name"]}', 'Pick an open time.', f'<link rel="stylesheet" href="/app/kit.css"><style>:root{{--a:{t["accent"]}}}</style>{extra}<meta name="robots" content="noindex">')
            + '</head><body><header class="ot-top"><span class="ot-brand"><span class="ot-dot" aria-hidden="true"></span>Book a time</span></header>'
            + '<main class="ot-main" id="main" style="max-width:820px"></main><script src="/app/kit.js"></script>' + seal_tag(t) + '<script src="/book/book.js" defer></script></body></html>\n')


def start(t):
    o = t['slug']
    body = f'''<main class="page"><h1>Start your own</h1>
<p class="lede">Anyone, anywhere, can start their own {E(t["name"])}. You don't need to ask us, and you can give it a different name. Our organization model is open: our designs, research and code are public domain.</p>
<p class="lede" style="font-size:16px">Where we are today: the first version works in your browser, and your data stays on your own device.</p>
<h2>1. Learn how it works</h2><p>Read <a href="/research/">our research page</a> and try <a href="/app/">{E(t["name"])}</a> yourself.</p>
<h2>2. Get the code</h2><p>All of our code is public domain: free to use, copy and change, with no sign-up. It is plain HTML, CSS and JavaScript with nothing to install: <a href="/app/app.js">app.js</a>, <a href="/app/kit.js">kit.js</a> and <a href="/app/kit.css">kit.css</a>. Save those with the app page and you have the whole tool.</p>
<h2>3. Run it</h2><p>Open the app folder on any web host, or on your own computer. There is no server to set up.</p>
<h2>4. Pick your name and put it online</h2><p>Host it anywhere, on any domain, in any country. Change anything you like.</p>
<h2>5. Keep it honest</h2><p>Keep it free of ads and tracking, keep people's data private, and say plainly what works and what doesn't yet.</p></main>'''
    return shell(t, f'Start your own | {t["name"]}', f'How to start your own {t["name"]}.', body)


def research(t):
    f = ''.join(f'<h2>{E(a)}</h2><p>{E(b)}</p>' for a, b in t['findings'])
    steps = ''.join(f'<li>{E(s)}</li>' for s in t['how'])
    body = f'''<main class="page"><h1>Research</h1>
<p class="lede">How {E(t["name"])} works, what we decided, and what we learned while building {E(t["what"])} that anyone can use free. All of it is public domain.</p>
<h2>How it works</h2><ol style="font-size:18px">{steps}</ol>
<h2>What we decided</h2><p>It runs in your browser with no account. Your data stays on your device, and you can save it to a file any time. It is free, with no ads and no tracking. Sign-in with BioLock and shared team data come next.{(' ' + E(t['note'])) if t.get('note') else ''}</p>
{f}</main>'''
    return shell(t, f'Research | {t["name"]}', f'How {t["name"]} works and the research behind it.', body)


def privacy(t):
    body = f'''<main class="page"><h1>Privacy</h1><p>{E(t["name"])} keeps your data in your own browser. We don't see it, store it or sell it. There are no ads and no tracking. If you clear your browser data, your {E(t["name"])} data goes with it, so save a file from time to time.</p><p>Our site counts visits with our own simple counter. It stores nothing about you.</p></main>'''
    return shell(t, f'Privacy | {t["name"]}', f'{t["name"]} privacy.', body)


def nf(t):
    body = '<main class="page"><h1>Page not found</h1><p><a href="/">Go to the home page</a> or <a href="/app/">open the app</a>.</p></main>'
    return shell(t, f'Not found | {t["name"]}', 'Page not found.', body)


KEEP = re.compile(r'<section data-pay-cash="1".*?</section>', re.S)


def write(path, text):
    """Write a page, keeping blocks other tools add later (the pay-cash note) in front of </main>."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path) and '</main>' in text:
        old = open(path).read()
        kept = [m for m in KEEP.findall(old) if m not in text]
        if kept:
            text = text.replace('</main>', ''.join(kept) + '</main>', 1)
    with open(path, 'w') as fh:
        fh.write(text)



# ---------- tillwell.ai: our tools website ----------
HUB = dict(slug='tillwell', domain='tillwell.ai', name='Tillwell', accent='#1f7a3d')
OTHER = [('Rosterley', 'https://rosterley.ai/', 'Shifts, days off and a time clock for every team.'),
         ('Calendarley', 'https://calendarley.ai/', 'A calm calendar with booking pages.')]


def hub_shell(title, desc, body, here=''):
    nav = ''.join(f'<a href="{t["base"]}/"{" aria-current=page" if here == t["slug"] else ""}>{E(t["label"])}</a>' for t in HUB_TOOLS)
    top = (f'<header><a class="brand" href="/"><span class="dot"></span>Tillwell</a>'
           f'<nav class="ct-nav hub-nav">{nav}</nav></header>')
    css = ('<style>.hub-nav{display:flex;flex-wrap:wrap;gap:6px 16px;justify-content:flex-end;margin-left:auto}.hub-nav a{color:var(--mut);text-decoration:none;font-weight:600;font-size:15px}'
           '.hub-nav a[aria-current],.hub-nav a:hover{color:var(--a)}.tool{display:flex;flex-direction:column;gap:10px;text-decoration:none;color:inherit}.tool:hover{border-color:var(--a)}'
           '.tool .go{margin-top:auto;color:var(--a);font-weight:700}.eyebrow{text-transform:uppercase;letter-spacing:.08em;font-size:13px;font-weight:700;color:var(--a);margin:0 0 10px}'
           '@media (max-width:720px){header{flex-direction:column;align-items:flex-start;gap:12px}.hub-nav{justify-content:flex-start;margin-left:0}}</style>')
    return (head(HUB, title, desc) + SITE_CSS.replace('ACC', HUB['accent']) + css + '</head><body><div class="wrap">' + top + body
            + '<footer><span><a href="/research/">Research</a></span></footer></div></body></html>\n')


def short(t):
    return t['lede'].split('. Free')[0] + '.'


def hub_home():
    cards = ''.join(f'<a class="card tool" href="{t["base"]}/"><h2>{E(t["label"])}</h2><p>{E(short(t))}</p><span class="go">Open {E(t["label"].lower())} &rarr;</span></a>' for t in HUB_TOOLS)
    others = ''.join(f'<a class="card tool" href="{u}"><h2>{E(n)}</h2><p>{E(d)}</p><span class="go">Open {E(n)} &rarr;</span></a>' for n, u, d in OTHER)
    body = ('<section class="hero"><div class="visitor-welcome" data-visitor-odometer data-visitor-site="tillwell"></div>'
            '<p class="eyebrow">Free tools for real work</p><h1>Every tool a shop, crew or team&nbsp;needs.</h1>'
            '<p class="lede">Checkout, stock, books, work orders and a store builder, in one place. Every tool is free, has no ads, and works in your browser. Your data stays on your own device.</p>'
            '<a class="btn" href="#tools">See the tools</a><a class="btn ghost" href="/start/">Start your own</a></section>'
            f'<section id="tools"><h2 style="font-size:28px;margin:0 0 4px">The tools</h2><div class="grid">{cards}</div></section>'
            f'<section><h2 style="font-size:28px;margin:0 0 4px">Also in the set</h2><div class="grid">{others}</div></section>'
            '<section class="steps"><h2>How every tool works</h2><ol><li>Open a tool. There is nothing to install and no account to make.</li>'
            '<li>Use it. Everything you enter is saved in your own browser.</li><li>Save a file any time to keep a copy or move to another computer.</li></ol>'
            '<p style="color:var(--mut)">Coming next: sign in with BioLock, shared team data, and payments through Paywell.</p></section>'
            + BRANCH.replace('NAME', 'Tillwell'))
    return hub_shell('Tillwell | Free tools for every shop, crew and team',
                     'Checkout, stock, books, work orders and a store builder. Free, no ads, and it works in your browser.', body)


def hub_tool(t):
    cards = ''.join(f'<div class="card"><h2>{E(a)}</h2><p>{E(b)}</p></div>' for a, b in t['cards'])
    steps = ''.join(f'<li>{E(s)}</li>' for s in t['how'])
    note = f'<p style="color:var(--mut)">{E(t["note"])}</p>' if t.get('note') else ''
    body = (f'<section class="hero"><p class="eyebrow">Tillwell {E(t["label"])}</p><h1>{E(t["title"])}.</h1><p class="lede">{E(t["lede"])}</p>'
            f'<a class="btn" href="{t["base"]}/app/">{E(t["open"])}</a></section>'
            f'<section class="grid">{cards}</section><section class="steps"><h2>How it works</h2><ol>{steps}</ol>{note}</section>')
    return hub_shell(f'{t["label"]} | Tillwell', t['lede'], body, t['slug'])


def hub_app(t):
    css = os.path.join(HERE, t['slug'], 'app.css')
    extra = f'<style>{open(css).read()}</style>' if os.path.exists(css) else ''
    page = (head(HUB, f'{t["label"]} | Tillwell', t['lede'], f'<link rel="stylesheet" href="/app/kit.css"><style>:root{{--a:{HUB["accent"]}}}</style>{extra}<meta name="robots" content="noindex">')
            + f'</head><body><script src="/app/kit.js"></script><script src="{t["base"]}/app/app.js" defer></script></body></html>\n')
    return page.replace('<html lang="en">', f'<html lang="en" data-home="{t["base"]}/">', 1)


def hub_start():
    files = ''.join(f'<li>{E(t["label"])}: <a href="{t["base"]}/app/app.js">{t["base"][1:]}/app/app.js</a></li>' for t in HUB_TOOLS)
    body = ('<main class="page"><h1>Start your own</h1>'
            '<p class="lede">Anyone, anywhere, can start their own Tillwell. You don\'t need to ask us, and you can give it a different name. Our organization model is open: our designs, research and code are public domain.</p>'
            '<h2>1. Learn how it works</h2><p>Read <a href="/research/">our research page</a> and try the tools yourself.</p>'
            '<h2>2. Get the code</h2><p>Every tool is plain HTML, CSS and JavaScript with nothing to install. The shared parts are <a href="/app/kit.js">kit.js</a> and <a href="/app/kit.css">kit.css</a>; each tool adds one file:</p>'
            f'<ul style="font-size:18px">{files}</ul>'
            '<h2>3. Run it</h2><p>Put the files on any web host, or open them on your own computer. There is no server to set up.</p>'
            '<h2>4. Pick your name and put it online</h2><p>Host it anywhere, on any domain, in any country. Change anything you like.</p>'
            '<h2>5. Keep it honest</h2><p>Keep it free of ads and tracking, keep people\'s data private, and say plainly what works and what doesn\'t yet.</p></main>')
    return hub_shell('Start your own | Tillwell', 'How to start your own Tillwell.', body)


def hub_research():
    parts = ''
    for t in HUB_TOOLS:
        parts += f'<h2>{E(t["label"])}</h2><p>{E(short(t))}</p>' + ''.join(f'<p><strong>{E(a)}.</strong> {E(b)}</p>' for a, b in t['findings'])
    body = ('<main class="page"><h1>Research</h1>'
            '<p class="lede">How Tillwell works, what we decided, and what we learned while building free tools that any shop, crew or team can use. All of it is public domain.</p>'
            '<h2>What we decided</h2><p>Every tool runs in your browser with no account. Your data stays on your device, and you can save it to a file any time. Every tool is free, with no ads and no tracking. Sign-in with BioLock, shared team data and payments through Paywell come next.</p>'
            '<h2>Where we are</h2><p>The first versions of all five tools work today in your browser. They do not share data with each other yet.</p>'
            + parts + '</main>')
    return hub_shell('Research | Tillwell', 'How Tillwell works and the research behind it.', body)


def hub_privacy():
    body = ('<main class="page"><h1>Privacy</h1><p>Every Tillwell tool keeps your data in your own browser. We don\'t see it, store it or sell it. There are no ads and no tracking. '
            'If you clear your browser data, your Tillwell data goes with it, so save a file from time to time.</p>'
            '<p>Our site counts visits with our own simple counter. It stores nothing about you. Cloudflare hosts this site.</p></main>')
    return hub_shell('Privacy | Tillwell', 'Tillwell privacy.', body)


def build_hub():
    d = os.path.join(SITES, HUB['domain'])
    # Tillwell used to be a single checkout app at /app/; it is now our tools website.
    for old in ('start', 'research', 'privacy', 'app'):
        shutil.rmtree(os.path.join(d, old), ignore_errors=True)
    os.makedirs(os.path.join(d, 'app'), exist_ok=True)
    for name in ('kit.js', 'kit.css'):
        shutil.copy(os.path.join(HERE, 'kit', name), os.path.join(d, 'app', name))
    write(os.path.join(d, 'app', 'index.html'), '<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/checkout/app/"><a href="/checkout/app/">Open Tillwell Checkout</a>\n')
    write(os.path.join(d, 'index.html'), hub_home())
    for t in HUB_TOOLS:
        td = os.path.join(d, t['base'][1:])
        write(os.path.join(td, 'index.html'), hub_tool(t))
        write(os.path.join(td, 'app', 'index.html'), hub_app(t))
        shutil.copy(os.path.join(HERE, t['slug'], 'app.js'), os.path.join(td, 'app', 'app.js'))
    write(os.path.join(d, 'start', 'index.html'), hub_start())
    write(os.path.join(d, 'research', 'index.html'), hub_research())
    write(os.path.join(d, 'privacy', 'index.html'), hub_privacy())
    write(os.path.join(d, '404.html'), hub_shell('Not found | Tillwell', 'Page not found.', '<main class="page"><h1>Page not found</h1><p><a href="/">See every tool</a>.</p></main>'))
    os.makedirs(os.path.join(d, 'assets'), exist_ok=True)
    for name in ('visitor-odometer.v1.css', 'visitor-odometer.v1.js'):
        if not os.path.exists(os.path.join(d, 'assets', name)):
            shutil.copy(os.path.join(ODO, name), os.path.join(d, 'assets', name))
    write(os.path.join(d, 'robots.txt'), 'User-agent: *\nAllow: /\n')
    print('wrote', HUB['domain'], '(tools website)')


def main():
    only = sys.argv[1:]
    for t in TOOLS:
        if only and t['slug'] not in only:
            continue
        d = os.path.join(SITES, t['domain'])
        os.makedirs(d, exist_ok=True)
        write(os.path.join(d, 'index.html'), home(t))
        os.makedirs(os.path.join(d, 'app'), exist_ok=True)
        for name in ('kit.js', 'kit.css'):
            shutil.copy(os.path.join(HERE, 'kit', name), os.path.join(d, 'app', name))
        shutil.copy(os.path.join(HERE, t['slug'], 'app.js'), os.path.join(d, 'app', 'app.js'))
        if seal_tag(t):
            shutil.copy(os.path.join(HERE, t['slug'], 'seal.js'), os.path.join(d, 'app', 'seal.js'))
        write(os.path.join(d, 'app', 'index.html'), app_page(t))
        if 'book' in t.get('extra', []):
            write(os.path.join(d, 'book', 'index.html'), book_page(t))
            shutil.copy(os.path.join(HERE, t['slug'], 'book.js'), os.path.join(d, 'book', 'book.js'))
        os.makedirs(os.path.join(d, 'assets'), exist_ok=True)
        for name in ('visitor-odometer.v1.css', 'visitor-odometer.v1.js'):
            if not os.path.exists(os.path.join(d, 'assets', name)):
                shutil.copy(os.path.join(ODO, name), os.path.join(d, 'assets', name))
        pages = {'start/index.html': start, 'research/index.html': research, 'privacy/index.html': privacy, '404.html': nf}
        for rel, fn in pages.items():
            p = os.path.join(d, rel)
            if t.get('keep_pages') and os.path.exists(p):
                continue
            write(p, fn(t))
        if not os.path.exists(os.path.join(d, 'robots.txt')):
            write(os.path.join(d, 'robots.txt'), 'User-agent: *\nAllow: /\n')
        print('wrote', t['domain'])
    if not only or 'tillwell' in only:
        build_hub()


if __name__ == '__main__':
    main()
