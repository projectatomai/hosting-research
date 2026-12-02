# Builds domain-sites/clothworks.ai from this script. Edit here, re-run, commit.
import os, json
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'domain-sites', 'clothworks.ai')
D = 'https://clothworks.ai'
NAME = 'Clothworks'
TAG = 'Clothes you can live and sleep in'
DESC = 'Tailored everyday clothes soft enough to sleep in. Gray and black pants, shirts and slip-on shoes, made from thread and fabric we are developing ourselves.'
FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%2318181a'/%3E%3Cpath d='M8 11h16M8 16h16M8 21h16' stroke='%23d9d7d2' stroke-width='2.4' stroke-linecap='round'/%3E%3C/svg%3E"
CSS = """*{box-sizing:border-box}:root{--bg:#efeeeb;--fg:#18181a;--mut:#5d5c59;--card:#f7f6f4;--line:#dcdad5;--a:#18181a;--ai:#f7f6f4;--soft:#e4e2de}
@media (prefers-color-scheme:dark){:root{--bg:#111112;--fg:#efede8;--mut:#a3a19b;--card:#19191a;--line:#2a2a2b;--a:#efede8;--ai:#111112;--soft:#1f1f20}}
html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
img{max-width:100%;height:auto;display:block}.wrap{max-width:1120px;margin:0 auto;padding:0 20px}a{color:inherit}
header{display:flex;align-items:center;justify-content:space-between;padding:22px 0;gap:16px;flex-wrap:wrap}
.brand{font-weight:800;font-size:21px;letter-spacing:.14em;text-transform:uppercase;text-decoration:none}
nav{display:flex;gap:20px;flex-wrap:wrap}nav a{color:var(--mut);text-decoration:none;font-size:15px}nav a:hover{color:var(--fg)}
.hero{display:grid;grid-template-columns:1fr 1.2fr;gap:36px;align-items:center;padding:40px 0 64px}
h1{font-size:clamp(40px,6.2vw,74px);line-height:1.02;margin:0 0 18px;letter-spacing:-.035em}
.lede{font-size:20px;color:var(--mut);max-width:520px;margin:0 0 28px}
.btns{display:flex;gap:12px;flex-wrap:wrap}
.btn{display:inline-block;padding:13px 24px;border-radius:999px;background:var(--a);color:var(--ai);text-decoration:none;font-weight:600;border:1px solid var(--a)}
.btn.ghost{background:transparent;color:var(--fg);border-color:var(--line)}
.pic{border-radius:28px;overflow:hidden;background:var(--soft)}
h2{font-size:clamp(28px,4vw,42px);letter-spacing:-.025em;line-height:1.1;margin:0 0 12px}
.sec{padding:64px 0;border-top:1px solid var(--line)}p.sub{color:var(--mut);max-width:640px;margin:0 0 34px;font-size:18px}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:20px}
.item{background:var(--card);border:1px solid var(--line);border-radius:24px;overflow:hidden;display:flex;flex-direction:column}
.item .pic{border-radius:0;aspect-ratio:1/1}.item .pic img{width:100%;height:100%;object-fit:cover}
.item.tall{grid-row:span 2}.item.tall .pic{aspect-ratio:auto;flex:1;min-height:0}.item.wide .pic{aspect-ratio:3/2}.mix{grid-column:1/-1}
.item .t{padding:20px 24px 26px}.item h3{margin:0 0 4px;font-size:22px}.k{margin:0 0 8px;font-size:13px;color:var(--mut);text-transform:uppercase;letter-spacing:.1em}.item p{margin:0;color:var(--mut)}
.sw{display:flex;gap:8px;margin:0 0 14px}.sw button{font:inherit;font-size:14px;padding:6px 14px 6px 10px;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--fg);cursor:pointer;display:flex;align-items:center;gap:8px}
.sw button[aria-pressed=true]{border-color:var(--fg)}.dot{width:14px;height:14px;border-radius:50%;border:1px solid #8886}.dot.g{background:#8d8c89}.dot.b{background:#141414}
.split{display:grid;grid-template-columns:1.1fr 1fr;gap:36px;align-items:center}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:22px}.card h3{font-size:19px;margin:0 0 6px}.card p{margin:0;color:var(--mut)}
.lab{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.lab .item .pic{aspect-ratio:3/2}
.note{color:var(--mut);font-size:15px;padding:8px 0 40px}
footer{border-top:1px solid var(--line);padding:24px 0 40px;color:var(--mut);font-size:14px}
section.priv{padding:40px 0 56px;max-width:720px}section.priv h2{font-size:24px;margin-top:28px}
@media (max-width:860px){.item.tall{grid-row:auto}.item.tall .pic{aspect-ratio:2/3}.hero,.split{grid-template-columns:1fr;padding-top:20px}.grid,.lab{grid-template-columns:1fr}nav{gap:14px}}
"""
NAV = '<header><a class="brand" href="/">Clothworks</a><nav><a href="/#clothes">Clothes</a><a href="/#shoes">Shoes</a><a href="/#day-and-night">Day and night</a><a href="/#remade">Remade</a><a href="/fabric/">Fabric</a></nav></header>'
FOOT = '<footer>&copy; Clothworks</footer>'

def page(path, title, desc, body, extra=''):
    url = D + path
    html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{D}/img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#efeeeb" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#111112" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{FAV}">
<style>{CSS}</style></head><body><div class="wrap">
{NAV}
{body}
{FOOT}
</div>{extra}</body></html>'''
    out = os.path.join(ROOT, path.strip('/'), 'index.html') if path != '/404' else os.path.join(ROOT, '404.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(html)

def item(name, kind, text, ids, alts, tall=False, wide=False):
    g, b = ids
    return f'''<article class="item{' tall' if tall else ''}{' wide' if wide else ''}" data-g="/img/{g}.webp" data-b="/img/{b}.webp" data-ga="{alts[0]}" data-ba="{alts[1]}"><div class="pic"><img src="/img/{g}.webp" width="{800 if tall else (1200 if wide else 1024)}" height="{1200 if tall else (800 if wide else 1024)}" alt="{alts[0]}" loading="lazy"></div><div class="t">
<div class="sw" role="group" aria-label="Color"><button type="button" aria-pressed="true" data-c="g"><span class="dot g"></span>Gray</button><button type="button" aria-pressed="false" data-c="b"><span class="dot b"></span>Black</button></div>
<p class="k">{kind}</p><h3>{name}</h3><p>{text}</p></div></article>'''

JS = '''<script>document.querySelectorAll('.item[data-g]').forEach(function(a){a.querySelectorAll('.sw button').forEach(function(b){b.addEventListener('click',function(){var c=b.dataset.c,i=a.querySelector('img');i.src=a.dataset[c];i.alt=a.dataset[c+'a'];a.querySelectorAll('.sw button').forEach(function(x){x.setAttribute('aria-pressed',x===b)})})})})</script>'''

home = f'''<section class="hero"><div><h1>Wear it all day. Sleep in it all night.</h1>
<p class="lede">We make tailored everyday clothes that are soft enough to sleep in. Get up, and you're already dressed. No changing, no second wardrobe.</p>
<div class="btns"><a class="btn" href="#clothes">See the clothes</a><a class="btn ghost" href="/fabric/">Our fabric</a></div></div>
<div class="pic"><img src="/img/hero.webp" width="1200" height="800" alt="A person beside a made bed in the morning, wearing a gray long-sleeve shirt, black tapered pants and gray slip-on shoes" fetchpriority="high"></div></section>

<section class="sec" id="clothes"><h2>The everyday set</h2>
<p class="sub">Three pieces in two colors, gray and black, chosen so everything goes with everything. Tap a color to see it.</p>
<div class="grid">
{item("Everyday Pants", "Tailored taper", "A clean, tailored cut that tapers all the way to the ankle, so they look sharp at work and at dinner. Inside, they feel like the most comfortable thing you own. Never baggy, never frumpy.", ("pants-gray","pants-black"), ("Clothworks Everyday Pants in heather gray, slim tailored fit tapering to the ankle","Clothworks Everyday Pants in black, slim tailored fit tapering to the ankle"), tall=True)}
{item("Short Sleeve Shirt", "Crew neck", "A fitted crew neck with a quiet matte finish. Smooth enough to wear under a jacket, soft enough to sleep in.", ("tee-gray","tee-black"), ("Clothworks Short Sleeve Shirt in heather gray","Clothworks Short Sleeve Shirt in black"))}
{item("Long Sleeve Shirt", "Crew neck", "The same fitted cut with slim sleeves and neat cuffs, for cool mornings, cold offices and long nights.", ("long-gray","long-black"), ("Clothworks Long Sleeve Shirt in heather gray","Clothworks Long Sleeve Shirt in black"))}
<article class="item mix"><div class="t"><p class="k">Mix and match</p><h3>Pick a shirt, pick a sleeve.</h3><p>Every shirt comes in gray and black, in short and long sleeve, and every one pairs with both colors of pants. Four shirts, two pants, eight outfits, all of them good enough to go out in and soft enough to sleep in.</p></div></article>
</div></section>

<section class="sec" id="shoes"><h2>Slip-on shoes</h2>
<p class="sub">The finishing piece: a soft knit slip-on that goes on in a second and matches the set.</p>
<div class="grid">
{item("Everyday Slip-On", "Knit, no laces", "A seamless stretch-knit upper, a padded heel and a light cushioned sole. Step in on your way out the door, kick them off when you get home.", ("shoe-gray","shoe-black"), ("Clothworks Everyday Slip-On in heather gray knit","Clothworks Everyday Slip-On in black knit"), wide=True)}
<div class="cards" style="align-content:center;grid-template-columns:1fr">
<div class="card"><h3>On in a second</h3><p>No laces to tie, so there's nothing slowing you down between the bed and the door.</p></div>
<div class="card"><h3>Made to match</h3><p>Gray and black, like the rest of the set, so the whole outfit works without thinking.</p></div>
</div></div></section>

<section class="sec" id="day-and-night"><div class="split"><div class="pic"><img src="/img/sleep.webp" width="1200" height="800" alt="A person asleep on a bed in a black long-sleeve shirt and gray tapered pants" loading="lazy"></div>
<div><h2>Everyday wear. Everyday sleep.</h2><p class="sub" style="margin-bottom:24px">Most clothes make you choose between looking put together and feeling comfortable. We think you shouldn't have to.</p>
<div class="cards">
<div class="card"><h3>No changing</h3><p>Sleep in what you wore today, get up and go. Fewer clothes, less laundry, more mornings that just start.</p></div>
<div class="card"><h3>Tailored, not sloppy</h3><p>Shaped seams and a tapered leg keep the look sharp, even after a night's sleep.</p></div>
<div class="card"><h3>Soft all the way through</h3><p>No scratchy tags, stiff waistbands or seams that dig in when you lie down.</p></div>
</div></div></div></section>

<section class="sec" id="fabric"><h2>We're making our own thread and fabric</h2>
<p class="sub">Clothes you can live in need fabric that doesn't exist yet. So we're developing our own, starting from the thread.</p>
<div class="lab">
<article class="item"><div class="pic"><img src="/img/thread.webp" width="1200" height="800" alt="Macro view of gray and black fibers being twisted into a single smooth thread" loading="lazy"></div><div class="t"><p class="k">Thread</p><h3>Spun for softness</h3><p>One fiber, spun for a thread that stays smooth against skin and strong enough for everyday wear.</p></div></article>
<article class="item"><div class="pic"><img src="/img/weave.webp" width="1200" height="800" alt="A gray fabric swatch stretching between two hands in a textile lab" loading="lazy"></div><div class="t"><p class="k">Fabric</p><h3>Stretch that springs back</h3><p>A knit-woven structure that moves with you, then returns to shape so nothing bags or sags.</p></div></article>
<article class="item"><div class="pic"><img src="/img/fabric-tests.webp" width="1200" height="800" alt="Fabric swatches being brushed clean during testing" loading="lazy"></div><div class="t"><p class="k">Testing</p><h3>Wear, wash, repeat</h3><p>We test how swatches shed lint and hair, hold their color and feel after many washes.</p></div></article>
</div><p style="margin-top:26px"><a class="btn ghost" href="/fabric/">More on our fabric</a></p></section>

<section class="sec" id="remade"><h2>Made to be remade</h2>
<p class="sub">When something wears out, it shouldn't end up in a landfill. So every piece is made from one material, top to bottom, and can be turned into new thread.</p>
<div class="cards">
<div class="card"><h3>One fiber, top to bottom</h3><p>Fabric, sewing thread, waistband, drawcord and tag are all one fiber. No blends, no spandex, and no buttons, zips or rivets.</p></div>
<div class="card"><h3>Color built in</h3><p>Color goes into the fiber before it's spun, so there's no dye bath, the gray and black don't fade, and it recycles cleanly.</p></div>
<div class="card"><h3>Shoes, one material too</h3><p>The slip-on's knit, cushion and sole are one flexible material, joined by heat with no glue, so the whole shoe can be remelted into new ones.</p></div>
<div class="card"><h3>Send it back</h3><p>Each piece has a small tag that knows what it's made of. Scan it, mail it back, and it goes to be made into new thread.</p></div>
</div></section>

<p class="note">Clothworks clothes and shoes are concepts in development. They aren't available yet; check back soon to see them come to life.</p>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"Organization","name":NAME,"url":D+"/","logo":D+"/img/og.jpg","description":DESC})}</script>'''
page('/', f'{NAME} | {TAG}', DESC, home, JS)

fabric = '''<section class="hero" style="grid-template-columns:1.2fr 1fr"><div><h1>Fabric, from the thread up.</h1>
<p class="lede">The clothes we want to make need a fabric that looks tailored, feels like bedding and lasts for years of daily wear. We're building it ourselves.</p></div>
<div class="pic"><img src="/img/thread.webp" width="1200" height="800" alt="Macro view of fibers being twisted into thread" fetchpriority="high"></div></section>
<section class="sec"><h2>What we're working on</h2><div class="cards">
<div class="card"><h3>Our own thread</h3><p>A single fiber and twist chosen for softness against skin, low pilling and strength at the seams, with no blends so it can be remade.</p></div>
<div class="card"><h3>Day-to-night fabric</h3><p>A knit-woven cloth with a smooth face that drapes like trousers and a soft back that sleeps like a sheet.</p></div>
<div class="card"><h3>Recovery</h3><p>Stretch that springs back, so knees don't bag and waistbands don't sag after a long day and a full night.</p></div>
<div class="card"><h3>Breathability</h3><p>Fabric that stays comfortable from a warm afternoon to a cool bedroom without feeling clammy.</p></div>
<div class="card"><h3>Easy care</h3><p>Surfaces that let go of lint and hair with a quick brush and come out of the wash looking the same.</p></div>
<div class="card"><h3>Color that lasts</h3><p>Deep blacks and even grays that hold their tone wash after wash.</p></div>
</div></section>
<section class="sec"><div class="split"><div class="pic"><img src="/img/weave.webp" width="1200" height="800" alt="A gray fabric swatch stretching between two hands" loading="lazy"></div>
<div><h2>How we test</h2><p class="sub">Every swatch goes through the same routine: worn all day, slept in all night, washed, and worn again. We keep the ones that still look and feel right after many rounds.</p></div></div></section>
<section class="sec"><div class="split"><div><h2>Where it goes</h2><p class="sub">Our first fabrics are for the everyday set: tailored pants and short and long sleeve shirts in gray and black, plus the knit uppers of our slip-on shoes.</p><a class="btn" href="/#clothes">See the clothes</a></div>
<div class="pic"><img src="/img/fabric-tests.webp" width="1200" height="800" alt="Fabric swatches being brushed clean during testing" loading="lazy"></div></div></section>
<p class="note">Our thread and fabric are in research and development.</p>'''
page('/fabric/', f'Fabric | {NAME}', 'We are developing our own thread and fabric: soft enough to sleep in, tailored enough to wear all day, made to last.', fabric)

priv = '''<section class="priv"><h1>Privacy</h1><p class="lede">This website has no accounts, no forms, no cookies and no tracking. We don't collect personal information when you visit.</p>
<h2>Where we host</h2><p>This site is hosted on Cloudflare, which processes basic request data (such as IP addresses) to deliver pages and keep the site secure.</p><p><a href="/">Back home</a></p></section>'''
page('/privacy/', f'Privacy | {NAME}', 'Clothworks collects no personal information. No accounts, forms, cookies or tracking.', priv)
page('/404', f'Page not found | {NAME}', DESC, '<section class="priv"><h1>Page not found</h1><p class="lede">That page isn\'t here. <a href="/">Go home</a>.</p></section>')

open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {D}/sitemap.xml\n')
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{D}{p}</loc></url>' for p in ['/', '/fabric/', '/privacy/']) + '</urlset>\n')
open(os.path.join(ROOT, 'llms.txt'), 'w').write(f'''# Clothworks

> {DESC} Everyday Pants (tailored, tapered), Short Sleeve and Long Sleeve Shirts, and the Everyday Slip-On, each in gray and black. Concepts in development.

- [Home]({D}/)
- [Fabric]({D}/fabric/)
- [Privacy]({D}/privacy/)
''')
print('built', ROOT)

# Keep the shared visitor welcome on the homepage after every rebuild.
import subprocess as _sp, sys as _sys, pathlib as _pl
_sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
