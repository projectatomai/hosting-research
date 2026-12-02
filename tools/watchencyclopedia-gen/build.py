# Builds domain-sites/watchencyclopedia.org. Edit here, run `python3 build.py`, push main.
# Photos (gpt-image-2.6) are optional: put them in domain-sites/watchencyclopedia.org/img/<id>.webp
# and re-run; every page falls back to its drawing when a photo is missing.
import os, json, math, html
from html import escape as e

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", "..", "domain-sites", "watchencyclopedia.org"))
NAME = "Watch Encyclopedia"
URL = "https://watchencyclopedia.org"

def has_img(i): return os.path.exists(os.path.join(SITE, "img", i + ".webp"))

def photo(i, alt, fallback="", cls="pic", eager=False):
    if has_img(i):
        return f'<figure class="{cls}"><img src="/img/{i}.webp" alt="{e(alt)}" width="1200" height="800"{" fetchpriority=\"high\"" if eager else " loading=\"lazy\""}></figure>'
    return f'<figure class="{cls} art" role="img" aria-label="{e(alt)}">{fallback}</figure>' if fallback else ""

# ---------- drawings ----------
def dial_svg(size=420, hour=10, minute=9, second=36, subdial=True):
    c = size / 2; r = c - 12
    p = [f'<svg viewBox="0 0 {size} {size}" xmlns="http://www.w3.org/2000/svg" class="dial">',
         f'<circle cx="{c}" cy="{c}" r="{r}" fill="var(--dial)" stroke="var(--case)" stroke-width="10"/>',
         f'<circle cx="{c}" cy="{c}" r="{r-16}" fill="none" stroke="var(--tick)" stroke-opacity=".25"/>']
    for i in range(60):
        a = math.radians(i * 6 - 90); big = i % 5 == 0
        r1 = r - 18; r2 = r - (40 if big else 27)
        p.append(f'<line x1="{c+r1*math.cos(a):.1f}" y1="{c+r1*math.sin(a):.1f}" x2="{c+r2*math.cos(a):.1f}" y2="{c+r2*math.sin(a):.1f}" stroke="var(--tick)" stroke-width="{5 if big else 1.6}" stroke-linecap="round"/>')
    if subdial:
        sx, sy, sr = c, c + r * .42, r * .2
        p.append(f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="none" stroke="var(--tick)" stroke-opacity=".5"/>')
        for i in range(12):
            a = math.radians(i * 30 - 90)
            p.append(f'<line x1="{sx+sr*.82*math.cos(a):.1f}" y1="{sy+sr*.82*math.sin(a):.1f}" x2="{sx+sr*math.cos(a):.1f}" y2="{sy+sr*math.sin(a):.1f}" stroke="var(--tick)" stroke-opacity=".6"/>')
        p.append(f'<line class="sec" x1="{sx}" y1="{sy}" x2="{sx}" y2="{sy-sr*.85}" stroke="var(--accent)" stroke-width="2" stroke-linecap="round" style="transform-origin:{sx}px {sy}px"/>')
    def hand(deg, length, w, col):
        a = math.radians(deg - 90)
        return f'<line x1="{c - length*.12*math.cos(a):.1f}" y1="{c - length*.12*math.sin(a):.1f}" x2="{c+length*math.cos(a):.1f}" y2="{c+length*math.sin(a):.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    p.append(hand(hour * 30 + minute * .5, r * .5, 9, "var(--hand)"))
    p.append(hand(minute * 6, r * .74, 6, "var(--hand)"))
    p.append(f'<circle cx="{c}" cy="{c}" r="9" fill="var(--hand)"/><circle cx="{c}" cy="{c}" r="3.5" fill="var(--accent)"/>')
    p.append('</svg>')
    return "".join(p)

def gear(cx, cy, r, teeth, cls=""):
    pts = []
    for i in range(teeth * 2):
        a = math.pi * i / teeth; rr = r if i % 2 == 0 else r * .86
        pts.append(f"{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}")
    return f'<g class="{cls}"><polygon points="{" ".join(pts)}" fill="var(--soft)" stroke="var(--ink)" stroke-width="1.5"/><circle cx="{cx}" cy="{cy}" r="{r*.18:.1f}" fill="var(--bg)" stroke="var(--ink)" stroke-width="1.5"/></g>'

def train_svg():
    s = ['<svg viewBox="0 0 900 380" xmlns="http://www.w3.org/2000/svg" class="diagram">']
    s.append('<g font-family="system-ui,sans-serif" font-size="21" fill="var(--ink)" text-anchor="middle">')
    # barrel
    s.append('<circle cx="110" cy="190" r="78" fill="var(--soft)" stroke="var(--ink)" stroke-width="1.5"/>')
    sp = []
    for i in range(160):
        t = i / 159 * 6 * math.pi; rr = 12 + 9 * t / math.pi
        sp.append(f"{110+rr*math.cos(t):.1f},{190+rr*math.sin(t):.1f}")
    s.append(f'<polyline points="{" ".join(sp)}" fill="none" stroke="var(--accent)" stroke-width="2"/>')
    s.append(gear(250, 150, 50, 22)); s.append(gear(370, 210, 40, 18)); s.append(gear(480, 150, 34, 16))
    # escape wheel
    ew = []
    for i in range(30):
        a = 2 * math.pi * i / 30; rr = 46 if i % 2 == 0 else 34
        ew.append(f"{600+rr*math.cos(a):.1f},{210+rr*math.sin(a):.1f}")
    s.append(f'<polygon points="{" ".join(ew)}" fill="var(--soft)" stroke="var(--ink)" stroke-width="1.5"/><circle cx="600" cy="210" r="7" fill="var(--bg)" stroke="var(--ink)"/>')
    # pallet fork
    s.append('<path d="M640 150 L700 120 L760 150 M700 120 L700 70" fill="none" stroke="var(--ink)" stroke-width="5" stroke-linecap="round"/><circle cx="700" cy="120" r="6" fill="var(--accent)"/>')
    # balance wheel
    s.append('<g class="balance" style="transform-origin:790px 70px"><circle cx="790" cy="70" r="52" fill="none" stroke="var(--ink)" stroke-width="5"/><line x1="738" y1="70" x2="842" y2="70" stroke="var(--ink)" stroke-width="3"/><line x1="790" y1="18" x2="790" y2="122" stroke="var(--ink)" stroke-width="3"/></g>')
    hs = []
    for i in range(200):
        t = i / 199 * 8 * math.pi; rr = 4 + 3.2 * t / math.pi
        hs.append(f"{790+rr*math.cos(t):.1f},{70+rr*math.sin(t):.1f}")
    s.append(f'<polyline points="{" ".join(hs)}" fill="none" stroke="var(--accent)" stroke-width="1.4"/>')
    labels = [(110, 300, "Mainspring"), (250, 232, "Gear train"), (480, 108, "To the hands"), (600, 290, "Escape wheel"), (690, 205, "Pallet fork"), (800, 150, "Balance")]
    for x, y, t in labels: s.append(f'<text x="{x}" y="{y}">{t}</text>')
    s.append('</g></svg>')
    return "".join(s)

def quartz_svg():
    return '''<svg viewBox="0 0 900 220" xmlns="http://www.w3.org/2000/svg" class="diagram"><g font-family="system-ui,sans-serif" font-size="17" fill="var(--ink)" text-anchor="middle">
<rect x="30" y="80" width="140" height="90" rx="45" fill="var(--soft)" stroke="var(--ink)" stroke-width="1.5"/><text x="100" y="131">Battery</text>
<path d="M170 125 H230" stroke="var(--accent)" stroke-width="3" marker-end="url(#ar)"/>
<rect x="240" y="95" width="120" height="60" rx="30" fill="var(--soft)" stroke="var(--ink)" stroke-width="1.5"/><text x="300" y="131">Quartz</text><text x="300" y="185" font-size="14">32,768 a second</text>
<path d="M360 125 H420" stroke="var(--accent)" stroke-width="3" marker-end="url(#ar)"/>
<rect x="430" y="80" width="150" height="90" rx="14" fill="var(--soft)" stroke="var(--ink)" stroke-width="1.5"/><text x="505" y="120">Chip divides</text><text x="505" y="142">to 1 pulse a second</text>
<path d="M580 125 H640" stroke="var(--accent)" stroke-width="3" marker-end="url(#ar)"/>
<rect x="650" y="80" width="100" height="90" rx="14" fill="var(--soft)" stroke="var(--ink)" stroke-width="1.5"/><text x="700" y="120">Stepper</text><text x="700" y="142">motor</text>
<path d="M750 125 H800" stroke="var(--accent)" stroke-width="3" marker-end="url(#ar)"/>
<circle cx="840" cy="125" r="36" fill="var(--dial)" stroke="var(--ink)" stroke-width="1.5"/><line x1="840" y1="125" x2="840" y2="97" stroke="var(--accent)" stroke-width="2.5"/><text x="840" y="190">Hands</text></g>
<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--accent)"/></marker></defs></svg>'''

def wr_svg():
    rows = [("30 m / 3 bar", "Splashes, rain, hand washing", 1), ("50 m / 5 bar", "Brief swims in calm water", 2), ("100 m / 10 bar", "Swimming and snorkeling", 3), ("200 m / 20 bar", "Diving with a dive-rated watch", 4), ("300 m+", "Serious diving, built to dive standards", 5)]
    s = ['<svg viewBox="0 0 900 300" xmlns="http://www.w3.org/2000/svg" class="diagram"><g font-family="system-ui,sans-serif" font-size="17" fill="var(--ink)">']
    for i, (a, b, n) in enumerate(rows):
        y = 20 + i * 56
        s.append(f'<rect x="20" y="{y}" width="{120+n*60}" height="42" rx="21" fill="var(--accent)" fill-opacity="{.18+n*.14:.2f}"/><text x="40" y="{y+27}" font-weight="700">{a}</text><text x="{170+n*60}" y="{y+27}">{b}</text>')
    s.append('</g></svg>')
    return "".join(s)

def moon_svg():
    names = ["New", "Waxing crescent", "First quarter", "Waxing gibbous", "Full", "Waning gibbous", "Last quarter", "Waning crescent"]
    s = ['<svg viewBox="0 0 900 190" xmlns="http://www.w3.org/2000/svg" class="diagram"><g font-family="system-ui,sans-serif" font-size="13" fill="var(--ink)" text-anchor="middle">']
    r = 38
    for i in range(8):
        cx, cy = 56 + i * 112, 80
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#3b362f" stroke="var(--ink)" stroke-width="1.2"/>')
        th = 2 * math.pi * i / 8; rx = abs(math.cos(th)) * r
        if i == 4:
            s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="var(--accent)"/>')
        elif i != 0:
            if i < 4:
                outer = f"M{cx},{cy-r} A{r},{r} 0 0 1 {cx},{cy+r}"; sw = 1 if i > 2 else 0
            else:
                outer = f"M{cx},{cy-r} A{r},{r} 0 0 0 {cx},{cy+r}"; sw = 1 if i > 6 or i == 7 else 0
                sw = 1 if i == 7 else 0
                if i == 6: sw = 0
            if i in (2, 6):
                d = outer + " Z"
            else:
                d = outer + f" A{rx:.1f},{r} 0 0 {sw} {cx},{cy-r} Z"
            s.append(f'<path d="{d}" fill="var(--accent)"/>')
        s.append(f'<text x="{cx}" y="150">{names[i]}</text>')
    s.append('</g></svg>')
    return "".join(s)

# ---------- layout ----------
NAV = [("/how-watches-work/", "How they work"), ("/movements/", "Movements"), ("/complications/", "Complications"), ("/styles/", "Styles"), ("/materials/", "Materials"), ("/history/", "History"), ("/care/", "Care"), ("/glossary/", "Glossary")]

CSS = """*{box-sizing:border-box}:root{--bg:#f6f2ea;--fg:#1d1a16;--ink:#2a251e;--mut:#625a4e;--card:#fffdf8;--line:#e2d9c9;--soft:#ece4d4;--accent:#9a6b2c;--dial:#fbf8f1;--case:#b9ac95;--tick:#2a251e;--hand:#1d1a16}
@media (prefers-color-scheme:dark){:root{--bg:#121110;--fg:#f1ece2;--ink:#e8e0d2;--mut:#ada393;--card:#1a1917;--line:#2e2b27;--soft:#26231f;--accent:#d5a35a;--dial:#1d1b18;--case:#5d564b;--tick:#e8e0d2;--hand:#f1ece2}}
html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--fg);font:18px/1.65 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;-webkit-font-smoothing:antialiased}
a{color:inherit}img{max-width:100%;height:auto;display:block}.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.sans,header,nav,.k,.btn,footer,.toc,.crumbs,.tag,input,.chip{font-family:system-ui,-apple-system,"Segoe UI",sans-serif}
header{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:20px 0;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;font-size:20px;text-decoration:none;letter-spacing:.01em}
.brand svg{width:30px;height:30px}
nav{display:flex;gap:6px 16px;flex-wrap:wrap}nav a{color:var(--mut);text-decoration:none;font-size:15px}nav a:hover,nav a[aria-current]{color:var(--fg)}
.menu{display:none;font:inherit;font-size:15px;background:none;border:1px solid var(--line);border-radius:999px;padding:6px 14px;color:var(--fg)}
h1,h2,h3{font-weight:700;letter-spacing:-.015em;line-height:1.12}
h1{font-size:clamp(38px,6vw,68px);margin:0 0 18px}h2{font-size:clamp(28px,3.8vw,40px);margin:0 0 12px}h3{font-size:22px;margin:0 0 6px}
.lede{font-size:21px;color:var(--mut);max-width:640px;margin:0 0 28px}
.hero{display:grid;grid-template-columns:1.1fr 1fr;gap:40px;align-items:center;padding:48px 0 64px}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn{display:inline-block;padding:12px 22px;border-radius:999px;background:var(--fg);color:var(--bg);text-decoration:none;font-weight:600;font-size:16px;border:1px solid var(--fg)}
.btn.ghost{background:transparent;color:var(--fg);border-color:var(--line)}
.dial{width:100%;max-width:440px;margin:0 auto;display:block;filter:drop-shadow(0 18px 40px rgba(0,0,0,.18))}
.dial .sec{animation:tick 60s steps(60) infinite}@keyframes tick{to{transform:rotate(360deg)}}
.diagram{width:100%;height:auto;display:block}.balance{animation:swing 1s ease-in-out infinite alternate}@keyframes swing{from{transform:rotate(-150deg)}to{transform:rotate(150deg)}}
@media (prefers-reduced-motion:reduce){.dial .sec,.balance{animation:none}}
.pic{margin:0;border-radius:24px;overflow:hidden;background:var(--soft)}.pic img{width:100%;height:100%;object-fit:cover}
.pic.art{background:none;border-radius:0;overflow:visible}
.sec-b{padding:64px 0;border-top:1px solid var(--line)}p.sub{color:var(--mut);max-width:680px;margin:0 0 32px;font-size:19px}
.k{margin:0 0 8px;font-size:12.5px;color:var(--accent);text-transform:uppercase;letter-spacing:.14em;font-weight:700}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:22px 24px;text-decoration:none;display:block}
a.card:hover{border-color:var(--accent)}.card p.k{color:var(--accent);font-size:12.5px}.card p{margin:0;color:var(--mut);font-size:17px}.card .k{margin-bottom:6px}
.card .pic{margin:-22px -24px 18px;border-radius:20px 20px 0 0;aspect-ratio:3/2}
.split{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}
.panel{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:26px}
.page-h{padding:44px 0 26px;max-width:780px}.crumbs{font-size:14px;color:var(--mut);margin-bottom:14px}.crumbs a{color:var(--mut)}
.layout{display:grid;grid-template-columns:220px 1fr;gap:48px;padding-bottom:64px}
.toc{position:sticky;top:20px;align-self:start;font-size:14.5px;border-left:2px solid var(--line);padding-left:14px}
.toc b{display:block;margin-bottom:8px;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--mut)}
.toc a{display:block;color:var(--mut);text-decoration:none;padding:3px 0}.toc a:hover{color:var(--fg)}
article{max-width:760px}article h2{font-size:30px;margin:44px 0 10px;scroll-margin-top:20px}article h2:first-child{margin-top:0}
article h3{margin:28px 0 6px}article p,article li{color:var(--fg)}article .fig{margin:24px 0 30px}
.entry{border-top:1px solid var(--line);padding:26px 0}.entry:first-of-type{border-top:0;padding-top:0}
.facts{display:grid;grid-template-columns:auto 1fr;gap:4px 16px;font-size:16px;margin:12px 0 0;padding:14px 18px;background:var(--card);border:1px solid var(--line);border-radius:14px}
.facts dt{color:var(--mut);font-family:system-ui,sans-serif;font-size:14px;padding-top:2px}.facts dd{margin:0}
.tl{list-style:none;padding:0;margin:0;border-left:2px solid var(--line)}
.tl li{position:relative;padding:0 0 26px 26px}.tl li:before{content:"";position:absolute;left:-7px;top:9px;width:12px;height:12px;border-radius:50%;background:var(--accent)}
.tl .yr{font-family:system-ui,sans-serif;font-weight:700;font-size:15px;color:var(--accent);display:block}
.gl input{width:100%;font-size:17px;padding:13px 18px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--fg);margin:0 0 20px}
.gl dl{margin:0}.gl dt{font-weight:700;font-size:20px;margin-top:20px}.gl dd{margin:2px 0 0;color:var(--mut)}
.letters{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}.chip{font-size:13px;padding:4px 10px;border:1px solid var(--line);border-radius:999px;text-decoration:none;color:var(--mut)}
.callout{border-left:3px solid var(--accent);padding:4px 0 4px 18px;color:var(--mut);margin:24px 0}
.note{color:var(--mut);font-size:15px}
footer{border-top:1px solid var(--line);padding:24px 0 44px;color:var(--mut);font-size:14px;display:flex;gap:18px;flex-wrap:wrap;justify-content:space-between}
footer a{color:var(--mut)}
@media (max-width:860px){.hero,.split{grid-template-columns:1fr}.hero{padding-top:20px}.layout{grid-template-columns:1fr;gap:20px}.toc{position:static;border:0;padding:0;display:flex;flex-wrap:wrap;gap:4px 14px}.toc b{width:100%}
.menu{display:inline-block}nav{display:none;width:100%;padding-top:6px}nav.open{display:flex}}
"""

LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="13" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M16 8v8l5 3" stroke="#b07a33" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg>'
FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='14' fill='%23f6f2ea' stroke='%231d1a16' stroke-width='2.5'/%3E%3Cpath d='M16 8v8l5 3' stroke='%23b07a33' stroke-width='2.8' fill='none' stroke-linecap='round'/%3E%3C/svg%3E"

def page(path, title, desc, body, full_title=None, schema=None):
    t = full_title or f"{title} | {NAME}"
    navh = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{n}</a>' for h, n in NAV)
    og = f"{URL}/img/og.jpg" if os.path.exists(os.path.join(SITE, "img", "og.jpg")) else ""
    ld = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{URL}{path}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{URL}{path}">{f'<meta property="og:image" content="{og}"><meta name="twitter:card" content="summary_large_image">' if og else ''}
<meta name="theme-color" content="#f6f2ea" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#121110" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{FAV}"><style>{CSS}</style>{ld}</head><body><div class="wrap">
<header><a class="brand" href="/">{LOGO}{NAME}</a><button class="menu" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav">{navh}</nav></header>
{body}
<footer><span>&copy; {NAME}</span><span><a href="/about/">About</a> &middot; <a href="/careers/">Careers</a> &middot; <a href="/privacy/">Privacy</a></span></footer>
</div><script>(function(){{var b=document.querySelector('.menu'),n=document.getElementById('nav');b.addEventListener('click',function(){{var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}})}})();</script></body></html>"""

def article_page(path, kicker, title, lede, sections, desc, extra_top=""):
    toc = "".join(f'<a href="#{sid}">{e(h)}</a>' for sid, h, _ in sections)
    arts = "".join(f'<h2 id="{sid}">{e(h)}</h2>{b}' for sid, h, b in sections)
    body = f"""<div class="page-h"><div class="crumbs"><a href="/">Home</a> / {e(title)}</div><p class="k">{kicker}</p><h1>{e(title)}</h1><p class="lede">{lede}</p></div>{extra_top}
<div class="layout"><aside class="toc"><b>On this page</b>{toc}</aside><article>{arts}</article></div>"""
    schema = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "publisher": {"@type": "Organization", "name": NAME}}
    return page(path, title, desc, body, schema=schema)

def facts(d): return '<dl class="facts">' + "".join(f"<dt>{e(k)}</dt><dd>{v}</dd>" for k, v in d) + "</dl>"

# ---------- content ----------
MOVEMENTS = [
 ("manual", "Hand-wound mechanical", "The oldest wristwatch movement. You turn the crown each day to tighten the mainspring, which then slowly unwinds through the gear train and escapement to drive the hands.",
  [("Power", "Mainspring, wound by hand"), ("Typical reserve", "About 38 to 72 hours, some much longer"), ("Accuracy", "Often within a few seconds to about 20 seconds a day"), ("Good to know", "Thin and light, since there is no rotor. Winding becomes a small daily habit.")]),
 ("automatic", "Automatic (self-winding) mechanical", "A hand-wound movement with a weighted rotor added. Every movement of your wrist swings the rotor, which winds the mainspring through a set of reverser wheels.",
  [("Power", "Mainspring, wound by wrist motion"), ("Typical reserve", "About 38 to 80 hours"), ("Accuracy", "Similar to hand-wound"), ("Good to know", "Stops if left off the wrist past its reserve. A watch winder or a few crown turns restarts it.")]),
 ("quartz", "Quartz", "A battery sends current through a tiny quartz crystal tuned to vibrate 32,768 times a second. A circuit counts those vibrations and pulses a stepper motor once a second.",
  [("Power", "Battery, usually lasting 2 to 5 years"), ("Accuracy", "Usually within about 15 seconds a month; high-accuracy versions within about 10 seconds a year"), ("Good to know", "Tough, thin and low upkeep. The seconds hand ticks once per second.")]),
 ("solar", "Solar quartz", "A quartz watch whose dial hides a light cell. Daylight or room light charges a rechargeable cell, so there is no battery to swap.",
  [("Power", "Light, stored in a rechargeable cell"), ("Typical reserve", "Months in darkness, often longer in power-save mode"), ("Good to know", "Leave it in the light now and then. The rechargeable cell can last well over a decade.")]),
 ("autoquartz", "Self-charging quartz", "Combines an automatic-style rotor with quartz timekeeping. The rotor spins a tiny generator that charges a capacitor, which then runs a normal quartz circuit.",
  [("Power", "Wrist motion turned into electricity"), ("Accuracy", "Quartz accuracy"), ("Good to know", "Quartz precision with no battery changes, as long as it gets worn.")]),
 ("glide", "Glide-wheel hybrid", "A mechanical mainspring drives the gear train, but instead of a ticking escapement, a small generator and a quartz reference brake the final wheel electronically. The seconds hand sweeps in one smooth, silent motion.",
  [("Power", "Mainspring, hand or self-wound"), ("Accuracy", "Close to quartz"), ("Good to know", "A rare design that blends both worlds.")]),
 ("radio", "Radio-controlled", "A quartz watch with a small antenna that listens for a time signal broadcast from a long-wave transmitter, and corrects itself, usually overnight.",
  [("Power", "Battery or solar"), ("Accuracy", "Matches the broadcast atomic time whenever it syncs"), ("Good to know", "Only syncs where a signal reaches. Some models use satellite signals instead, and work worldwide outdoors.")]),
 ("smart", "Smartwatch", "A small wrist computer with a screen, processor, sensors and radios. The time comes from your phone or network, so it is effectively always right.",
  [("Power", "Rechargeable battery, often charged daily or every few days"), ("Accuracy", "Synced to network time"), ("Good to know", "Does far more than tell time, but depends on charging and software updates.")]),
]

COMPLICATIONS = [
 ("date", "Date", "Shows the day of the month in a small window. A wheel printed 1 to 31 advances once each night around midnight. In months shorter than 31 days, a simple date needs to be moved forward by hand."),
 ("day-date", "Day and date", "Adds the day of the week, either in a second window or spelled out beside the date."),
 ("gmt", "GMT and dual time", "An extra hour hand that goes around once every 24 hours, read against a 24-hour scale on the dial or bezel. Set it to a second time zone and you can read home time and local time at a glance."),
 ("world-time", "World time", "A rotating ring of city names and a 24-hour ring show the time in all 24 standard time zones at once."),
 ("chronograph", "Chronograph", "A stopwatch built into the watch. Pushers start, stop and reset a central seconds hand, while small subdials count elapsed minutes and hours. Tachymeter scales on the bezel turn a timed distance into an average speed."),
 ("flyback", "Flyback chronograph", "A chronograph that can be reset and restarted with a single press while running, once prized by pilots timing successive legs of a flight."),
 ("moonphase", "Moon phase", "A disc painted with two moons turns slowly behind a curved opening to show the moon's phase. A common gear ratio is off by about one day every two and a half years; finer designs stay right for over a century."),
 ("power-reserve", "Power reserve indicator", "A small hand that shows how much energy is left in the mainspring, like a fuel gauge."),
 ("annual", "Annual calendar", "Knows which months have 30 days and which have 31, so it only needs one correction a year, at the end of February."),
 ("perpetual", "Perpetual calendar", "Tracks the date, day, month and leap-year cycle mechanically. Most will not need a date correction until the year 2100, which skips its leap day."),
 ("alarm", "Alarm", "A second mainspring powers a small hammer that buzzes against a pin or the case at a time you set."),
 ("repeater", "Minute repeater", "Chimes the time on demand. Slide a lever and tiny hammers strike gongs: low tones for hours, paired tones for quarter hours, high tones for minutes. Among the hardest mechanisms to build."),
 ("tourbillon", "Tourbillon", "Puts the escapement and balance in a small rotating cage, usually turning once a minute, to average out the effect of gravity when a watch sits in one position. Today it is admired mostly as a feat of craft."),
 ("equation", "Equation of time", "Shows the difference between clock time and solar time, which drifts by up to about 16 minutes over the year."),
]

STYLES = [
 ("dive", "Dive watch", "Built for underwater timing. A one-way rotating bezel marks the start of a dive; it can only turn in the direction that shortens remaining time. Bold glowing markers, a screw-down crown and water resistance of at least 100 meters are typical, and dive standards add checks for legibility, shock and magnetism.", "A diver checks a rotating bezel before descending."),
 ("pilot", "Pilot watch", "Made to be read fast from a cockpit: very large, high-contrast numerals on a dark dial, oversized crowns for gloved hands, and often a triangle at 12 o'clock. Some add slide-rule bezels for flight math."),
 ("field", "Field watch", "Rooted in military issue watches: simple, rugged, very legible, usually with a 24-hour inner track, a matte dial and a sturdy cloth or leather strap."),
 ("dress", "Dress watch", "Thin enough to slip under a shirt cuff, with a clean dial, few or no extra functions, and usually a leather strap. Restraint is the point."),
 ("racing", "Racing chronograph", "A chronograph with a tachymeter bezel and contrasting subdials, made for timing laps and reading average speed."),
 ("travel", "Travel and GMT", "Adds a second time zone through a 24-hour hand and bezel, sometimes with a local hour hand that jumps independently so the date stays correct after a flight."),
 ("digital", "Digital", "Shows numbers on an LCD or LED instead of hands. Often packs alarms, stopwatches, timers and backlights into a light, tough case."),
 ("smart", "Smartwatch", "A wearable computer with a touchscreen. Notifications, maps, health sensors and payments, with timekeeping almost as an afterthought."),
]

HISTORY = [
 ("c. 1300s", "Mechanical clocks appear in European towers, regulated by the verge escapement and a swinging foliot. They lose or gain many minutes a day."),
 ("c. 1500", "The coiled mainspring makes clocks portable. Small spring-driven timepieces, worn on chains or carried, follow in southern Germany and elsewhere."),
 ("1657", "Christiaan Huygens applies the pendulum to clocks, cutting errors from minutes to seconds a day."),
 ("1675", "The balance spring (hairspring) gives portable watches a natural rhythm of their own, and minute hands become practical."),
 ("1704", "Jewels drilled from ruby and sapphire begin to be used as bearings, reducing friction and wear."),
 ("c. 1755", "The detached lever escapement is invented in England. Refined over the next century, it becomes the heart of nearly every mechanical watch."),
 ("1761", "A marine chronometer keeps time well enough on a voyage to the Caribbean to find longitude at sea, changing navigation for good."),
 ("1770s", "Self-winding pocket watches with an oscillating weight are built in Switzerland and France."),
 ("1795", "The tourbillon is invented in Paris to offset gravity's pull on the balance."),
 ("1840s", "Keyless winding through the crown replaces separate winding keys."),
 ("1850s", "Factories in the United States begin making watches with interchangeable parts, bringing reliable watches to far more people."),
 ("1880s", "Railroads adopt strict watch standards after timing errors cause accidents. Standard time zones are agreed in 1884."),
 ("1910s", "Wristwatches move from novelty to necessity in the trenches of the First World War, where pulling out a pocket watch is impractical."),
 ("1923", "A self-winding wristwatch is patented in England, using a swinging weight."),
 ("1926", "The first truly sealed, water-resistant wristwatch case arrives, using screw-down parts."),
 ("1930s", "The full-rotor automatic winding system appears, winding in one or both directions."),
 ("1950s", "Purpose-built dive, pilot and travel watches emerge. In 1957 the first battery-powered electric wristwatch goes on sale."),
 ("1960", "Tuning-fork watches hum at 360 vibrations a second and become accurate enough for space missions."),
 ("1969", "The first quartz wristwatch goes on sale in Japan. The same year brings the first automatic chronograph movements."),
 ("1970s", "LED and then LCD digital watches arrive. Mass-produced, accurate quartz shakes the mechanical industry; many old workshops close."),
 ("1980s", "Simple plastic quartz watches with few parts revive watchmaking regions, and mechanical watches find new life as crafts."),
 ("1999", "A new co-axial escapement, designed in England in the 1970s, goes into series production, needing less lubrication."),
 ("2000s", "Silicon hairsprings and escapement parts, immune to magnetism and needing no oil, begin to appear."),
 ("2010s", "Smartwatches become everyday devices, measuring heart rate, steps and sleep, while mechanical watches thrive as objects people keep for life."),
]

GLOSSARY = [
 ("Amplitude", "How far the balance wheel swings each way, measured in degrees. Healthy watches often swing around 270 to 310 degrees when fully wound."),
 ("Analog", "A display with hands moving over a dial."),
 ("Applied index", "An hour marker made separately and fixed to the dial, rather than printed on it."),
 ("Arbor", "The axle that a wheel or pinion turns on."),
 ("Balance spring", "Also called the hairspring. The fine coiled spring that makes the balance wheel swing back and forth at a steady rate."),
 ("Balance wheel", "The weighted wheel that swings back and forth and sets the beat of a mechanical watch."),
 ("Barrel", "The drum that holds the mainspring. Its toothed edge drives the gear train."),
 ("Beat rate", "How many times the balance swings per hour. 28,800 vibrations per hour (4 Hz) is common today."),
 ("Bezel", "The ring around the crystal. It may be fixed, or rotate to track elapsed time or a second time zone."),
 ("Bridge", "A plate that holds the top pivots of wheels in place."),
 ("Caliber", "A specific movement design, often given a model number."),
 ("Caseback", "The back of the case. A display caseback has a clear window onto the movement."),
 ("Chapter ring", "The ring of minute or hour marks around the dial's edge."),
 ("Chronograph", "A watch with a built-in stopwatch."),
 ("Chronometer", "A watch tested and certified for high accuracy across several temperatures and positions."),
 ("Complication", "Any function beyond hours, minutes and seconds."),
 ("Crown", "The knob used to wind the watch and set the time. A screw-down crown seals against water."),
 ("Crystal", "The clear cover over the dial: acrylic, mineral glass or sapphire."),
 ("Dial", "The face of the watch."),
 ("Escapement", "The mechanism that releases the gear train one small step at a time, keeping the balance swinging and the hands moving at a steady pace."),
 ("Escape wheel", "The last wheel in the train, with specially shaped teeth that meet the pallet fork."),
 ("Exhibition caseback", "A caseback with a clear window."),
 ("Gasket", "A rubber ring that seals the case, crown or crystal against water and dust."),
 ("Gear train", "The series of wheels that carries power from the barrel to the escapement and drives the hands."),
 ("Guilloché", "A pattern cut into a dial or case with a rose engine lathe, catching light in fine lines."),
 ("Hacking seconds", "A feature that stops the seconds hand while you set the time, so you can sync to the second."),
 ("Isochronism", "A balance's ability to keep the same rate whether its swings are large or small."),
 ("Jewel", "A synthetic ruby used as a low-friction bearing. Most mechanical watches have about 17 to 25."),
 ("Lug", "The arms on the case where the strap or bracelet attaches."),
 ("Lume", "Glow-in-the-dark paint on hands and markers. Modern lume charges in light and is not radioactive."),
 ("Mainplate", "The base plate of the movement that everything else is built on."),
 ("Mainspring", "The coiled spring that stores the watch's energy."),
 ("Mechanical", "Powered by a mainspring and regulated by a balance and escapement, with no battery."),
 ("Movement", "The engine inside the case that keeps time."),
 ("Pallet fork", "The lever that rocks between the escape wheel and the balance, locking and releasing the train."),
 ("Pinion", "A small gear with few teeth, usually driven by a larger wheel."),
 ("Positions", "The orientations a watch is tested in, such as dial up or crown down. Gravity changes the rate slightly in each."),
 ("Power reserve", "How long a fully wound watch runs before stopping."),
 ("Pusher", "A button on the case, used for chronographs and quick-set functions."),
 ("Quartz", "A movement regulated by a vibrating quartz crystal and powered by electricity."),
 ("Rate", "How many seconds a watch gains or loses per day."),
 ("Regulator", "The part used to adjust the effective length of the hairspring, and so the rate."),
 ("Rotor", "The swinging weight that winds an automatic watch."),
 ("Sapphire crystal", "A very hard, scratch-resistant synthetic crystal."),
 ("Shock protection", "Spring-mounted jewels that protect the delicate balance pivots from knocks."),
 ("Skeleton", "A movement with metal cut away so you can see through it."),
 ("Subdial", "A small dial within the main dial, for seconds, chronograph counts or other readings."),
 ("Sweep seconds", "A central seconds hand that moves in many small steps per second, so it looks smooth."),
 ("Tachymeter", "A scale that converts the time taken to cover a known distance into speed."),
 ("Tourbillon", "A rotating cage holding the escapement, meant to average out gravity's effect."),
 ("Vibrations per hour", "The number of single swings the balance makes each hour. Two swings make one full oscillation."),
 ("Water resistance", "How well a watch keeps water out, given in meters, bar or atmospheres from a pressure test."),
 ("Winding stem", "The rod that connects the crown to the movement."),
 ("Wrist shot", "A photo of a watch being worn."),
]

MATERIALS = [
 ("steel", "Stainless steel", "The most common case metal. Most watch steel is a low-carbon alloy that resists rust and sweat, polishes to a mirror and can be brushed to a satin finish. Tough, repairable, and slightly heavy."),
 ("titanium", "Titanium", "About 40 percent lighter than steel, strong, and kind to skin. Its gray tone is a touch darker. Plain titanium scratches more easily, so many cases get a hardened surface treatment."),
 ("gold", "Gold", "Watch gold is usually 18 karat: 75 percent pure gold, alloyed with copper and silver for yellow, rose or white tones. Soft and heavy, and warm in color."),
 ("platinum", "Platinum", "Dense, very heavy, naturally white and resistant to tarnish. Hard to machine, so rare."),
 ("ceramic", "Ceramic", "Zirconium oxide fired at high heat. Nearly impossible to scratch in daily use, light, and colorfast, but it can crack from a hard knock."),
 ("bronze", "Bronze", "A copper alloy that develops a patina over time, so every case ages differently. Casebacks are often steel or titanium for comfort."),
 ("carbon", "Carbon composites", "Layers of carbon fiber or forged carbon set in resin. Very light, with a marbled pattern unique to each case."),
 ("resin", "Resin and plastics", "Light, easy to produce and very tough. Common on digital and sports watches."),
]
CRYSTALS = [("Acrylic", "Plastic. Warm and slightly domed, shatter-resistant, scratches easily but polishes out."), ("Mineral glass", "Hardened glass. More scratch-resistant than acrylic, can chip or crack."), ("Sapphire", "Synthetic sapphire, second only to diamond in hardness. Very hard to scratch; often given an anti-reflective coating.")]
STRAPS = [("Bracelet", "Linked metal, adjustable by adding or removing links."), ("Leather", "Comfortable and dressy; keep it away from water."), ("Rubber and silicone", "Waterproof and good for sport and diving."), ("Woven nylon", "Light, washable and secure, since it threads under the case.")]

CARE = [
 ("wr", "Water resistance, read plainly", f"<p>Water resistance numbers come from a pressure test in a lab, not a real dive. Treat them as a rough guide to what a watch is built for, not a depth limit.</p><div class='fig'>{wr_svg()}</div><ul><li>Never use the crown or pushers underwater unless the watch says it is made for it.</li><li>Screw the crown fully down before swimming, if it is a screw-down crown.</li><li>Gaskets age. Have water resistance checked every year or two if you swim with your watch.</li><li>Hot showers, saunas and hot tubs are hard on gaskets. Take the watch off.</li></ul>"),
 ("winding", "Winding and setting", "<p>Wind a hand-wound watch at about the same time each day, until you feel firm resistance, then stop. Automatics wind as you wear them; give one 20 to 30 crown turns if it has stopped.</p><p>Avoid changing the date between about 9 PM and 3 AM on many mechanical watches, when the date wheel is already engaged. Set the time past 6 o'clock first, then set the date.</p>"),
 ("service", "Servicing", "<p>Mechanical watches use tiny amounts of oil that thicken over time. A watchmaker takes the movement apart, cleans it, oils it, adjusts it and reseals the case. Many makers suggest a service every five to ten years, or sooner if the watch starts running fast, slow or stops early.</p><p>Quartz watches need a new battery every few years. Replace a dead one soon, since an old battery can leak.</p>"),
 ("magnetism", "Magnetism", "<p>Phones, laptop lids, speakers and bag clasps hold strong magnets. If they magnetize a steel hairspring, its coils stick together and the watch suddenly runs very fast. A watchmaker can demagnetize it in seconds. Some modern watches use silicon or special alloys that are unaffected.</p>"),
 ("cleaning", "Cleaning and storage", "<p>Wipe the case with a soft cloth. Clean a metal bracelet with a soft toothbrush and mild soapy water, if the watch is water resistant. Dry leather straps away from heat.</p><p>Store watches out of direct sun, away from magnets and away from each other so they don't scratch. A watch you won't wear for months can simply be left to stop.</p>"),
 ("accuracy", "Checking accuracy", "<p>Set your watch to an atomic time source, then check it at the same time each day for a week. Divide the total gain or loss by seven to get its daily rate. Many mechanical watches run within a few seconds to about 20 seconds a day; how you store it overnight (dial up, crown down) can nudge the rate a few seconds either way.</p>"),
]

def movements_page():
    secs = [("how", "How a mechanical movement works", f"""<p>Every mechanical watch does the same five things. A <b>mainspring</b> stores energy. A <b>gear train</b> carries that energy along and turns the hands. An <b>escapement</b> lets the energy out a little at a time. A <b>balance wheel</b> and its <b>hairspring</b> swing back and forth at a steady rhythm, setting the pace. And the <b>hands</b> show the result.</p>
<div class="fig">{photo("movement", "An open mechanical watch movement with gears and a balance wheel", train_svg(), cls="pic")}</div>
<p>The escapement is the clever part. The escape wheel pushes on the pallet fork, which gives the balance a small kick to keep it swinging. As the balance swings back, it unlocks the fork, letting the escape wheel move forward one tooth. That tick you hear is the fork locking and unlocking, usually 6 or 8 times a second.</p>""")]
    secs.append(("quartz", "How a quartz movement works", f"<p>Quartz crystal bends slightly when voltage is applied, and rings at a precise frequency when cut into a tiny tuning fork. Watch crystals are tuned to 32,768 vibrations a second, a number that halves neatly fifteen times down to exactly one pulse per second.</p><div class='fig'>{quartz_svg()}</div><p>Because quartz vibrates so fast and so steadily, a basic quartz watch is far more accurate than nearly any mechanical one.</p>"))
    for sid, n, d, f in MOVEMENTS:
        secs.append((sid, n, f"<p>{d}</p>{facts(f)}"))
    secs.append(("choose", "Which is right for you", "<p>If you want a watch that is simply right and asks nothing of you, choose quartz, solar or radio-controlled. If you enjoy the craft, the sweep of a seconds hand and a small machine that runs on your own motion, choose mechanical. Neither is better. They are different answers to the same question.</p>"))
    return secs

def complications_page():
    secs = []
    for sid, n, d in COMPLICATIONS:
        extra = f"<div class='fig'>{moon_svg()}</div>" if sid == "moonphase" else ""
        secs.append((sid, n, f"<p>{d}</p>{extra}"))
    return secs

def styles_page():
    return [(sid, n, photo("style-" + sid, n, "", cls="pic fig") + f"<p>{d}</p>") for sid, n, d, *rest in STYLES]

def materials_page():
    secs = [(sid, n, f"<p>{d}</p>") for sid, n, d in MATERIALS]
    secs.append(("crystals", "Crystals", "".join(f"<h3>{a}</h3><p>{b}</p>" for a, b in CRYSTALS)))
    secs.append(("straps", "Straps and bracelets", "".join(f"<h3>{a}</h3><p>{b}</p>" for a, b in STRAPS) + "<p>Strap width is measured between the lugs in millimeters. Spring bars make most straps easy to swap at home with a simple tool.</p>"))
    secs.append(("lume", "Lume", "<p>Early glowing dials used radium, which was dangerous to the people who painted them. Today's lume uses strontium aluminate, which charges in light and glows for hours, safely. Some watches use tiny sealed tubes of tritium gas that glow on their own for years.</p>"))
    return secs

def history_page():
    tl = "".join(f'<li><span class="yr">{y}</span>{e(t)}</li>' for y, t in HISTORY)
    return f"""<div class="page-h"><div class="crumbs"><a href="/">Home</a> / History</div><p class="k">Seven centuries</p><h1>A short history of the watch</h1><p class="lede">From iron tower clocks that drifted by the hour to wrist computers synced to atomic time.</p></div>
{photo("history", "An antique open-face pocket watch on a wooden desk beside old tools", "", cls="pic fig")}
<div class="layout"><aside class="toc"><b>Eras</b><a href="#early">Early clocks</a><a href="#pocket">Pocket watches</a><a href="#wrist">The wristwatch</a><a href="#quartz">Quartz and after</a></aside><article><ol class="tl">{tl}</ol>
<p class="callout">Dates mark when an idea first appeared or became practical. Many inventions were improved for decades before they became common.</p></article></div>"""

def glossary_page():
    letters = sorted({t[0][0].upper() for t in GLOSSARY})
    chips = "".join(f'<a class="chip" href="#g-{l}">{l}</a>' for l in letters)
    items, cur = [], None
    for t, d in GLOSSARY:
        L = t[0].upper()
        anchor = f' id="g-{L}"' if L != cur else ""; cur = L
        items.append(f'<div class="g" data-t="{e((t+" "+d).lower())}"><dt{anchor}>{e(t)}</dt><dd>{e(d)}</dd></div>')
    return f"""<div class="page-h"><div class="crumbs"><a href="/">Home</a> / Glossary</div><p class="k">{len(GLOSSARY)} terms</p><h1>Glossary</h1><p class="lede">Watch words, explained in plain language.</p></div>
<div class="gl" style="max-width:780px;padding-bottom:64px"><input type="search" id="q" placeholder="Search terms" aria-label="Search the glossary"><div class="letters">{chips}</div><dl id="gl">{"".join(items)}</dl><p id="none" class="note" hidden>No terms match that search.</p></div>
<script>(function(){{var q=document.getElementById('q'),g=[].slice.call(document.querySelectorAll('.g')),n=document.getElementById('none');q.addEventListener('input',function(){{var v=q.value.trim().toLowerCase(),c=0;g.forEach(function(x){{var s=!v||x.dataset.t.indexOf(v)>-1;x.hidden=!s;if(s)c++}});n.hidden=c>0}})}})();</script>"""

def home():
    hero_art = photo("hero", "Close view of an open mechanical watch movement, its balance wheel and gears in warm light", dial_svg(), cls="pic", eager=True)
    topics = [("/how-watches-work/", "Start here", "How watches work", "The five parts every mechanical watch shares, and why quartz is so accurate.", "movement"),
              ("/movements/", "Engines", "Movements", "Hand-wound, automatic, quartz, solar, radio and smart, side by side.", "quartz"),
              ("/complications/", "Beyond the time", "Complications", "Dates, chronographs, moon phases, perpetual calendars and chiming repeaters.", "moonphase"),
              ("/styles/", "Families", "Styles", "Dive, pilot, field, dress, racing, travel, digital and smart.", "style-dive"),
              ("/materials/", "What they are made of", "Materials", "Steel, titanium, gold, ceramic, bronze, crystals, straps and lume.", "materials"),
              ("/history/", "Seven centuries", "History", "From tower clocks to wrist computers, in one timeline.", "history"),
              ("/care/", "Keep it running", "Care", "Water resistance, winding, servicing, magnetism and storage.", "care"),
              ("/glossary/", f"{len(GLOSSARY)} terms", "Glossary", "Every watch word, explained in plain language and searchable.", "")]
    cards = "".join(f'<a class="card" href="{h}">{photo(img, t, "", cls="pic") if img else ""}<p class="k">{k}</p><h3>{t}</h3><p>{d}</p></a>' for h, k, t, d, img in topics)
    did = [("32,768", "Times a second a watch quartz crystal vibrates."), ("28,800", "Vibrations per hour in a typical modern mechanical watch."), ("2100", "The next year most perpetual calendars need a correction."), ("17+", "Jewels in a typical mechanical movement, used as bearings.")]
    didh = "".join(f'<div class="card"><h3 style="font-size:34px;margin-bottom:4px">{a}</h3><p>{b}</p></div>' for a, b in did)
    body = f"""<section class="hero"><div><p class="k">A free, open reference</p><h1>Everything about watches, explained clearly.</h1>
<p class="lede">How they work, what the words mean, where they came from and how to care for them. Written in plain language, free for everyone, with no brand to sell.</p>
<div class="btns"><a class="btn" href="/how-watches-work/">How watches work</a><a class="btn ghost" href="/glossary/">Browse the glossary</a></div></div>
<div>{hero_art}</div></section>
<section class="sec-b"><p class="k">Explore</p><h2>Eight ways in</h2><p class="sub">Start with the basics, or jump to whatever you are curious about. Every page stands on its own.</p><div class="cards">{cards}</div></section>
<section class="sec-b split"><div><p class="k">Inside the case</p><h2>A tiny machine that never stops</h2><p class="sub">A mechanical watch beats several times every second, for years, powered by nothing but a coiled spring. Here is the path that energy takes.</p><a class="btn ghost" href="/how-watches-work/">Follow the power</a></div><div class="panel">{train_svg()}</div></section>
<section class="sec-b"><p class="k">Numbers worth knowing</p><h2>Small facts, big ideas</h2><div class="cards">{didh}</div></section>
<section class="sec-b split"><div class="panel">{quartz_svg()}</div><div><p class="k">Mechanical or quartz?</p><h2>Two answers to one question</h2><p class="sub">Quartz is precise and easy. Mechanical is craft you can hear. We explain both fairly, so you can choose what fits your life.</p><a class="btn ghost" href="/movements/">Compare movements</a></div></section>
<section class="sec-b"><p class="k">How we write</p><h2>Clear, fair and free</h2><div class="cards"><div class="card"><h3>Plain language</h3><p>Every term is explained the first time it appears, and again in the glossary.</p></div><div class="card"><h3>No brand to sell</h3><p>We describe ideas, mechanisms and styles, not products. No logos, no rankings, no ads.</p></div><div class="card"><h3>Careful with facts</h3><p>We check dates and figures against published histories and technical references, and fix mistakes when we find them.</p></div><div class="card"><h3>Free to read</h3><p>No account, no paywall, nothing to sign up for.</p></div></div></section>"""
    schema = {"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": URL + "/", "description": "A free, open encyclopedia of watches."}
    return page("/", "", "A free, open encyclopedia of watches: how they work, movements, complications, styles, materials, history, care and a plain-language glossary.", body, full_title=f"{NAME} | Everything about watches, explained clearly", schema=schema)

def how_page():
    secs = [("parts", "The parts of a watch", f"<div class='fig'>{photo('anatomy', 'A wristwatch shown from the front with its crown, bezel, dial and hands', '<div class=\"panel\" style=\"max-width:360px;margin:0 auto\">' + dial_svg(360) + '</div>')}</div><p>From the outside, a watch is a <b>case</b> holding a <b>dial</b> under a <b>crystal</b>, with <b>hands</b> that show the time. The <b>crown</b> on the side winds and sets it. A <b>bezel</b> rings the crystal, and <b>lugs</b> hold the strap. Inside sits the <b>movement</b>, the engine that keeps time.</p>"),
            ("five", "Five jobs every mechanical watch does", f"<div class='fig panel'>{train_svg()}</div><ol><li><b>Store energy.</b> A coiled mainspring in a drum called the barrel.</li><li><b>Carry it.</b> A gear train of wheels and pinions steps the power down.</li><li><b>Release it slowly.</b> The escapement lets the train move one tooth at a time.</li><li><b>Keep the beat.</b> The balance wheel and hairspring swing at a steady rhythm.</li><li><b>Show the time.</b> The motion works gear the hands so the hour hand turns once every 12 hours.</li></ol>"),
            ("escapement", "The escapement, slowly", "<p>Picture the escape wheel always trying to spin, pushed by the mainspring. The pallet fork blocks it. Each time the balance swings past center, a small pin on the balance knocks the fork sideways. That frees the escape wheel for an instant; it pushes the fork as it turns, and the fork passes that push back to the balance to keep it swinging. Then the other side of the fork catches the next tooth. Lock, push, lock, push: many times a second, for years.</p>"),
            ("quartz", "How quartz keeps time", f"<div class='fig panel'>{quartz_svg()}</div><p>A quartz watch swaps the spring and balance for a battery and a vibrating crystal. A circuit counts 32,768 vibrations, then sends one pulse to a tiny motor, which moves the seconds hand forward one step.</p>"),
            ("accuracy", "Why watches drift", "<p>Temperature changes the stiffness of a hairspring and the frequency of a quartz crystal. Gravity tugs differently on a balance depending on how the watch is held. Magnetism, wear and old oil all add small errors. Good watchmaking is the long work of making those errors smaller and more predictable.</p>"),
            ("next", "Where to go next", "<p>See every kind of <a href='/movements/'>movement</a>, the extra functions called <a href='/complications/'>complications</a>, or look up any term in the <a href='/glossary/'>glossary</a>.</p>")]
    return article_page("/how-watches-work/", "Start here", "How watches work", "A wristwatch is a machine for dividing time into equal pieces. Here is how it does that, in plain language.", secs, "How mechanical and quartz watches work: mainspring, gear train, escapement, balance wheel and quartz crystal, explained simply.")

def about_page():
    body = """<div class="page-h"><div class="crumbs"><a href="/">Home</a> / About</div><p class="k">About</p><h1>About Watch Encyclopedia</h1><p class="lede">We're building a free, open reference to watches: how they work, what they're made of, where they came from and how to look after them.</p></div>
<article style="padding-bottom:64px"><h2>What we cover</h2><p>Mechanisms, movements, complications, styles, materials, history and care. We write about ideas and techniques, not about which brand is best, and we never rank or review products.</p>
<h2>How we write</h2><p>We use plain language, explain every term, and keep each page useful on its own. Dates and numbers are checked against published histories and technical references. When a fact is uncertain or disputed, we say so.</p>
<h2>Independent</h2><p>Watch Encyclopedia isn't tied to any watchmaker or seller. We don't use makers' logos or trademarks, run ads, or take placements.</p>
<h2>Free for everyone</h2><p>Every page is free to read, with no account and nothing to sign up for.</p>
<h2>Growing</h2><p>We're adding entries every week, from individual mechanisms to the history of watchmaking regions.</p></article>"""
    return page("/about/", "About", "Watch Encyclopedia is a free, independent, plain-language reference to watches.", body)

def nf_page():
    body = f"""<section class="hero"><div><p class="k">404</p><h1>This page has stopped.</h1><p class="lede">We couldn't find that page. It may have moved, or it hasn't been written yet.</p><div class="btns"><a class="btn" href="/">Home</a><a class="btn ghost" href="/glossary/">Glossary</a></div></div><div>{dial_svg(360, 4, 4, 0, False)}</div></section>"""
    return page("/404", "Page not found", "That page could not be found.", body)

def write(rel, s):
    p = os.path.join(SITE, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(s)

def careers_page():
    body = """<main class="cr" style="padding-top:40px"><div class="crumbs"><a href="/">Home</a> / Careers</div>
<h1>Careers</h1>
<p>We're always glad to hear from people who love watches and clear writing: writers, editors, illustrators, photographers, watchmakers, historians and developers. Tell us what kind of work you'd like to do and how we can reach you.</p>
<p class="cr-bonus">All our roles are part-time, up to 39 hours a week. Team members can earn Bitcoin bonuses based on performance, and get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</p>
<form id="cr-form" novalidate>
<label for="cr-request">Your request for employment</label>
<textarea id="cr-request" name="request" required maxlength="4000" placeholder="What work would you like to do with us? Add an email or phone number so we can reply."></textarea>
<div class="cr-hp" aria-hidden="true"><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></div>
<button type="submit">Send request</button>
<p id="cr-msg" class="cr-msg" role="status" aria-live="polite"></p>
</form></main>
<link rel="stylesheet" href="/careers/careers.css"><script src="/careers/careers.js" defer></script>"""
    return page("/careers/", "Careers", "Careers at Watch Encyclopedia. Send us a short request for employment.", body)

def privacy_page():
    body = """<div class="page-h"><div class="crumbs"><a href="/">Home</a> / Privacy</div><h1>Privacy</h1><p class="lede">This website has no accounts, no cookies, no ads and no tracking. We don't collect personal information when you read it.</p></div>
<article style="padding-bottom:64px"><h2>Careers requests</h2><p>If you send a request for employment on our Careers page, we receive only what you type, and use it only to reply to you about working with us. We don't sell or share it.</p>
<h2>Where we host</h2><p>This site is hosted on Cloudflare, which processes basic request data (such as IP addresses) to deliver pages and keep the site secure.</p></article>"""
    return page("/privacy/", "Privacy", "Watch Encyclopedia privacy: no accounts, cookies, ads or tracking.", body)

def make_og():
    src, dst = os.path.join(SITE, "img", "hero.webp"), os.path.join(SITE, "img", "og.jpg")
    if os.path.exists(src) and not os.path.exists(dst):
        from PIL import Image
        im = Image.open(src).convert("RGB"); w, h = im.size; th = int(w * 630 / 1200)
        im.crop((0, (h - th) // 2, w, (h - th) // 2 + th)).resize((1200, 630)).save(dst, quality=85)

def main():
    make_og()
    write("index.html", home())
    write("how-watches-work/index.html", how_page())
    write("movements/index.html", article_page("/movements/", "Engines", "Movements", "The movement is the engine inside a watch. Here is every major kind, how each works, and what it is like to live with.", movements_page(), "Every kind of watch movement explained: hand-wound, automatic, quartz, solar, self-charging, hybrid, radio-controlled and smartwatch."))
    write("complications/index.html", article_page("/complications/", "Beyond the time", "Complications", "Watchmakers call any function beyond hours, minutes and seconds a complication. Some are everyday helpers, and some are among the most intricate machines ever made by hand.", complications_page(), "Watch complications explained: date, GMT, world time, chronograph, moon phase, annual and perpetual calendars, minute repeater, tourbillon and more."))
    write("styles/index.html", article_page("/styles/", "Families", "Watch styles", "Most watches belong to a family shaped by the job it was first made for. Knowing the families makes every watch easier to read.", styles_page(), "Watch styles explained: dive, pilot, field, dress, racing chronograph, travel GMT, digital and smartwatch.", photo("styles", "A row of unbranded wristwatches in different styles on a linen surface", "", cls="pic fig")))
    write("materials/index.html", article_page("/materials/", "What they are made of", "Materials", "Case metals, crystals, straps and glowing paint each change how a watch looks, feels, wears and ages.", materials_page(), "Watch materials explained: stainless steel, titanium, gold, platinum, ceramic, bronze, carbon, crystals, straps and lume.", photo("materials", "Small samples of steel, titanium, ceramic and bronze watch cases arranged on a table", "", cls="pic fig")))
    write("history/index.html", page("/history/", "History", "A short history of the watch, from tower clocks and pocket watches to quartz and smartwatches.", history_page()))
    write("care/index.html", article_page("/care/", "Keep it running", "Caring for a watch", "A little care keeps a watch accurate, sealed and good-looking for decades.", CARE, "How to care for a watch: water resistance ratings, winding, servicing, magnetism, cleaning, storage and checking accuracy.", photo("care", "A watchmaker's bench with small screwdrivers, tweezers and an open watch under a lamp", "", cls="pic fig")))
    write("glossary/index.html", page("/glossary/", "Glossary", "A plain-language glossary of watch terms, from amplitude to winding stem.", glossary_page()))
    write("about/index.html", about_page())
    write("careers/index.html", careers_page())
    write("privacy/index.html", privacy_page())
    write("404.html", nf_page())
    paths = ["/", "/how-watches-work/", "/movements/", "/complications/", "/styles/", "/materials/", "/history/", "/care/", "/glossary/", "/about/", "/careers/", "/privacy/"]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in paths) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n")
    write("llms.txt", f"# {NAME}\n\n> A free, open, plain-language encyclopedia of watches.\n\n" + "".join(f"- [{n}]({URL}{h})\n" for h, n in NAV) + f"- [About]({URL}/about/)\n")
    print("built", SITE)

if __name__ == "__main__":
    main()

# Keep the shared visitor welcome on the homepage after every rebuild.
import subprocess as _sp, sys as _sys, pathlib as _pl
_sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
