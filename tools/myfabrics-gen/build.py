#!/usr/bin/env python3
"""Builds domain-sites/myfabrics.ai. Edit here, re-run, push main. All internal links are relative
so the site also works on the preview path atom-domain-sites.pages.dev/myfabrics.ai/."""
import os, html, json
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'domain-sites', 'myfabrics.ai')
DOMAIN = 'https://myfabrics.ai'
NAME = 'MyFabrics'

LOGO = ('<svg class="logo" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="11" fill="var(--ink)"/>'
        '<path d="M9 28c0-9 3.5-14 6-14s4 5 5 9c1-4 2.5-9 5-9s6 5 6 14" fill="none" stroke="var(--coral)" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M8 32.5h24" stroke="var(--paper)" stroke-width="1.6" stroke-linecap="round" opacity=".55"/></svg>')
FAV = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Crect width='40' height='40' rx='11' fill='%23202466'/%3E"
       "%3Cpath d='M9 28c0-9 3.5-14 6-14s4 5 5 9c1-4 2.5-9 5-9s6 5 6 14' fill='none' stroke='%23ff6b57' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")

CSS = r"""*{box-sizing:border-box}
:root{--paper:#fbf8f3;--bg:#fbf8f3;--fg:#17183a;--mut:#555872;--card:#ffffff;--line:#e6e1d8;--ink:#202466;--coral:#ff6b57;--sage:#7c9a7e;--sun:#f5b83d;--soft:#f1ece3;--btn:#202466;--btni:#ffffff}
@media (prefers-color-scheme:dark){:root{--bg:#0f1024;--fg:#f2efe9;--mut:#a9abc4;--card:#17183a;--line:#2a2c52;--ink:#3a3fa8;--soft:#1b1d42;--btn:#ff6b57;--btni:#12132b}}
html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-font-smoothing:antialiased}
img{max-width:100%;height:auto;display:block}a{color:inherit}.wrap{max-width:1160px;margin:0 auto;padding:0 20px}
.skip{position:absolute;left:-9999px}.skip:focus{left:16px;top:12px;background:var(--card);padding:10px 16px;border-radius:999px;z-index:9}
header.top{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:14px;min-height:68px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;font-weight:800;font-size:21px;letter-spacing:-.02em}.logo{width:36px;height:36px;flex:none}
.brand b{color:var(--coral);font-weight:800}
nav{display:flex;gap:4px;flex-wrap:wrap}nav a{text-decoration:none;color:var(--mut);font-size:15.5px;padding:10px 14px;border-radius:999px;min-height:44px;display:inline-flex;align-items:center}
nav a:hover,nav a[aria-current=page]{color:var(--fg);background:var(--soft)}
a:focus-visible,button:focus-visible{outline:3px solid var(--coral);outline-offset:2px}
.hero{display:grid;grid-template-columns:1fr 1.15fr;gap:40px;align-items:center;padding-top:56px;padding-bottom:64px}
.eyebrow{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--coral);margin:0 0 14px}
h1{font-size:clamp(40px,6vw,72px);line-height:1.02;letter-spacing:-.035em;margin:0 0 18px}
h1 em,h2 em{font-style:normal;color:var(--coral)}
.lede{font-size:20px;color:var(--mut);max-width:540px;margin:0 0 28px}
.btns{display:flex;gap:12px;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;min-height:48px;padding:12px 26px;border-radius:999px;background:var(--btn);color:var(--btni);text-decoration:none;font-weight:650;border:1.5px solid var(--btn)}
.btn.ghost{background:transparent;color:var(--fg);border-color:var(--line)}
.pic{border-radius:28px;overflow:hidden;background:var(--soft)}.pic img{width:100%;height:100%;object-fit:cover}
.status{display:flex;gap:12px;align-items:flex-start;background:var(--card);border:1px solid var(--line);border-radius:20px;padding:16px 20px;margin:0 0 8px;font-size:16px;color:var(--mut)}
.status::before{content:"";flex:none;width:10px;height:10px;margin-top:8px;border-radius:50%;background:var(--sun);box-shadow:0 0 0 5px color-mix(in srgb,var(--sun) 25%,transparent)}
.sec{padding:72px 0;border-top:1px solid var(--line)}
h2{font-size:clamp(30px,4vw,46px);letter-spacing:-.03em;line-height:1.08;margin:0 0 14px}
h3{font-size:21px;margin:0 0 6px;letter-spacing:-.01em}
p.sub{color:var(--mut);max-width:680px;margin:0 0 36px;font-size:18.5px}
.grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.item{background:var(--card);border:1px solid var(--line);border-radius:24px;overflow:hidden;display:flex;flex-direction:column;text-decoration:none}
.item .pic{border-radius:0;aspect-ratio:1/1}.item.wide .pic{aspect-ratio:3/2}.item .t{padding:20px 22px 24px}.item p{margin:0;color:var(--mut)}
.k{margin:0 0 6px;font-size:12.5px;font-weight:700;color:var(--coral);text-transform:uppercase;letter-spacing:.11em}
.split{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:center}.split.rev .pic{order:2}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:22px}.card p{margin:0;color:var(--mut)}
.card .n{display:inline-grid;place-items:center;width:34px;height:34px;border-radius:999px;background:var(--soft);color:var(--coral);font-weight:800;margin-bottom:10px}
ul.ticks{list-style:none;padding:0;margin:0 0 24px;display:grid;gap:10px}ul.ticks li{padding-left:30px;position:relative}
ul.ticks li::before{content:"";position:absolute;left:0;top:7px;width:18px;height:18px;border-radius:50%;background:var(--sage);-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Ccircle cx='10' cy='10' r='10'/%3E%3C/svg%3E");}
ul.ticks li::after{content:"";position:absolute;left:5px;top:12px;width:8px;height:4px;border:2px solid #fff;border-top:0;border-right:0;transform:rotate(-45deg)}
.spec{width:100%;border-collapse:collapse;font-size:16px;background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden}
.spec th,.spec td{text-align:left;padding:13px 18px;border-bottom:1px solid var(--line);vertical-align:top}.spec th{width:36%;color:var(--mut);font-weight:600}.spec tr:last-child th,.spec tr:last-child td{border-bottom:0}
.label{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--soft);border:1.5px dashed var(--line);border-radius:20px;padding:22px;font-size:14.5px;line-height:1.7;color:var(--mut)}
.label b{color:var(--fg);font-size:28px;display:block;line-height:1;margin-bottom:8px}
.pills{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 0}.pills span{font-size:13.5px;padding:5px 12px;border-radius:999px;background:var(--soft);color:var(--mut)}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 12px}.chip{width:22px;height:22px;border-radius:50%;border:1px solid #8885}
.prose{max-width:760px}.prose h2{font-size:30px;margin-top:44px}.prose p,.prose li{color:var(--mut)}.prose li{margin-bottom:6px}
.callout{background:var(--ink);color:#fff;border-radius:28px;padding:40px}.callout p{color:#dfe0f5}.callout h2{color:#fff}
.pagehead{padding-top:56px;padding-bottom:36px}.pagehead p{font-size:20px;color:var(--mut);max-width:700px;margin:0}
footer{border-top:1px solid var(--line);padding:28px 0 44px;color:var(--mut);font-size:15px}footer .wrap{display:flex;gap:18px;flex-wrap:wrap;align-items:center}footer a{text-decoration:none;padding:10px 0}
@media (max-width:960px){.grid4{grid-template-columns:repeat(2,1fr)}.grid3{grid-template-columns:1fr 1fr}}
@media (max-width:760px){.hero,.split{grid-template-columns:1fr;gap:26px;padding-top:28px}.split.rev .pic{order:0}.grid2,.grid3{grid-template-columns:1fr}.sec{padding:52px 0}nav{width:100%;overflow-x:auto;flex-wrap:nowrap;margin:0 -6px 6px}nav a{padding:8px 12px;white-space:nowrap}.callout{padding:28px 22px}.spec th{width:42%}}
@media (max-width:560px){.grid4{grid-template-columns:1fr}}
"""

NAV = [('', 'Home'), ('collections/', 'Collections'), ('tagless/', 'Tagless'), ('fabric/', 'Fabric'), ('custom/', 'Custom printing')]

def page(path, title, desc, body, jsonld=None, extra_head=''):
    depth = path.count('/')
    rel = '../' * depth
    url = DOMAIN + '/' + path
    full_title = f'{NAME} | {title}' if path == '' else f'{title} | {NAME}'
    nav = ''.join(f'<a href="{rel}{p}"' + (' aria-current="page"' if p == path else '') + f'>{n}</a>' for p, n in NAV)
    ld = f'<script type="application/ld+json">{json.dumps(jsonld)}</script>' if jsonld else ''
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{html.escape(full_title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{DOMAIN}/img/og.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(full_title)}"><meta name="twitter:description" content="{html.escape(desc)}"><meta name="twitter:image" content="{DOMAIN}/img/og.jpg">
<meta name="theme-color" content="#fbf8f3" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#0f1024" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{FAV}">
<style>{CSS}</style>{extra_head}{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><a class="brand" href="{rel or './'}">{LOGO}<span>My<b>Fabrics</b></span></a><nav aria-label="Main">{nav}</nav></div></header>
<main id="main">
{body.replace('{rel}', rel)}
</main>
<footer><div class="wrap"><span>&copy; {NAME}</span><span class="views" hidden><span id="pv"></span> views</span><a href="{rel}fair-pay/">Fair pay</a><a href="{rel}careers/">Careers</a><a href="{rel}privacy/">Privacy</a></div></footer>
<script src="{rel}counter.js" defer></script>
</body>
</html>
'''
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(doc)
    return doc

def img(name, alt, w=1200, h=1200, eager=False):
    return f'<img src="{{rel}}img/{name}.webp" alt="{html.escape(alt)}" width="{w}" height="{h}"' + ('' if eager else ' loading="lazy"') + ' decoding="async">'

STATUS = '<p class="status">We are developing our first fabrics and our first collection now. Nothing is available to order yet. Everything shown here is the product we are building toward.</p>'

PRODUCTS = [
    ('underwear', 'underwear-indigo', 'Stretch Underwear Shorts', 'Unisex · everyday base layer',
     'A smooth, second-skin short for every body. Bonded flat seams, a soft wide waistband with nothing printed or woven on the outside, and cut-and-sealed leg openings that never roll or dig.',
     ['Brief-length and trunk-length', 'Contour and relaxed pouch options', 'Bonded, seam-free sides', 'XS to 4XL'], ['#202466', '#3b3c44', '#7c9a7e', '#c9a28a']),
    ('shorts', 'shorts', 'Everyday Shorts', 'Unisex · walk, work, train',
     'Light, quick-drying stretch shorts that look neat in town and move like training gear. A flat waistband with a hidden drawcord, bonded pocket edges and no bulky inside seams.',
     ['5", 7" and 9" inseams', 'Slim and relaxed fits', 'Hidden zip pocket', 'XS to 4XL'], ['#5f6b3d', '#202466', '#2b2b30', '#c46a4d']),
    ('tee', 'tee', 'Premium Stretch Tee', 'Unisex · the everyday shirt',
     'A silky, breathable crew neck with real drape. Four-way stretch keeps its shape through the day, and the neckline and sides are bonded flat so there is nothing to rub.',
     ['Classic, relaxed and fitted cuts', 'Crew and V neck', 'Short and long sleeve', 'XS to 4XL'], ['#7c9a7e', '#202466', '#b8574a', '#f4f1ea']),
    ('graphic', 'graphic-tee', 'Printed Graphic Tees', 'Unisex · art you can wear',
     'Our premium stretch tee, printed with soft, flexible inks that move with the fabric instead of cracking on top of it. Rotating artist collections, always tagless inside.',
     ['Soft-hand stretch inks', 'Print stays flexible wash after wash', 'Seasonal artist drops', 'XS to 4XL'], ['#f4f1ea', '#202466', '#f5b83d', '#2b2b30']),
]

def chips(cs): return '<div class="chips">' + ''.join(f'<span class="chip" style="background:{c}"></span>' for c in cs) + '</div>'

# ---------- HOME ----------
prod_cards = ''.join(f'''<a class="item" href="{{rel}}collections/#{pid}"><div class="pic">{img(im, t)}</div><div class="t"><p class="k">{k}</p><h3>{t}</h3><p>{d.split('. ')[0]}.</p></div></a>''' for pid, im, t, k, d, _, _ in PRODUCTS)
home = f'''
<section class="wrap hero">
<div>
<p class="eyebrow">Fabric mill · everyday clothing · custom printing</p>
<h1>Smooth inside. <em>Nothing to scratch.</em></h1>
<p class="lede">We make our own silky four-way stretch fabric and turn it into everyday underwear shorts, shorts and T-shirts for every body. Every piece is completely tagless: sizing and care are printed softly on the inside.</p>
<div class="btns"><a class="btn" href="{{rel}}collections/">See the collections</a><a class="btn ghost" href="{{rel}}tagless/">Our tagless standard</a></div>
</div>
<div class="pic" style="aspect-ratio:3/2">{img('hero', 'Folded stretch T-shirts, underwear shorts and everyday shorts in indigo, sage, clay and white', 1200, 800, True)}</div>
</section>
<div class="wrap">{STATUS}</div>

<section class="sec"><div class="wrap">
<h2>Four everyday pieces. <em>One fabric family.</em></h2>
<p class="sub">Every piece is cut from fabric we knit ourselves, built with flat or seamless construction, and offered in gender-inclusive sizes and fits.</p>
<div class="grid4">{prod_cards}</div>
</div></section>

<section class="sec"><div class="wrap split">
<div class="pic" style="aspect-ratio:3/2">{img('inside-print', 'Inside of a shirt neck with size and care symbols printed directly on the fabric, no sewn tag', 1200, 800)}</div>
<div>
<p class="k">The tagless standard</p>
<h2>No tags. No labels. <em>Ever.</em></h2>
<p class="sub">There are no sewn-in labels, scratchy tags or raised logos anywhere on our clothes. Size, fabric content, care and origin are printed directly on the inside in soft, flexible ink that you cannot feel.</p>
<a class="btn ghost" href="{{rel}}tagless/">How it works</a>
</div>
</div></section>

<section class="sec"><div class="wrap split rev">
<div class="pic" style="aspect-ratio:3/2">{img('stretch', 'Hands stretching smooth indigo knit fabric in four directions', 1200, 800)}</div>
<div>
<p class="k">Our fabric</p>
<h2>Silky, breathable, <em>four-way stretch.</em></h2>
<ul class="ticks"><li>Nylon and elastane blends, knit in our own mill</li><li>Stretches in every direction and springs back</li><li>Breathes, wicks and dries fast</li><li>Smooth enough to forget you are wearing it, tough enough to last for years</li></ul>
<a class="btn ghost" href="{{rel}}fabric/">Explore the fabric</a>
</div>
</div></section>

<section class="sec"><div class="wrap split">
<div class="pic" style="aspect-ratio:3/2">{img('custom-examples', 'Six stretch T-shirts in different colors, each with a different custom printed design', 1200, 800)}</div>
<div>
<p class="k">Custom printing</p>
<h2>Your design, <em>on our best shirt.</em></h2>
<p class="sub">Teams, clubs, events, artists and families will be able to print their own designs on our premium stretch tees, with the same soft inks and the same tagless inside.</p>
<a class="btn ghost" href="{{rel}}custom/">Custom printing</a>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="pic" style="aspect-ratio:2/1;margin-bottom:28px">{img('people', 'Four friends of different genders, ages and sizes laughing on a rooftop in colorful stretch tees and shorts', 1200, 800)}</div>
<h2>Made for every body.</h2>
<p class="sub">Our clothes are designed unisex first, then offered in several fits so everyone can find the cut that feels right: slim, classic or relaxed, from XS to 4XL.</p>
</div></section>
'''
page('', 'Tagless everyday clothing in silky stretch fabric', 'MyFabrics knits silky four-way stretch nylon-elastane fabric and makes completely tagless everyday underwear shorts, shorts, T-shirts and custom printed apparel. In development.', home,
     {"@context": "https://schema.org", "@type": "Organization", "name": NAME, "url": DOMAIN + "/", "logo": DOMAIN + "/img/logo.png", "description": "Fabric mill, tagless everyday clothing and custom printed apparel."})

# ---------- COLLECTIONS ----------
sections = ''
for i, (pid, im, t, k, d, feats, cs) in enumerate(PRODUCTS):
    extra = ''
    if pid == 'underwear':
        extra = f'<div class="pic" style="aspect-ratio:1/1;margin-top:18px;max-width:260px">{img("underwear-charcoal", "Charcoal stretch underwear shorts with bonded seam-free sides")}</div>'
    sections += f'''<section class="sec" id="{pid}"><div class="wrap split{' rev' if i % 2 else ''}">
<div class="pic" style="aspect-ratio:1/1">{img(im, t + ' product photo')}</div>
<div><p class="k">{k}</p><h2>{t}</h2>{chips(cs)}<p class="sub" style="margin-bottom:22px">{d}</p>
<ul class="ticks">{''.join(f'<li>{f}</li>' for f in feats)}<li>Tagless: size and care printed inside</li></ul>{extra}</div>
</div></section>'''
coll = f'''<section class="wrap pagehead"><p class="eyebrow">Collections</p><h1>Everyday clothes, <em>nothing to scratch.</em></h1>
<p>Four core pieces, each made from our own stretch fabric, built with flat or seamless construction and sized for every body.</p></section>
<div class="wrap">{STATUS}</div>
{sections}
<section class="sec"><div class="wrap">
<h2>Fits for everyone</h2>
<p class="sub">We start every pattern unisex, then grade it into several fits and a wide size range. You choose by how you like clothes to feel, not by a label.</p>
<div class="cards">
<div class="card"><h3>Slim</h3><p>Close to the body without squeezing. Four-way stretch does the work.</p></div>
<div class="card"><h3>Classic</h3><p>Our everyday cut: clean lines with easy room through the chest and seat.</p></div>
<div class="card"><h3>Relaxed</h3><p>Extra room and drape, still neat. Never boxy or sloppy.</p></div>
<div class="card"><h3>XS to 4XL</h3><p>Every piece, every fit, every color, across the full size range.</p></div>
</div></div></section>'''
page('collections/', 'Collections', 'Unisex stretch underwear shorts, everyday shorts, premium stretch T-shirts and printed graphic tees. Tagless, flat-seamed, XS to 4XL. In development.', coll)

# ---------- TAGLESS ----------
tagless = f'''<section class="wrap pagehead"><p class="eyebrow">Our tagless standard</p><h1>Everything you need to know, <em>printed inside.</em></h1>
<p>Every piece of clothing we make is completely tagless. It is not an option or a special line. It is the rule.</p></section>
<section class="sec" style="border-top:0;padding-top:12px"><div class="wrap split">
<div class="pic" style="aspect-ratio:3/2">{img('inside-print', 'Size and care information printed directly on the inside of the fabric', 1200, 800, True)}</div>
<div><h2>What is printed inside</h2>
<p class="sub" style="margin-bottom:18px">One small, soft print sits where a tag used to be. It holds everything the law and you need:</p>
<div class="label"><b>M</b>CLASSIC FIT · UNISEX<br>78% NYLON · 22% ELASTANE<br>MACHINE WASH COLD · HANG OR TUMBLE LOW<br>DO NOT BLEACH · DO NOT IRON PRINT<br>STYLE / LOT NUMBER · COUNTRY OF ORIGIN</div>
</div></div></section>
<section class="sec"><div class="wrap">
<h2>Our rules</h2>
<div class="cards">
<div class="card"><span class="n">1</span><h3>No sewn-in labels</h3><p>No care labels, size tabs or brand labels stitched into any seam.</p></div>
<div class="card"><span class="n">2</span><h3>No scratchy tags</h3><p>Nothing to cut out, nothing that leaves a sharp stub behind.</p></div>
<div class="card"><span class="n">3</span><h3>No raised prints</h3><p>Inside prints use thin, flexible ink pressed into the fabric so you cannot feel an edge.</p></div>
<div class="card"><span class="n">4</span><h3>No unnecessary branding</h3><p>No logos on waistbands or chests unless it is a graphic you chose.</p></div>
<div class="card"><span class="n">5</span><h3>Built to last</h3><p>The inside print is tested to stay readable for the life of the garment.</p></div>
<div class="card"><span class="n">6</span><h3>Everything required</h3><p>Size, fit, fiber content, care, origin and lot number, all in one place.</p></div>
</div></div></section>
<section class="sec"><div class="wrap split rev">
<div class="pic" style="aspect-ratio:3/2">{img('seams', 'Macro photo of a smooth flat-bonded seam on sage green stretch fabric', 1200, 800)}</div>
<div><p class="k">Flat and seamless</p><h2>Nothing rubs, <em>anywhere.</em></h2>
<p class="sub">Tagless is half the story. Our seams are bonded flat or knit seamless, so there are no ridges at the sides, shoulders or waistband. Leg openings and hems are cut and sealed instead of folded over.</p></div>
</div></section>
<section class="sec"><div class="wrap"><div class="callout"><h2>For sensitive skin and busy days</h2><p>People with sensitive skin, people who feel every seam, kids, athletes and anyone who has ever cut a tag out of a new shirt: we built these clothes for you.</p></div></div></section>'''
page('tagless/', 'Our tagless standard', 'Every MyFabrics garment is completely tagless. Size, care and fabric content are printed softly on the inside. No sewn labels, scratchy tags or raised prints.', tagless)

# ---------- FABRIC ----------
fabric = f'''<section class="wrap pagehead"><p class="eyebrow">Fabric</p><h1>We make the fabric <em>first.</em></h1>
<p>Our clothes start as yarn. We knit our own nylon and elastane stretch fabrics so we control how they feel, breathe, stretch and last.</p></section>
<section class="sec" style="border-top:0;padding-top:12px"><div class="wrap"><div class="pic" style="aspect-ratio:2/1">{img('fabric-rolls', 'Rows of colorful stretch fabric rolls in a bright textile mill', 1200, 800, True)}</div></div></section>
<section class="sec"><div class="wrap split">
<div><h2>What our fabric does</h2>
<ul class="ticks"><li><b>Four-way stretch.</b> Stretches across, along and on the bias, then recovers its shape.</li><li><b>Silky smooth.</b> Fine-gauge knit with a soft, cool hand and a gentle sheen.</li><li><b>Breathable.</b> Open micro-structure lets air and moisture move through.</li><li><b>Quick-drying.</b> Synthetic fibers shed water instead of holding it.</li><li><b>Durable.</b> Resists pilling, holds color and survives years of washing.</li><li><b>Comfortable.</b> No itch, no cling, no bunching.</li></ul></div>
<div class="pic" style="aspect-ratio:3/2">{img('stretch', 'Hands stretching silky indigo fabric to show four-way stretch', 1200, 800)}</div>
</div></section>
<section class="sec"><div class="wrap split rev">
<div class="pic" style="aspect-ratio:3/2">{img('knitting', 'Circular knitting machine producing charcoal stretch fabric from nylon and elastane yarn', 1200, 800)}</div>
<div><h2>Our fabric family</h2><p class="sub" style="margin-bottom:20px">Three knits cover everything we make. Exact blends are still being tuned in testing.</p>
<table class="spec"><tr><th>Second Skin</th><td>Light jersey, nylon with about 20 to 25% elastane. Underwear shorts.</td></tr><tr><th>Everyday Jersey</th><td>Medium jersey, nylon with about 12 to 18% elastane. T-shirts and graphic tees.</td></tr><tr><th>Move Weave</th><td>Light stretch woven, nylon with about 8 to 12% elastane. Everyday shorts.</td></tr><tr><th>Stretch</th><td>Four-way on all three</td></tr><tr><th>Finish</th><td>Silky, quick-dry, breathable</td></tr></table></div>
</div></section>
<section class="sec"><div class="wrap split">
<div><p class="k">Fabric for makers</p><h2>Synthetic stretch fabric <em>by the roll.</em></h2>
<p class="sub">We plan to offer our stretch knits to designers, small workshops, dancewear and activewear makers and schools, in a wide range of colors. Fabric orders are not open yet.</p></div>
<div class="pic" style="aspect-ratio:3/2">{img('swatches', 'Fan of colorful silky stretch fabric swatches', 1200, 800)}</div>
</div></section>'''
page('fabric/', 'Fabric', 'MyFabrics knits its own silky nylon and elastane fabrics: four-way stretch, breathable, quick-drying and durable. Fabric for makers coming later.', fabric)

# ---------- CUSTOM ----------
custom = f'''<section class="wrap pagehead"><p class="eyebrow">Custom printing</p><h1>Your design, <em>soft to the touch.</em></h1>
<p>We will print your artwork on our premium stretch tees with flexible inks that move with the fabric. Same silky shirt, same tagless inside.</p></section>
<section class="sec" style="border-top:0;padding-top:12px"><div class="wrap"><div class="pic" style="aspect-ratio:2/1">{img('custom-print', 'Direct-to-garment printer printing a colorful design on a white stretch T-shirt', 1200, 800, True)}</div></div></section>
<section class="sec"><div class="wrap">
<h2>Who it is for</h2>
<div class="cards">
<div class="card"><h3>Teams and clubs</h3><p>Shirts that move with you, for practice, games and fans.</p></div>
<div class="card"><h3>Events</h3><p>Races, reunions, festivals and fundraisers.</p></div>
<div class="card"><h3>Artists and creators</h3><p>Small runs of your own art on a shirt worth wearing.</p></div>
<div class="card"><h3>Schools and groups</h3><p>Classes, crews, choirs and volunteers.</p></div>
</div></div></section>
<section class="sec"><div class="wrap split">
<div class="pic" style="aspect-ratio:3/2">{img('custom-examples', 'Six custom printed stretch tees in different colors and designs', 1200, 800)}</div>
<div><h2>How it will work</h2>
<div class="cards" style="grid-template-columns:1fr">
<div class="card"><span class="n">1</span><h3>Send your art</h3><p>Upload a design or describe one and we help shape it.</p></div>
<div class="card"><span class="n">2</span><h3>Pick shirts, colors and fits</h3><p>Mix sizes and fits in one order, XS to 4XL.</p></div>
<div class="card"><span class="n">3</span><h3>We print and finish</h3><p>Soft stretch inks on the outside, your sizing printed on the inside. No tags.</p></div>
</div></div>
</div></section>
<section class="sec"><div class="wrap split rev">
<div class="pic" style="aspect-ratio:1/1">{img('graphic-tee', 'White stretch tee with a vivid abstract ribbon graphic')}</div>
<div><h2>Print quality</h2><ul class="ticks"><li>Water-based, flexible inks that stretch instead of cracking</li><li>Full color, fine detail, any size from pocket to full front</li><li>Prints tested through many wash cycles</li><li>Single shirts to large runs</li></ul>
<p class="status">Custom printing opens after our first collection. Orders are not open yet.</p></div>
</div></section>'''
page('custom/', 'Custom printing', 'Custom printed apparel on MyFabrics premium stretch tees, with soft flexible inks and tagless insides. For teams, events, artists and groups. Opening later.', custom)

# ---------- FAIR PAY ----------
fair = '''<section class="wrap pagehead"><p class="eyebrow">Fair pay</p><h1>Fair pay. <em>No tipping.</em></h1>
<p>How we pay the people who make and deliver our clothes, and what everyone on our team should know about Bitcoin.</p></section>
<section class="sec" style="border-top:0;padding-top:12px"><div class="wrap prose">
<h2>Our pay policy</h2>
<ul class="ticks">
<li>Every team member earns a guaranteed livable wage that meets or beats every wage law where they work.</li>
<li>On top of that, team members can earn weekly bonuses paid in Bitcoin.</li>
<li>We do not ask for tips and our team does not accept them. You will never see a tipping prompt from us.</li>
<li>Bonuses are paid by us, never by customers.</li>
</ul>
<h2>How customers say thank you</h2>
<p>After an order, a fitting or a custom print job, you may get a private link by receipt, QR code, text or email to rate your experience. No app and no account are needed, and rating never costs you anything.</p>
<ul>
<li>Great ratings raise the bonus a team member can earn that week.</li>
<li>A verified poor rating may lower a pending bonus that has not been earned yet, only where the law allows.</li>
<li>No rating means no change at all.</li>
<li>Guaranteed wages, pay already earned and money already in someone's wallet are never reduced.</li>
</ul>
<h2>Fair to our team</h2>
<p>Every team member can see each rating that affects them and can dispute it. Disputes are reviewed by a person. We check ratings for fraud, duplicates and abuse, and ratings that fail those checks do not count.</p>
<h2>Dollars first</h2>
<p>Our team pay tools always show Bitcoin balances in U.S. dollars first, so you can see what your money buys today. The Bitcoin amount and exchange rate are shown as extra detail. We want people to understand their purchasing power, not to speculate.</p>
</div></section>
<section class="sec"><div class="wrap prose">
<h2 style="margin-top:0">Bitcoin basics for our team</h2>
<p>Bitcoin is digital money you can hold yourself. Here is what you can do with it, and what to watch out for.</p>
<div class="cards" style="margin:24px 0">
<div class="card"><h3>Hold it</h3><p>You can keep Bitcoin in a wallet app without a bank account.</p></div>
<div class="card"><h3>Send it</h3><p>You can move it to another wallet you own, or to someone else.</p></div>
<div class="card"><h3>Spend it</h3><p>Some stores and services accept Bitcoin directly.</p></div>
<div class="card"><h3>Convert it</h3><p>Supported exchanges and apps can turn it into dollars in your bank or on a card.</p></div>
</div>
<h2>Things to know</h2>
<ul>
<li><b>Fees.</b> Sending Bitcoin or converting it to dollars usually costs a fee. Check the fee before you confirm.</li>
<li><b>Price changes.</b> The dollar value of Bitcoin goes up and down, sometimes a lot in one day. If you need a set amount of dollars for bills, consider converting what you need.</li>
<li><b>Taxes.</b> Bonuses are taxable pay. Selling or spending Bitcoin later can also create a tax gain or loss. Keep your records.</li>
<li><b>Wallet security.</b> Use a strong device passcode and turn on every security option your wallet offers. Nobody from our team will ever ask for your passcode or keys.</li>
<li><b>Recovery phrase.</b> Your wallet gives you a list of words. Anyone with those words can take your Bitcoin, and without them a lost phone can mean lost money. Write them down, keep them somewhere safe and private, and never type them into a website or share them.</li>
</ul>
<p>This page is general information, not financial or tax advice.</p>
</div></section>'''
page('fair-pay/', 'Fair pay and Bitcoin basics', 'How MyFabrics pays its team: a guaranteed livable wage, weekly Bitcoin bonuses, no tipping. Plus Bitcoin basics: fees, price changes, taxes and wallet safety.', fair)

# ---------- CAREERS ----------
careers = '''<section class="wrap pagehead" style="max-width:720px"><p class="eyebrow">Careers</p><h1>Careers</h1>
<p>We’re always glad to hear from people who want to build with us: knitters, dyers, pattern makers, sewing and bonding technicians, printers, designers and more. Tell us what kind of work you’d like to do and how we can reach you.</p>
<p style="font-weight:650;color:var(--fg);margin-top:14px">Our team members can earn crypto bonuses.</p>
<p style="margin-top:10px;font-size:17px"><a href="{rel}fair-pay/">How we pay our team</a></p>
<div class="cr" style="padding:8px 0 48px;margin:0">
<form id="cr-form" novalidate>
<label for="cr-request">Your request</label>
<textarea id="cr-request" name="request" required maxlength="4000" placeholder="What work would you like to do with us? Add an email or phone number so we can reply."></textarea>
<div class="cr-hp" aria-hidden="true"><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></div>
<button type="submit">Send request</button>
<p id="cr-msg" class="cr-msg" role="status" aria-live="polite"></p>
</form></div></section>'''
page('careers/', 'Careers', 'Careers at MyFabrics. Send us a short request to work with us.', careers,
     extra_head='<link rel="stylesheet" href="careers.css"><script src="careers.js" defer></script>')

# ---------- PRIVACY ----------
priv = '''<section class="wrap pagehead prose"><p class="eyebrow">Privacy</p><h1>Privacy</h1>
<p>We keep this simple.</p>
<h2>What we collect</h2><p>This site has no accounts, no advertising and no tracking cookies. We do not use Google Analytics or any ad tracker. We count page views in a simple, anonymous way that does not identify you.</p>
<h2>Career requests</h2><p>If you send a request on our Careers page, we keep what you wrote so we can reply. We never sell or share it.</p>
<h2>Hosting</h2><p>This site is hosted on Cloudflare, which processes basic request data (such as IP address) to deliver pages and keep the site secure.</p>
</section>'''
page('privacy/', 'Privacy', 'MyFabrics privacy: no accounts, no ads, no tracking cookies. Hosted on Cloudflare.', priv)

# ---------- 404 + extras ----------
nf = page('_404/', 'Page not found', 'This page does not exist.', '<section class="wrap pagehead"><h1>Nothing here.</h1><p>That page does not exist. <a href="/">Go to the home page</a>.</p></section>')
nf = nf.replace('href="../', 'href="/').replace('src="../', 'src="/').replace('href="./"', 'href="/"')
open(os.path.join(OUT, '404.html'), 'w').write(nf.replace('<meta name="description"', '<meta name="robots" content="noindex"><meta name="description"'))
import shutil; shutil.rmtree(os.path.join(OUT, '_404'))
pages = ['', 'collections/', 'tagless/', 'fabric/', 'custom/', 'fair-pay/', 'careers/', 'privacy/']
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{DOMAIN}/{p}</loc></url>' for p in pages) + '</urlset>\n')
open(os.path.join(OUT, 'llms.txt'), 'w').write(f'''# {NAME}

> Fabric mill, everyday clothing and custom printed apparel. We knit silky four-way stretch nylon-elastane fabric and make completely tagless unisex underwear shorts, everyday shorts, premium stretch T-shirts and printed graphic tees (XS to 4XL, several fits). Sizing and care are printed inside; no sewn labels. In development, not yet available to order.

''' + ''.join(f'- [{n}]({DOMAIN}/{p})\n' for p, n in NAV + [('fair-pay/', 'Fair pay'), ('careers/', 'Careers'), ('privacy/', 'Privacy')]))
open(os.path.join(OUT, 'counter.js'), 'w').write("(function(){var el=document.getElementById('pv');if(!el)return;fetch('/api/count',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({path:location.pathname})}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){if(typeof d.count!=='number')return;el.textContent=d.count.toLocaleString();el.parentNode.hidden=false}).catch(function(){})})();\n")
print('built', OUT)
