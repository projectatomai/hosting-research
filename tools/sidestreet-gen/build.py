# Builds domain-sites/sidestreetmakers.com (Side Street Makers, our outdoor furniture brand).
# Run: python3 tools/sidestreet-gen/build.py   Images: python3 tools/sites-gen/gen.py sidestreetmakers.com (on the Mac).
import os
D = "sidestreetmakers.com"
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "domain-sites", D)
NAME = "Side Street Makers"

CSS = """*{box-sizing:border-box}:root{--bg:#f3efe6;--fg:#1c2722;--mut:#5a625c;--card:#fbf9f4;--line:#e0d9cb;--a:#2c5446;--on:#f3efe6}
@media (prefers-color-scheme:dark){:root{--bg:#141815;--fg:#eee9de;--mut:#a7ab9f;--card:#1c211d;--line:#2c332e;--a:#9fc7b6;--on:#141815}}
html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
img{max-width:100%;height:auto;display:block}.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
header{display:flex;align-items:center;justify-content:space-between;padding:22px 0;gap:16px;flex-wrap:wrap}
.brand{font-weight:800;font-size:21px;letter-spacing:-.02em;color:var(--fg);text-decoration:none;display:flex;align-items:center;gap:10px}
.brand svg{width:30px;height:30px}
nav{display:flex;gap:20px;flex-wrap:wrap}nav a{color:var(--mut);text-decoration:none;font-size:15px}nav a:hover{color:var(--fg)}
.hero{display:grid;grid-template-columns:1fr 1.2fr;gap:36px;align-items:center;padding:40px 0 60px}
h1{font-size:clamp(40px,6.2vw,70px);line-height:1.03;margin:0 0 18px;letter-spacing:-.035em}
.lede{font-size:20px;color:var(--mut);max-width:520px;margin:0 0 28px}
.btn{display:inline-block;padding:13px 26px;border-radius:999px;background:var(--a);color:var(--on);text-decoration:none;font-weight:600}
.shot{border-radius:26px;overflow:hidden;background:var(--line)}
h2{font-size:clamp(28px,4vw,42px);letter-spacing:-.025em;line-height:1.1;margin:0 0 12px}
.sec{padding:60px 0;border-top:1px solid var(--line)}.sub{color:var(--mut);max-width:640px;margin:0 0 32px;font-size:18px}
.split{display:grid;grid-template-columns:1.1fr 1fr;gap:36px;align-items:center}.split.rev{grid-template-columns:1fr 1.1fr}.split.rev .shot{order:2}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px}.card h3{font-size:19px;margin:0 0 6px}.card p{margin:0;color:var(--mut)}
.items{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.item{background:var(--card);border:1px solid var(--line);border-radius:22px;overflow:hidden;display:flex;flex-direction:column}
.new-projects .shot img{width:100%;aspect-ratio:3/2;object-fit:cover}.new-projects figure{margin:0}.new-projects figcaption{color:var(--mut);font-size:13px;margin-top:8px}.new-projects .items{margin-top:24px}.new-projects .status{color:var(--mut);font-size:15px;margin:14px 0 0}.item .shot{border-radius:0}.item .t{padding:20px 22px 24px}.item h3{margin:0 0 4px;font-size:21px}.k{margin:0 0 8px;font-size:13px;color:var(--mut);text-transform:uppercase;letter-spacing:.09em}.item p{margin:0;color:var(--mut)}
ul.ticks{list-style:none;padding:0;margin:0;display:grid;gap:10px}ul.ticks li{padding-left:28px;position:relative}ul.ticks li:before{content:"";position:absolute;left:4px;top:.55em;width:10px;height:10px;border-radius:50%;background:var(--a)}
.sw{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:14px;margin:0;padding:0;list-style:none}
.sw li{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px;font-size:15px}
.sw i{display:block;height:58px;border-radius:10px;margin-bottom:10px;border:1px solid rgba(0,0,0,.08)}
.sw small{display:block;color:var(--mut);font-size:13px}
h3.swh{font-size:20px;margin:34px 0 14px}
.note{color:var(--mut);font-size:15px;padding:10px 0 44px}
footer{border-top:1px solid var(--line);padding:24px 0 40px;color:var(--mut);font-size:14px}
section.priv{padding:40px 0 56px;max-width:720px}section.priv h2{font-size:24px;margin-top:28px}a{color:inherit}
@media (max-width:860px){.hero,.split,.split.rev{grid-template-columns:1fr;gap:24px}.hero{padding:16px 0 40px}.split.rev .shot{order:0}.items{grid-template-columns:1fr}nav{gap:14px}}"""

CSS += """
:root{--bg:#f7f7f3;--fg:#141414;--mut:#50504d;--card:#fdfdfa;--line:#d7d7d1;--a:#151515;--on:#fff}
body{background:var(--bg)}.wrap{max-width:1250px;padding-inline:clamp(16px,4vw,44px)}
header{border-bottom:1px solid var(--line)}nav{gap:clamp(12px,2vw,24px)}
.brand svg{filter:grayscale(1) brightness(.68)}
.k,.piece span,.feature figcaption{font:600 11px/1.5 ui-monospace,monospace;letter-spacing:.13em;text-transform:uppercase}
.collection-hero{padding:clamp(24px,5vw,66px) 0 54px;display:grid;grid-template-columns:.75fr 1.55fr;gap:clamp(18px,4vw,56px);align-items:center}
.collection-hero h1{font-size:clamp(56px,7vw,106px);line-height:.91;letter-spacing:-.075em;margin:14px 0 20px}
.collection-hero .lede{font-size:clamp(16px,1.7vw,20px);max-width:29ch}
.btn{border-radius:3px}.btn span{padding-inline-start:10px}
.feature{margin:0;min-width:0}.feature img{width:100%;border-radius:3px;box-shadow:0 1px 0 #0002}
.feature figcaption{display:flex;justify-content:space-between;gap:12px;color:var(--mut);margin-top:11px}
.section-intro,.material-note{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:end}.section-intro .sub{margin:0 0 12px}
.section-intro h2{font-size:clamp(37px,5vw,64px);letter-spacing:-.065em}
.piece-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:24px 0 32px}
.piece{min-width:0}.piece-image{position:relative;aspect-ratio:4/3;overflow:hidden;background:#ddd;border-radius:3px;margin-bottom:14px}
.piece-image img{position:absolute;max-width:none;width:225%;height:auto;top:var(--y);left:var(--x)}
.piece-chair{--x:-2%;--y:-69%}.piece-loveseat{--x:-78%;--y:-52%}.piece-table{--x:-86%;--y:-99%}
.piece h3,.material-note h3{font-size:24px;line-height:1.12;margin:6px 0 8px;letter-spacing:-.04em}
.piece p,.material-note p{margin:0;color:var(--mut)}.piece span{color:var(--mut)}
.material-note{border-block:1px solid var(--line);padding:19px 0;align-items:center}
#bradenton .shot img{aspect-ratio:1340/686;object-fit:contain}.new-projects .shot,.shot{border-radius:3px}
.collection-intro .visitor-odometer{margin:0 0 20px}
@media(max-width:860px){.collection-hero{grid-template-columns:1fr;gap:25px;padding-bottom:40px}.collection-hero h1 br{display:none}.section-intro,.material-note{grid-template-columns:1fr;gap:9px}}
@media(max-width:580px){.piece-grid{grid-template-columns:1fr;gap:28px}.feature figcaption{font-size:9px}header{gap:11px}.sec{padding-block:42px}}
"""

ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%232c5446'/%3E"
        "%3Cpath d='M9 8h3v15H9zM14 8h3v15h-3zM19 8h3v15h-3zM7 17h18v3H7z' fill='%23f3efe6'/%3E%3C/svg%3E")
MARK = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#2c5446"/>'
        '<path d="M9 8h3v15H9zM14 8h3v15h-3zM19 8h3v15h-3zM7 17h18v3H7z" fill="#f3efe6"/></svg>')

NAV = '<nav><a href="/#chair">The Lowline chair</a><a href="/#lanai">Lanai collection</a><a href="/#hardware">Hardware</a><a href="/bed/">Bed</a><a href="/#bradenton">Bradenton</a><a href="/#factory">Factory</a></nav>'
FOOT = f'<footer>{NAME} <span aria-hidden="true">·</span> <a href="/privacy/">Privacy</a> <span aria-hidden="true">·</span> <a href="/careers/">Careers</a></footer>'
DESC = "Low outdoor lounge furniture built around solid recycled-plastic lumber, replaceable boards, and removable cushions. Designed for Florida lanais."

def head(title, desc, path, extra=""):
    url = f"https://{D}{path}"
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://{D}/img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f3efe6"><link rel="icon" href="{ICON}">
<style>{CSS}</style>{extra}</head><body>"""

def top():
    return f'<div class="wrap"><header><a class="brand" href="/">{MARK}{NAME}</a>{NAV}</header>'

CHAIR_COLORS = [("Harbor White", "#eeebe3", "Bright and clean on any porch"), ("Driftwood Gray", "#9a958c", "Soft, weathered gray"),
                ("Cedar", "#a8653a", "Warm, classic wood tone"), ("Weathered Teak", "#b8936a", "Light honey brown"),
                ("Forest Green", "#2f5240", "Deep, traditional green"), ("Lake Blue", "#2f5c7a", "Calm, dusky blue"),
                ("Sunflower", "#e2b23a", "Cheerful yellow"), ("Coal Black", "#24262a", "Sharp and modern")]
CUSHION_COLORS = [("Canvas", "#ddd3c1"), ("Charcoal", "#43464a"), ("Sea Glass", "#9cc3b5"), ("Navy", "#22324d"),
                  ("Brick", "#a5473a"), ("Stripe Navy & White", "repeating-linear-gradient(90deg,#22324d 0 10px,#f1ede4 10px 20px)")]

def sw(name, color, note=""):
    bg = color if color.startswith("#") else color
    return f'<li><i style="background:{bg}"></i>{name}' + (f"<small>{note}</small>" if note else "") + "</li>"

index = head(f"{NAME} | Recycled-plastic furniture for the lanai", DESC, "/", '<link rel="stylesheet" href="/assets/visitor-odometer.v1.css"><script src="/assets/visitor-odometer.v1.js" defer></script>') + top() + f"""
<main>
<section class="collection-hero" aria-labelledby="home-title">
<div class="collection-intro">
<div data-visitor-odometer data-visitor-site="sidestreetmakers"></div>
<p class="k">SIDE STREET MAKERS / COLLECTION 01</p>
<h1 id="home-title">A better seat<br> outside.</h1>
<p class="lede">Low lounge furniture for the Florida lanai. Solid recycled-plastic lumber, deep gray cushions, and a table worth pulling up to.</p>
<a class="btn" href="#lanai">Explore the collection <span aria-hidden="true">↓</span></a>
</div>
<figure class="feature"><img src="/img/lanai-original.webp" width="1440" height="960" alt="Two low white lounge chairs and a loveseat with deep gray cushions around a wide, gray-topped coffee table on a screened Florida lanai" fetchpriority="high"><figcaption><span>01 / THE LANAI SET</span><span>Original concept rendering</span></figcaption></figure>
</section>

<section class="sec new-projects" id="lanai" aria-labelledby="lanai-title">
<div class="section-intro"><div><p class="k">THE PRODUCT / IN DEVELOPMENT</p><h2 id="lanai-title">White frames. Deep cushions.</h2></div><p class="sub">We’re developing a low lounge chair and two-seat loveseat around one material: solid recycled-plastic lumber. Start with a white frame, a deep gray seat and back, and the matching white-base, gray-top table.</p></div>
<div class="piece-grid">
<article class="piece"><div class="piece-image piece-chair"><img src="/img/lanai-original.webp" alt="Detail of the original low lounge chair with a broad white arm and deep cushion" loading="lazy"></div><span>01 / SIT</span><h3>Lounge chair</h3><p>A low, angled seat with wide arms and a thick, removable cushion.</p></article>
<article class="piece"><div class="piece-image piece-loveseat"><img src="/img/lanai-original.webp" alt="Detail of the two-seat white loveseat with gray back cushions" loading="lazy"></div><span>02 / SHARE</span><h3>Loveseat</h3><p>Two deep seats. Same low profile and replaceable frame boards.</p></article>
<article class="piece"><div class="piece-image piece-table"><img src="/img/lanai-original.webp" alt="Detail of the gray slatted coffee-table top and white base" loading="lazy"></div><span>03 / SET DOWN</span><h3>Coffee table</h3><p>A low gray slatted top on a solid white base, with a compact side table planned.</p></article>
</div>
<div class="material-note"><div><p class="k">THE BUILD</p><h3>Replace a part, not the set.</h3></div><p>The design calls for bolted boards rather than a glued shell, replaceable 316 stainless steel hardware, and removable outdoor covers. The goal is to repair an arm, slat, or cushion without replacing the furniture.</p></div>
<p class="status">Concept illustrations. Dimensions, testing and production are still ahead. Ordering is not open.</p>
</section>

<section class="sec new-projects" id="chair" aria-labelledby="chair-title">
<div class="section-intro"><div><p class="k">NEW CONCEPT / THE LOWLINE</p><h2 id="chair-title">The Lowline chair.</h2></div><p class="sub">An Adirondack in how it sits, not how it looks. We kept the low seat, gentle recline and easy arms. The fan back and bulky paddles are gone.</p></div>
<figure class="feature"><img src="/img/lowline-chair.webp" width="1440" height="960" alt="Modern low lounge chair with a rectangular white horizontal-slat back, splayed legs, slim arms, and dark gray seat and lumbar cushions" loading="lazy"><figcaption><span>LOWLINE / 01</span><span>New chair concept</span></figcaption></figure>
<div class="items">
<article class="item" id="parts"><div class="t"><p class="k">01 / FRAME</p><h3>Cut from flat stock</h3><p>Solid recycled-HDPE boards, a straight horizontal back, and visible 316 stainless steel fasteners. A broken board should come off without tearing apart the whole frame.</p></div></article>
<article class="item" id="comfort"><div class="t"><p class="k">02 / SEAT</p><h3>Low, not hard to get out of</h3><p>A cushioned seat and separate lumbar pad. The first prototype will test the recline, seat height and arm position with real people.</p></div></article>
<article class="item" id="colors"><div class="t"><p class="k">03 / FINISH</p><h3>Chalk white and charcoal</h3><p>One finish for the first build: satin white recycled-plastic lumber and removable charcoal covers. The cleaner palette lets the shape do the work.</p></div></article>
</div><p class="status">Design concept. Geometry, fasteners and safety have not yet been validated on a physical chair.</p></section>

<section class="sec new-projects" id="hardware" aria-labelledby="hardware-title">
<div class="section-intro"><div><p class="k">THE HARDWARE / 316 STAINLESS STEEL</p><h2 id="hardware-title">Only stainless steel. Built for salt air.</h2></div><p class="sub">Every bolt, nut, washer and bracket on every piece we make is quality 316 marine-grade stainless steel. Nothing plated, nothing painted, nothing that rusts through. With solid recycled-plastic lumber that can't rot, every product is made to stand up to Florida sun, rain and salt air for years.</p></div>
<div class="items">
<article class="item"><div class="t"><p class="k">01 / THE GRADE</p><h3>Why 316</h3><p>Added molybdenum makes 316 far more resistant to salt than ordinary 304 stainless. It's the grade used on boat fittings and seaside railings, and we use it for every part, made to the ASTM F593 bolt standard.</p></div></article>
<article class="item"><div class="t"><p class="k">02 / THE PROOF</p><h3>Decades of seaside testing</h3><p>Long-term beachfront exposure studies have shown 316 stainless holding up for decades in marine air. Our research page links the studies and standards behind this.</p></div></article>
<article class="item"><div class="t"><p class="k">03 / OUR TESTS</p><h3>Tested before it ships</h3><p>We'll put our hardware and finished pieces through ASTM B117 salt-spray testing and outdoor Florida exposure, use one metal throughout so no rust starts where metals meet, and keep bolt heads where rain rinses them clean.</p></div></article>
</div>
<p style="margin-top:22px"><a class="btn" href="/research/">Read the hardware research <span aria-hidden="true">↗</span></a></p></section>

<section class="sec new-projects" id="bed" aria-labelledby="bed-title">
<div class="section-intro"><div><p class="k">NEW CONCEPT / INDOORS</p><h2 id="bed-title">The Lowline bed.</h2></div><p class="sub">A low, solid platform bed and a deep, cool memory foam mattress we're developing ourselves. Six layers, nothing glued, every part replaceable, and the whole design open for anyone to use.</p></div>
<figure class="feature"><img src="/img/bed-hero.webp" width="1536" height="1024" alt="A low solid oak platform bed with a thick white memory foam mattress in a calm, sunlit bedroom" loading="lazy"><figcaption><span>LOWLINE BED / 01</span><span>Concept image</span></figcaption></figure>
<p style="margin-top:22px"><a class="btn" href="/bed/">See the bed, mattress and open design <span aria-hidden="true">↗</span></a></p></section>

<section class="sec new-projects" id="bradenton" aria-labelledby="bradenton-title">
<div class="split rev"><figure><div class="shot"><img src="/img/showroom-original.webp" width="1340" height="686" alt="Concept exterior for a small Florida furniture showroom with a covered display porch" loading="lazy"></div><figcaption>Original showroom concept. No location or opening date has been confirmed.</figcaption></figure>
<div><p class="k">First storefront · Planned</p><h2 id="bradenton-title">Bradenton, Florida</h2>
<p class="sub">Our first showroom will be in Bradenton. We want you to sit in the chairs, try the cushions, and see how a full lanai set fits together before you buy.</p>
<p class="status">The showroom is not open yet. An address and opening date have not been announced.</p></div></div></section>

<section class="sec new-projects" id="factory" aria-labelledby="factory-title">
<p class="k">Local manufacturing · Planned</p><h2 id="factory-title">Built by us, near Bradenton</h2>
<p class="sub">We plan to build our own furniture at a Side Street Makers factory near Bradenton, Florida. The factory will be separate from the showroom and will make the furniture and its replaceable parts.</p>
<p><a class="btn" href="/research/manufacturing/">Explore our manufacturing research <span aria-hidden="true">↗</span></a></p><p class="status">The factory site and opening date have not been announced.</p></section>
</main><script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"{NAME}","url":"https://{D}/","logo":"https://{D}/img/og.jpg"}}</script>
{FOOT}</div></body></html>"""

privacy = head(f"{NAME} | Privacy", "How this website handles your information.", "/privacy/") + top() + f"""
<section class="priv"><h1>Privacy</h1><p class="lede">This website has no accounts, no cookies and no tracking. We don't collect personal information when you visit.</p>
<h2>Careers requests</h2><p>If you send a request on our Careers page, we keep what you write so we can read it and reply.</p>
<h2>Where we host</h2><p>This site is hosted on Cloudflare, which processes basic request data (such as IP addresses) to deliver pages and keep the site secure.</p><p><a href="/">Back home</a></p></section>
{FOOT}</div></body></html>"""

nf = head(f"{NAME} | Not found", "Page not found", "/") + top() + f"""
<section class="priv"><h1>Page not found</h1><p class="lede">That page isn't here. <a href="/">Go home</a>.</p></section>
{FOOT}</div></body></html>"""

careers = head(f"Careers · {NAME}", f"Careers at {NAME}. Send us a short request to work with us.", "/careers/", '<link rel="stylesheet" href="/careers/careers.css">') + f"""
<main class="cr">
<a class="cr-home" href="/">&larr; {NAME}</a>
<h1>Careers</h1>
<p>We’re always glad to hear from people who want to build with us. Tell us what kind of work you’d like to do and how we can reach you.</p>
<p class="cr-bonus">All our roles are part-time and paid by the hour. Work as much or as little as you want, up to 39 hours a week, and take days off whenever you want. Team members get a Bitcoin bonus every day, paid out automatically, that grows with performance, and get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</p>
<form id="cr-form" novalidate>
<label for="cr-request">Your request</label>
<textarea id="cr-request" name="request" required maxlength="4000" placeholder="What work would you like to do with us? Add an email or phone number so we can reply."></textarea>
<div class="cr-hp" aria-hidden="true"><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></div>
<button type="submit">Send request</button>
<p id="cr-msg" class="cr-msg" role="status" aria-live="polite"></p>
</form>
</main>
<script src="/careers/careers.js" defer></script>
<div class="wrap">{FOOT}</div>
</body></html>"""

files = {
    "index.html": index, "privacy/index.html": privacy, "404.html": nf, "careers/index.html": careers,
    "robots.txt": f"User-agent: *\nAllow: /\nSitemap: https://{D}/sitemap.xml\n",
    "sitemap.xml": f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://{D}/</loc></url><url><loc>https://{D}/privacy/</loc></url><url><loc>https://{D}/bed/</loc></url><url><loc>https://{D}/careers/</loc></url></urlset>\n',
    "llms.txt": f"# {NAME}\n\n> Outdoor furniture in development. Lowline is a modern take on the Adirondack: solid recycled-HDPE boards, a horizontal back, slim arms, visible fasteners, and removable charcoal cushions. Concepts only; not yet in production.\n\n- [Home](https://{D}/)\n- [Privacy](https://{D}/privacy/)\n- [Careers](https://{D}/careers/)\n\n## In development\n\n- [Lanai collection](https://{D}/#lanai): low-profile lounge chair and loveseat, washable outdoor cushions, and compact coffee and side tables.\n- [Bradenton showroom](https://{D}/#bradenton): planned first storefront in Bradenton, Florida; not open.\n- [Manufacturing research](https://{D}/research/manufacturing/): prototype, machinery, shop safety and testing, for a proposed factory near Bradenton.\n",
}
for p, s in files.items():
    fp = os.path.join(root, p); os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(s)
print("built", len(files), "files")
