"""pureloo.ai: Pureloo, the battery bidet that fits any toilet (Brad 2026-12-02).
A bidet seat that bolts onto almost any toilet, plus a slim tank unit that stands behind it with its own
water bottle and swappable battery packs. No plumbing, no outlet. Every part removable and replaceable.
Open design (CC0): every spec, drawing and number here may be copied by anyone.

Run: python3 tools/pureloo-gen/build.py   (reuses tools/sites-gen/grove.py page shell)
Then: python3 tools/research-gen/build.py pureloo.ai && python3 tools/site-shell/apply.py && python3 tools/careers-template/apply.py pureloo.ai
Images: tools/pureloo-gen/prompts.json -> gen.py on the Mac -> tools/pureloo-gen/img/ (copied to domain-sites/pureloo.ai/img)."""
import glob, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "sites-gen"))
import grove as G  # noqa: E402

esc, img, write, page = G.esc, G.img, G.write, G.page
N = "Pureloo"
STATUS = '<p class="notice"><b>In design.</b> Pureloo is not available yet. We are building and testing the first units now, and every number on this site is a design target, not a tested rating.</p>'
OPEN_NOTE = '<div class="open"><p><b>Open design.</b> Everything on this page, including the drawings, specs, parts list and numbers, is public domain (CC0). Anyone may copy, build, sell or improve it without asking us. Sources we cite belong to their authors.</p></div>'

CSS = """<style>
.tw{overflow-x:auto;margin:0 0 24px}table.spec{border-collapse:collapse;width:100%;background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;font-size:16px}
table.spec th{text-align:left;font-size:13px;text-transform:uppercase;letter-spacing:.08em;color:var(--mut);padding:12px 16px;border-bottom:1px solid var(--line);background:var(--soft)}
table.spec td{padding:12px 16px;border-bottom:1px solid var(--line);vertical-align:top}table.spec tr:last-child td{border-bottom:0}table.spec td:first-child{font-weight:700;min-width:160px}
.src{list-style:none;padding:0;margin:0;display:grid;gap:12px}.src li{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 20px}.src a{font-weight:700}.src span{display:block;color:var(--mut);font-size:14px}.src p{margin:6px 0 0;color:var(--mut);font-size:16px}
.diagram{color:var(--fg)}.diagram text{fill:currentColor;font:600 15px system-ui,sans-serif}.diagram .m{opacity:.7;font-weight:500;font-size:13px}
.cg{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:18px}.cg figure{margin:0}.cg .ph{border-radius:18px}.cg figcaption{font-size:15px;color:var(--mut);padding:8px 4px 0}.cg figcaption b{color:var(--fg);display:block}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}.fact{background:var(--card);border:1px solid var(--line);border-left:5px solid var(--a);border-radius:14px;padding:18px 20px}.fact b{display:block;font-size:22px;margin-bottom:4px}.fact p{margin:0;color:var(--mut);font-size:16px}
.open{background:var(--soft);border-radius:18px;padding:18px 22px;max-width:760px}.open p{margin:0;color:var(--fg)}
.math{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px 22px;margin:0 0 16px}.math p{margin:0 0 8px;color:var(--mut)}.math p:last-child{margin:0}.math b{color:var(--fg)}
</style>"""


def table(rows, head=("Part", "Design target")):
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table class="spec"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def gal(items):
    return '<div class="cg">' + "".join(f'<figure>{img(i, t + ": " + alt)}<figcaption><b>{esc(t)}</b> {esc(alt)}</figcaption></figure>' for i, t, alt in items) + "</div>"


def sources(items):
    return '<ul class="src">' + "".join(f'<li><a href="{u}" rel="noopener">{esc(t)}</a><span>{esc(who)}</span><p>{esc(why)}</p></li>' for t, who, u, why in items) + "</ul>"


def cards(items):
    return '<div class="cards">' + "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in items) + "</div>"


def steps(items):
    return '<div class="steps">' + "".join(f'<div class="step"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in items) + "</div>"


# ---------- the design, in one place (also published as JSON) ----------
SPEC = {
    "name": "Pureloo bidet attachment",
    "status": "In design. Design targets, not tested ratings.",
    "license": "CC0 1.0 (public domain)",
    "system": {
        "seat": "Bidet seat and soft-close lid that replace your current seat on the same two bolt holes",
        "tank_unit": "Slim freestanding unit behind the toilet: removable water bottle, pump, warm-water cell, battery bay and controller",
        "line": "One thin braided line from the tank unit to the seat hinge, carrying water and low-voltage power, with quick-connect ends",
        "packs": "Two swappable battery packs and a small charging dock",
    },
    "fit": {
        "toilets": "Most floor-standing and wall-hung toilets with two seat bolt holes",
        "bowl_shapes": "Round and elongated (two seat sizes)",
        "bolt_spacing_mm": [120, 190],
        "plumbing_needed": False,
        "outlet_needed": False,
        "tools": "One screwdriver",
    },
    "water": {
        "bottle_liters": 7,
        "water_per_wash_liters": [0.3, 0.45],
        "washes_per_fill": "about 20",
        "default_temperature": "Room temperature",
        "warm_mode": "Heats only the water for one wash in a 0.35 L cell, just before use; never stores warm water",
        "warm_mode_max_c": 40,
        "fill": "Lift the bottle out by its handle, fill at any tap, set it back. Optional auto-fill kit for homes that want it.",
        "filter": "Washable mesh screen in the bottle cap",
        "freshness": "Tank light reminds you to empty and refill water that has sat for 48 hours",
    },
    "power": {
        "pack_chemistry": "Lithium iron phosphate (LFP)",
        "pack_nominal_v": 12.8,
        "pack_wh": 90,
        "packs_included": 2,
        "room_temp_washes_per_pack": "about 1,000 (pump about 0.07 Wh per wash; standby about 1 Wh a day)",
        "everyday_use_per_pack": "about one month for a household of four on room-temperature water",
        "warm_washes_per_pack": "about 10 (about 8 Wh per warm wash)",
        "charging": "USB-C wall dock, about 2 hours per pack; a pack can also charge in place over USB-C",
        "voltage_at_seat": "Low voltage only. No mains power in the bathroom.",
        "pack_cycle_life": "2,000 or more full cycles (LFP design target)",
    },
    "seat": {
        "nozzle": "Stainless steel, retractable, rinses itself before and after every wash; snap-out cartridge and replaceable tip",
        "modes": ["Rear wash", "Front wash", "Gentle", "Oscillate"],
        "control": "One side dial: turn for pressure, push to change mode, hold for warm mode; raised dots for touch",
        "sensor": "Seat sensor: water runs only while someone is seated",
        "finishes": ["Chalk white", "Graphite"],
        "lid": "Soft-close; seat lifts off its plate for cleaning",
        "left_out": "No heated seat and no warm-air dryer. They would drain a battery in days. A warm-touch seat material is used instead.",
    },
    "ratings_targets": {
        "seat": "IPX5 (water jets)",
        "tank_unit": "IPX4 (splashes)",
        "standards": ["ASME A112.4.2 / CSA B45.16 (personal hygiene devices for water closets)", "IEC 62133-2 and UL 2054 (battery packs)", "UN 38.3 (battery transport)", "Food-contact grade materials for every wetted part"],
    },
    "dimensions_targets": {
        "tank_unit_cm": {"width": 38, "depth": 13, "height": 42},
        "seat_rear_housing_depth_cm": 5,
        "weights_kg": {"seat": 2.2, "tank_unit_empty": 2.4, "pack": 0.9},
    },
    "replaceable_parts": [
        "Seat ring", "Lid", "Nozzle cartridge", "Nozzle tip", "Mount plate and bolts", "Braided line",
        "Water bottle", "Bottle cap and filter screen", "Tank shell", "Pump module", "Warm-water cell",
        "Controller board", "Side dial", "Seat sensor", "Battery pack", "Charging dock",
    ],
}

PARTS = [
    ("Seat ring", "Matte polypropylene, warm-touch finish, chalk white or graphite", "Lifts off the mount plate"),
    ("Lid", "Soft-close hinge", "Two clips"),
    ("Nozzle cartridge", "316 stainless wand, retracting slide, self-rinse port", "Snaps out from under the seat"),
    ("Nozzle tip", "Stainless, multi-jet", "Twists off"),
    ("Mount plate", "Universal plate, adjustable 120 to 190 mm bolt spacing", "Two seat bolts, one screwdriver"),
    ("Braided line", "Food-grade silicone water tube and low-voltage wire in one sleeve", "Quick-connect both ends"),
    ("Water bottle", "7 L, opaque food-grade polypropylene, carry handle, wide mouth", "Lifts out, dishwasher safe on the top rack"),
    ("Cap and filter", "Washable stainless mesh screen", "Twists off"),
    ("Pump module", "Quiet 12 V diaphragm pump with check valve", "Slides out, one plug"),
    ("Warm-water cell", "0.35 L cell with an over-temperature cutoff", "Slides out, one plug"),
    ("Controller", "Open firmware, works with no internet and no app", "Two screws, one plug"),
    ("Side dial", "Rotary dial with push and hold, raised dots", "One screw"),
    ("Seat sensor", "Seat-occupied sensor", "One plug"),
    ("Battery pack", "12.8 V, 90 Wh LFP, built-in protection board, teal pull tab", "Lift out, drop in"),
    ("Charging dock", "USB-C wall dock with a status light", "Any USB-C charger"),
    ("Tank shell", "Recycled polypropylene, IPX4", "Every module comes out of it"),
]

# ---------- diagrams (theme-aware inline SVG) ----------
SYSTEM_SVG = """<div class="diagram"><svg viewBox="0 0 960 440" role="img" aria-labelledby="sysT"><title id="sysT">Side view of a toilet with the Pureloo seat on top and the tank unit standing behind it. One line runs from the tank unit to the seat. Inside the tank unit: battery pack, controller, water bottle, warm-water cell and pump.</title>
<g fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" opacity=".55">
 <path d="M300 250h250c26 0 40 16 36 40l-10 40c-6 26-30 40-58 40H420l-14 50H330l-10-52c-34-8-56-34-56-64v-14c0-24 14-40 36-40z"/>
 <rect x="292" y="120" width="120" height="118" rx="12"/>
 <path d="M860 70v360"/><path d="M120 420h740"/></g>
<g fill="none" stroke="currentColor" stroke-width="3">
 <rect x="650" y="150" width="190" height="268" rx="22"/>
 <rect x="668" y="166" width="154" height="34" rx="8" fill="#0f6e8c" fill-opacity=".18" stroke="#0f6e8c"/>
 <rect x="668" y="212" width="154" height="26" rx="6" stroke-dasharray="5 4"/>
 <rect x="676" y="250" width="138" height="112" rx="14" fill="#7fd0e3" fill-opacity=".22" stroke="#2fa7c4"/>
 <rect x="676" y="372" width="62" height="34" rx="6" fill="#e98a3b" fill-opacity=".25" stroke="#e98a3b"/>
 <rect x="752" y="372" width="62" height="34" rx="6" fill="#3fb37f" fill-opacity=".25" stroke="#3fb37f"/>
 <path d="M300 246h270c18 0 26-6 32-14" stroke="#0f6e8c" stroke-width="6" stroke-linecap="round"/>
 <path d="M650 390c-60 0-60-150-90-150h-10" stroke="#0f6e8c" stroke-width="3" stroke-dasharray="7 5"/>
 <path d="M440 262h70" stroke="#2fa7c4" stroke-width="5" stroke-linecap="round"/><path d="M510 262c10-8 20-8 28 0" stroke="#7fd0e3"/></g>
<g>
 <text x="40" y="70">Pureloo seat</text><text x="40" y="90" class="m">bolts on where your old seat was</text><path d="M200 84 L330 240" stroke="currentColor" fill="none"/>
 <text x="40" y="300">Nozzle cartridge</text><text x="40" y="320" class="m">stainless, rinses itself, snaps out</text><path d="M180 306 L450 264" stroke="currentColor" fill="none"/>
 <text x="430" y="70">Braided line</text><text x="430" y="90" class="m">water + low-voltage power, quick-connect</text><path d="M540 98 L600 240" stroke="currentColor" fill="none"/>
 <text x="690" y="40">Battery pack</text><text x="690" y="60" class="m">90 Wh, lifts out from the top</text><path d="M740 66 L745 166" stroke="currentColor" fill="none"/>
 <text x="690" y="104">Controller</text><text x="690" y="124" class="m">open firmware, no app needed</text><path d="M720 130 L720 212" stroke="currentColor" fill="none" opacity=".6"/>
 <text x="700" y="310">Water bottle</text><text x="700" y="330" class="m">7 L, lifts out to fill</text>
 <text x="560" y="436" class="m">Warm cell</text><text x="760" y="436" class="m">Pump</text>
</g></svg></div>"""

FLOW_SVG = """<div class="diagram"><svg viewBox="0 0 960 200" role="img" aria-labelledby="flT"><title id="flT">One wash, step by step: sit down, the nozzle rinses itself, you choose a mode, the wash runs, the nozzle rinses again and tucks away, and the line drains.</title>
<g fill="none" stroke="currentColor" stroke-width="2.5">
 <rect x="10" y="50" width="140" height="90" rx="16"/><rect x="170" y="50" width="140" height="90" rx="16"/><rect x="330" y="50" width="140" height="90" rx="16" stroke="#0f6e8c"/>
 <rect x="490" y="50" width="140" height="90" rx="16" stroke="#2fa7c4"/><rect x="650" y="50" width="140" height="90" rx="16"/><rect x="810" y="50" width="140" height="90" rx="16"/>
 <path d="M150 95h20M310 95h20M470 95h20M630 95h20M790 95h20" stroke-width="3"/></g>
<g text-anchor="middle">
 <text x="80" y="90">You sit</text><text x="80" y="112" class="m">sensor wakes it</text>
 <text x="240" y="90">Pre-rinse</text><text x="240" y="112" class="m">nozzle cleans itself</text>
 <text x="400" y="90">Choose</text><text x="400" y="112" class="m">turn and push the dial</text>
 <text x="560" y="90">Wash</text><text x="560" y="112" class="m">about 0.3 to 0.45 L</text>
 <text x="720" y="90">Post-rinse</text><text x="720" y="112" class="m">nozzle tucks away</text>
 <text x="880" y="90">Rest</text><text x="880" y="112" class="m">line drains, sleeps</text>
</g></svg></div>"""

ENERGY_SVG = """<div class="diagram"><svg viewBox="0 0 960 230" role="img" aria-labelledby="enT"><title id="enT">Energy per wash compared with one 90 watt-hour pack: a room-temperature wash uses about 0.07 watt-hours, a warm wash about 8 watt-hours, and a heated seat plus air dryer would use far more than the pack holds each day.</title>
<g><text x="10" y="40">One 90 Wh pack</text><rect x="300" y="24" width="600" height="24" rx="6" fill="#0f6e8c" fill-opacity=".85"/><text x="910" y="42" class="m">90 Wh</text>
<text x="10" y="90">Room-temperature wash</text><rect x="300" y="74" width="3" height="24" rx="1" fill="#2fa7c4"/><text x="312" y="92" class="m">about 0.07 Wh, about 1,000 washes a pack</text>
<text x="10" y="140">Warm wash</text><rect x="300" y="124" width="53" height="24" rx="4" fill="#e98a3b"/><text x="362" y="142" class="m">about 8 Wh, about 10 warm washes a pack</text>
<text x="10" y="190">Heated seat + air dryer</text><rect x="300" y="174" width="600" height="24" rx="6" fill="#c2453b" fill-opacity=".35" stroke="#c2453b" stroke-dasharray="6 4"/><text x="312" y="192" class="m">a typical heated seat alone can use more than a full pack every day, so we left both out</text></g>
</svg></div>"""

SRC = [
    ("Be kind to your behind: a systematic review of the habitual use of bidets in benign perianal disease", "Systematic review, PMC, 2022", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9173983/",
     "The medical evidence on regular bidet use is limited and mixed, and very strong water pressure may irritate. So our default is gentle, and pressure is always in your hand."),
    ("Bidet toilet seats with warm-water tanks: residual chlorine, microbial community, and structural analyses", "Journal of Water and Health, 2016", "https://doi.org/10.2166/wh.2015.057",
     "Researchers found that warm-water tanks in bidet seats lose their chlorine and can grow bacteria. That is why Pureloo never keeps warm water waiting: it warms one wash at a time and keeps stored water cool, dark and fresh."),
    ("Public health and healthcare-associated risk of electric, warm-water bidet toilets", "Journal of Hospital Infection, 2017", "https://pubmed.ncbi.nlm.nih.gov/28756169/",
     "A review of hospital bidet toilets points to nozzles and warm-water parts as places germs can live. Our nozzle rinses itself before and after every wash, and snaps out to be cleaned or replaced."),
    ("Safe water storage", "U.S. Centers for Disease Control and Prevention", "https://www.cdc.gov/global-water-sanitation-hygiene/about/about-safe-water-storage.html",
     "Covered containers that are cleaned often keep stored water cleaner. Our bottle is closed, opaque, wide-mouthed for washing, and dishwasher safe."),
    ("The potential of wash-and-dry toilets to improve the toileting experience for nursing home residents", "The Gerontologist, 2005", "https://pubmed.ncbi.nlm.nih.gov/16199405/",
     "Wash-and-dry toilets helped some nursing home residents use the toilet more independently. Independence matters, so our dial has raised dots and works by touch."),
    ("Wipe or wash? Do bidets save forest and water resources?", "Scientific American", "https://www.scientificamerican.com/article/earth-talks-bidets/",
     "Making toilet paper takes trees, water and energy. A bidet uses a small amount of water per wash and can cut paper use sharply."),
    ("Airline passengers and batteries", "U.S. Federal Aviation Administration", "https://www.faa.gov/hazmat/packsafe/airline-passengers-and-batteries",
     "Lithium-ion batteries of 100 watt-hours or less are the easiest to carry and ship. Our packs stay at 90 Wh, so they can travel with you when you move."),
    ("ASME A112.4.2 / CSA B45.16: personal hygiene devices for water closets", "ASME and CSA Group, 2021 edition", "https://webstore.ansi.org/standards/asme/asmea1122021csab451621",
     "The North American standard for bidet seats and similar devices. We are designing Pureloo to be tested against it before anything is sold."),
]


def build(s, out):
    paths = []
    # ---- home ----
    home = f"""{CSS}<section class="hero"><div><span class="eyebrow">Taylor, Texas · Made in the USA</span><h1>The bidet that fits any toilet. No plumbing.</h1>
<p class="lede">{N} turns the toilet you already have into a bidet. The seat bolts on where your old seat was. A slim tank stands behind the toilet with its own water and swappable batteries. No pipes to cut, no outlet to add, nothing to call a plumber for.</p>
{STATUS}<div class="btns"><a class="btn" href="/bidet/">See the bidet</a><a class="btn ghost" href="/open-specs/">Open specs</a></div></div>{img("hero", "A Pureloo bidet seat on an ordinary toilet, with its slim tank unit standing beside it", True)}</section>
<section class="sec"><div class="facts">
<div class="fact"><b>Fits any toilet</b><p>Round or elongated, most toilets with two seat bolts.</p></div>
<div class="fact"><b>No plumbing</b><p>Its own 7 liter water bottle. Fill it at any tap.</p></div>
<div class="fact"><b>Battery powered</b><p>Two swappable packs. No outlet, no cords near water.</p></div>
<div class="fact"><b>Every part replaceable</b><p>Sixteen parts, each one comes out with one screwdriver or none.</p></div></div></section>
<section class="sec split"><div>{img("rear", "The tank unit standing next to the toilet, with one braided line to the seat")}</div><div><h2>Two pieces, one line between them</h2><p>The seat holds only what has to be there: the nozzle, the dial and a seat sensor. Everything heavy or electric lives in the tank unit that stands behind or beside the toilet: the water bottle, the pump, a small warm-water cell and the battery. One thin braided line joins them.</p><a class="btn ghost" href="/how-it-works/">How it works</a></div></section>
<section class="sec split flip"><div>{img("refill", "Carrying the water bottle from the sink to the tank unit")}</div><div><h2>Fill it at the sink</h2><p>Lift the bottle out by its handle, fill it at any tap and set it back. One fill gives about twenty washes. A light tells you when it is low, and when water has sat for two days and should be changed.</p></div></section>
<section class="sec split"><div>{img("battery", "Lifting a battery pack out of the tank unit, with the spare charging on the wall")}</div><div><h2>Swap the battery, keep going</h2><p>Pureloo comes with two packs. One runs the bidet while the other waits, charged, on a small USB-C dock. On room-temperature water, one pack lasts about a month for a family of four. When it is low, lift it out and drop the other one in.</p><a class="btn ghost" href="/bidet/">Full details</a></div></section>
<section class="sec split flip"><div>{img("rental", "Pureloo in a small apartment bathroom")}</div><div><h2>Made for renters, too</h2><p>Nothing is drilled, cut or connected to the building. When you move, unbolt the seat, put your old one back, and take {N} with you.</p><a class="btn ghost" href="/setup/">Setup in ten minutes</a></div></section>
<section class="sec"><h2>See every concept</h2><p class="sub">Renders, sketches and drawings of every part, made while we design. They are not photos of finished products.</p>{gal([("exploded", "Every part", "The whole system, taken apart."), ("dark", "Graphite", "The second finish."), ("sketch", "Early sketches", "Where the shape came from.")])}
<p style="margin-top:18px"><a class="btn" href="/concepts/">All concepts</a></p></section>
<section class="sec">{OPEN_NOTE}</section>"""
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": N, "url": "https://pureloo.ai/", "slogan": "The bidet that fits any toilet. No plumbing.", "logo": "https://pureloo.ai/img/og.jpg"}
    write(os.path.join(out, "index.html"), page(s, f"{N} | The bidet that fits any toilet. No plumbing.", s["desc"], home, "/", ld))

    # ---- the bidet (product page) ----
    feats = [
        ("Fits the toilet you have", "A universal mount plate fits round and elongated bowls, with seat bolt spacing from 120 to 190 mm."),
        ("No plumbing at all", "Water comes from its own 7 liter bottle, not your water line. Nothing connects to the building."),
        ("No outlet, no cords", "Two swappable battery packs. Only low voltage ever reaches the seat."),
        ("Gentle, adjustable water", "Rear, front, gentle and oscillating washes. Turn the dial for more or less pressure."),
        ("Warm when you want it", "Hold the dial and the tank warms just enough water for one wash, in about a minute and a half."),
        ("A nozzle that cleans itself", "The stainless nozzle rinses before and after every wash, tucks away, and snaps out to clean or replace."),
        ("Only runs when you sit", "A seat sensor keeps water off unless someone is seated."),
        ("Every part replaceable", "Sixteen parts, each sold on its own, each removable with one screwdriver or no tools at all."),
        ("Takes it with you", "Moving? Unbolt it, put your old seat back, and take it to the next home."),
    ]
    prod = f"""{CSS}<section class="hero"><div><span class="eyebrow">The bidet</span><h1 class="sm">A bidet seat, a tank and two batteries</h1>
<p class="lede">Everything you need to turn any toilet into a bidet, with no plumber, no electrician and no changes to your home.</p>{STATUS}
<div class="btns"><a class="btn" href="#specs">Specs</a><a class="btn ghost" href="/setup/">Setup</a></div></div>{img("studio", "The Pureloo seat, tank unit and line, three-quarter view", True)}</section>
<section class="sec"><h2>What it does</h2>{cards(feats)}</section>
<section class="sec split"><div>{img("dial", "The side dial with its teal ring and raised dots")}</div><div><h2>One dial, by touch</h2><p>Turn it for more or less water pressure. Push to move between rear, front, gentle and oscillating washes. Hold it for warm water. Raised dots make it easy to use without looking, and a soft ring light shows the battery and water level.</p><p>There is no app and no account. It works the same on day one and in year twenty.</p></div></section>
<section class="sec split flip"><div>{img("nozzle", "The stainless nozzle with a gentle fan of water")}</div><div><h2>Cleaner by design</h2><p>Bidet research has found germs can grow in warm-water tanks and on nozzles. So {N} never keeps warm water waiting: it warms one wash at a time. The bottle is closed and opaque, so light cannot grow anything in it, and it goes in the dishwasher. The nozzle rinses itself before and after every wash.</p><a class="btn ghost" href="/research/">The research</a></div></section>
<section class="sec"><h2>What we left out, and why</h2><p class="sub">A heated seat and a warm-air dryer would drain a battery in days, and they are the parts that most often fail on bidet seats. We chose a seat material that feels warm to the touch instead, and kept the energy for what matters: clean water at the right pressure.</p>{ENERGY_SVG}</section>
<section class="sec"><h2>Two finishes</h2>{gal([("family", "Chalk white", "Soft white, for bright and warm bathrooms."), ("dark", "Graphite", "Deep gray, for dark stone and brass."), ("colors", "Side by side", "Same parts, same fit.")])}</section>
<section class="sec" id="specs"><h2>Specs</h2><p class="sub">Design targets. Final numbers will be published here after testing. The full spec is also published as <a href="/open-specs/pureloo-spec.json">open data</a>.</p>{table([
 ("Fits", "Most floor-standing and wall-hung toilets with two seat bolt holes; round and elongated bowls (two seat sizes); bolt spacing 120 to 190 mm"),
 ("In the box", "Seat and lid, tank unit with 7 L bottle, braided line, two battery packs, USB-C dock, mount plate and bolts"),
 ("Water", "Own 7 L bottle; about 0.3 to 0.45 L per wash; about 20 washes per fill"),
 ("Warm water", "Optional; warms one wash at a time in a 0.35 L cell, up to 40 °C; never stores warm water"),
 ("Battery", "Two 12.8 V, 90 Wh lithium iron phosphate packs; about a month per pack on room-temperature water for a family of four; about 10 warm washes per pack"),
 ("Charging", "USB-C dock, about 2 hours per pack; packs can also charge in place"),
 ("Washes", "Rear, front, gentle, oscillating; pressure set by the dial"),
 ("Nozzle", "316 stainless steel, retractable, self-rinsing, snap-out cartridge"),
 ("Safety", "Seat sensor; low voltage only at the seat; over-temperature cutoff; pack protection board"),
 ("Water resistance", "Seat IPX5, tank unit IPX4"),
 ("Tank unit size", "38 cm wide, 13 cm deep, 42 cm tall"),
 ("Weights", "Seat 2.2 kg; tank unit 2.4 kg empty; pack 0.9 kg"),
 ("Finishes", "Chalk white, graphite"),
 ("Not included, on purpose", "Heated seat, warm-air dryer, app, account, internet connection"),
], ("", "Design target"))}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "bidet", "index.html"), page(s, f"The bidet | {N}", f"{N}: a bidet seat, a slim tank and two swappable batteries that turn any toilet into a bidet with no plumbing and no outlet. Features and specs.", prod, "/bidet/"))
    paths.append("/bidet/")

    # ---- how it works ----
    how = f"""{CSS}<section class="hero"><div><span class="eyebrow">How it works</span><h1 class="sm">Inside {N}</h1>
<p class="lede">The seat stays light and simple. The tank unit behind the toilet carries the water, the pump, the warm-water cell and the battery. One line joins them.</p>{STATUS}</div>{img("cutaway", "Cutaway illustration of the tank unit: bottle, pump, warm cell and battery bay", True)}</section>
<section class="sec"><h2>The system</h2>{SYSTEM_SVG}</section>
<section class="sec"><h2>One wash, step by step</h2>{FLOW_SVG}</section>
<section class="sec split"><div><h2>Room-temperature water, by default</h2><p>Most washes use water straight from the bottle. The pump runs for well under a minute and uses about a fourteenth of a watt-hour, so one pack lasts a month or more.</p><h3>Warm water, one wash at a time</h3><p>Hold the dial and the warm-water cell heats just enough water for one wash, about a third of a liter, to a set temperature no higher than 40 °C. That takes about a minute and a half and about 8 watt-hours. The cell empties after each warm wash, so warm water never sits and waits.</p></div>{img("base", "The tank unit behind the toilet with its level window and battery pack")}</section>
<section class="sec"><h2>The numbers, worked out</h2>
<div class="math"><p><b>Warm wash energy.</b> Warming 0.35 L of water by about 17 °C (from 23 to 40 °C) takes 0.35 × 17 × 1.16 = about 6.9 Wh. Add about 15% for losses: about 8 Wh. A 90 Wh pack gives about 10 warm washes.</p></div>
<div class="math"><p><b>Room-temperature wash energy.</b> A 6 W pump running about 40 seconds uses 6 × 40 ÷ 3600 = about 0.07 Wh. Sleep and the sensor use about 1 Wh a day.</p></div>
<div class="math"><p><b>A month on one pack.</b> A family of four, about 12 washes a day: 12 × 0.07 + 1 = about 1.9 Wh a day, so 90 Wh lasts about 45 days. We say about a month to leave room for cold rooms and aging cells.</p></div>
<div class="math"><p><b>Water.</b> 7 L at 0.3 to 0.45 L per wash is 15 to 23 washes, about 20 on average.</p></div>
<div class="math"><p><b>Heated seat, for comparison.</b> Plug-in bidet seats with heaters commonly draw tens of watts to keep the seat warm. Even 10 W all day is 240 Wh, more than two full packs every day. That is why we left it out.</p></div></section>
<section class="sec split flip"><div>{img("outage", "The bidet still working by candlelight in a power outage")}</div><div><h2>Works in a power outage</h2><p>{N} has no plug, so a blackout changes nothing. As long as a pack has charge and the bottle has water, it works. A charged spare pack lasts weeks on room-temperature water.</p></div></section>
<section class="sec"><h2>Safe by design</h2>{cards([
 ("Low voltage only", "The pack is 12.8 V. No mains power comes anywhere near the bathroom."),
 ("A safer battery chemistry", "Lithium iron phosphate cells are known for stability and long life. Each pack has its own protection board."),
 ("Capped warmth", "Warm water is capped at 40 °C, with a separate cutoff if anything runs hot."),
 ("Seat sensor", "No water runs unless someone is seated."),
 ("No backflow risk", "The water never touches your home's supply, so toilet water can never flow back into it."),
 ("Easy to clean", "The seat lifts off its plate. The bottle and nozzle come out and go in the dishwasher or the sink."),
])}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "how-it-works", "index.html"), page(s, f"How it works | {N}", f"Inside {N}: the seat, the tank unit, the battery and the warm-water cell, with every number worked out.", how, "/how-it-works/"))
    paths.append("/how-it-works/")

    # ---- setup ----
    setup = f"""{CSS}<section class="hero"><div><span class="eyebrow">Setup</span><h1 class="sm">On in about ten minutes, with one screwdriver</h1>
<p class="lede">No plumber, no electrician, no drilling. If you can change a toilet seat, you can set up {N}.</p>{STATUS}</div>{img("setup", "Tightening the mount plate onto the toilet's seat bolt holes", True)}</section>
<section class="sec"><h2>Six steps</h2>{steps([
 ("Take off the old seat", "Unscrew the two bolts at the back of the toilet and lift the seat off. Keep it if you might move."),
 ("Fit the mount plate", "Slide the plate to match your bolt holes and tighten the two bolts."),
 ("Click on the seat", "Set the seat on the plate until it clicks. It lifts off again for cleaning."),
 ("Stand the tank behind", "Set the tank unit on the floor behind the toilet, against the wall."),
 ("Connect the line", "Push the braided line into the tank and the seat hinge until each end clicks."),
 ("Fill and power", "Fill the bottle at the sink, drop in a charged pack, and sit. The dial lights up."),
])}</section>
<section class="sec"><h2>Will it fit my toilet?</h2><div class="split" style="align-items:start"><div>
<ul class="ticks" style="grid-template-columns:1fr"><li>Your toilet has two bolt holes at the back for the seat.</li><li>The holes are between 120 and 190 mm apart, center to center. Almost every toilet in North America is 140 mm (5.5 inches).</li><li>There is about 13 cm (5 inches) of floor between the back of the toilet and the wall, or room beside it.</li><li>Round or elongated bowl: choose the matching seat size.</li></ul>
<p class="sub" style="margin-top:12px">Tight space behind the toilet? The tank unit can also stand beside it, and the line reaches either side.</p></div>{img("fit", "Round and elongated toilets, each fitted with a Pureloo seat")}</div></section>
<section class="sec split flip"><div>{img("travel", "Pureloo packed in its carry case for a move")}</div><div><h2>Taking it with you</h2><p>Unclip the line, lift the seat off its plate, undo two bolts and put your old seat back. The whole system packs into a carry case. The packs stay at 90 Wh so they are easy to move and ship.</p></div></section>
<section class="sec"><h2>Optional auto-fill</h2><p class="sub">Some people would rather never fill the bottle. An optional auto-fill kit connects the tank unit to the toilet's cold-water valve with a standard tee and a float valve, with a built-in air gap so water can never flow back. It is never required, and {N} works the same without it.</p></section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "setup", "index.html"), page(s, f"Setup | {N}", f"How to set up {N} on almost any toilet in about ten minutes with one screwdriver, and how to check it will fit.", setup, "/setup/"))
    paths.append("/setup/")

    # ---- care and parts ----
    care = f"""{CSS}<section class="hero"><div><span class="eyebrow">Care and parts</span><h1 class="sm">Every part comes out, every part can be replaced</h1>
<p class="lede">{N} is made of sixteen parts. Any of them can be cleaned, swapped or replaced at home, and each one will be sold on its own, for as long as {N} is in use.</p>{STATUS}</div>{img("parts", "Every replaceable Pureloo part laid out in a grid", True)}</section>
<section class="sec"><h2>Everyday care</h2>{cards([
 ("Change the water", "Empty and refill the bottle at least every two days. The tank light reminds you."),
 ("Wash the bottle", "Rinse it each refill. Once a week, put it in the dishwasher on the top rack, or wash it with hot soapy water."),
 ("Clean the nozzle", "It rinses itself every wash. Once a month, snap the cartridge out and wash it in warm soapy water."),
 ("Clean the seat", "Lift the seat off its plate and wipe both with mild soap. No harsh cleaners on the seat."),
 ("Rinse the filter", "Twist off the bottle cap and rinse the mesh screen under the tap."),
 ("Swap the pack", "When the ring light shows low, lift the pack out and drop in the charged spare."),
])}</section>
<section class="sec"><h2>The parts</h2>{table(PARTS, ("Part", "What it is", "How it comes out"))}</section>
<section class="sec split"><div>{img("dock", "A battery pack charging on its USB-C dock, with the spare on the shelf")}</div><div><h2>Battery care</h2><p>Lithium iron phosphate packs are built for thousands of cycles. Keep the spare on its dock, away from heat. When a pack finally wears out, send it back to us and we will recycle it. Never put a pack in household trash.</p></div></section>
<section class="sec split flip"><div>{img("exploded", "Every part of the system, shown apart")}</div><div><h2>Built to come apart</h2><p>No glue where a clip or screw will do. Modules slide out of the tank shell on one plug each. The seat is one ring, one lid, one cartridge and one dial. That makes it easy to fix, and easy to recycle at the very end.</p><a class="btn ghost" href="/open-specs/">Open specs</a></div></section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "care", "index.html"), page(s, f"Care and parts | {N}", f"How to keep {N} clean and fresh, and every replaceable part: seat, nozzle, bottle, pump, warm cell, controller, battery packs and dock.", care, "/care/"))
    paths.append("/care/")

    # ---- open specs ----
    specs = f"""{CSS}<section class="hero" style="grid-template-columns:1fr"><div class="prose"><span class="eyebrow">Open specs</span><h1 class="sm">The whole design, free to copy</h1>
<p class="lede">Here is everything we know about {N} so far: the design targets, the parts, the numbers behind them, the standards we will test against and what we have not solved yet. It is all public domain. Anyone may build it, sell it or make it better.</p>{STATUS}
<div class="btns"><a class="btn" href="/open-specs/pureloo-spec.json">Download the spec (JSON)</a></div></div></section>
<section class="sec"><h2>The system</h2>{SYSTEM_SVG}</section>
<section class="sec"><h2>Design targets</h2>{table([
 ("Fit", "Two-bolt seats, round and elongated; bolt spacing 120 to 190 mm; tank unit behind or beside the toilet"),
 ("Water", "7 L removable opaque bottle; 0.3 to 0.45 L per wash; washable mesh filter; 48-hour freshness reminder"),
 ("Warm water", "0.35 L on-demand cell, about 300 W for about 90 s, capped at 40 °C, drains after use"),
 ("Pump", "12 V diaphragm pump, about 6 W, with check valve; pressure set by the dial"),
 ("Battery", "4S lithium iron phosphate, 12.8 V nominal, 7 Ah, about 90 Wh; protection board; 2,000+ cycles"),
 ("Charging", "USB-C Power Delivery dock; about 2 hours per pack"),
 ("Seat", "Polypropylene, warm-touch finish; 316 stainless nozzle cartridge; seat sensor; soft-close lid"),
 ("Controls", "One rotary dial with push and hold; raised dots; ring light for battery and water"),
 ("Firmware", "Open source; runs with no internet, no app and no account"),
 ("Water resistance", "Seat IPX5; tank unit IPX4"),
 ("Sizes", "Tank unit 38 × 13 × 42 cm; seat rear housing 5 cm deep"),
 ("Weights", "Seat 2.2 kg; tank unit 2.4 kg empty; pack 0.9 kg"),
], ("Part", "Design target"))}</section>
<section class="sec"><h2>Parts list</h2>{table(PARTS, ("Part", "What it is", "How it comes out"))}</section>
<section class="sec"><h2>Standards we will test against</h2>{table([
 ("ASME A112.4.2 / CSA B45.16", "Personal hygiene devices for water closets (bidet seats): water temperature, pressure, backflow and durability"),
 ("IEC 62133-2 and UL 2054", "Safety of rechargeable lithium battery packs"),
 ("UN 38.3", "Testing so packs can be shipped safely"),
 ("Food-contact materials", "Every part that touches water made from food-contact grade materials"),
 ("IP ratings (IEC 60529)", "Seat IPX5, tank unit IPX4"),
], ("Standard", "What it covers"))}</section>
<section class="sec"><h2>Decisions we have made</h2><ul class="ticks" style="grid-template-columns:1fr">
<li>An attachment for any toilet, not a new toilet. It reaches far more homes, and nothing is thrown away.</li>
<li>Its own water, never the home's supply. No plumbing, and no backflow risk.</li>
<li>Battery power only, with low voltage at the seat. No outlet needed, and no mains power near water.</li>
<li>Warm water one wash at a time. Warm water never sits in a tank.</li>
<li>No heated seat and no dryer. Not worth the energy on a battery.</li>
<li>Packs under 100 Wh, so they are easy to ship and move.</li>
<li>Every part replaceable, every part sold on its own, every design public.</li></ul></section>
<section class="sec"><h2>What we have not solved yet</h2>{cards([
 ("Very tight spaces", "Some toilets sit almost against the wall. We are testing a narrower tank unit and side placement."),
 ("Cold bathrooms", "Battery capacity drops in the cold. We need real-world numbers from cold homes."),
 ("Water freshness", "We are testing how long water stays fresh in the bottle in warm climates, and whether a low-power UV-C light in the cap is worth its energy."),
 ("Odd seat mounts", "Some toilets use top-fix or unusual hinges. We will publish adapter plates as we find them."),
])}</section>
<section class="sec"><h2>How we plan to make it</h2>{steps([
 ("Design in the open", "Drawings, specs and test results go public as they are made."),
 ("Prototype", "Small batches, tested on many different toilets in real homes."),
 ("Certify", "Independent testing against the standards above before any sale."),
 ("Build in the U.S.", "Final assembly and pack building in our own U.S. workshop, using the best cells we can source."),
 ("Take back", "Worn parts and packs come back to be rebuilt or recycled."),
])}</section>
<section class="sec">{img("workshop", "Technicians testing seats and tank units in a small workshop")}</section>
<section class="sec"><h2>Research behind the design</h2>{sources(SRC)}<p style="margin-top:18px"><a class="btn ghost" href="/research/">Full research library</a></p></section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "open-specs", "index.html"), page(s, f"Open specs | {N}", f"The full {N} design, public domain: design targets, parts list, energy and water math, standards, decisions and open problems.", specs, "/open-specs/"))
    write(os.path.join(out, "open-specs", "pureloo-spec.json"), json.dumps(SPEC, indent=2, ensure_ascii=False) + "\n")
    paths.append("/open-specs/")

    # ---- concepts ----
    conc = f"""{CSS}<section class="hero" style="grid-template-columns:1fr"><div class="prose"><span class="eyebrow">Concepts</span><h1 class="sm">Every concept, every part</h1>
<p class="lede">These are concept images, made to show the design while we build and test it. They are not photos of finished products. Like everything here, they are public domain.</p></div></section>
<section class="sec"><h2>The bidet</h2>{gal([("hero", "At home", "On an ordinary toilet."), ("studio", "The system", "Seat, tank unit and line."), ("rear", "Side by side", "How the tank unit stands."), ("fit", "Round and elongated", "Two seat sizes."), ("colors", "Two finishes", "Chalk white and graphite.")])}</section>
<section class="sec"><h2>The parts</h2>{gal([("exploded", "Exploded view", "Every part, apart."), ("parts", "Parts, laid out", "Sixteen replaceable parts."), ("cutaway", "Inside the tank unit", "Bottle, pump, warm cell, battery."), ("base", "Tank unit", "Level window and battery bay."), ("nozzle", "Nozzle", "Stainless, self-rinsing."), ("dial", "Dial", "Raised dots, ring light.")])}</section>
<section class="sec"><h2>Living with it</h2>{gal([("setup", "Setup", "One screwdriver."), ("refill", "Refill, step by step", "At any tap."), ("battery", "Battery swap", "Lift out, drop in."), ("dock", "Charging dock", "USB-C, on the wall."), ("outage", "Power outage", "Still works."), ("travel", "Moving day", "Comes with you.")])}</section>
<section class="sec"><h2>Rooms</h2>{gal([("family", "Family bathroom", "Chalk white."), ("dark", "Stone bathroom", "Graphite."), ("rental", "Apartment", "No changes to the building.")])}</section>
<section class="sec"><h2>Drawings and the workshop</h2>{gal([("sketch", "Concept sketches", "Marker and pencil."), ("blueprint", "Line drawing", "Front and side views."), ("workshop", "Workshop", "Testing on the bench.")])}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "concepts", "index.html"), page(s, f"Concepts | {N}", f"Concept images of {N}: the seat, the tank unit, every part, setup, refilling, battery swaps, finishes and drawings.", conc, "/concepts/"))
    paths.append("/concepts/")

    # ---- old paths from the earlier toilet design: 301s live in domain-sites/functions/_middleware.js ----
    for old in ("toilet", "installation"):
        shutil.rmtree(os.path.join(out, old), ignore_errors=True)
    return paths


def main():
    s = dict(domain="pureloo.ai", name=N, icon=G.PL_ICON,
             c=dict(bg="#f6f9fa", fg="#0f1b22", mut="#55656e", card="#ffffff", line="#dde7eb", a="#0f6e8c", aT="#f6f9fa", soft="#e2eff3",
                    dbg="#0b1216", dfg="#e9f1f4", dmut="#9fb1b9", dcard="#111b21", dline="#1f2d35", da="#7fd0e3", daT="#0b1216", dsoft="#14242c"),
             nav=[("/bidet/", "The bidet"), ("/how-it-works/", "How it works"), ("/setup/", "Setup"), ("/care/", "Care and parts"), ("/concepts/", "Concepts"), ("/open-specs/", "Open specs")],
             desc=f"{N}, based in Taylor, Texas, turns any toilet into a bidet with no plumbing: a seat that bolts on, a slim tank with its own water, and swappable batteries. Every part replaceable. Open design.",
             careers="Join our team in Taylor, Texas. We're building a team of industrial designers, mechanical, electrical and firmware engineers, battery specialists, testers and builders. Tell us what you do and how we can reach you.",
             llms=f"{N} (Taylor, Texas) is designing a bidet attachment for almost any toilet that needs no plumbing and no outlet: a bidet seat that bolts on in place of the existing seat, a slim tank unit that stands behind the toilet with its own 7 liter refillable water bottle, pump and on-demand warm-water cell, and two swappable 90 Wh lithium iron phosphate battery packs with a USB-C dock. Self-rinsing stainless nozzle, seat sensor, one tactile dial, no app. Every part removable and replaceable. All designs public domain (CC0). In design; not for sale yet.")
    out = os.path.join(G.ROOT, s["domain"])
    # images: generated concept images live in tools/pureloo-gen/img; copy the site's set in
    src = os.path.join(HERE, "img")
    if os.path.isdir(src):
        os.makedirs(os.path.join(out, "img"), exist_ok=True)
        for f in os.listdir(src):
            if f.startswith("research-"):
                os.makedirs(os.path.join(out, "research", "img"), exist_ok=True)
                shutil.copy(os.path.join(src, f), os.path.join(out, "research", "img", f[len("research-"):]))
            else:
                shutil.copy(os.path.join(src, f), os.path.join(out, "img", f))
        for old in ("control", "install", "service"):  # images of the earlier toilet design
            p = os.path.join(out, "img", old + ".webp")
            if os.path.exists(p):
                os.remove(p)
    paths = build(s, out)
    G.common(s, out, paths)
    for f in glob.glob(os.path.join(out, "**", "*.html"), recursive=True):
        t = open(f).read()
        m = re.search(r'<footer><span>[^<]+</span><a href="([^"]*)fair-pay/">', t)
        if m and 'concepts/">Concepts' not in t[t.find("<footer"):]:
            pre = m.group(1)
            t = t.replace(m.group(0), m.group(0)[:m.group(0).index("<a ")] + f'<a href="{pre}concepts/">Concepts</a><a href="{pre}open-specs/">Open specs</a><a href="{pre}research/">Research</a>' + m.group(0)[m.group(0).index("<a "):], 1)
            open(f, "w").write(t)
    for f in glob.glob(os.path.join(out, "**", "*.html"), recursive=True):  # footer: home base
        t = open(f).read()
        n = t.replace(f"<footer><span>{N}</span>", f"<footer><span>{N} · Taylor,&nbsp;Texas</span>")
        if n != t:
            open(f, "w").write(n)
    print("built", s["domain"], len(paths) + 3, "pages")


if __name__ == "__main__":
    main()
