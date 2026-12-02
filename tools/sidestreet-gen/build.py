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

ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%232c5446'/%3E"
        "%3Cpath d='M9 8h3v15H9zM14 8h3v15h-3zM19 8h3v15h-3zM7 17h18v3H7z' fill='%23f3efe6'/%3E%3C/svg%3E")
MARK = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#2c5446"/>'
        '<path d="M9 8h3v15H9zM14 8h3v15h-3zM19 8h3v15h-3zM7 17h18v3H7z" fill="#f3efe6"/></svg>')

NAV = '<nav><a href="/#chair">The chair</a><a href="/#parts">Parts</a><a href="/#colors">Colors</a><a href="/#comfort">Cushions &amp; leg rests</a><a href="/#lanai">Lanai collection</a><a href="/#bradenton">Bradenton</a><a href="/#factory">Factory</a></nav>'
FOOT = f'<footer>&copy; {NAME} <span aria-hidden="true">·</span> <a href="/privacy/">Privacy</a> <span aria-hidden="true">·</span> <a href="/careers/">Careers</a></footer>'
DESC = "Adirondack chairs made from solid recycled-plastic lumber, built to last a lifetime, with every board and bolt replaceable. Fitted cushions and matching leg rests."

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

index = head(f"{NAME} | Adirondack chairs built to last a lifetime", DESC, "/") + top() + f"""
<section class="hero"><div><p class="k">Our first chair</p><h1>An Adirondack chair for the rest of your life.</h1>
<p class="lede">We build classic Adirondack chairs from solid synthetic lumber that won't rot, splinter or need paint. Every board and every bolt can be replaced, so the chair you sit in this summer is the one you'll still sit in decades from now.</p>
<a class="btn" href="#chair">See the chair</a></div>
<div class="shot"><img src="/img/hero.webp" width="1536" height="1024" alt="A Side Street Makers Adirondack chair in Forest Green with a fitted cushion and matching leg rest on a lakeside porch at golden hour" fetchpriority="high"></div></section>

<section class="sec" id="chair"><div class="split"><div><h2>The Side Street Adirondack</h2>
<p class="sub">The wide, low, slat-back chair everyone knows, made from boards that look and feel like painted wood but are solid recycled plastic all the way through.</p>
<ul class="ticks">
<li><b>Solid synthetic lumber.</b> Thick boards of recycled HDPE plastic, blended with fine mineral particles for stiffness. No hollow shells and no particle board that swells when it gets wet.</li>
<li><b>Color all the way through.</b> The color is mixed into the material, not painted on, so scratches don't show bare wood and there's nothing to peel.</li>
<li><b>Weather proof.</b> Rain, snow, salt air and sprinklers don't hurt it. No rot, no splinters, no sanding, no staining, no sealing.</li>
<li><b>Easy to clean.</b> Soap, water and a soft brush. That's the whole care routine.</li>
<li><b>Heavy and steady.</b> Wide feet and real weight keep it planted on decks, docks and windy lawns.</li>
</ul></div>
<div class="shot"><img src="/img/chair.webp" width="1536" height="1024" alt="A single Cedar colored synthetic-wood Adirondack chair on a lawn" loading="lazy"></div></div></section>

<section class="sec" id="lifetime"><h2>Built to last a lifetime</h2>
<p class="sub">Most outdoor chairs end up at the curb because one part fails. We designed ours so that never has to happen.</p>
<div class="grid">
<div class="card"><h3>Materials that don't wear out</h3><p>Plastic lumber doesn't rot, crack or get eaten by insects, and it holds its color in years of sun.</p></div>
<div class="card"><h3>Stainless steel throughout</h3><p>Every bolt, nut and washer is marine-grade stainless steel, so nothing rusts or stains the boards.</p></div>
<div class="card"><h3>Bolted, never glued</h3><p>The whole chair comes apart with two wrenches. Nothing is glued, stapled or riveted in place.</p></div>
<div class="card"><h3>Recycled again</h3><p>When a board finally does wear out, it can be ground up and made into new boards.</p></div>
</div></section>

<section class="sec" id="parts"><div class="split rev"><div class="shot"><img src="/img/parts.webp" width="1536" height="1024" alt="The boards and stainless steel bolts of a disassembled Adirondack chair laid out neatly on a workshop table" loading="lazy"></div>
<div><h2>Every part replaceable</h2>
<p class="sub">If a board gets cracked by a falling branch or a bolt goes missing, you replace that one piece, not the whole chair.</p>
<ul class="ticks">
<li><b>Numbered boards.</b> Each board carries a small part number on its underside, so a replacement fits exactly.</li>
<li><b>Standard bolts.</b> We use common stainless carriage bolts, nuts and washers in everyday sizes, the kind any hardware store carries.</li>
<li><b>Two wrenches, no special tools.</b> Swap a slat, an arm or a leg in a few minutes.</li>
<li><b>Same parts for years.</b> We keep the design and part numbers the same, so a board made years from now still fits your chair.</li>
<li><b>Tighten, don't toss.</b> If the chair ever feels loose, a quarter turn on the bolts makes it solid again.</li>
</ul></div></div></section>

<section class="sec" id="colors"><h2>Colors</h2>
<p class="sub">Eight colors, each mixed all the way through the board. Mix and match chairs, leg rests and cushions however you like.</p>
<div class="shot" style="margin-bottom:28px"><img src="/img/colors.webp" width="1536" height="1024" alt="A row of Adirondack chairs in white, gray, cedar, teak, green, blue, yellow and black on a wooden deck" loading="lazy"></div>
<h3 class="swh">Chair and leg rest colors</h3>
<ul class="sw">{''.join(sw(n, c, d) for n, c, d in CHAIR_COLORS)}</ul>
<h3 class="swh">Cushion colors</h3>
<ul class="sw">{''.join(sw(n, c) for n, c in CUSHION_COLORS)}</ul>
</section>

<section class="sec" id="comfort"><h2>Cushions and leg rests</h2>
<p class="sub">Made to fit our chair exactly, so they sit right, stay put and look like they belong.</p>
<div class="items">
<article class="item"><div class="shot"><img src="/img/cushion.webp" width="1536" height="1024" alt="A fitted Sea Glass seat and back cushion on a white Adirondack chair" loading="lazy"></div><div class="t"><p class="k">Fitted cushions</p><h3>Seat and back cushion</h3><p>Shaped to the chair's curved back and sloped seat, with soft straps that loop around the slats so it doesn't slide or blow away. Quick-dry foam and fade-resistant outdoor fabric, with covers that zip off for washing.</p></div></article>
<article class="item"><div class="shot"><img src="/img/legrest.webp" width="1536" height="1024" alt="A matching Lake Blue leg rest in front of a Lake Blue Adirondack chair" loading="lazy"></div><div class="t"><p class="k">Matching leg rest</p><h3>Adirondack leg rest</h3><p>A low, slatted leg rest built from the same boards and the same stainless bolts as the chair, in every chair color. It slides up to the chair to stretch out, or stands on its own as a footstool.</p></div></article>
<article class="item"><div class="shot"><img src="/img/legcushion.webp" width="1536" height="1024" alt="A fitted Canvas colored cushion on an Adirondack leg rest" loading="lazy"></div><div class="t"><p class="k">Leg rest cushion</p><h3>Leg rest cushion</h3><p>A fitted pad for the leg rest in the same fabrics and colors as the chair cushions, so the whole set matches.</p></div></article>
</div></section>
<section class="sec new-projects" id="lanai" aria-labelledby="lanai-title">
<div class="split"><div><p class="k">Collection in development</p><h2 id="lanai-title">Furniture for the lanai</h2>
<p class="sub">Low-profile seating deep enough to settle into, with soft outdoor cushions and compact tables sized for a screened porch. The first finish pairing is a white frame with charcoal-gray cushions and a gray tabletop.</p></div>
<figure><div class="shot"><img src="/img/lanai-collection.webp" width="1440" height="960" alt="White low-profile lounge chair and loveseat with gray cushions and a matching coffee table in a screened lanai" loading="lazy"></div><figcaption>Side Street Makers concept rendering.</figcaption></figure></div>
<div class="items">
<article class="item"><div class="t"><p class="k">01 / Seating</p><h3>Lounge chair and loveseat</h3><p>Low frames designed in our replaceable-board style, in single-seat and two-seat versions.</p></div></article>
<article class="item"><div class="t"><p class="k">02 / Comfort</p><h3>Deep outdoor cushions</h3><p>Soft seat and back cushions with removable, washable covers designed for outdoor use.</p></div></article>
<article class="item"><div class="t"><p class="k">03 / Tables</p><h3>Compact coffee and side tables</h3><p>Small tables in the same solid synthetic lumber as the seating, with a white base and gray top.</p></div></article>
</div><p class="status">These are design concepts. Ordering is not open yet.</p></section>

<section class="sec new-projects" id="bradenton" aria-labelledby="bradenton-title">
<div class="split rev"><figure><div class="shot"><img src="/img/bradenton-showroom.webp" width="1440" height="960" alt="Concept exterior for a small Florida furniture showroom with a covered display porch" loading="lazy"></div><figcaption>Proposed showroom. This rendering does not depict a confirmed location.</figcaption></figure>
<div><p class="k">First storefront · Planned</p><h2 id="bradenton-title">Bradenton, Florida</h2>
<p class="sub">Our first showroom will be in Bradenton. We want you to sit in the chairs, try the cushions, and see how a full lanai set fits together before you buy.</p>
<p class="status">The showroom is not open yet. An address and opening date have not been announced.</p></div></div></section>

<section class="sec new-projects" id="factory" aria-labelledby="factory-title">
<p class="k">Local manufacturing · Planned</p><h2 id="factory-title">Built by us, near Bradenton</h2>
<p class="sub">We plan to build our own furniture at a Side Street Makers factory near Bradenton, Florida. The factory will be separate from the showroom and will make the furniture and its replaceable parts.</p>
<p class="status">The factory site and opening date have not been announced.</p></section>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"{NAME}","url":"https://{D}/","logo":"https://{D}/img/og.jpg"}}</script>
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
<p class="cr-bonus">All our roles are part-time, up to 39 hours a week. Team members can earn Bitcoin bonuses based on performance, and get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</p>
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
    "sitemap.xml": f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://{D}/</loc></url><url><loc>https://{D}/privacy/</loc></url><url><loc>https://{D}/careers/</loc></url></urlset>\n',
    "llms.txt": f"# {NAME}\n\n> Outdoor furniture. First piece: the Side Street Adirondack chair, made from solid recycled-plastic (HDPE) synthetic lumber with color all the way through, marine-grade stainless steel hardware, bolted not glued, every board numbered and replaceable with standard bolts. Eight colors. Fitted seat and back cushions, a matching leg rest and leg rest cushion. In development.\n\n- [Home](https://{D}/)\n- [Privacy](https://{D}/privacy/)\n- [Careers](https://{D}/careers/)\n\n## In development\n\n- [Lanai collection](https://{D}/#lanai): low-profile lounge chair and loveseat, washable outdoor cushions, and compact coffee and side tables.\n- [Bradenton showroom](https://{D}/#bradenton): planned first storefront in Bradenton, Florida; not open.\n- [Manufacturing](https://{D}/#factory): Side Street Makers plans to build its own furniture at a factory near Bradenton.\n",
}
for p, s in files.items():
    fp = os.path.join(root, p); os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(s)
print("built", len(files), "files")
