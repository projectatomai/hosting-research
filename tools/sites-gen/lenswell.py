"""Builds lenswell.ai (multi-page). Run `python3 tools/sites-gen/lenswell.py`, then
`python3 tools/research-gen/build.py lenswell.ai` (runs start-gen, branch-gen and site-shell),
`python3 tools/careers-template/apply.py lenswell.ai`, `python3 tools/no-brands/sweep.py lenswell.ai`, push main.

Lenswell (Brad 2026-12-03): our digital imaging organization, based in Taylor, Texas (outside Austin).
It designs and builds home cameras, custom cameras, lens systems and image sensors, and builds the camera
technology inside every product our other organizations make (never named here: independent brands).
Every camera shoots 4K at exactly two frame rates: 24 fps (cinematic) and 60 fps. Affordable, with the best
lenses we can make; we look for optics and image-sensor BUILDERS (never "engineers"), including people
trained in the German precision-optics tradition.
Rules: no outside brand names, no credits or outbound links (source URLs live only in tools/research-gen),
no prices, no SEO, "organization model" wording, footer = Research · Source (site-shell), honest status:
nothing is built yet. Images are drawn diagrams (inline SVG), so the site never shows a broken image."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Homegrove ----------")])  # esc, CSS, img, page, rel, write, fair_pay, careers, CAREERS_JS

D = "lenswell.ai"
SITE_ID = "lenswell"
ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#10151c"/>'
        '<circle cx="24" cy="24" r="15" fill="none" stroke="#e9eef5" stroke-width="2.6"/>'
        '<circle cx="24" cy="24" r="9.5" fill="#2c7be5"/><circle cx="24" cy="24" r="4.2" fill="#10151c"/>'
        '<circle cx="20.6" cy="20.4" r="1.8" fill="#e9eef5" opacity=".85"/></svg>')

S = dict(domain=D, name="Lenswell", icon=ICON,
    c=dict(bg="#f5f6f8", fg="#10151c", mut="#4f5866", card="#ffffff", line="#dfe3ea", a="#1f5fbf", aT="#ffffff", soft="#e8eef8",
           dbg="#0b0f14", dfg="#e9eef5", dmut="#9aa6b5", dcard="#121821", dline="#232c38", da="#6fb1ff", daT="#0b0f14", dsoft="#16202c"),
    nav=[("/cameras/", "Cameras"), ("/lenses/", "Lenses"), ("/optics/", "Optics"), ("/sensors/", "Sensors"), ("/video/", "Video"), ("/factory/", "Factory")],
    desc="Lenswell designs and builds cameras, lenses and image sensors in Taylor, Texas. Every camera shoots 4K at two speeds: 24 frames a second for a film look and 60 for smooth motion.",
    careers=("We're looking for builders, or those aspiring to become one. At Lenswell a builder makes things you can hold: lenses that are ground, polished, coated and tested to a fraction of a wavelength; "
             "image sensors, from the pixel to the readout chip; and cameras, from the first sketch to the last screw. "
             "We especially want optics builders trained in the German precision-optics tradition, image-sensor builders, camera and video builders, machinists, assemblers and testers, in Taylor, Texas."))

EXTRA_CSS = """<style>
.dz{border-top:1px solid var(--line);padding:56px 0}.dz:first-of-type{border-top:0}
.dz h2{margin-bottom:10px}.tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}.jump a{padding:8px 16px;border-radius:999px;background:var(--soft);text-decoration:none;font-weight:600;font-size:15px}
.prose ul,.prose ol{padding-left:22px}.prose li{margin:0 0 8px}.prose b{color:var(--fg)}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin:8px 0 28px}
.facts div{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px}.facts b{display:block;font-size:28px;letter-spacing:-.02em;color:var(--a)}.facts span{color:var(--mut);font-size:15px}
.kv{display:grid;grid-template-columns:minmax(150px,260px) 1fr;border:1px solid var(--line);border-radius:16px;overflow:hidden;background:var(--card);margin:12px 0 24px;max-width:880px}
.kv div{padding:12px 16px;border-bottom:1px solid var(--line)}.kv div:nth-child(odd){font-weight:700}.kv div:nth-child(even){color:var(--mut)}
.kv div:nth-last-child(-n+2){border-bottom:0}
@media (max-width:620px){.kv{grid-template-columns:1fr}.kv div:nth-child(odd){border-bottom:0;padding-bottom:2px}}
.gl dt{font-weight:700;margin-top:18px;font-size:18px}.gl dd{margin:4px 0 0;color:var(--mut);font-size:17px}
.hero-art{border-radius:28px;overflow:hidden;background:var(--soft)}.hero-art svg{display:block;width:100%;height:auto}
.formula{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--soft);border-radius:12px;padding:12px 16px;display:inline-block;margin:4px 0 14px;font-size:16px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:18px}@media (max-width:820px){.two{grid-template-columns:1fr}}
.rate{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:26px}.rate b.big{display:block;font-size:56px;letter-spacing:-.03em;color:var(--a);line-height:1}
</style>"""


def pg(title, desc, body, path):
    out = page(S, title, desc, body, path)
    head = EXTRA_CSS
    if path == "/":
        head += '<link rel="stylesheet" href="/assets/visitor-odometer.v1.css"><script defer src="/assets/visitor-odometer.v1.js"></script>'
    return out.replace("</head>", head + "</head>", 1)


OUT = os.path.join(ROOT, D)


def W(path, title, desc, body):
    write(os.path.join(OUT, path.strip("/"), "index.html") if path != "/" else os.path.join(OUT, "index.html"), pg(title, desc, body, path))


def hero(eyebrow, h1, lede, extra=""):
    return (f'<section class="hero" style="grid-template-columns:1fr"><div class="prose"><span class="eyebrow">{esc(eyebrow)}</span>'
            f'<h1 class="sm">{esc(h1)}</h1><p class="lede">{lede}</p>{extra}</div></section>')


def sec(id_, tag, h2, inner):
    return f'<section class="dz" id="{id_}"><div class="prose"><span class="tag">{esc(tag)}</span><h2>{esc(h2)}</h2>{inner}</div></section>'


def jump(items):
    return '<nav class="jump" aria-label="On this page">' + "".join(f'<a href="#{i}">{esc(t)}</a>' for i, t in items) + "</nav>"


def kv(rows):
    return '<div class="kv">' + "".join(f"<div>{esc(k)}</div><div>{v}</div>" for k, v in rows) + "</div>"


def ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def diagram(svg, label):
    return f'<figure class="diagram" role="img" aria-label="{esc(label)}" style="margin:8px 0 28px">{svg}</figure>'


def flow(labels, sub=None, w=1100):
    n = len(labels); gap = 24; bw = (w - 40 - gap * (n - 1)) / n; h = 150 if sub else 110
    parts = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">']
    for i, t in enumerate(labels):
        x = 20 + i * (bw + gap)
        parts.append(f'<rect x="{x:.0f}" y="20" width="{bw:.0f}" height="{h-40}" rx="16" fill="var(--soft)" stroke="var(--a)" stroke-width="2"/>')
        parts.append(f'<text x="{x+bw/2:.0f}" y="{58 if sub else 62}" text-anchor="middle" font-size="16" font-weight="700" fill="var(--fg)">{esc(t)}</text>')
        if sub:
            for j, line in enumerate(sub[i].split("|")):
                parts.append(f'<text x="{x+bw/2:.0f}" y="{84+j*20}" text-anchor="middle" font-size="13" fill="var(--mut)">{esc(line)}</text>')
        if i < n - 1:
            ax = x + bw + 4
            parts.append(f'<path d="M{ax:.0f} {h/2:.0f} h{gap-10}" stroke="var(--a)" stroke-width="2.5"/><path d="M{ax+gap-10:.0f} {h/2-6:.0f} l7 6 -7 6" fill="none" stroke="var(--a)" stroke-width="2.5"/>')
    parts.append("</svg>")
    return "".join(parts)


# ---------------------------------------------------------------- diagrams
def _lens_el(x, w, h, kind="pos"):
    """A lens element drawn as two arcs. kind pos = thicker in the middle, neg = thinner."""
    c = w * (1.0 if kind == "pos" else -0.6)
    top, bot = 280 - h / 2, 280 + h / 2
    return (f'<path d="M{x} {top} Q{x - c} 280 {x} {bot} L{x + w} {bot} Q{x + w + c} 280 {x + w} {top} Z" '
            f'fill="var(--a)" fill-opacity=".16" stroke="var(--a)" stroke-width="2.2"/>')


HERO_ART = ('<svg viewBox="0 0 840 560" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="840" height="560" fill="var(--soft)"/>'
    + "".join(f'<path d="M30 {280 + dy} L250 {280 + dy * 0.96} L470 {280 + dy * 0.5} L700 280" fill="none" stroke="var(--a)" stroke-opacity=".55" stroke-width="2"/>'
              for dy in (-150, -100, -50, 0, 50, 100, 150))
    + _lens_el(240, 34, 330) + _lens_el(330, 22, 270, "neg") + _lens_el(400, 30, 250) + _lens_el(460, 26, 230)
    + '<rect x="696" y="200" width="16" height="160" rx="3" fill="var(--fg)" opacity=".85"/>'
    + '<g fill="var(--a)">' + "".join(f'<rect x="716" y="{206 + i * 12}" width="10" height="9" rx="2" opacity="{.4 + (i % 3) * .2:.1f}"/>' for i in range(13)) + "</g>"
    + '<circle cx="700" cy="280" r="7" fill="#f5c451"/></svg>')

LIGHT_PATH = flow(["Scene", "Lens", "Aperture", "Sensor", "Processor", "File"],
                  ["Light leaves|every point", "Glass bends it|to a focus", "Sets how much|light gets in", "Photons become|electrons", "Raw numbers|become a picture", "4K video at|24 or 60 fps"])

ISP = flow(["Raw", "Black level", "Demosaic", "White balance", "Color", "Denoise", "Tone", "Encode"],
           ["Sensor|numbers", "Subtract the|dark offset", "Fill in each|pixel's colors", "Make white|look white", "Map to a|standard space", "Remove grain,|keep detail", "Fit the scene|to the screen", "Compress to|an open format"])

ABERR = ('<svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">'
    + '<text x="250" y="28" text-anchor="middle" font-size="16" font-weight="700" fill="var(--fg)">One simple lens: colors focus apart</text>'
    + '<text x="750" y="28" text-anchor="middle" font-size="16" font-weight="700" fill="var(--fg)">A corrected pair: colors meet</text>'
    + '<path d="M120 60 Q100 160 120 260 L150 260 Q170 160 150 60 Z" fill="var(--a)" fill-opacity=".16" stroke="var(--a)" stroke-width="2"/>'
    + "".join(f'<path d="M20 {y} L135 {y} L{x} 160" fill="none" stroke="{c}" stroke-width="2.2"/>' for y in (80, 240) for x, c in ((330, "#2c6bed"), (370, "#2a9d55"), (410, "#d94141")))
    + '<path d="M590 60 Q570 160 590 260 L625 260 Q645 160 625 60 Z" fill="var(--a)" fill-opacity=".16" stroke="var(--a)" stroke-width="2"/>'
    + '<path d="M625 60 Q615 160 625 260 L650 260 Q640 160 650 60 Z" fill="var(--a)" fill-opacity=".32" stroke="var(--a)" stroke-width="2"/>'
    + "".join(f'<path d="M520 {y} L620 {y} L870 160" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="{d}"/>' for y in (80, 240) for c, d in (("#2c6bed", "0"), ("#2a9d55", "7 5"), ("#d94141", "2 5")))
    + '<text x="370" y="290" text-anchor="middle" font-size="14" fill="var(--mut)">blue, green and red land in different places</text>'
    + '<text x="760" y="290" text-anchor="middle" font-size="14" fill="var(--mut)">two glasses with different dispersion cancel it</text></svg>')

PIXEL = ('<svg viewBox="0 0 900 360" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">'
    + "".join(f'<path d="M{80 + i * 200} 70 q80 -50 160 0" fill="var(--a)" fill-opacity=".2" stroke="var(--a)" stroke-width="2"/>' for i in range(4))
    + "".join(f'<rect x="{80 + i * 200}" y="80" width="160" height="34" fill="{c}" opacity=".8"/>' for i, c in enumerate(("#d94141", "#2a9d55", "#d94141", "#2a9d55")))
    + "".join(f'<rect x="{80 + i * 200}" y="124" width="160" height="110" rx="6" fill="var(--soft)" stroke="var(--a)" stroke-width="2"/><text x="{160 + i * 200}" y="185" text-anchor="middle" font-size="15" fill="var(--fg)">photodiode</text>' for i in range(4))
    + '<rect x="60" y="244" width="780" height="60" rx="10" fill="var(--card)" stroke="var(--a)" stroke-width="2"/><text x="450" y="280" text-anchor="middle" font-size="15" fill="var(--fg)">wiring and readout (behind the photodiodes in a backside-lit sensor)</text>'
    + '<text x="20" y="62" font-size="13" fill="var(--mut)">microlens</text><text x="20" y="102" font-size="13" fill="var(--mut)">color filter</text>'
    + '<text x="450" y="340" text-anchor="middle" font-size="14" fill="var(--mut)">one row of pixels, side view: light comes in from the top</text></svg>')

BAYER = ('<svg viewBox="0 0 300 300" xmlns="http://www.w3.org/2000/svg">'
    + "".join(f'<rect x="{10 + c * 70}" y="{10 + r * 70}" width="64" height="64" rx="8" fill="{("#d94141" if c % 2 == 0 else "#2a9d55") if r % 2 == 0 else ("#2a9d55" if c % 2 == 0 else "#2c6bed")}" opacity=".85"/>' for r in range(4) for c in range(4))
    + "</svg>")

FPS = ('<svg viewBox="0 0 1000 250" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">'
    + '<text x="20" y="40" font-size="16" font-weight="700" fill="var(--fg)">24 frames a second</text>'
    + "".join(f'<rect x="{230 + i * 31.25:.1f}" y="20" width="{31.25 * 0.5:.1f}" height="34" rx="3" fill="var(--a)"/>' for i in range(24))
    + '<text x="20" y="124" font-size="16" font-weight="700" fill="var(--fg)">60 frames a second</text>'
    + "".join(f'<rect x="{230 + i * 12.5:.1f}" y="104" width="6.25" height="34" rx="2" fill="var(--a)"/>' for i in range(60))
    + '<path d="M230 170 H980" stroke="var(--mut)" stroke-width="1.5"/><text x="230" y="194" font-size="13" fill="var(--mut)">0</text><text x="980" y="194" text-anchor="end" font-size="13" fill="var(--mut)">1 second</text>'
    + '<text x="605" y="234" text-anchor="middle" font-size="14" fill="var(--mut)">Filled bars: the shutter is open for half of each frame (a 180-degree shutter): 1/48 s at 24, 1/120 s at 60</text></svg>')

# ---------------------------------------------------------------- home
DECIDED = ["Every camera shoots 4K at exactly two speeds: 24 and 60 frames a second.",
           "We design and grind our own lenses, and design our own image sensors.",
           "Home cameras keep video on the camera. No account or cloud is needed to use one.",
           "A real lens cover you can see, and a recording light no software can switch off.",
           "Open file formats, an open lens mount and open repair information.",
           "Affordable: one shared sensor, one shared lens system and shared parts across every camera.",
           "Designed and built in Taylor, Texas.",
           "Every design, measurement and summary is public domain."]

home = f"""<section class="hero"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="{SITE_ID}"></div>
<span class="eyebrow">Cameras, lenses and image sensors</span><h1>Honest glass. Clear pictures.</h1>
<p class="lede">We design and build cameras, lenses and image sensors in Taylor, Texas: cameras for the home, custom cameras built into other products, and lens systems made with the care of the best optical workshops in the world, at prices people can afford.</p>
<div class="btns"><a class="btn" href="/cameras/">Our cameras</a><a class="btn ghost" href="/lenses/">How we make lenses</a></div></div>
<div class="hero-art">{HERO_ART}</div></section>
<p class="notice"><b>Just starting.</b> No Lenswell camera, lens or sensor is built yet. Everything here is our plan and the public research behind it, written in our own words, and it grows as we work.</p>
<section class="sec"><h2>From light to a picture</h2><p class="sub">Six steps happen inside every camera, thousands of times a minute. We design every one of them ourselves.</p>
{diagram(LIGHT_PATH, "Light from the scene passes through the lens and aperture, lands on the sensor, is processed and saved as 4K video at 24 or 60 frames a second")}
<div class="cards">
<a class="card" href="/cameras/" style="text-decoration:none"><h3>Cameras</h3><p>A home camera that keeps your video at home, custom camera modules for other products, and a 4K camera for film-makers.</p></a>
<a class="card" href="/lenses/" style="text-decoration:none"><h3>Lenses</h3><p>How a lens is designed, corrected, ground, polished, coated, centered and tested.</p></a>
<a class="card" href="/optics/" style="text-decoration:none"><h3>Optics</h3><p>The physics underneath: refraction, glass, focal length, aperture, diffraction and sharpness.</p></a>
<a class="card" href="/sensors/" style="text-decoration:none"><h3>Image sensors</h3><p>Pixels, photodiodes, color filters, readout, noise and dynamic range, from the silicon up.</p></a>
<a class="card" href="/video/" style="text-decoration:none"><h3>Video</h3><p>Why we shoot only 24 and 60 frames a second, and what happens between the sensor and the file.</p></a>
<a class="card" href="/factory/" style="text-decoration:none"><h3>Factory</h3><p>Our plan for an optics shop, clean rooms and a camera line in Taylor, Texas.</p></a>
<a class="card" href="/research/" style="text-decoration:none"><h3>Research</h3><p>The public research we build on: optics, lens making, sensors, video and camera security.</p></a>
<a class="card" href="/glossary/" style="text-decoration:none"><h3>Glossary</h3><p>Every camera, lens and sensor term on this site in one or two plain sentences.</p></a>
</div></section>
<section class="sec"><h2>Only two speeds</h2><p class="sub">Most cameras offer a dozen frame rates. Ours offer two, and we tune everything around them.</p>
<div class="two"><div class="rate"><b class="big">24</b><h3>Cinematic</h3><p>The rate films have used for nearly a century. Each frame carries a little natural motion blur, which is what gives film its calm, familiar look.</p></div>
<div class="rate"><b class="big">60</b><h3>Smooth</h3><p>Two and a half times the frames. Fast motion stays crisp and fluid: sports, kids, pets, and anything a camera has to watch closely.</p></div></div>
<p style="margin-top:18px"><a class="btn ghost" href="/video/">Why only two</a></p></section>
<section class="sec split"><div><h2>What we have decided</h2>
<ul class="ticks" style="grid-template-columns:1fr">{"".join(f"<li>{esc(x)}</li>" for x in DECIDED)}</ul></div>
<div class="card"><h3>The camera inside everything</h3><p>Locks, lights, robots, cars and tools all need eyes now. We build the camera modules that go inside them: our sensor, our lenses and our processing, tuned for each product and built the same careful way.</p>
<p style="margin-top:14px"><a class="btn ghost" href="/cameras/#custom">Custom cameras</a></p></div></section>"""
W("/", "Lenswell | Cameras, lenses and image sensors", S["desc"], home)

# ---------------------------------------------------------------- cameras
cams = hero("Cameras", "Three cameras, one heart", "Every Lenswell camera shares the same image sensor, the same processing and the same two frame rates. The lens and the body change with the job.",
            jump([("home", "Home camera"), ("custom", "Custom cameras"), ("cinema", "4K camera"), ("specs", "Shared targets")]))
cams += sec("home", "For the house", "The home camera", "<p>A small camera for a doorway, a nursery, a porch or a shop. It records 4K at 24 or 60 frames a second and keeps everything on the camera itself.</p>" + ul([
    "<b>Your video stays home.</b> Footage is stored and processed on the camera, encrypted. You watch it in your browser on your own network. No account and no cloud are needed.",
    "<b>A cover you can see.</b> A real sliding cover closes over the lens. When it is shut, nothing can see.",
    "<b>A light you can trust.</b> The recording light is wired to the sensor's power, so no software, update or intruder can record with the light off.",
    "<b>Security first.</b> No default passwords, signed updates for the life of the camera, and a public list of exactly what data leaves the device: none, unless you choose.",
    "<b>Sign in with BioLock.</b> Your fingerprint or face, no passwords.",
    "<b>Night vision without the glow.</b> A sensor tuned for near-infrared and a lens corrected for it, so night video stays sharp.",
    "<b>Easy to fix.</b> Standard screws, a replaceable lens and cable, and open repair guides."]))
cams += sec("custom", "Inside other products", "Custom cameras and modules", "<p>The same sensor and processing, built into a module sized for each product: a lock that knows who is at the door, a light that sees a room, a robot or a car that needs to see where it is going.</p>" + ul([
    "<b>One platform.</b> Every module uses our sensor, our processing and our open connector, so improvements reach every product at once.",
    "<b>Lenses for the job.</b> Wide lenses for rooms, narrow lenses for distance, rugged sealed lenses for outdoors and vehicles.",
    "<b>Tuned and calibrated.</b> Each module is measured on our own test benches and ships with its own calibration file.",
    "<b>Built to order.</b> Small runs for prototypes, and full production for products that ship."]))
cams += sec("cinema", "For film-makers", "The 4K camera", "<p>A compact camera body with our open lens mount, for people who make films, videos and documentaries.</p>" + ul([
    "<b>4K at 24 or 60.</b> Nothing else, so every part of the camera is tuned for the two rates that matter.",
    "<b>Raw or finished.</b> Record our open raw format for full control in editing, or finished video in an open, royalty-free format.",
    "<b>An open mount.</b> The mount's dimensions and contacts are published, so anyone can build a lens or an adapter for it.",
    "<b>Our own prime lenses.</b> A small set of fixed focal lengths, matched in color and size, designed for 4K and built to be serviced for decades."]))
cams += sec("specs", "Targets", "Shared targets", "<p>These are goals, not results. We will publish measured numbers beside every target as testing begins.</p>" + kv([
    ("Resolution", "3840 × 2160 (4K UHD)"), ("Frame rates", "24 and 60 frames a second, nothing else"),
    ("Shutter", "180 degrees by default: 1/48 s at 24, 1/120 s at 60"), ("Bit depth", "10-bit finished video; 12-bit raw"),
    ("Color", "Standard HD and wide-gamut color, with both common high dynamic range curves"), ("Formats", "Open, royalty-free video; open raw"),
    ("Storage", "On the camera, encrypted; removable card on the 4K camera"), ("Repair", "Public manuals, parts and calibration tools")]))
W("/cameras/", "Cameras | Lenswell", "Lenswell's home camera, custom camera modules and 4K camera: one sensor, two frame rates, open formats.", cams)

# ---------------------------------------------------------------- optics
opt = hero("Optics", "The physics of a picture", "Everything a camera does starts with light bending through glass. Here is the physics we design with, in plain words.",
           jump([("refraction", "Refraction"), ("glass", "Glass"), ("focal", "Focal length"), ("aperture", "Aperture"), ("diffraction", "Diffraction"), ("sharp", "Sharpness")]))
opt += sec("refraction", "Bending light", "Refraction", "<p>Light slows down in glass. When it crosses a surface at an angle, it bends. How much depends on the glass's <b>refractive index</b>: about 1.5 for ordinary glass, up to about 2 for the densest optical glasses. A curved surface bends light by different amounts at different heights, and that is how a lens brings light from one point in the scene back to one point on the sensor.</p>"
            '<p class="formula">n₁ · sin θ₁ = n₂ · sin θ₂</p><p>That one rule, applied surface after surface, is the heart of every lens design program.</p>')
opt += sec("glass", "The raw material", "Optical glass", "<p>Optical glass is melted from very pure sand, oxides and other minerals, then cooled slowly over days or weeks so it has no strain and the same index all the way through. Two numbers describe it:</p>" + ul([
    "<b>Refractive index</b>: how strongly it bends light.",
    "<b>Abbe number</b>: how little it spreads colors apart. A high Abbe number means low dispersion. Pairing a low-dispersion glass with a high-dispersion one is how lenses cancel color fringes."]) +
    "<p>A glass map plots every glass by these two numbers. Choosing glasses from that map is one of the first and most important decisions in a design. Germany's optical glass science began in Jena in the 1880s, when a physicist, an instrument maker and a glass chemist worked out how to make glasses with exactly the properties a design called for. Their methods still shape the field.</p>")
opt += sec("focal", "How wide it sees", "Focal length and field of view", "<p>Focal length is the distance from the lens's optical center to the sensor when it is focused far away. A short focal length sees wide; a long one sees narrow and magnifies. What counts is focal length compared with sensor size: the same lens is wider on a big sensor than on a small one.</p>"
            '<p class="formula">field of view = 2 · arctan( sensor width / (2 · focal length) )</p>')
opt += sec("aperture", "How much light", "Aperture and f-number", "<p>The aperture is the opening that lets light through. Its size is given as an <b>f-number</b>: focal length divided by the opening's diameter. Each full stop (f/2, f/2.8, f/4, f/5.6…) halves the light. A wide aperture gathers more light and blurs the background more; a narrow one keeps more of the scene in focus.</p>"
            '<p class="formula">N = f / D</p>')
opt += sec("diffraction", "The limit of light", "Diffraction", "<p>Light is a wave, so even a perfect lens cannot focus to a perfect point. It makes a tiny blur called the Airy disk, whose size grows with the f-number:</p>"
            '<p class="formula">Airy disk diameter ≈ 2.44 · wavelength · N</p>'
            "<p>For green light at f/8 that is about 11 micrometers: wider than the pixels on most sensors. That is why stopping a lens down too far makes pictures softer, and why we pair every lens with the pixel size it was designed for.</p>")
opt += sec("sharp", "Measuring sharpness", "MTF: how sharpness is measured", "<p>Sharpness is measured with the <b>modulation transfer function</b> (MTF): how much contrast a lens keeps for finer and finer line patterns, from the center of the picture to the corners. A 4K sensor needs a lens that keeps strong contrast all the way out to its pixel pitch, across the whole frame. We will publish the measured MTF of every lens we make.</p>")
W("/optics/", "Optics | Lenswell", "The physics behind cameras, in plain words: refraction, optical glass, focal length, aperture, diffraction and MTF.", opt)

# ---------------------------------------------------------------- lenses
lens = hero("Lenses", "How a lens is made", "A camera is only as good as its glass. Our lenses are designed on the computer, then ground, polished, coated, centered, assembled and tested by hand and by machine, the way the great optical workshops do it.",
            jump([("aberrations", "Aberrations"), ("designs", "Classic designs"), ("design", "Designing"), ("tolerance", "Tolerancing"), ("making", "Making"), ("coating", "Coating"), ("testing", "Testing"), ("tradition", "The tradition")]))
lens += sec("aberrations", "What goes wrong", "The seven classic flaws", "<p>A single curved lens never makes a perfect image. Lens design is the art of cancelling these flaws against each other:</p>" + ul([
    "<b>Spherical aberration</b>: rays through the edge of the lens focus closer than rays through the middle, making a soft glow.",
    "<b>Coma</b>: points near the edge of the frame smear into little comet shapes.",
    "<b>Astigmatism</b>: lines in one direction focus at a different place from lines in the other.",
    "<b>Field curvature</b>: the sharp image lies on a curved surface, while the sensor is flat.",
    "<b>Distortion</b>: straight lines bow outward (barrel) or inward (pincushion).",
    "<b>Axial color</b>: colors focus at different distances.",
    "<b>Lateral color</b>: colors are magnified by different amounts, leaving fringes at the edges."]) + diagram(ABERR, "A single lens focuses blue, green and red at different points; a pair of different glasses brings them together"))
lens += sec("designs", "Standing on giants", "Classic designs", "<p>Most camera lenses grow from a few families worked out over the last two centuries:</p>" + ul([
    "<b>The triplet</b>: two positive lenses with a negative one between them. Three elements, just enough freedom to correct all seven flaws at a modest aperture.",
    "<b>The double Gauss</b>: two thick lens groups facing each other around the aperture. The basis of most fast standard lenses for a century.",
    "<b>The retrofocus wide angle</b>: a negative group in front pushes the lens far enough from the sensor to see very wide.",
    "<b>The telephoto</b>: a negative group behind makes a long lens physically shorter than its focal length.",
    "<b>The zoom</b>: groups that move against each other to change focal length while staying in focus."]))
lens += sec("design", "On the computer", "How we design", ul([
    "Start from the job: sensor size, field of view, f-number, size, weight and what the camera will see.",
    "Pick a starting form from the classic families and choose glasses from the glass map.",
    "Trace hundreds of thousands of rays and let an optimizer adjust every curve, thickness and spacing to shrink the flaws.",
    "Use <b>aspheric</b> surfaces, which are not parts of a sphere, where they replace two or three ordinary elements.",
    "Check MTF, distortion, color, relative brightness and stray light across the whole frame and focus range.",
    "Design the barrel and mechanics with the optics, never after."]))
lens += sec("tolerance", "Real parts", "Tolerancing", "<p>A design is only useful if it still works when built. Every radius, thickness, index, tilt and offset will be slightly off. We simulate thousands of built lenses with random errors, find the few dimensions that matter most, hold those tightly and relax the rest. That is how a lens becomes both excellent and affordable.</p>")
lens += sec("making", "In the shop", "Grinding, polishing and molding", ul([
    "<b>Generating</b>: diamond tools grind a glass blank close to its curve.",
    "<b>Fine grinding and polishing</b>: finer and finer abrasives, then polishing pads, bring the surface to within a fraction of a wavelength of light.",
    "<b>Precision molding</b>: for aspheres, a glass blank is heated until soft and pressed between polished molds. One good mold makes thousands of identical lenses.",
    "<b>Centering</b>: each lens is spun on its optical axis and its edge ground true, so every element lines up.",
    "<b>Measuring</b>: interferometers compare each surface to a perfect reference using light itself."]))
lens += sec("coating", "Fighting reflections", "Coating", "<p>Every bare glass surface reflects about 4 percent of the light. With a dozen surfaces, that adds up to dull, low-contrast pictures full of ghosts. Thin layers of minerals, each about a quarter of a wavelength thick, make reflections cancel themselves out. Modern multi-layer coatings bring each surface below a fraction of a percent. The first practical anti-reflection coating for lenses was invented in Jena in 1935.</p>")
lens += sec("testing", "Proof", "Testing every lens", ul([
    "MTF measured at the center, the edges and the corners.",
    "Distortion, color and brightness falloff across the frame.",
    "Stray light and ghosts with a bright source in and near the frame.",
    "Temperature, shock and humidity for lenses that live outdoors or in vehicles.",
    "A published test report for every model, and a serial-number report for every 4K camera lens."]))
lens += sec("tradition", "Where the craft comes from", "The German tradition", "<p>Modern lens making grew up largely in a few German towns: Jena, where the science of lens design and optical glass was put on a firm mathematical footing in the 1870s and 1880s, and Wetzlar, where generations of precision craftspeople built microscopes and cameras. The habits that came from those workshops are the ones we want in ours: calculate before you cut, measure everything, never ship a lens you have not tested, and keep improving the craft for decades. Those habits, not any one name, are what we mean when we look for people trained in that tradition.</p>")
W("/lenses/", "Lenses | Lenswell", "How a camera lens is designed, corrected, made, coated and tested, and the German precision-optics tradition behind it.", lens)

# ---------------------------------------------------------------- sensors
sen = hero("Image sensors", "From photons to numbers", "An image sensor is a chip covered in millions of tiny light meters. We are designing our own, so every camera we make starts from the same carefully measured heart.",
           jump([("pixel", "The pixel"), ("color", "Color"), ("readout", "Readout"), ("shutter", "Shutters"), ("noise", "Noise"), ("measure", "Measuring"), ("ours", "Our sensor"), ("future", "What's next")]))
sen += sec("pixel", "The basic unit", "The pixel", "<p>Each pixel has a <b>photodiode</b>: a patch of silicon where arriving light knocks electrons loose. During an exposure the pixel collects those electrons, and at the end the camera counts them. Nearly every modern sensor uses a <b>pinned photodiode</b>, a design that empties completely at each readout, which keeps noise and leftover images very low.</p>"
           "<p>On top of every pixel sits a color filter, and on top of that a tiny <b>microlens</b> that funnels light into the photodiode. In a <b>backside-lit</b> sensor the chip is flipped and thinned so light arrives from the back, without passing the metal wiring first. Most sensors today are also <b>stacked</b>: the pixel layer is bonded to a second chip that holds the readout and processing.</p>"
           + diagram(PIXEL, "Side view of four pixels: microlenses on top, red and green color filters, photodiodes, and the readout wiring below"))
sen += sec("color", "Seeing in color", "Color filters", f'<div class="split" style="grid-template-columns:2fr 1fr;gap:28px;align-items:center"><div><p>A photodiode only counts light; it cannot tell color. So each pixel gets a red, green or blue filter, usually in a repeating 2 × 2 pattern with two greens, one red and one blue, because our eyes are most sensitive to green. The camera then fills in the two missing colors at every pixel from its neighbors. That step is called <b>demosaicing</b>.</p></div><figure class="diagram" role="img" aria-label="A color filter pattern: rows of red and green alternate with rows of green and blue" style="margin:0">{BAYER}</figure></div>')
sen += sec("readout", "Counting electrons", "Readout", "<p>Most pixels have four transistors: one moves the electrons from the photodiode to a small storage node, one resets it, one amplifies its voltage and one connects it to a column wire. Each column has its own analog-to-digital converter, so a whole row is read at once. To read a 4K frame 60 times a second, the sensor reads more than 130,000 rows every second.</p>"
           "<p><b>Correlated double sampling</b> reads each pixel twice, once just after reset and once after the charge arrives, and subtracts. That removes most of the reset noise and makes very dark scenes usable.</p>")
sen += sec("shutter", "Rolling or global", "Shutters", "<p>A <b>rolling shutter</b> exposes and reads the sensor row by row, top to bottom. It is simple and has the lowest noise, but fast-moving things can lean or wobble. A <b>global shutter</b> exposes every pixel at the same instant, using an extra storage spot in each pixel. It freezes motion perfectly but costs some light and some noise. We plan a fast rolling readout for our home and 4K cameras and global-shutter versions for custom modules that watch fast motion.</p>")
sen += sec("noise", "Where grain comes from", "Noise and dynamic range", ul([
    "<b>Shot noise</b>: light itself arrives in random clumps. It is set by physics, and the only cure is more light.",
    "<b>Read noise</b>: the electronics add a little noise each time a pixel is read.",
    "<b>Dark current</b>: heat frees electrons even with no light. It doubles roughly every 6 to 8 °C, so cool sensors are clean sensors.",
    "<b>Full-well capacity</b>: how many electrons a pixel can hold before it overflows.",
    "<b>Dynamic range</b>: full-well capacity divided by read noise. It decides how much shadow and highlight a single frame can keep."]))
sen += sec("measure", "Proof", "Measuring a sensor", "<p>We measure every sensor design with the open, industry-standard method for camera characterization: quantum efficiency (the share of photons that become electrons), read noise, dark current, full-well capacity, dynamic range, linearity and how evenly pixels respond. We will publish those numbers for every sensor we make, in the same standard form, so anyone can compare.</p>")
sen += sec("ours", "Our plan", "The Lenswell sensor", ul([
    "4K (3840 × 2160) with a little extra margin for stabilization and lens correction.",
    "Backside-lit, stacked pixels with a pinned photodiode.",
    "Readout tuned for exactly 24 and 60 frames a second, which lets us spend the saved speed on lower noise.",
    "Pixels sized for our lenses, so neither is wasted on the other.",
    "Near-infrared versions for night vision, and global-shutter versions for machines.",
    "Fabricated in the United States where we can."]))
sen += sec("future", "Research", "What's next", "<p>Sensors are moving toward counting single photons. Research sensors split each pixel into many tiny bits that each answer one question, did a photon arrive, thousands of times a second, then add the answers up. They promise clean pictures in near darkness and a huge dynamic range. We follow that work closely.</p>")
W("/sensors/", "Image sensors | Lenswell", "How image sensors work: pixels, pinned photodiodes, color filters, readout, rolling and global shutters, noise and dynamic range.", sen)

# ---------------------------------------------------------------- video
vid = hero("Video", "24 and 60. Nothing else.", "Every Lenswell camera records 4K at two frame rates. Fewer choices means every part, from the sensor to the file, is tuned for the two that matter most.",
           jump([("why", "Why two"), ("shutter", "Shutter"), ("flicker", "Flicker"), ("pipeline", "Processing"), ("color", "Color and HDR"), ("formats", "Formats")]))
vid += sec("why", "The choice", "Why only two frame rates", "<p><b>24 frames a second</b> has been the speed of film since sound arrived in the late 1920s. It is the slowest rate that still reads as smooth motion, and its slight blur is the look people know from the movies.</p>"
           "<p><b>60 frames a second</b> is what screens refresh at, and it shows fast motion clearly. Recorded at 60, video can also be slowed down to 24 for smooth slow motion at two and a half times slower.</p>"
           "<p>Every camera we know of offers many more rates. Each one has to be tested, tuned and supported. By choosing two, we can make both perfect: sensor readout, noise processing, flicker handling and the encoder are all built around exactly 24 and 60.</p>"
           + diagram(FPS, "Frames in one second: 24 frames with a long exposure each, and 60 frames with a short exposure each"))
vid += sec("shutter", "Natural motion", "The 180-degree shutter", "<p>Film cameras used a spinning half-circle shutter, so each frame was exposed for half the frame time. That amount of blur looks natural to our eyes, and it is our default:</p>" + kv([
    ("At 24 frames a second", "each frame exposed for 1/48 second"), ("At 60 frames a second", "each frame exposed for 1/120 second")]) +
    "<p>In bright light we use built-in neutral filters to keep that shutter, instead of making the exposure shorter and the motion choppy.</p>")
vid += sec("flicker", "Under real lights", "Flicker", "<p>Most lights pulse with the power line, 120 times a second in North America and 100 in much of the world, and many LED lights pulse even faster. A camera exposing for the wrong time catches bright and dark moments and makes bands roll across the picture. Our cameras measure the flicker in a room and pick the closest exposure that is a whole number of pulses, while staying as close to 180 degrees as they can.</p>")
vid += sec("pipeline", "Inside the camera", "From sensor numbers to a picture", "<p>The sensor gives a grid of raw numbers. Our processor turns them into a picture in a fixed series of steps, 24 or 60 times a second:</p>" + diagram(ISP, "Image processing steps: raw, black level, demosaic, white balance, color, denoise, tone and encode") +
    "<p>Our raw format saves the numbers before most of these steps, so an editor can redo them later with full control.</p>")
vid += sec("color", "Color you can trust", "Color and high dynamic range", ul([
    "<b>Standard color</b>: the color space used for HD television and the web, for video that looks right everywhere.",
    "<b>Wide color</b>: the larger color space defined for 4K television, which holds deeper greens, reds and blues.",
    "<b>High dynamic range</b>: both standard curves that let bright highlights stay bright on screens that can show them, one tuned for film-style grading and one for live video that also looks right on ordinary screens.",
    "<b>10-bit</b> finished video, so smooth skies and skin show no banding."]))
vid += sec("formats", "Open by default", "Formats", "<p>Our finished video uses an open, royalty-free video format that plays in every modern browser. Our raw format and our lens and camera metadata are published in full, so footage never depends on our software to be opened, edited or kept.</p>")
W("/video/", "Video | Lenswell", "Why Lenswell cameras shoot 4K at only 24 and 60 frames a second, the 180-degree shutter, flicker, processing, color and open formats.", vid)

# ---------------------------------------------------------------- factory
fac = hero("Factory", "Made in Taylor, Texas", "We plan to grind lenses, test sensors and build cameras under one roof in Taylor, Texas, northeast of Austin.")
fac += sec("shop", "Glass", "The optics shop", ul([
    "Generating, grinding and polishing machines for spherical lenses.",
    "Precision glass molding presses for aspheres.",
    "Centering, edging and cleaning lines.",
    "Vacuum coating chambers for multi-layer anti-reflection coatings.",
    "Interferometers and surface measurement in a temperature-controlled room."]))
fac += sec("clean", "Assembly", "Clean rooms and the camera line", ul([
    "A clean room for bonding sensors and placing lenses over them, where a single speck of dust ruins a module.",
    "Active alignment stations that move each lens while watching a live test image, then lock it in place at the sharpest point.",
    "A camera assembly and test line: focus, color and noise calibration for every camera before it ships.",
    "A repair bench, because every camera we sell should come back to life when it breaks."]))
fac += sec("test", "Proof", "Test lab", ul([
    "MTF and distortion benches for every lens design.",
    "A sensor characterization bench using the standard open method.",
    "Light boxes with calibrated lights, including flickering ones, for 24 and 60 frame-rate tuning.",
    "Heat, cold, humidity, drop and vibration chambers."]))
fac += sec("plan", "Order of work", "How we get there", "<ol><li>Design the first lens and test it with bought sample glass.</li><li>Build the optics shop's first polishing and measuring cell.</li><li>Characterize sample sensors and tape out our own.</li><li>Build the home camera in small batches.</li><li>Add custom modules and the 4K camera on the same line.</li></ol>")
W("/factory/", "Factory | Lenswell", "Lenswell's plan for an optics shop, clean rooms, a camera line and a test lab in Taylor, Texas.", fac)

# ---------------------------------------------------------------- glossary
TERMS = [
    ("Aberration", "Any way a real lens falls short of a perfect image."), ("Abbe number", "How little a glass spreads colors apart. Higher means less color fringing."),
    ("Airy disk", "The smallest spot a perfect lens can focus light to, set by diffraction."), ("Aperture", "The opening that controls how much light passes through a lens."),
    ("Asphere", "A lens surface whose shape is not part of a sphere, used to correct flaws with fewer elements."), ("Backside-lit sensor", "A sensor flipped and thinned so light reaches the photodiodes without passing the wiring."),
    ("Color filter array", "The pattern of red, green and blue filters over a sensor's pixels."), ("Correlated double sampling", "Reading a pixel before and after exposure and subtracting, to remove reset noise."),
    ("Dark current", "Electrons freed by heat rather than light. It grows quickly with temperature."), ("Demosaicing", "Filling in the two missing colors at each pixel from its neighbors."),
    ("Diffraction", "The spreading of light as a wave, which limits how sharp any lens can be."), ("Dynamic range", "The span from the darkest to the brightest detail a sensor can record in one frame."),
    ("f-number", "Focal length divided by aperture diameter. Each full stop halves the light."), ("Field curvature", "When a lens focuses a flat scene onto a curved surface."),
    ("Focal length", "How strongly a lens bends light. Short sees wide, long sees narrow."), ("Frame rate", "How many pictures a camera takes each second. Ours: 24 or 60."),
    ("Full-well capacity", "How many electrons a pixel can hold before it overflows."), ("Global shutter", "A sensor that exposes every pixel at the same instant."),
    ("High dynamic range (HDR)", "Video that keeps bright highlights bright on screens that can show them."), ("Interferometer", "An instrument that measures a surface's shape using the interference of light."),
    ("Microlens", "A tiny lens over each pixel that funnels light into the photodiode."), ("MTF", "Modulation transfer function: how much contrast a lens keeps for finer and finer detail."),
    ("Neutral density filter", "A gray filter that cuts light evenly, so the shutter can stay at 180 degrees in bright light."), ("Photodiode", "The part of a pixel that turns light into electrons."),
    ("Pinned photodiode", "A photodiode design that empties completely at readout, for low noise."), ("Quantum efficiency", "The share of arriving photons that become electrons."),
    ("Raw", "The sensor's numbers saved before processing, for full control in editing."), ("Read noise", "Noise added by the electronics each time a pixel is read."),
    ("Refractive index", "How much a material slows and bends light."), ("Rolling shutter", "A sensor that exposes and reads row by row, top to bottom."),
    ("Shot noise", "Randomness in how photons arrive. Set by physics; only more light reduces it."), ("Shutter angle", "Exposure time as a share of each frame. 180 degrees means half the frame time."),
    ("Stacked sensor", "A sensor whose pixel layer is bonded to a separate chip for readout and processing."), ("Tolerancing", "Working out how much each dimension of a lens can vary while it still performs."),
    ("4K UHD", "Video 3840 pixels wide and 2160 tall."),
]
gl = hero("Glossary", "Glossary", "Every term on this site, in one or two plain sentences.")
gl += '<section class="dz" style="border-top:0"><div class="prose"><dl class="gl">' + "".join(f"<dt>{esc(t)}</dt><dd>{esc(d)}</dd>" for t, d in TERMS) + "</dl></div></section>"
W("/glossary/", "Glossary | Lenswell", "Plain definitions of the camera, lens and image-sensor terms used on this site.", gl)

# ---------------------------------------------------------------- shared: fair pay, careers, privacy
W("/fair-pay/", "Fair pay and Bitcoin bonuses | Lenswell", "How Lenswell pays its team: part-time roles paid by the hour, daily Bitcoin bonuses, no tipping.", fair_pay(S))
W("/careers/", "Careers | Lenswell", "Join our team building cameras, lenses and image sensors in Taylor, Texas. We look for builders, or those aspiring to become one.", careers(S))
write(os.path.join(OUT, "careers", "careers.js"), CAREERS_JS)
open(os.path.join(OUT, "careers", "index.html"), "a").write('<script src="careers.js" defer></script>\n')

priv = hero("Privacy", "Privacy", "This site has no accounts, no ads and no tracking cookies.") + """<section class="priv"><div class="prose">
<h2>Visitor count</h2><p>The home page shows a simple visitor count. It stores a running total and a number in your own browser, nothing about who you are.</p>
<h2>What you send us</h2><p>If you send us a careers request, we keep only what you write, and use it only to reply.</p>
<h2>Our cameras</h2><p>When Lenswell cameras exist, video will be stored and processed on the camera itself. Nothing leaves your home unless you choose to send it, and we will publish exactly what each camera sends and why.</p>
<h2>Sign-in</h2><p>This site has no accounts. Any sign-in we add will use BioLock only: your fingerprint or face, with no passwords.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></div></section>"""
W("/privacy/", "Privacy | Lenswell", "How Lenswell handles privacy, on this site and in our cameras.", priv)

nf = hero("Not found", "This page doesn't exist", 'Try the <a href="/">home page</a>.')
write(os.path.join(OUT, "404.html"), pg("Not found | Lenswell", "Page not found.", nf, "/404"))
write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\n")

import shutil
for n in ("visitor-odometer.v1.css", "visitor-odometer.v1.js"):
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "glintwell.ai", "assets", n), os.path.join(OUT, "assets", n))
js = os.path.join(OUT, "assets", "visitor-odometer.v1.js")
s = open(js).read()
if "'lenswell'" not in s:
    open(js, "w").write(s.replace("'glintwell']", "'glintwell', 'lenswell']", 1))
print("lenswell.ai built")
