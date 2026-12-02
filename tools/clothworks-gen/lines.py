#!/usr/bin/env python3
"""Adds the Everyday stretch line, tagless standard, custom printing and fair pay pages to clothworks.ai
(2026-12-02, folded in from the MyFabrics brief). Reuses the live fabric page's <head> styles.
Run after build.py; safe to re-run."""
import os, re, shutil, html
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', '..', 'domain-sites', 'clothworks.ai')
SRC_IMG = os.path.join(HERE, 'everyday-img')
D = 'https://clothworks.ai'

NAV = ('<header><a class="brand" href="/">Clothworks</a><nav><a href="/#clothes">Clothes</a><a href="/everyday/">Everyday stretch</a>'
       '<a href="/#shoes">Shoes</a><a href="/tagless/">Tagless</a><a href="/custom/">Custom printing</a><a href="/#remade">Remade</a><a href="/fabric/">Fabric</a></nav></header>')
FOOT = '<footer>Clothworks <span aria-hidden="true">·</span> <a href="/fair-pay/">Fair pay</a> <span aria-hidden="true">·</span> <a href="/careers/">Careers</a></footer>'
EXTRA_CSS = ('.ticks{list-style:none;padding:0;margin:0 0 20px;display:grid;gap:8px}.ticks li{padding-left:26px;position:relative;color:var(--mut)}'
             '.ticks li::before{content:"";position:absolute;left:4px;top:9px;width:10px;height:10px;border-radius:50%;background:var(--fg)}'
             '.label{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--soft);border:1.5px dashed var(--line);border-radius:20px;padding:22px;font-size:14.5px;line-height:1.7;color:var(--mut)}'
             '.label b{color:var(--fg);font-size:28px;display:block;line-height:1;margin-bottom:8px}'
             '.prose{max-width:760px}.prose li{color:var(--mut);margin-bottom:6px}.prose p{color:var(--mut)}.prose h2{margin-top:36px}'
             '.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}@media (max-width:960px){.g4{grid-template-columns:1fr 1fr}}@media (max-width:560px){.g4{grid-template-columns:1fr}}'
             'nav a{min-height:40px;display:inline-flex;align-items:center}')

fab = open(os.path.join(SITE, 'fabric', 'index.html')).read()
HEAD_STYLE = fab[fab.index('<meta name="theme-color"'):fab.index('</style>')] + EXTRA_CSS + '</style>'

def page(path, title, desc, body):
    url = f'{D}/{path}'
    t = f'{title} | Clothworks'
    doc = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
           f'<title>{html.escape(t)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">\n'
           f'<meta property="og:type" content="website"><meta property="og:site_name" content="Clothworks"><meta property="og:title" content="{html.escape(t)}">'
           f'<meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{D}/img/og.jpg"><meta name="twitter:card" content="summary_large_image">\n'
           f'{HEAD_STYLE}</head><body><div class="wrap">\n{NAV}\n{body}\n{FOOT}\n</div></body></html>\n')
    os.makedirs(os.path.join(SITE, path), exist_ok=True)
    open(os.path.join(SITE, path, 'index.html'), 'w').write(doc)

def img(n, alt, w=1200, h=800, lazy=True):
    return f'<img src="/img/ev-{n}.webp" width="{w}" height="{h}" alt="{html.escape(alt)}"' + (' loading="lazy"' if lazy else ' fetchpriority="high"') + '>'

for f in os.listdir(SRC_IMG):
    shutil.copy(os.path.join(SRC_IMG, f), os.path.join(SITE, 'img', 'ev-' + f))

NOTE = '<p class="note">The Everyday stretch line is in development and isn\'t available yet.</p>'
PRODUCTS = [
 ('underwear', 'underwear-indigo', 'Stretch Underwear Shorts', 'Unisex base layer', 'A smooth, second-skin short for every body. Bonded flat seams, a soft wide waistband with nothing printed or woven on the outside, and cut-and-sealed leg openings that never roll or dig.', ['Brief and trunk lengths', 'Contour and relaxed pouch options', 'Bonded, seam-free sides', 'XS to 4XL']),
 ('shorts', 'shorts', 'Everyday Shorts', 'Unisex, walk to workout', 'Light, quick-drying stretch shorts that look neat in town and move like training gear. A flat waistband with a hidden drawcord and no bulky inside seams.', ['5, 7 and 9 inch inseams', 'Slim and relaxed fits', 'Bonded pocket edges', 'XS to 4XL']),
 ('tee', 'tee', 'Stretch Tee', 'Unisex crew neck', 'A silky, breathable crew neck with real drape. Four-way stretch keeps its shape all day, and the neckline and sides are bonded flat so nothing rubs.', ['Classic, relaxed and fitted cuts', 'Short and long sleeve', 'Crew and V neck', 'XS to 4XL']),
 ('graphic', 'graphic-tee', 'Printed Graphic Tees', 'Art you can wear', 'Our stretch tee with color dyed right into the fiber, so prints move with the fabric and never crack or peel. Rotating artist collections, always tagless.', ['Print is part of the fabric, not a layer on top', 'Stays soft and stretchy', 'Seasonal artist drops', 'XS to 4XL']),
]

# ---- Everyday stretch
cards = ''.join(f'<a class="item" href="#{p}" style="text-decoration:none"><div class="pic">{img(i, t, 1024, 1024)}</div><div class="t"><p class="k">{k}</p><h3>{t}</h3><p>{d.split(". ")[0]}.</p></div></a>' for p, i, t, k, d, _ in PRODUCTS)
secs = ''
for n, (p, i, t, k, d, f) in enumerate(PRODUCTS):
    extra = f'<div class="pic" style="max-width:240px;margin-top:16px">{img("underwear-charcoal", "Charcoal stretch underwear shorts", 1024, 1024)}</div>' if p == 'underwear' else ''
    pic = f'<div class="pic">{img(i, t + " product photo", 1024, 1024)}</div>'
    txt = f'<div><p class="k">{k}</p><h2>{t}</h2><p class="sub" style="margin-bottom:18px">{d}</p><ul class="ticks">{"".join(f"<li>{x}</li>" for x in f)}<li>Tagless: size and care printed inside</li></ul>{extra}</div>'
    secs += f'<section class="sec" id="{p}"><div class="split">{pic + txt if n % 2 == 0 else txt + pic}</div></section>'
page('everyday/', 'Everyday stretch', 'Clothworks Everyday stretch: unisex tagless underwear shorts, everyday shorts, stretch tees and printed graphic tees in silky four-way stretch fabric, XS to 4XL. In development.', f'''
<section class="hero"><div><h1>Everyday stretch.</h1>
<p class="lede">Underwear shorts, shorts and tees in a silky four-way stretch knit we make ourselves. Unisex, tagless, flat-seamed, and made from one fiber so every piece can be remade.</p>
<div class="btns"><a class="btn" href="#underwear">See the line</a><a class="btn ghost" href="/tagless/">Our tagless standard</a></div></div>
<div class="pic">{img('hero', 'Folded stretch tees, underwear shorts and everyday shorts in indigo, sage, clay and white', lazy=False)}</div></section>
<section class="sec"><h2>Four everyday pieces</h2><p class="sub">Built on the same idea as the rest of Clothworks: comfortable enough to forget, neat enough to go anywhere.</p><div class="g4">{cards}</div></section>
{secs}
<section class="sec"><h2>Fits for everyone</h2><p class="sub">Every pattern starts unisex, then comes in several fits and a wide size range. Choose by how you like clothes to feel.</p>
<div class="cards"><div class="card"><h3>Slim</h3><p>Close to the body without squeezing. Four-way stretch does the work.</p></div>
<div class="card"><h3>Classic</h3><p>Clean lines with easy room through the chest and seat.</p></div>
<div class="card"><h3>Relaxed</h3><p>Extra room and drape, still neat. Never boxy or sloppy.</p></div>
<div class="card"><h3>XS to 4XL</h3><p>Every piece, every fit, every color.</p></div></div></section>
<section class="sec"><div class="split"><div class="pic">{img('people', 'Four friends of different genders, ages and sizes laughing on a rooftop in stretch tees and shorts')}</div>
<div><h2>Made for every body</h2><p class="sub">People who feel every seam, people with sensitive skin, kids, athletes and anyone who has ever cut a tag out of a new shirt: we built this line for you.</p></div></div></section>
{NOTE}''')

# ---- Tagless
page('tagless/', 'Our tagless standard', 'Every Clothworks piece is completely tagless. Size, care, fiber and a recycling code are printed softly on the inside. No sewn labels, scratchy tags or raised prints.', f'''
<section class="hero"><div><h1>No tags. Everything printed inside.</h1>
<p class="lede">Every piece we make is completely tagless. It isn't a special line. It's the rule for all our clothes.</p></div>
<div class="pic">{img('inside-print', 'Size and care symbols printed directly on the inside of a shirt neck, no sewn tag', lazy=False)}</div></section>
<section class="sec"><div class="split"><div><h2>What's printed inside</h2><p class="sub" style="margin-bottom:18px">One small, soft print sits where a tag used to be, with everything the law and you need:</p>
<div class="label"><b>M</b>CLASSIC FIT · UNISEX<br>100% ONE FIBER · REMAKE ME<br>MACHINE WASH COLD · HANG OR TUMBLE LOW<br>DO NOT BLEACH · DO NOT IRON PRINT<br>STYLE / LOT · COUNTRY OF ORIGIN · RETURN CODE</div></div>
<div><h2>Scan it to send it back</h2><p class="sub">The return code that used to live on a tag is printed inside too. When a piece wears out, scan it, mail it back, and it becomes new thread. The print is made from the same fiber family as the garment, so it recycles with it.</p></div></div></section>
<section class="sec"><h2>Our rules</h2><div class="cards">
<div class="card"><h3>No sewn-in labels</h3><p>No care labels, size tabs or brand labels stitched into any seam.</p></div>
<div class="card"><h3>No scratchy tags</h3><p>Nothing to cut out and no sharp stub left behind.</p></div>
<div class="card"><h3>No raised prints</h3><p>Thin, flexible prints pressed into the fabric, so you can't feel an edge.</p></div>
<div class="card"><h3>No unnecessary branding</h3><p>No logos on waistbands or chests unless it's a graphic you chose.</p></div>
<div class="card"><h3>Made to last</h3><p>The inside print stays readable for the life of the garment.</p></div>
<div class="card"><h3>Everything required</h3><p>Size, fit, fiber, care, origin, lot and return code in one place.</p></div></div></section>
<section class="sec"><div class="split"><div class="pic">{img('seams', 'Macro photo of a smooth flat-bonded seam on stretch fabric')}</div>
<div><h2>Flat seams too</h2><p class="sub">Tagless is half of it. Seams are bonded flat or knit seamless, so there are no ridges at the sides, shoulders or waistband, and hems are cut and sealed instead of folded over. Nothing digs in, day or night.</p></div></div></section>''')

# ---- Custom printing
page('custom/', 'Custom printing', 'Custom printed Clothworks stretch tees for teams, events, artists and groups. Color is dyed into the fiber, so prints stay soft and the shirt can still be remade. Opening later.', f'''
<section class="hero"><div><h1>Your design, dyed in.</h1>
<p class="lede">We'll print your artwork on our stretch tees by dyeing the color right into the fiber. No plastic ink layer, nothing to crack, and the shirt can still be remade into new thread.</p></div>
<div class="pic">{img('custom-print', 'A printer printing a colorful design on a white stretch T-shirt', lazy=False)}</div></section>
<section class="sec"><h2>Who it's for</h2><div class="cards">
<div class="card"><h3>Teams and clubs</h3><p>Shirts that move with you, for practice, games and fans.</p></div>
<div class="card"><h3>Events</h3><p>Races, reunions, festivals and fundraisers.</p></div>
<div class="card"><h3>Artists and creators</h3><p>Small runs of your own art on a shirt worth wearing.</p></div>
<div class="card"><h3>Schools and groups</h3><p>Classes, crews, choirs and volunteers.</p></div></div></section>
<section class="sec"><div class="split"><div class="pic">{img('custom-examples', 'Six custom printed stretch tees in different colors and designs')}</div>
<div><h2>How it will work</h2><div class="cards" style="grid-template-columns:1fr">
<div class="card"><h3>1. Send your art</h3><p>Upload a design or describe one and we'll help shape it.</p></div>
<div class="card"><h3>2. Pick shirts and fits</h3><p>Mix sizes and fits in one order, XS to 4XL.</p></div>
<div class="card"><h3>3. We print and finish</h3><p>Color dyed into the fabric outside, your sizing printed inside. No tags.</p></div></div></div></div></section>
<section class="sec"><div class="split"><div><h2>Print quality</h2><ul class="ticks"><li>Full color and fine detail, pocket size to all-over</li><li>Stays as soft and stretchy as the shirt</li><li>Won't crack, peel or fade in the wash</li><li>Single shirts to large runs</li></ul></div>
<div class="pic">{img('graphic-tee', 'White stretch tee with a vivid abstract ribbon print', 1024, 1024)}</div></div></section>
<p class="note">Custom printing opens after our first collection. It isn't available yet.</p>''')

BONUS_DIAGRAM = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "paywell-gen", "bonus_diagram.html")).read()
# ---- Fair pay
page('fair-pay/', 'Fair pay and Bitcoin basics', 'How Clothworks pays its team: part-time roles, a guaranteed wage, daily Bitcoin bonuses and no tipping. Plus Bitcoin basics: fees, price changes, taxes and wallet safety.', '''
<section class="hero" style="grid-template-columns:1fr"><div><h1>Fair pay. No tipping.</h1><p class="lede" style="max-width:720px">How we pay the people who make and deliver our clothes, and what everyone on our team should know about Bitcoin.</p></div></section>
<section class="sec prose"><h2 style="margin-top:0">Our pay policy</h2><ul class="ticks">
<li>All our roles are part-time and paid by the hour. Work as much or as little as you want, up to 39 hours a week, and take days off whenever you want.</li>
<li>Every team member earns a guaranteed wage that meets or beats every wage law where they work.</li>
<li>On top of that, every team member gets a Bitcoin bonus every day, paid out automatically, based on performance.</li>
<li>Team members get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</li>
<li>We don't ask for tips and our team doesn't accept them. You'll never see a tipping prompt from us.</li>
<li>Bonuses are paid by us, never by customers.</li></ul>
<h2>How bonuses are worked out</h2><p>Everyone gets a bonus every day, paid out automatically. Its size comes from what customers and teammates say about someone's work, and from their tier. There are three tiers.</p>
''' + BONUS_DIAGRAM + '''
<h2>How customers say thank you</h2><p>After an order, a fitting or a custom print job, you may get a private link by receipt, QR code, text or email to rate your experience. No app and no account are needed, and rating never costs you anything.</p>
<ul><li>Great ratings raise that team member's daily bonus.</li><li>A verified poor rating may lower a pending bonus that hasn't been earned yet, only where the law allows.</li><li>No rating means no change at all.</li><li>Guaranteed wages, pay already earned and money already in someone's wallet are never reduced.</li></ul>
<h2>Fair to our team</h2><p>Every team member can see each rating that affects them and can dispute it. Disputes are reviewed by a person. We check ratings for fraud, duplicates and abuse, and ratings that fail those checks don't count.</p>
<h2>Dollars first</h2><p>Our team pay tools always show Bitcoin balances in U.S. dollars first, so you can see what your money buys today. The Bitcoin amount and exchange rate are extra detail. The goal is clear purchasing power, not speculation.</p></section>
<section class="sec prose"><h2 style="margin-top:0">Bitcoin basics for our team</h2><p>Bitcoin is digital money you can hold yourself.</p>
<div class="cards" style="margin:20px 0"><div class="card"><h3>Hold it</h3><p>Keep it in a wallet app, no bank account needed.</p></div><div class="card"><h3>Send it</h3><p>Move it to another wallet you own, or to someone else.</p></div><div class="card"><h3>Spend it</h3><p>Some stores and services accept Bitcoin directly.</p></div><div class="card"><h3>Convert it</h3><p>Supported exchanges and apps can turn it into dollars.</p></div></div>
<h2>Things to know</h2><ul>
<li><b>Fees.</b> Sending Bitcoin or converting it to dollars usually costs a fee. Check it before you confirm.</li>
<li><b>Price changes.</b> Bitcoin's dollar value goes up and down, sometimes a lot in a day. If you need a set amount for bills, consider converting what you need.</li>
<li><b>Taxes.</b> Bonuses are taxable pay, and selling or spending Bitcoin later can create a gain or loss. Keep your records.</li>
<li><b>Wallet security.</b> Use a strong passcode and every security option your wallet offers. We'll never ask for your passcode or keys.</li>
<li><b>Recovery phrase.</b> Your wallet gives you a list of words. Anyone with them can take your Bitcoin, and without them a lost phone can mean lost money. Write them down, keep them private and safe, and never type them into a website.</li></ul>
<p>This page is general information, not financial or tax advice.</p></section>''')

# ---- patch existing pages: nav, footer, tag copy, home teaser, fabric section
for root, _, files in os.walk(SITE):
    for f in files:
        if not f.endswith('.html'): continue
        p = os.path.join(root, f); s = open(p).read(); o = s
        s = re.sub(r'<header><a class="brand" href="/">Clothworks</a><nav>.*?</nav></header>', NAV, s)
        s = s.replace('<footer>Clothworks <span aria-hidden="true">·</span> <a href="/careers/">Careers</a></footer>', FOOT)
        s = s.replace("Fabric, sewing thread, waistband, drawcord and tag are all one fiber.", "Fabric, sewing thread, waistband, drawcord and the print inside are all one fiber.")
        s = s.replace("Each piece has a small tag that knows what it's made of. Scan it,", "Each piece has a small code printed inside, where a tag would be. Scan it,")
        if f == 'index.html' and root.rstrip('/').endswith('clothworks.ai') and 'id="everyday"' not in s:
            teaser = (f'<section class="sec" id="everyday"><div class="split"><div class="pic">{img("hero", "Folded stretch tees, underwear shorts and shorts in several colors")}</div>'
                      '<div><h2>Everyday stretch</h2><p class="sub">Underwear shorts, everyday shorts, stretch tees and graphic tees in a silky four-way stretch knit. Unisex, XS to 4XL, and completely tagless.</p>'
                      '<div class="btns"><a class="btn" href="/everyday/">See the line</a><a class="btn ghost" href="/custom/">Custom printing</a></div></div></div></section>'
                      f'<section class="sec" id="tagless"><div class="split"><div><h2>No tags. Ever.</h2><p class="sub">There are no sewn-in labels or scratchy tags on anything we make. Size, care and your return code are printed softly inside.</p><a class="btn ghost" href="/tagless/">Our tagless standard</a></div>'
                      f'<div class="pic">{img("inside-print", "Size and care printed on the inside of a shirt neck")}</div></div></section>')
            s = s.replace('<section class="sec" id="remade">', teaser + '<section class="sec" id="remade">', 1)
        if root.endswith('fabric') and 'id="stretch"' not in s:
            add = (f'<section class="sec" id="stretch"><div class="split"><div><h2>Four-way stretch, one fiber</h2><p class="sub">For the Everyday stretch line we knit a fine, silky fabric that stretches in every direction and springs back. The stretch comes from the knit and a springy yarn in the same fiber family, not spandex, so it stays one material and can be remade.</p>'
                   '<ul class="ticks"><li>Silky smooth and cool to the touch</li><li>Breathable and quick-drying</li><li>Holds its shape wash after wash</li><li>Color built into the fiber</li></ul></div>'
                   f'<div class="pic">{img("stretch", "Hands stretching smooth indigo knit fabric in four directions")}</div></div></section>'
                   f'<section class="sec"><div class="split"><div class="pic">{img("knitting", "Circular knitting machine making stretch fabric")}</div><div><h2>Made in our own mill</h2><p class="sub">We plan to knit and finish our fabric ourselves, so we control how it feels, breathes and lasts.</p></div></div></section>'
                   f'<section class="sec"><div class="split"><div><h2>Fabric for makers</h2><p class="sub">Later, we plan to offer our stretch knits by the roll to designers, small workshops, dancewear and activewear makers and schools, in a wide range of colors. Fabric orders aren\'t open yet.</p></div>'
                   f'<div class="pic">{img("swatches", "Fan of colorful stretch fabric swatches")}</div></div></section>')
            s = s.replace('<p class="note">', add + '<p class="note">', 1)
        if s != o: open(p, 'w').write(s)

pages = ['', 'everyday/', 'tagless/', 'custom/', 'fabric/', 'fair-pay/', 'careers/', 'privacy/']
open(os.path.join(SITE, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{D}/{p}</loc></url>' for p in pages) + '</urlset>\n')
llms = open(os.path.join(SITE, 'llms.txt')).read()
if 'Everyday stretch' not in llms:
    llms += '- [Everyday stretch](https://clothworks.ai/everyday/): tagless unisex underwear shorts, shorts, stretch tees, graphic tees\n- [Tagless standard](https://clothworks.ai/tagless/)\n- [Custom printing](https://clothworks.ai/custom/)\n- [Fair pay](https://clothworks.ai/fair-pay/)\n- [Careers](https://clothworks.ai/careers/)\n'
    open(os.path.join(SITE, 'llms.txt'), 'w').write(llms)
print('done')

# Keep the shared visitor welcome on the homepage after every rebuild.
import subprocess as _sp, sys as _sys, pathlib as _pl
_sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
