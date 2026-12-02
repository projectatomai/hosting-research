"""Builds homegrove.ai and pureloo.ai (multi-page). Run `python3 tools/sites-gen/grove.py`, push main.
Images: domain-sites/<domain>/img/*.webp from tools/sites-gen/gen.py (prompts.json)."""
import os, html, json

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "domain-sites")
def esc(s): return html.escape(s, quote=True)

CSS = """*{box-sizing:border-box}:root{--bg:%(bg)s;--fg:%(fg)s;--mut:%(mut)s;--card:%(card)s;--line:%(line)s;--a:%(a)s;--aT:%(aT)s;--soft:%(soft)s}
@media (prefers-color-scheme:dark){:root{--bg:%(dbg)s;--fg:%(dfg)s;--mut:%(dmut)s;--card:%(dcard)s;--line:%(dline)s;--a:%(da)s;--aT:%(daT)s;--soft:%(dsoft)s}}
html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
img{max-width:100%%;height:auto;display:block}.wrap{max-width:1160px;margin:0 auto;padding:0 20px}a{color:inherit}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:var(--a);color:var(--aT);padding:10px 16px;border-radius:999px;z-index:9}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid var(--a);outline-offset:3px;border-radius:6px}
header{display:flex;align-items:center;justify-content:space-between;padding:18px 0;gap:16px;flex-wrap:wrap}
.brand{font-weight:800;font-size:22px;letter-spacing:-.02em;color:var(--fg);text-decoration:none;display:flex;align-items:center;gap:10px;min-height:48px}.brand svg{width:38px;height:38px}
nav{display:flex;gap:4px;flex-wrap:wrap}nav a{color:var(--mut);text-decoration:none;font-size:15px;font-weight:600;padding:12px 14px;border-radius:999px;min-height:48px;display:inline-flex;align-items:center}nav a:hover,nav a[aria-current]{color:var(--fg);background:var(--soft)}
.hero{display:grid;grid-template-columns:1fr 1.15fr;gap:40px;align-items:center;padding:36px 0 60px}
.eyebrow{display:inline-block;font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.12em;color:var(--a);margin:0 0 14px}
h1{font-size:clamp(40px,6.2vw,72px);line-height:1.02;margin:0 0 20px;letter-spacing:-.04em}h1.sm{font-size:clamp(36px,5vw,58px)}
.lede{font-size:20px;color:var(--mut);max-width:580px;margin:0 0 28px}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn{display:inline-flex;align-items:center;min-height:50px;padding:12px 26px;border-radius:999px;background:var(--a);color:var(--aT);text-decoration:none;font-weight:700}.btn.ghost{background:transparent;color:var(--fg);border:1.5px solid var(--line)}
.ph{border-radius:28px;overflow:hidden;background:var(--soft)}.ph img{width:100%%;aspect-ratio:3/2;object-fit:cover}
h2{font-size:clamp(30px,4.2vw,44px);letter-spacing:-.03em;line-height:1.08;margin:0 0 12px}h3{line-height:1.25}
.sec{padding:64px 0;border-top:1px solid var(--line)}p.sub{color:var(--mut);max-width:680px;margin:0 0 32px;font-size:18px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:center}.split.flip>div:first-child{order:2}.split p{color:var(--mut);font-size:18px;margin:0 0 16px}
.pills{display:flex;flex-wrap:wrap;gap:10px;margin-top:8px}.pill{padding:8px 16px;border-radius:999px;background:var(--soft);font-size:15px;font-weight:600;text-decoration:none}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.d{background:var(--card);border:1px solid var(--line);border-radius:22px;overflow:hidden;text-decoration:none;color:inherit;display:block;transition:transform .15s}.d:hover{transform:translateY(-3px)}.d .ph{border-radius:0}.d div.t{padding:18px 20px 22px}.d h3{margin:0 0 6px;font-size:20px}.d p{margin:0;color:var(--mut);font-size:16px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px}.card h3{font-size:19px;margin:0 0 6px}.card p{margin:0;color:var(--mut)}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}
.step{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px}.step:before{counter-increment:s;content:counter(s);display:inline-grid;place-items:center;width:36px;height:36px;border-radius:50%%;background:var(--a);color:var(--aT);font-weight:700;margin-bottom:10px}
.step h3{margin:0 0 6px;font-size:19px}.step p{margin:0;color:var(--mut)}
.band{background:var(--a);color:var(--aT);border-radius:28px;padding:44px;display:grid;grid-template-columns:1.2fr 1fr;gap:32px;align-items:center}
.band h2{color:var(--aT)}.band p{opacity:.92;margin:0 0 14px;font-size:18px}.band .btn{background:var(--aT);color:var(--a)}
ul.ticks{list-style:none;padding:0;margin:0 0 20px;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px 24px}ul.ticks li{padding-left:30px;position:relative;color:var(--fg)}ul.ticks li:before{content:"";position:absolute;left:0;top:7px;width:16px;height:9px;border-left:3px solid var(--a);border-bottom:3px solid var(--a);transform:rotate(-45deg)}
.prose{max-width:760px}.prose p,.prose li{color:var(--mut);font-size:18px}.prose h2{margin-top:44px}.prose h3{font-size:22px;margin:28px 0 6px;color:var(--fg)}
details{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:0 20px;margin:0 0 10px}summary{cursor:pointer;font-weight:700;padding:16px 0;min-height:48px;list-style-position:outside}details p{color:var(--mut);margin:0 0 16px}
.notice{background:var(--soft);border-radius:18px;padding:16px 20px;font-size:16px;margin:0 0 28px;max-width:680px}.notice b{color:var(--a)}
table.usd{border-collapse:collapse;width:100%%;max-width:560px;margin:8px 0 20px;background:var(--card);border-radius:14px;overflow:hidden}table.usd td{padding:12px 16px;border-bottom:1px solid var(--line)}table.usd td.r{text-align:right;font-weight:700}table.usd small{display:block;color:var(--mut);font-weight:400}
.gal{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.gal figure{margin:0}.gal .ph{border-radius:18px}.gal figcaption{font-size:14px;color:var(--mut);padding:6px 4px 0}.gal .big{grid-column:span 2;grid-row:span 2}.gal .big .ph img{aspect-ratio:auto;height:100%%}.gal .big .ph{height:100%%}@media (max-width:820px){.gal{grid-template-columns:repeat(2,1fr)}}@media (max-width:520px){.gal{grid-template-columns:1fr}.gal .big{grid-column:auto;grid-row:auto}}
.diagram{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:20px}.diagram svg{width:100%%;height:auto}
footer{border-top:1px solid var(--line);padding:24px 0 40px;color:var(--mut);font-size:14px;display:flex;gap:10px 18px;flex-wrap:wrap;align-items:center}footer a{padding:10px 0}footer .count{margin-left:auto}
section.priv{padding:20px 0 56px;max-width:720px}section.priv h2{font-size:24px;margin-top:28px}
@media (max-width:900px){.tiles{grid-template-columns:repeat(2,1fr)}}
@media (max-width:820px){.hero,.split,.band{grid-template-columns:1fr}.split.flip>div:first-child{order:0}.hero{padding:12px 0 44px}.band{padding:30px 24px}footer .count{margin-left:0}}
@media (max-width:520px){.tiles{grid-template-columns:1fr}nav a{padding:10px 10px}}"""


def img(name, alt, prio=False):
    return f'<div class="ph"><img src="/img/{name}.webp" width="840" height="560" alt="{esc(alt)}"{" fetchpriority=\"high\"" if prio else " loading=\"lazy\""}></div>'

LANAI_BLACK = [("lanai-b1","Straight black over a Gulf sunset"),("lanai-b2","Black frame, lake view"),("lanai-b3","Black enclosure, bay at dusk"),("lanai-b4","Modern home, ocean view"),("lanai-b5","Black frames, golf-course view"),("lanai-b6","Slim black beams, black screen")]
LANAI_GAL = [("lanai-g1","Golf-course lake at sunrise"),("lanai-g2","Pool and spa over the Gulf"),("lanai-g3","Mangrove bay view"),("lanai-g4","Outdoor kitchen, river view"),("lanai-g5","Sunset over open water"),("lanai-g6","Waterfront home from above"),("lanai-g7","Lake view at blue hour"),("lanai-g8","Ranch home, preserve view"),("lanai-g9","Beach and ocean view"),("lanai-g10","Slim white beams, solar screen"),("lanai-g11","Marsh view at dusk"),("lanai-g12","Family afternoon by the lake")]
WORK_GAL = [("work-deck","Deck and pergola"),("work-living","Living room renovation"),("work-exterior","Exterior paint and impact windows"),("work-garden","Front-yard landscape"),("work-laundry","Laundry room remodel"),("work-pool","Pool resurfacing")]
def gallery(items, big_first=True):
    out = []
    for n, (im, cap) in enumerate(items):
        cls = ' class="big"' if big_first and n == 0 else ""
        out.append(f'<figure{cls}>{img(im, ("Straight black panoramic lanai: " if im.startswith("lanai-b") else "White panoramic solar-screen lanai: ") + cap if im.startswith("lanai") else cap)}<figcaption>{esc(cap)}</figcaption></figure>')
    return '<div class="gal">' + "".join(out) + "</div>"

def page(s, title, desc, body, path="/", ld=None):
    d = s["domain"]
    icon_uri = "data:image/svg+xml," + s["icon"].replace("<", "%3C").replace(">", "%3E").replace("#", "%23").replace('"', "'")
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if path.startswith(h) and h != "/" else ""}>{esc(t)}</a>' for h, t in s["nav"])
    ldj = f'<script type="application/ld+json">{json.dumps(ld)}</script>' if ld else ""
    out = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="https://{d}{path}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{esc(s['name'])}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="https://{d}{path}"><meta property="og:image" content="https://{d}/img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://{d}/img/og.jpg">
<meta name="theme-color" content="{s['c']['bg']}"><link rel="icon" href="{icon_uri}">{ldj}
<style>{CSS % s['c']}</style></head><body><a class="skip" href="#main">Skip to content</a><div class="wrap">
<header><a class="brand" href="/" aria-label="{esc(s['name'])} home">{s['icon'].replace('<svg ', '<svg aria-hidden="true" ', 1)}{esc(s['name'])}</a><nav aria-label="Main">{nav}</nav></header>
<main id="main">
{body}
</main>
<footer><span>{esc(s['name'])}</span><a href="/fair-pay/">Fair pay</a><a href="/careers/">Careers</a><a href="/privacy/">Privacy</a></footer>
</div></body></html>"""
    return rel(out, path)

def rel(text, path):
    depth = 0 if path in ("/", "/404") else path.strip("/").count("/") + 1
    pre = "../" * depth or "./"
    return text.replace('href="/', 'href="' + pre).replace('src="/', 'src="' + pre).replace('href="' + pre + '#', 'href="#')

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(text)

# ---------- Shared: fair pay + Bitcoin education ----------
BONUS_DIAGRAM = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "paywell-gen", "bonus_diagram.html")).read()
def fair_pay(s):
    n = s["name"]
    return f"""<section class="hero" style="grid-template-columns:1fr"><div class="prose">
<span class="eyebrow">Fair pay. No tipping.</span><h1 class="sm">How we pay our team</h1>
<p class="lede">Everyone who works at {esc(n)} works part-time and is paid by the hour, as much or as little as they want up to 39 hours a week, with days off whenever they want, for a guaranteed hourly wage plus daily Bitcoin bonuses based on performance, paid by us. You will never see a tip jar, a tip screen or a tip line. If someone did great work, you can say so with a free rating, and that rating helps their bonus.</p>
</div></section>
<section class="sec"><h2>Our pay promise</h2><div class="cards">
<div class="card"><h3>Flexible hours, days off anytime</h3><p>All our roles are part-time and paid by the hour. Work as much or as little as you want, up to 39 hours a week, and take days off whenever you want.</p></div>
<div class="card"><h3>A guaranteed hourly wage</h3><p>Every team member is paid by the hour, at a guaranteed wage that meets or beats every wage law where they work. It is paid in U.S. dollars, on time, every time.</p></div>
<div class="card"><h3>Daily Bitcoin bonuses</h3><p>On top of that wage, every team member gets a Bitcoin bonus every day, paid out automatically, and it grows with how well they perform. We fund every bonus ourselves. It never comes from customers.</p></div>
<div class="card"><h3>No tips, ever</h3><p>Our team does not ask for or accept tips. You will never see a tipping prompt from us, at the door, on a receipt or in a text.</p></div>
<div class="card"><h3>Praise that counts</h3><p>You can reward great service by rating your visit. It costs you nothing, and positive ratings raise that person's daily bonus.</p></div>
<div class="card"><h3>Holistic health care</h3><p>Team members get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</p></div>
</div></section>
<section class="sec"><h2>How bonuses are worked out</h2><p>Everyone gets a bonus every day, paid out automatically. Its size comes from what customers and teammates say about someone's work, and from their tier. There are three tiers.</p>{BONUS_DIAGRAM}</section>
<section class="sec split"><div><h2>Rate your experience</h2>
<p>After a visit you get a private rating link on your receipt, by text or email, or as a QR code. Open it, tap a rating, add a note if you like. No app and no account.</p>
<ul class="ticks"><li>A good rating raises that person's eligible bonus.</li><li>A verified poor rating may lower a pending bonus that has not been earned yet, only where the law allows.</li><li>No rating means no change at all.</li><li>We never touch base wages, pay already earned, or anything in a wallet.</li></ul>
<p>Pay, bonuses and ratings run on Paywell, the pay platform our companies share. Rating links are coming as we open.</p></div>
<div class="card"><h3>Fair to our team</h3><p style="margin-bottom:12px">Every team member can see each rating that affects them and can dispute it. A real person reviews every dispute, and a rating stays on hold until the review is done.</p>
<h3>Fair to everyone</h3><p>Each rating link works once, for one visit. We check for fake, repeated or pressured ratings and remove them. Team members can never ask you for a rating in exchange for anything.</p></div></section>
<section class="sec"><div class="prose"><span class="eyebrow">Bitcoin, in plain words</span><h2>What our team should know about Bitcoin</h2>
<p>We want our bonuses to help people, not to push anyone into speculation. So we always show Bitcoin in U.S. dollars first: what it can buy today. The amount of Bitcoin and the exchange rate are shown second, for anyone who wants them.</p>
<table class="usd" aria-label="Example of how a balance is shown"><tr><td>Bonus balance<small>Shown first, in dollars</small></td><td class="r">$&#8202;value today</td></tr><tr><td>Bitcoin amount<small>Shown second, smaller</small></td><td class="r">₿ amount</td></tr></table>
<h3>You don't need a bank account</h3><p>Bitcoin lives in a digital wallet on your phone. You can hold it without a traditional bank account.</p>
<h3>You can send it</h3><p>You can move Bitcoin to any other wallet, including one you set up yourself or a family member's.</p>
<h3>You can spend it</h3><p>Some stores and services accept Bitcoin directly. Many more do not yet.</p>
<h3>You can turn it into dollars</h3><p>Supported providers can convert Bitcoin into regular money and send it to a bank account or card. You decide if and when.</p>
<h3>Fees</h3><p>Sending Bitcoin and converting it to dollars can cost a fee. Fees change, and the app shows the fee before you confirm.</p>
<h3>Prices move</h3><p>Bitcoin's value in dollars goes up and down, sometimes quickly. A bonus worth a certain amount today may be worth more or less tomorrow. Only keep in Bitcoin what you are comfortable seeing change.</p>
<h3>Taxes</h3><p>Bitcoin bonuses are pay, and are taxed like pay. Selling or spending Bitcoin later can also count for taxes. We report bonuses the way the law requires. A tax professional can help with your own situation.</p>
<h3>Keep your wallet safe</h3><p>Use a strong passcode and turn on every security feature your phone offers. Never share your wallet access with anyone, including anyone who says they work for us. We will never ask for it.</p>
<h3>Your recovery phrase</h3><p>A recovery phrase is a list of words that can restore your wallet if your phone is lost. Write it down on paper and keep it somewhere safe and private. Anyone who has it can take your Bitcoin, and if you lose it, no one, not even us, can get it back.</p>
<p style="font-size:15px">This page explains how our pay works. It is not financial, legal or tax advice.</p>
</div></section>"""

def careers(s):
    return f"""<section class="hero" style="grid-template-columns:1fr"><div class="prose">
<span class="eyebrow">Careers</span><h1 class="sm">Work with us</h1>
<p class="lede">{esc(s['careers'])}</p>
<p><b>All our roles are part-time and paid by the hour. Work as much or as little as you want, up to 39 hours a week, and take days off whenever you want. Team members get a Bitcoin bonus every day, paid out automatically, that grows with performance, and get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</b> <a href="/fair-pay/">How our pay works</a></p>
<form id="cr-form" novalidate style="max-width:640px">
<label for="cr-request" style="font-weight:700;display:block;margin:0 0 8px">Your request</label>
<textarea id="cr-request" name="request" required maxlength="4000" rows="6" style="width:100%;font:inherit;padding:14px;border-radius:16px;border:1.5px solid var(--line);background:var(--card);color:var(--fg)" placeholder="What work would you like to do with us? Add an email or phone number so we can reply."></textarea>
<div style="position:absolute;left:-9999px" aria-hidden="true"><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></div>
<p><button type="submit" class="btn" style="border:0;cursor:pointer;font:inherit;font-weight:700">Send request</button></p>
<p id="cr-msg" role="status" aria-live="polite"></p>
</form></div></section>"""

CAREERS_JS = open(os.path.join(ROOT, "commongrocer.ai", "careers", "careers.js")).read()

def common(s, out, pages_list):
    write(os.path.join(out, "fair-pay", "index.html"), page(s, f"Fair pay and Bitcoin bonuses | {s['name']}", f"How {s['name']} pays its team: part-time roles, a guaranteed wage, daily Bitcoin bonuses, no tipping, free customer ratings, and plain-language Bitcoin education.", fair_pay(s), "/fair-pay/"))
    write(os.path.join(out, "careers", "index.html"), page(s, f"Careers | {s['name']}", f"Careers at {s['name']}. Send us a short request to work with us.", careers(s), "/careers/"))
    write(os.path.join(out, "careers", "careers.js"), CAREERS_JS)
    open(os.path.join(out, "careers", "index.html"), "a").write('<script src="careers.js" defer></script>\n')
    priv = f"""<section class="priv"><h1 class="sm">Privacy</h1><p>{esc(s['name'])} keeps this site simple. We use no cookies, no ads and no tracking scripts, and we never sell information.</p>
<h2>Page counts</h2><p>Each page keeps a simple visit count. We store only the page address and a running total, nothing about you.</p>
<h2>What you send us</h2><p>If you send a careers request or a rating, we keep only what you write, and use it only to reply or to handle that rating.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></section>"""
    write(os.path.join(out, "privacy", "index.html"), page(s, f"Privacy | {s['name']}", f"How {s['name']} handles privacy.", priv, "/privacy/"))
    nf = f'<section class="hero" style="grid-template-columns:1fr"><div><h1 class="sm">Page not found</h1><p class="lede">That page doesn’t exist.</p><a class="btn" href="/">Go home</a></div></section>'
    write(os.path.join(out, "404.html"), page(s, f"Not found | {s['name']}", s["desc"], nf, "/404"))
    allp = pages_list + ["/fair-pay/", "/careers/", "/privacy/"]
    write(os.path.join(out, "robots.txt"), f"User-agent: *\nAllow: /\nSitemap: https://{s['domain']}/sitemap.xml\n")
    write(os.path.join(out, "sitemap.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://{s['domain']}{p}</loc></url>" for p in allp) + "</urlset>\n")
    write(os.path.join(out, "llms.txt"), f"# {s['name']}\n\n> {s['llms']}\n\n" + "".join(f"- https://{s['domain']}{p}\n" for p in allp))

# ---------- Homegrove ----------
HG_ICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#1f5e46"/><path d="M9 23 24 10l15 13" fill="none" stroke="#f3efe2" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M13.5 21.5V37h21V21.5" fill="none" stroke="#f3efe2" stroke-width="3.4" stroke-linejoin="round"/><path d="M24 36.5V27" stroke="#e7b75a" stroke-width="2.6" stroke-linecap="round"/><circle cx="24" cy="24.5" r="5.2" fill="#8fc79b"/><circle cx="20.6" cy="27" r="3.4" fill="#8fc79b"/><circle cx="27.4" cy="27" r="3.4" fill="#8fc79b"/></svg>'

HG_DIV = [
 ("electrical","Electrical","electrical","Panels, wiring, lighting and EV chargers, done safely and to code.",
  "Our electricians handle everything from a dead outlet to a full panel upgrade, with clean work, careful testing and permits pulled where needed.",
  ["Panel upgrades and replacements","Outlets, switches and dimmers","Indoor and outdoor lighting","Ceiling fans","EV charger installation","Whole-home surge protection","Generator hookups and transfer switches","Code corrections for home sales","Troubleshooting and repairs","Wiring for remodels and additions"]),
 ("plumbing","Plumbing","plumbing","Leaks, drains, water heaters, fixtures and full repipes.",
  "Our plumbers fix what's broken and install what's new, from a dripping faucet to a whole-home repipe. They can also set up and service Pureloo bidet attachments.",
  ["Leak detection and repair","Drain cleaning and camera inspection","Tank and tankless water heaters","Faucets, sinks, showers and tubs","Toilet replacement and bidet setup, including Pureloo bidet attachments","Garbage disposals","Gas lines","Sewer and main line repair","Repiping","Fixture moves for remodels"]),
 ("hvac","Heating and cooling","hvac","Heat pumps, AC, furnaces, ductwork and clean indoor air.",
  "We keep your home comfortable all year, with honest advice on when to repair, when to replace and how to cut your energy use.",
  ["Heat pump installation and service","Central air conditioning","Furnaces and boilers","Ductless mini-splits","Duct repair, sealing and cleaning","Thermostats and zoning","Air filtration and purification","Humidity control","Seasonal tune-ups","Emergency no-heat and no-cool calls"]),
 ("lanais","Lanais and screen enclosures","lanai","Custom panoramic lanais in crisp white or straight black.",
  "In Florida, the lanai is where life happens. We build custom panoramic lanais in two finishes: crisp white aluminum with solar screen, or straight black, with a black frame and black screen. Both come with wide panoramic panels, so nothing stands between you and the view. Our construction team builds it, and our maintenance team keeps it clean, tight and storm-ready.",
  ["Custom panoramic lanais and pool enclosures","Two finishes: crisp white or straight black","White: white aluminum frame with solar screen","Black: black aluminum frame with black screen","Wide panoramic panels with no bars at eye level","Rescreening to match your finish","Frame repair and repainting in white or black","Screen doors and hardware","Hurricane-rated enclosure upgrades","Pressure washing","Yearly check-ups"]),
 ("storm-shutters","Storm shutters","shutters","Shutter repair, parts and installs, ready before storm season.",
  "Our maintenance team repairs every common type of storm shutter and sources the parts to fix them, so a stuck track or a missing wing nut never leaves a window unprotected when a storm is coming.",
  ["Accordion shutter repair","Roll-down shutter motors, slats and manual overrides","Storm panel repair and replacement","Colonial and Bahama shutters","Hard-to-find parts sourced and replaced","Tracks, wheels, locks and hardware","Anchors, bolts and wing nuts","Pre-season test runs and lubrication","Storm-day shutter closing service","New shutter installation"]),
 ("garage-doors","Garage doors","garage-doors","New doors, openers, springs, tracks and repairs.",
  "From a snapped spring to a brand-new insulated door, our technicians get your garage opening smoothly and safely again.",
  ["New garage door installation","Insulated and wind-rated doors","Openers and smart openers","Spring replacement","Cable, roller and track repair","Safety sensor alignment","Weather seals","Keypads and remotes","Noise reduction tune-ups","Storm bracing"]),
 ("handyman","Handyman and maintenance","handyman","The long list of small jobs, done in one visit.",
  "Save up your to-do list. One visit from a skilled technician can knock out a dozen small jobs, so you don't need a different person for each one.",
  ["Mounting TVs, shelves and art","Furniture assembly","Drywall patching","Caulking and sealing","Door and cabinet adjustments","Hardware replacement","Gutter cleaning","Pressure washing","Childproofing and grab bars","Home-ready repairs for sales and rentals"]),
 ("construction","Home construction","construction","Additions, garages, ADUs and structural work.",
  "When you need more space, we design and build it, with one team handling framing, electrical, plumbing, HVAC and finishes from start to finish.",
  ["Room additions","Accessory dwelling units","Garage builds and conversions","Covered patios and porches","Decks","Structural repairs","Load-bearing wall removal","Permits and inspections","Storm hardening","Accessibility upgrades"]),
 ("remodeling","Kitchen and bath remodeling","kitchen","Kitchens and bathrooms planned, built and finished by one team.",
  "A remodel touches nearly every trade. Ours stay under one roof: a single project coordinator organizes design, demolition, plumbing, electrical, cabinets, tile and paint.",
  ["Full kitchen remodels","Cabinet and countertop replacement","Backsplashes and tile","Bathroom remodels","Walk-in showers and tub conversions","Accessible bathrooms","Vanities and fixtures","Lighting design","Layout changes","Design help and material selection"]),
 ("carpentry","Carpentry","carpentry","Trim, built-ins, stairs, decks and custom woodwork.",
  "Our carpenters bring fine finish work and solid rough carpentry to every room, inside and out.",
  ["Custom built-ins and shelving","Crown molding, baseboards and trim","Interior doors","Stairs and railings","Wainscoting and wall paneling","Closet systems","Wood rot repair","Decks and pergolas","Fences and gates","Framing for remodels"]),
 ("flooring","Flooring","flooring","Hardwood, tile, vinyl plank and carpet, installed right.",
  "We help you pick the right floor for the room and the way you live, then prep the subfloor properly so it lasts.",
  ["Hardwood installation and refinishing","Luxury vinyl plank","Porcelain and ceramic tile","Natural stone","Carpet","Laminate","Subfloor repair and leveling","Baseboard and transition work","Water-damage floor replacement","Stair treads"]),
 ("painting","Painting","painting","Interior and exterior painting with careful prep.",
  "Good paint jobs are mostly good prep. Our painters protect your home, repair surfaces and leave clean lines and a tidy space.",
  ["Interior walls and ceilings","Trim, doors and cabinets","Exterior painting","Deck and fence staining","Drywall and plaster repair","Wallpaper removal","Color consultation","Low-odor paints","Pressure washing before painting","Touch-up and refresh visits"]),
 ("windows-doors","Windows and doors","windows-doors","Energy-efficient windows, entry doors and sliders.",
  "New windows and doors make a home quieter, safer and cheaper to heat and cool. We install them square, sealed and weather-tight.",
  ["Window replacement","Impact and storm-rated windows","Entry doors","Sliding and French patio doors","Storm doors","Skylights","Screens","Weatherstripping and sealing","Locks and smart locks","Window and door repair"]),
 ("appliances","Appliances","appliances","Installation and repair for every major appliance.",
  "We install new appliances properly, hooked up and tested, and repair the ones you already have when a fix makes more sense.",
  ["Refrigerators and ice makers","Dishwashers","Ranges, cooktops and wall ovens","Range hoods and vent runs","Microwaves","Washers and dryers","Dryer vent cleaning","Gas appliance hookups","Water lines for fridges","Old appliance haul-away"]),
 ("landscaping","Landscaping and irrigation","landscaping","Lawns, gardens, trees and smart irrigation.",
  "We design, plant and care for yards that look good and use water wisely, with irrigation that waters only what needs it.",
  ["Landscape design and planting","Lawn care and mowing","Sod installation","Tree and shrub trimming","Mulch and garden beds","Irrigation installation","Sprinkler repair","Drip irrigation","Smart irrigation controllers","Outdoor lighting"]),
 ("pool-spa","Pool and spa","pool-spa","Weekly care, repairs and equipment for pools and spas.",
  "Clear water, safe chemistry and equipment that runs quietly. Our technicians keep pools and hot tubs ready to use.",
  ["Weekly cleaning and chemistry","Pump and filter repair","Variable-speed pump upgrades","Heaters and heat pumps","Salt systems","Spa and hot tub service","Leak detection","Tile and waterline cleaning","Safety covers and fencing","Opening and closing service"]),
 ("water","Water filtration and softening","water","Cleaner, softer water for the whole home.",
  "We test your water first, then recommend only what it needs, from a drinking-water filter to a whole-home system.",
  ["Free water testing","Whole-home filtration","Water softeners","Reverse osmosis drinking water","Well water treatment","UV disinfection","Sediment and iron filters","Filter changes and service","Scale protection for appliances","System repair"]),
 ("smart-home","Smart home and networking","smart-home","Wi-Fi, security, cameras and smart devices that just work.",
  "We set up the technology in your home so it's reliable and easy to use, and we show you how it works before we leave.",
  ["Whole-home Wi-Fi and mesh networks","Network wiring and access points","Smart thermostats","Smart locks and doorbells","Security cameras","Smart lighting and switches","TV and home theater setup","Smart speakers and hubs","Backup power for networks","Setup help and training"]),
 ("pest","Pest control","pest","Inspection, prevention and treatment, home-safe.",
  "We find out why pests are getting in and fix it, using the gentlest effective treatment and safe methods for kids and pets.",
  ["Home inspections","Ants, roaches and spiders","Termite inspection and treatment","Rodent exclusion","Mosquito reduction","Bed bug treatment","Wildlife exclusion","Sealing entry points","Pet- and child-safe methods","Ongoing prevention plans"]),
 ("cleaning","Home cleaning","cleaning","Regular, deep and move-in cleaning by a team you know.",
  "The same trusted cleaners each visit, with a checklist you choose and products that are kind to your home.",
  ["Weekly and every-other-week cleaning","Deep cleaning","Move-in and move-out cleaning","After-construction cleaning","Window cleaning","Carpet and upholstery cleaning","Kitchen and bath detailing","Green cleaning products","Closet and garage organizing","Vacation home turnovers"]),
]

def homegrove():
    s = dict(domain="homegrove.ai", name="Homegrove", icon=HG_ICON,
      c=dict(bg="#f5f3ec", fg="#16241c", mut="#56625a", card="#fffdf7", line="#e2ddcf", a="#1f5e46", aT="#f5f3ec", soft="#e3ece4",
             dbg="#0f1612", dfg="#edf1ec", dmut="#a3b0a7", dcard="#16201a", dline="#26332b", da="#8fc79b", daT="#0f1612", dsoft="#1a281f"),
      nav=[("/services/", "Services"), ("/how-we-work/", "How we work"), ("/products/", "Products we install"), ("/fair-pay/", "Fair pay")],
      desc="Homegrove: one company for everything your home needs. Electrical, plumbing, HVAC, remodeling, landscaping, cleaning and more, from our own team.",
      careers="We're building a team of skilled electricians, plumbers, HVAC technicians, carpenters, painters, cleaners, project coordinators and more. Tell us what you do and how we can reach you.",
      llms="Homegrove is a home services company getting ready to open: one company for electrical, plumbing, HVAC, lanais and screen enclosures in Florida, storm shutter repair and parts, garage doors, handyman work, construction, kitchen and bath remodeling, carpentry, flooring, painting, windows and doors, appliances, landscaping and irrigation, pool and spa, water filtration, smart home and networking, pest control and cleaning. No roofing. Own employed tradespeople, central scheduling, upfront written quotes, emergency service, maintenance plans and workmanship warranties. Sets up and services Pureloo battery bidet attachments. Not yet booking jobs.")
    out = os.path.join(ROOT, s["domain"])
    prelaunch = '<p class="notice"><b>Opening soon.</b> We’re hiring our team and getting licensed and insured in every trade. We aren’t booking jobs yet.</p>'
    tiles = "".join(f'<a class="d" href="/services/{sl}/">{img(im, n)}<div class="t"><h3>{esc(n)}</h3><p>{esc(sh)}</p></div></a>' for sl, n, im, sh, _, _ in HG_DIV)
    home = f"""<section class="hero"><div><span class="eyebrow">Homegrove</span><h1>One company. Everything your home needs.</h1>
<p class="lede">Electricians, plumbers, HVAC technicians, carpenters, painters, landscapers, cleaners and more, all on one team. One call, one schedule and one project coordinator, instead of a dozen different contractors.</p>
{prelaunch}<div class="btns"><a class="btn" href="/services/">See all 20 services</a><a class="btn ghost" href="/how-we-work/">How we work</a></div></div>
{img("hero", "A Homegrove team of tradespeople in front of a home", True)}</section>
<section class="sec" id="services"><h2>20 trades. One team.</h2><p class="sub">Every service below is done by our own trained, employed tradespeople, never handed off to strangers. Roofing is the one thing we don't do.</p>
<div class="tiles">{tiles}</div></section>
<section class="sec split flip"><div>{img("lanai-view", "Inside a custom white Florida lanai with a panoramic water view")}</div><div><span class="eyebrow">Florida lanais</span><h2>Custom panoramic lanais in white or black</h2>
<p>We build panoramic lanais in two finishes: crisp white with solar screen, or straight black with a black frame and black screen. Both have wide panoramic panels that keep the sun and bugs out and the view wide open. Our construction team builds it, and our maintenance team keeps it bright, tight and storm-ready for years.</p>
<a class="btn" href="/services/lanais/">Lanais and screen enclosures</a></div></section>
<section class="sec"><h2>Panoramic lanais we design and build</h2><p class="sub">Every Homegrove lanai has wide panoramic panels, in crisp white or straight black.</p>{gallery(LANAI_GAL[:3] + LANAI_BLACK[:3])}<p style="margin-top:20px"><a class="btn ghost" href="/services/lanais/">See all lanais</a></p></section>
<section class="sec"><h2>Around the home</h2><p class="sub">A few of the kinds of projects our team takes on, inside and out.</p>{gallery(WORK_GAL, False)}</section>
<section class="sec split"><div>{img("planning", "A Homegrove project coordinator reviewing a remodel plan with homeowners")}</div><div><h2>You call once. We coordinate the rest.</h2>
<p>A kitchen remodel can need a plumber, an electrician, a carpenter, a tile setter and a painter. Usually that means five companies and five schedules. With us, one project coordinator plans every trade in the right order, and you get one plan, one written quote and one point of contact.</p>
<a class="btn" href="/how-we-work/">How a project works</a></div></section>
<section class="sec"><h2>How we work</h2><div class="cards">
<div class="card"><h3>Our own tradespeople</h3><p>Dedicated, employed and trained. The person at your door works for us.</p></div>
<div class="card"><h3>Licensed and insured</h3><p>Every trade will carry the licenses and insurance it requires before we take a job.</p></div>
<div class="card"><h3>One schedule</h3><p>Central scheduling for every trade, with clear arrival windows.</p></div>
<div class="card"><h3>Upfront quotes</h3><p>A clear, written quote before work starts. No surprises at the end.</p></div>
<div class="card"><h3>Emergency service</h3><p>Burst pipes, no heat, no power: a team ready day and night.</p></div>
<div class="card"><h3>Backed by a warranty</h3><p>We stand behind our workmanship, in writing.</p></div></div></section>
<section class="sec split flip"><div>{img("toilet-install", "A plumber installing a modern toilet")}</div><div><h2>We install what our partners make</h2>
<p>We carry Pureloo bidet attachments, which turn almost any toilet into a bidet with no plumbing. Our team can set one up during any visit and replace its parts for years after.</p>
<a class="btn ghost" href="/products/">Products we install</a></div></section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Our part-time team earns a guaranteed wage plus daily Bitcoin bonuses for great work, paid by us. You'll never see a tip prompt. Loved the work? A free rating helps their bonus.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{img("van", "Homegrove work vans")}</div></section>"""
    ld = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": "Homegrove", "url": "https://homegrove.ai/", "slogan": "One company. Everything your home needs.", "image": "https://homegrove.ai/img/og.jpg"}
    write(os.path.join(out, "index.html"), page(s, "Homegrove | One company. Everything your home needs.", s["desc"], home, "/", ld))
    # services index
    sidx = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Services</span><h1 class="sm">Everything around the home, from one team</h1>
<p class="lede">Twenty trades, one company. Pick a service to see what we do. Need several at once? That's what we're built for.</p>{prelaunch}</div></section>
<section class="sec"><div class="tiles">{tiles}</div></section>"""
    write(os.path.join(out, "services", "index.html"), page(s, "Services | Homegrove", "All 20 Homegrove home services: electrical, plumbing, HVAC, lanais and screen enclosures, storm shutters, garage doors, handyman, construction, remodeling, carpentry, flooring, painting, windows, appliances, landscaping, pools, water, smart home, pest control and cleaning.", sidx, "/services/"))
    paths = ["/", "/services/", "/how-we-work/", "/products/"]
    for i, (sl, n, im, sh, lede, items) in enumerate(HG_DIV):
        others = [HG_DIV[(i + k) % len(HG_DIV)] for k in (1, 2, 3)]
        extra = img("bathroom", "A finished remodeled bathroom") if sl == "remodeling" else img("lanai-work", "Homegrove crew installing solar screen on a white lanai") if sl == "lanais" else img("shutters-work", "A Homegrove technician repairing an accordion storm shutter") if sl == "storm-shutters" else img("maintenance" if i % 2 else "planning", "A Homegrove technician at work")
        prod = '<p>Our plumbers can also set up and service <a href="/products/">Pureloo bidet attachments</a>.</p>' if sl == "plumbing" else ""
        body = f"""<section class="hero"><div><span class="eyebrow">Homegrove {esc(n.lower())}</span><h1 class="sm">{esc(n)}</h1><p class="lede">{esc(lede)}</p>{prelaunch}
<div class="btns"><a class="btn ghost" href="/services/">All services</a></div></div>{img(im, n + " by Homegrove", True)}</section>
<section class="sec"><h2>What we do</h2><ul class="ticks">{''.join(f'<li>{esc(x)}</li>' for x in items)}</ul>{prod}</section>{('<section class="sec"><h2>Our panoramic lanais</h2><p class="sub">Two finishes, one standard: crisp white with solar screen, or straight black with black screen. Always panoramic.</p>' + '<h3 style="font-size:24px;margin:8px 0 14px">Crisp white, with solar screen</h3>' + gallery(LANAI_GAL) + '<h3 style="font-size:24px;margin:36px 0 14px">Straight black, with black screen</h3>' + gallery(LANAI_BLACK) + '</section>') if sl == "lanais" else ""}
<section class="sec split"><div><h2>How it works</h2><div class="steps" style="grid-template-columns:1fr">
<div class="step"><h3>Tell us what you need</h3><p>One request covers this job and anything else on your list.</p></div>
<div class="step"><h3>Get a written quote</h3><p>A clear, upfront quote before any work starts.</p></div>
<div class="step"><h3>Our own team does the work</h3><p>Licensed for the trade, insured, and backed by our workmanship warranty.</p></div></div></div>{extra}</section>
<section class="sec"><h2>Often paired with</h2><div class="tiles">{''.join(f'<a class="d" href="/services/{o[0]}/">{img(o[2], o[1])}<div class="t"><h3>{esc(o[1])}</h3><p>{esc(o[3])}</p></div></a>' for o in others)}</div></section>"""
        ld = {"@context": "https://schema.org", "@type": "Service", "name": n, "serviceType": n, "provider": {"@type": "HomeAndConstructionBusiness", "name": "Homegrove", "url": "https://homegrove.ai/"}, "description": sh}
        write(os.path.join(out, "services", sl, "index.html"), page(s, f"{n} | Homegrove", f"Homegrove {n.lower()}: {sh}", body, f"/services/{sl}/", ld))
        paths.append(f"/services/{sl}/")
    how = f"""<section class="hero"><div><span class="eyebrow">How we work</span><h1 class="sm">No more juggling contractors</h1><p class="lede">Homegrove is built so you never have to find, vet and schedule a different company for every job. Here's how that works.</p>{prelaunch}</div>{img("planning", "A Homegrove project coordinator planning with homeowners", True)}</section>
<section class="sec"><h2>From first call to final walk-through</h2><div class="steps">
<div class="step"><h3>One request</h3><p>Tell us everything on your list, big or small, in one call or message.</p></div>
<div class="step"><h3>One project coordinator</h3><p>A single person plans every trade your project needs and stays your contact throughout.</p></div>
<div class="step"><h3>One written quote</h3><p>Clear scope and upfront pricing in writing, before anything starts.</p></div>
<div class="step"><h3>One schedule</h3><p>Trades arrive in the right order, so nobody waits on anybody else.</p></div>
<div class="step"><h3>One walk-through</h3><p>We check every finished item with you and back it with our warranty.</p></div></div></section>
<section class="sec split"><div><h2>Dedicated, qualified tradespeople</h2><p>Everyone who works on your home is a Homegrove employee, trained in their trade and in how we treat people's homes. We don't hand jobs to the lowest bidder.</p><p>Every trade will hold the licenses and insurance it requires before we take a single job.</p></div>{img("van", "Homegrove work vans at the workshop")}</section>
<section class="sec split flip"><div><h2>Emergency service</h2><p>Burst pipe at midnight? No heat in January? No cooling in August? Our emergency teams answer around the clock for plumbing, electrical, heating, cooling and garage doors.</p></div>{img("emergency", "A Homegrove plumber arriving at night")}</section>
<section class="sec split"><div><h2>Preventive maintenance</h2><p>Small checks prevent big repairs. Our home care plans schedule HVAC tune-ups, water heater flushes, filter changes, dryer vent cleaning, gutter cleaning, pest prevention and safety checks, so your home stays ahead of trouble.</p></div>{img("maintenance", "A technician replacing a furnace filter")}</section>
<section class="sec"><h2>Our workmanship warranty</h2><p class="sub">If something we did isn't right, we come back and make it right. Every job comes with a written workmanship warranty, and manufacturer warranties on products we install are registered for you.</p></section>"""
    write(os.path.join(out, "how-we-work", "index.html"), page(s, "How we work | Homegrove", "One request, one project coordinator, one written quote, one schedule. Homegrove coordinates every trade, offers emergency service, preventive maintenance and a workmanship warranty.", how, "/how-we-work/"))
    prods = f"""<section class="hero"><div><span class="eyebrow">Products we install</span><h1 class="sm">Installed and cared for by the people who know them</h1><p class="lede">We install and maintain products made by our partner companies, so the same team that puts them in can keep them running for years.</p>{prelaunch}</div>{img("toilet-install", "A Homegrove plumber installing a toilet", True)}</section>
<section class="sec split"><div><h2>Pureloo bidet attachments</h2><p>Pureloo turns almost any toilet into a bidet with no plumbing and no outlet: a bidet seat that bolts on, a slim tank with its own water behind the toilet, and swappable battery packs.</p>
<p>Most people set Pureloo up themselves in about ten minutes. If you would rather not, our team can do it during any visit, show you how it works, and replace any of its parts later.</p>
</div>{img("plumbing", "A Homegrove plumber at work")}</section>
<section class="sec"><h2>What we can do for a Pureloo</h2><ul class="ticks"><li>Check that it fits your toilet</li><li>Set up the seat, tank and line</li><li>Fit the optional auto-fill kit</li><li>A walk-through of every feature</li><li>Replace worn parts</li><li>Take back old battery packs for recycling</li></ul></section>"""
    write(os.path.join(out, "products", "index.html"), page(s, "Products we install | Homegrove", "Homegrove can set up and service Pureloo bidet attachments: a bidet seat, a slim water tank and swappable batteries, with no plumbing.", prods, "/products/"))
    common(s, out, paths)

# ---------- Pureloo ----------
PL_ICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#0f6e8c"/><path d="M24 8.5c5.6 7.3 10 12.6 10 18.4a10 10 0 0 1-20 0c0-5.8 4.4-11.1 10-18.4z" fill="#eaf6fa"/><path d="M19.5 28.5a4.8 4.8 0 0 0 4.5 3.6" fill="none" stroke="#0f6e8c" stroke-width="2.4" stroke-linecap="round"/><path d="M13 39.5h22" stroke="#7fd0e3" stroke-width="2.6" stroke-linecap="round"/></svg>'

PL_DIAGRAM = """<svg viewBox="0 0 760 420" role="img" aria-labelledby="dgT"><title id="dgT">How a Pureloo toilet works: side view showing the water heater, pump, nozzle, dryer, heated seat, flush valve and service panel</title>
<rect x="0" y="0" width="760" height="420" fill="none"/>
<g fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round" opacity=".85">
<path d="M150 120h300c30 0 52 18 60 44l18 62c8 30-14 54-46 54H330l-22 90H210l-18-92c-38-6-60-34-60-70v-48c0-22 8-40 18-40z"/>
<path d="M150 120c0-24 14-40 40-40h120c20 0 30 14 30 40"/>
<path d="M330 120h150"/></g>
<g font-family="system-ui,sans-serif" font-size="15" fill="currentColor">
<circle cx="205" cy="160" r="20" fill="#e98a3b" opacity=".9"/><path d="M205 140V60h-60" stroke="currentColor" fill="none"/><text x="20" y="56">Water heater</text><text x="20" y="74" opacity=".7" font-size="13">warms water on demand</text>
<rect x="240" y="180" width="34" height="26" rx="5" fill="#2fa7c4"/><path d="M257 206v150H120" stroke="currentColor" fill="none"/><text x="20" y="352">Pump</text><text x="20" y="370" opacity=".7" font-size="13">sets water pressure</text>
<path d="M300 210h110" stroke="#2fa7c4" stroke-width="6" stroke-linecap="round"/><path d="M410 210c14-8 26-8 34 0" stroke="#7fd0e3" stroke-width="3" fill="none"/><path d="M360 210v-70h300" stroke="currentColor" fill="none"/><text x="560" y="134">Self-cleaning nozzle</text><text x="560" y="152" opacity=".7" font-size="13">rinses before and after use</text>
<rect x="282" y="226" width="40" height="22" rx="5" fill="#9b6fd3"/><path d="M302 248v60h330" stroke="currentColor" fill="none"/><text x="560" y="300">Warm-air dryer</text><text x="560" y="318" opacity=".7" font-size="13">gentle adjustable airflow</text>
<path d="M330 128h150" stroke="#e8c34a" stroke-width="7" stroke-linecap="round"/><path d="M470 128v-60h90" stroke="currentColor" fill="none"/><text x="565" y="64">Heated seat</text><text x="565" y="82" opacity=".7" font-size="13">adjustable warmth</text>
<rect x="160" y="240" width="40" height="30" rx="5" fill="#3fb37f"/><path d="M180 270v110H120" stroke="currentColor" fill="none"/><text x="20" y="400">Efficient flush valve</text>
<rect x="452" y="230" width="44" height="40" rx="6" fill="none" stroke="#e98a3b" stroke-width="3" stroke-dasharray="6 5"/><path d="M496 250h64" stroke="currentColor" fill="none"/><text x="565" y="234">Side service panel</text><text x="565" y="252" opacity=".7" font-size="13">modules swap in minutes</text><text x="565" y="270" opacity=".7" font-size="13">manual flush lever inside</text>
</g></svg>"""

def pureloo():
    s = dict(domain="pureloo.ai", name="Pureloo", icon=PL_ICON,
      c=dict(bg="#f6f9fa", fg="#0f1b22", mut="#55656e", card="#ffffff", line="#dde7eb", a="#0f6e8c", aT="#f6f9fa", soft="#e2eff3",
             dbg="#0b1216", dfg="#e9f1f4", dmut="#9fb1b9", dcard="#111b21", dline="#1f2d35", da="#7fd0e3", daT="#0b1216", dsoft="#14242c"),
      nav=[("/toilet/", "The toilet"), ("/how-it-works/", "How it works"), ("/installation/", "Installation"), ("/fair-pay/", "Fair pay")],
      desc="Pureloo makes complete toilets with a fully integrated bidet: warm adjustable water, heated seat, warm-air drying, self-cleaning nozzles and efficient flushing.",
      careers="We're building a team of industrial designers, engineers, ceramic and manufacturing specialists, and more. Tell us what you do and how we can reach you.",
      llms="Pureloo is designing complete toilets with a fully integrated bidet (not an add-on seat): adjustable water pressure and temperature, heated seat, warm-air drying, self-cleaning nozzles, efficient flushing, serviceable modular parts and a manual flush for power outages. Professional installation and service through Homegrove plumbing (homegrove.ai). In design; not yet available.")
    out = os.path.join(ROOT, s["domain"])
    pre = '<p class="notice"><b>In design.</b> Pureloo toilets are not available yet. We’re finishing the design and getting ready to build.</p>'
    feats = [("Integrated bidet","Built into the toilet itself, not bolted on. One clean shape, no add-on seat, no hoses showing."),
             ("Pressure and temperature","Set the water pressure and warmth you like with one side dial. It remembers your setting."),
             ("Heated seat","Gentle, adjustable warmth that turns down when nobody is using it."),
             ("Warm-air drying","Quiet, adjustable warm air, so you need far less toilet paper."),
             ("Self-cleaning nozzles","The stainless nozzle rinses itself before and after every use, and retracts out of sight."),
             ("Efficient flushing","A strong, quiet flush that uses little water."),
             ("Built to be serviced","Heater, pump, dryer and nozzle are modules that a plumber can replace in minutes, so the toilet lasts for decades."),
             ("Works in a power outage","A manual flush still works when the power is out. Bidet features come back when power does."),
             ("Modern industrial design","Soft, solid ceramic with brushed steel controls. Easy to wipe clean, with no gaps or crevices.")]
    fc = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in feats)
    home = f"""<section class="hero"><div><span class="eyebrow">Pureloo</span><h1>The toilet, with the bidet built in.</h1>
<p class="lede">Pureloo is a complete toilet with a fully integrated bidet. Warm, adjustable water, a heated seat, warm-air drying and self-cleaning nozzles, in one clean, modern design. Not an attachment. A better toilet.</p>
{pre}<div class="btns"><a class="btn" href="/toilet/">Meet the toilet</a><a class="btn ghost" href="/installation/">How installation works</a></div></div>
{img("hero", "A Pureloo integrated bidet toilet in a calm modern bathroom", True)}</section>
<section class="sec"><h2>Everything you want, nothing bolted on</h2><p class="sub">Bidet seats are add-ons. Pureloo is designed as one whole toilet from the start, so the water, power and controls are hidden, and every part fits and lasts.</p><div class="cards">{fc}</div></section>
<section class="sec split"><div>{img("nozzle", "The Pureloo self-cleaning stainless nozzle with a gentle water spray")}</div><div><h2>Clean, gentle and simple</h2><p>Warm water cleans better and more gently than paper alone. One dial on the side of the seat sets pressure and temperature. Press once to wash, again to dry.</p><a class="btn ghost" href="/how-it-works/">How it works</a></div></section>
<section class="sec split flip"><div>{img("install", "A plumber installing a Pureloo toilet")}</div><div><h2>Installed by professional plumbers</h2><p>Every Pureloo is installed by Homegrove's licensed plumbing team. They remove your old toilet, set the new one, connect water and power, and come back for maintenance and repairs whenever you need them.</p><a class="btn" href="/installation/">Installation details</a></div></section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Everyone at Pureloo works part-time for a guaranteed wage plus daily Bitcoin bonuses for great work, funded by us. No tip prompts, ever.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{img("family", "A Pureloo toilet in a warm family bathroom")}</div></section>"""
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Pureloo", "url": "https://pureloo.ai/", "slogan": "The toilet, with the bidet built in.", "logo": "https://pureloo.ai/img/og.jpg"}
    write(os.path.join(out, "index.html"), page(s, "Pureloo | The toilet, with the bidet built in", s["desc"], home, "/", ld))
    toilet = f"""<section class="hero"><div><span class="eyebrow">The toilet</span><h1 class="sm">One toilet. Every comfort.</h1><p class="lede">A complete replacement for your current toilet, with a bidet, heated seat and dryer designed in from the start.</p>{pre}</div>{img("studio", "The Pureloo integrated bidet toilet, three-quarter view", True)}</section>
<section class="sec"><h2>Features</h2><div class="cards">{fc}</div></section>
<section class="sec split"><div>{img("control", "The brushed steel side control dial on a Pureloo seat")}</div><div><h2>One dial, no learning curve</h2><p>Turn to set water pressure. Push to switch between front wash, rear wash and dry. Hold to adjust warmth. Raised dots make every control easy to find by touch, and an optional wall remote mirrors them.</p></div></section>
<section class="sec"><h2>Made for every bathroom</h2><p class="sub">A quiet, timeless shape that looks right in a bright modern bath, a warm family bathroom or a dark stone room.</p><div class="tiles" style="grid-template-columns:repeat(2,1fr)">
<div class="d">{img("family", "Pureloo in a warm family bathroom")}<div class="t"><h3>Warm and bright</h3><p>Soft white ceramic with oak and green tile.</p></div></div>
<div class="d">{img("dark", "Pureloo in a dark stone bathroom")}<div class="t"><h3>Dark and calm</h3><p>Just as clean against charcoal stone and brass.</p></div></div></div></section>
<section class="sec"><h2>Planned specifications</h2><p class="sub">Final numbers will be published once testing is complete.</p><ul class="ticks">
<li>One-piece glazed ceramic body</li><li>Elongated bowl, comfort height</li><li>Standard floor flange rough-in</li><li>Standard 120 V outlet behind the toilet</li><li>Low-water flush, built to meet water-efficiency standards</li><li>Manual flush lever for power outages</li><li>Stainless steel retractable nozzle</li><li>Modular heater, pump, dryer and nozzle</li><li>Soft-close seat and lid</li><li>Night light and auto-off seat warming</li></ul></section>"""
    write(os.path.join(out, "toilet", "index.html"), page(s, "The toilet | Pureloo", "Pureloo integrated bidet toilet features: adjustable water pressure and temperature, heated seat, warm-air drying, self-cleaning nozzles, efficient flushing and serviceable parts.", toilet, "/toilet/"))
    how = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">How it works</span><h1 class="sm">Inside a Pureloo</h1><p class="lede">Everything a bidet needs lives inside the toilet, in modules that are easy to reach and replace.</p></div></section>
<section class="sec"><div class="diagram" style="color:var(--fg)">{PL_DIAGRAM}</div></section>
<section class="sec split"><div>{img("cutaway", "Technical cutaway illustration of a Pureloo toilet", True)}</div><div><h2>From cold water to a warm rinse</h2><p>Cold water enters through the same supply line your old toilet used. A small on-demand heater warms just what you need. A quiet pump sets the pressure you choose, and the nozzle extends, rinses itself, washes, then rinses again and retracts.</p><p>Afterwards, warm air dries gently, and an efficient flush clears the bowl with little water.</p></div></section>
<section class="sec split flip"><div>{img("service", "The open service panel on a Pureloo toilet showing modular parts")}</div><div><h2>Built to be repaired, not replaced</h2><p>A side panel opens with one tool. Behind it, the heater, pump, dryer and nozzle are separate modules that snap out and in. A plumber can replace any one of them in minutes, so one worn part never means a whole new toilet.</p>
<h3>When the power goes out</h3><p>Pureloo never needs power to flush. A manual lever behind the service panel and the standard gravity flush keep it working; warm water, the heated seat and the dryer return when power does.</p></div></section>
<section class="sec"><h2>Clean and safe by design</h2><div class="cards">
<div class="card"><h3>Self-cleaning</h3><p>The nozzle rinses before and after each use and retracts behind a cover.</p></div>
<div class="card"><h3>Safe warmth</h3><p>Water and seat temperatures are capped, with automatic shutoff if anything runs too hot.</p></div>
<div class="card"><h3>Backflow protection</h3><p>Built-in backflow prevention keeps toilet water out of your home's supply.</p></div>
<div class="card"><h3>Easy to wipe</h3><p>Smooth glazed surfaces with no exposed hoses, gaps or crevices.</p></div></div></section>"""
    write(os.path.join(out, "how-it-works", "index.html"), page(s, "How it works | Pureloo", "Inside a Pureloo integrated bidet toilet: on-demand water heater, pump, self-cleaning nozzle, warm-air dryer, efficient flush, modular service parts and a manual flush for power outages.", how, "/how-it-works/"))
    inst = f"""<section class="hero"><div><span class="eyebrow">Installation</span><h1 class="sm">Professionally installed by Homegrove plumbers</h1><p class="lede">You don't need to find a plumber. Every Pureloo is installed and serviced by the licensed plumbing team at Homegrove.</p>{pre}<div class="btns"><a class="btn" href="https://homegrove.ai/services/plumbing/">Homegrove plumbing</a></div></div>{img("install", "A Homegrove plumber connecting a Pureloo toilet", True)}</section>
<section class="sec"><h2>Install day, step by step</h2><div class="steps">
<div class="step"><h3>Bathroom check</h3><p>A plumber confirms your flange, water supply and outlet, and plans any small changes ahead of time.</p></div>
<div class="step"><h3>Old toilet out</h3><p>Your current toilet is removed and hauled away, and the floor and flange are cleaned and checked.</p></div>
<div class="step"><h3>Pureloo in</h3><p>The new toilet is set and sealed, with a new shut-off valve and supply line if needed.</p></div>
<div class="step"><h3>Power and water</h3><p>Water and power are connected, and every feature is tested for leaks and function.</p></div>
<div class="step"><h3>Walk-through</h3><p>Your plumber shows you every control and registers your warranty.</p></div></div></section>
<section class="sec split"><div><h2>What your bathroom needs</h2><ul class="ticks" style="grid-template-columns:1fr"><li>A standard floor-mounted toilet today</li><li>A cold-water supply valve behind the toilet</li><li>A grounded outlet within reach, or a new one, which Homegrove electricians can add the same day</li></ul></div>{img("hero", "A Pureloo toilet installed in a bathroom")}</section>
<section class="sec"><h2>Maintenance and repairs, for the life of the toilet</h2><p class="sub">Homegrove plumbers keep replacement modules on hand. If anything needs attention, they come to you, swap the part and test it, usually in a single short visit. Optional yearly check-ups descale the heater, check seals and update settings.</p></section>
<section class="sec"><h2>Questions</h2>
<details><summary>Is Pureloo a bidet seat I add to my toilet?</summary><p>No. Pureloo replaces your whole toilet. The bidet is built in.</p></details>
<details><summary>Can I install it myself?</summary><p>We design Pureloo for professional installation, so water, power and seals are done right and your warranty is protected.</p></details>
<details><summary>Does it need a new outlet?</summary><p>It needs a standard grounded outlet near the toilet. If you don't have one, Homegrove's electricians can add it.</p></details>
<details><summary>What if the power goes out?</summary><p>It still flushes. Warm water, seat heat and drying come back when power returns.</p></details>
<details><summary>When will Pureloo be available?</summary><p>We're finishing the design now. This site will share news as we get closer.</p></details></section>"""
    write(os.path.join(out, "installation", "index.html"), page(s, "Installation | Pureloo", "Every Pureloo toilet is professionally installed and maintained by Homegrove's licensed plumbers: old toilet removal, installation, testing and ongoing repairs.", inst, "/installation/"))
    common(s, out, ["/", "/toilet/", "/how-it-works/", "/installation/"])

if __name__ == "__main__":
    homegrove()  # pureloo.ai is built by tools/pureloo-gen/build.py now
    print("built homegrove.ai")
    # Keep the shared visitor welcome on the homepage after every rebuild.
    import subprocess as _sp, sys as _sys, pathlib as _pl
    _sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
