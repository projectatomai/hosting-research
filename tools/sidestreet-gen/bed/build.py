# Builds domain-sites/sidestreetmakers.com/bed/ : the Lowline low platform bed and memory foam mattress,
# with the full open design (CC0). Run: python3 tools/sidestreet-gen/bed/build.py
# Images: python3 tools/sites-gen/gen.py sidestreetmakers.com (ids bed-*) on the Mac.
from pathlib import Path

here = Path(__file__).resolve().parent
site = here.parents[2] / "domain-sites" / "sidestreetmakers.com"
NAME = "Side Street Makers"

CSS = """*{box-sizing:border-box}html{scroll-behavior:smooth}
:root{--bg:#f7f7f3;--fg:#141414;--mut:#50504d;--card:#fdfdfa;--line:#d7d7d1;--a:#151515;--on:#fff}
@media (prefers-color-scheme:dark){:root{--bg:#121311;--fg:#eeede8;--mut:#a9a8a1;--card:#1a1b19;--line:#2d2e2b;--a:#eeede8;--on:#121311}}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.62 system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit;text-underline-offset:.2em}img{max-width:100%;height:auto;display:block}
.wrap{max-width:1180px;margin:0 auto;padding:0 clamp(16px,4vw,44px)}
header{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;padding:20px 0;border-bottom:1px solid var(--line)}
.brand{font-weight:800;font-size:20px;text-decoration:none;letter-spacing:-.02em}nav{display:flex;gap:18px;flex-wrap:wrap}nav a{color:var(--mut);text-decoration:none;font-size:15px}nav a:hover{color:var(--fg)}
.k{font:700 11px/1.4 ui-monospace,monospace;letter-spacing:.13em;text-transform:uppercase;color:var(--mut);margin:0 0 8px}
.hero{display:grid;grid-template-columns:.85fr 1.4fr;gap:clamp(18px,4vw,52px);align-items:center;padding:clamp(26px,5vw,64px) 0 48px}
h1{font-size:clamp(46px,6.6vw,92px);line-height:.93;letter-spacing:-.07em;margin:10px 0 20px}
h2{font-size:clamp(30px,4.2vw,52px);line-height:1.04;letter-spacing:-.05em;margin:0 0 14px}
h3{font-size:21px;letter-spacing:-.02em;margin:22px 0 8px}
.lede{font-size:clamp(17px,1.8vw,21px);color:var(--mut);max-width:34ch;margin:0 0 22px}
.sub{color:var(--mut);font-size:18px;max-width:70ch;margin:0 0 26px}p{max-width:78ch}
figure{margin:0}figure img{width:100%;border-radius:3px}figcaption{color:var(--mut);font-size:13px;margin-top:8px}
.sec{padding:clamp(40px,6vw,64px) 0;border-top:1px solid var(--line)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:20px}.card h3{margin:0 0 6px;font-size:19px}.card p{margin:0;color:var(--mut)}
.split{display:grid;grid-template-columns:1fr 1fr;gap:clamp(18px,4vw,48px);align-items:start}
.layers{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.layers li{display:grid;grid-template-columns:86px 1fr;gap:14px;background:var(--card);border:1px solid var(--line);border-radius:6px;padding:14px 16px}
.layers b.n{font:700 13px/1.3 ui-monospace,monospace}.layers li span{color:var(--mut)}
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:0 0 18px}
table{border-collapse:collapse;width:100%;min-width:560px;font-size:15px}th,td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}th{font:700 11px/1.4 ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
ul.t{padding-left:20px;margin:0 0 14px}ul.t li{margin:4px 0}
.btn{display:inline-block;padding:12px 22px;border-radius:3px;background:var(--a);color:var(--on);text-decoration:none;font-weight:600}
.status{color:var(--mut);font-size:15px}
.toc{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 6px;padding:0;list-style:none}.toc a{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:6px 14px;font-size:14px;text-decoration:none;color:var(--mut)}
footer{border-top:1px solid var(--line);padding:24px 0 40px;color:var(--mut);font-size:14px}
@media(max-width:860px){.hero,.split{grid-template-columns:1fr}.layers li{grid-template-columns:1fr;gap:4px}}"""

ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%232c5446'/%3E"
        "%3Cpath d='M9 8h3v15H9zM14 8h3v15h-3zM19 8h3v15h-3zM7 17h18v3H7z' fill='%23f3efe6'/%3E%3C/svg%3E")

def fig(src, alt, cap, lazy=True):
    return (f'<figure><img src="/img/{src}.webp" width="1536" height="1024" alt="{alt}"'
            + (' loading="lazy"' if lazy else ' fetchpriority="high"') + f'><figcaption>{cap}</figcaption></figure>')

def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

TITLE = f"Lowline bed and memory foam mattress | {NAME}"
DESC = ("Our low platform bed and deep, cool memory foam mattress, with the full open design: layers, foam densities, "
        "cooling, safety standards, frame cut list and how we plan to make it in the USA.")

SIZES = [("Twin", "38 × 75", "97 × 191"), ("Twin XL", "38 × 80", "97 × 203"), ("Full", "54 × 75", "137 × 191"),
         ("Queen", "60 × 80", "152 × 203"), ("King", "76 × 80", "193 × 203"), ("California King", "72 × 84", "183 × 213")]

LAYERS = [
    ("Cover", "Zip-off knit cover", "Soft stretch knit with a cool-to-touch face and a breathable 3D mesh border. Unzips all the way around so it can be washed or replaced."),
    ("Barrier", "Fire barrier sock", "A thin knit sock of inherently flame-resistant fiber wrapped around the foam. It lets the mattress meet federal fire rules with no flame-retardant chemicals added to the foam."),
    ("Layer 1 · 2 in", "Cooling memory foam", "Open-cell memory foam, 4.0 to 4.5 lb/ft³ (64 to 72 kg/m³), IFD 10 to 12, infused with gel or graphite and pinhole-ventilated. This is the slow, hugging layer that relieves shoulders and hips."),
    ("Layer 2 · 2 in", "Responsive transition foam", "Fast-recovery polyurethane foam, 2.5 to 3.0 lb/ft³ (40 to 48 kg/m³), IFD 18 to 22. Stops you from sinking through to the core and makes it easy to roll over."),
    ("Layer 3 · 7 in", "Zoned support core", "High-density polyurethane foam, 2.0 to 2.2 lb/ft³ (32 to 35 kg/m³), IFD 32 to 36. Cut into three zones with a firmer middle third under the hips, and air channels cut into the underside."),
    ("Layer 4 · 1 in", "Base layer", "Firm 1.8 lb/ft³ foam that gives the stack a flat, stable bottom on the slats."),
]

FOAM_ROWS = [
    ("Memory foam (L1)", "4.0–4.5 lb/ft³", "10–12", "Pressure relief, slow contour", "Under 3 lb/ft³ softens and sags within a few years"),
    ("Transition foam (L2)", "2.5–3.0 lb/ft³", "18–22", "Bridge between soft and firm, quick bounce-back", "Too soft lets hips sink; too firm feels like a board"),
    ("Support core (L3)", "2.0–2.2 lb/ft³", "32–36 (zoned)", "Keeps the spine straight, gives the mattress its life", "Below 1.8 lb/ft³ is the most common cause of early body dents"),
    ("Base (L4)", "1.8 lb/ft³", "40+", "Flat, stable bottom", "Keeps the core from wearing on the slat edges"),
]

CERTS = [
    ("CertiPUR-US", "Every foam layer", "Foam made without ozone depleters, PBDE, TDCPP or TCEP flame retardants, mercury, lead and other heavy metals, formaldehyde or prohibited phthalates, and with low VOC emissions (under 0.5 parts per million). Tested by independent labs."),
    ("16 CFR 1633", "Finished mattress", "US federal open-flame test. A prototype of each design is burned in a lab and must stay under strict heat-release limits. We meet it with the fiber barrier sock, not chemicals."),
    ("16 CFR 1632", "Finished mattress", "US federal cigarette-ignition test for the surface and edges."),
    ("OEKO-TEX Standard 100", "Cover fabric, thread, zipper tape", "Textiles tested for harmful substances."),
    ("GREENGUARD Gold", "Finished mattress", "Chamber-tested low chemical emissions, so it is suitable for bedrooms, kids and sensitive sleepers."),
    ("Law label and state registration", "Every mattress", "The required content label sewn to the mattress, and registration as a bedding maker in the states that require it."),
]

TESTS = [
    ("Density", "ASTM D3574 Test A", "Every foam bun", "Within ±5% of spec"),
    ("Firmness (IFD 25%)", "ASTM D3574 Test B1", "Every foam bun", "Within ±10% of spec"),
    ("Compression set", "ASTM D3574 Test D", "Each new foam lot", "10% or less"),
    ("Long-term fatigue", "ASTM D3574 Test I", "Each new foam formula", "Little loss of thickness and firmness after repeated pounding"),
    ("Whole-mattress durability", "ASTM F1566 roller test", "Each design", "No more than a small loss of height and firmness after the cycle count"),
    ("Odor and VOC check", "In-house sniff panel + GREENGUARD lab test", "Daily panel; lab yearly", "Low odor when unboxed"),
    ("Height, size, squareness", "Tape and square", "Every mattress", "±1/4 in"),
]

CUT = [
    ("Side rails", "2", "1½ × 5½ × 81 in", "White oak or ash, solid"),
    ("End rails", "2", "1½ × 5½ × 61½ in", "Same"),
    ("Center rail", "1", "1½ × 5½ × 78 in", "Same"),
    ("Ledger cleats", "2", "¾ × 1½ × 79 in", "Screwed to the inside of the side rails; slats rest on them"),
    ("Slats", "14", "¾ × 3½ × 60¾ in", "Spaced about 2 in apart (never over 3 in)"),
    ("Legs", "6", "3½ × 3½ × 4 in", "4 corners + 2 under the center rail"),
    ("Corner bolts", "8", "M8 × 120 mm hex bolt + barrel nut", "316 stainless steel; standard hardware-store size"),
    ("Center rail brackets", "2", "316 stainless steel hook bracket", "Center rail drops in, lifts out"),
    ("Leg bolts", "6", "M8 hanger bolt + threaded insert", "316 stainless steel; legs screw on by hand"),
    ("Slat screws", "28", "#8 × 1¼ in 316 stainless wood screw", "One per slat end, so no slat can shift"),
    ("Finish", "—", "Plant-based hardwax oil", "Low-odor, repairable by re-oiling"),
]

FOAM_BOM = [
    ("Layer 1 memory foam", "60 × 80 × 2 in", "5.6 ft³", "about 25 lb"),
    ("Layer 2 transition foam", "60 × 80 × 2 in", "5.6 ft³", "about 17 lb"),
    ("Layer 3 support core (3 zones)", "60 × 80 × 7 in", "19.4 ft³", "about 40 lb"),
    ("Layer 4 base", "60 × 80 × 1 in", "2.8 ft³", "about 5 lb"),
    ("Barrier sock, inner sleeve, cover", "fitted", "—", "about 8 lb"),
    ("Finished queen mattress", "60 × 80 × 12 in", "—", "about 95 lb"),
]

body = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}</title><meta name="description" content="{DESC}"><link rel="canonical" href="https://sidestreetmakers.com/bed/">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{TITLE}"><meta property="og:description" content="{DESC}"><meta property="og:url" content="https://sidestreetmakers.com/bed/"><meta property="og:image" content="https://sidestreetmakers.com/img/bed-hero.webp"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f7f7f3"><link rel="icon" href="{ICON}"><style>{CSS}</style></head><body><div class="wrap">
<header><a class="brand" href="/">{NAME}</a><nav><a href="/">Outdoor</a><a href="#mattress">Mattress</a><a href="#frame">Frame</a><a href="#make">How we make it</a><a href="#open">Open design</a></nav></header>
<main>
<section class="hero"><div><p class="k">NEW · LOW PLATFORM BED · IN DEVELOPMENT</p><h1>Lowline bed.</h1>
<p class="lede">A low, solid platform bed and a deep memory foam mattress we're developing ourselves: soft where you need it, supportive where it counts, and cool all night.</p>
<a class="btn" href="#mattress">See the mattress</a></div>
{fig("bed-hero", "A low solid oak platform bed with a thick white memory foam mattress and light linen bedding in a calm, sunlit bedroom", "Concept image. Lowline bed with the Lowline mattress.", lazy=False)}</section>
<ul class="toc"><li><a href="#mattress">Mattress layers</a></li><li><a href="#foam">Foam research</a></li><li><a href="#cool">Cooling</a></li><li><a href="#safe">Safety</a></li><li><a href="#frame">Frame</a></li><li><a href="#build">Cut list</a></li><li><a href="#make">Making it in the USA</a></li><li><a href="#tests">Testing</a></li><li><a href="#open">Open design</a></li></ul>

<section class="sec" id="mattress"><div class="split"><div><p class="k">THE MATTRESS · 12 IN / 30 CM · MEDIUM (ABOUT 6 OF 10)</p><h2>Six layers, nothing glued.</h2>
<p class="sub">Most foam mattresses are glued into one block, so one tired layer means a new mattress. Ours stacks loose inside a snug inner sleeve. Any layer can be swapped for a new one, or for a softer or firmer one, and every layer can be recycled on its own.</p></div>
{fig("bed-layers", "Cutaway corner of a memory foam mattress showing a knit cover, a gray cooling foam layer, a white transition layer and a thick zoned support core", "Concept cutaway of the six layers.")}</div>
<ol class="layers">{''.join(f'<li><b class="n">{a}</b><div><b>{b}.</b> <span>{c}</span></div></li>' for a, b, c in LAYERS)}</ol>
<h3>Firmness choices</h3><ul class="t"><li><b>Soft:</b> 3 in memory foam on top, 1 in less transition foam.</li><li><b>Medium (standard):</b> the stack above.</li><li><b>Firm:</b> transition foam at IFD 26 to 30 and a firmer core.</li></ul>
<p>Because nothing is glued, you can change your mind later by swapping one layer.</p></section>

<section class="sec" id="foam"><p class="k">RESEARCH · WHAT MAKES MEMORY FOAM GOOD</p><h2>Density decides how long it lasts.</h2>
<p class="sub">Memory foam (viscoelastic polyurethane) softens with body heat and slowly takes your shape, which spreads pressure away from shoulders and hips. Two numbers matter most: <b>density</b> (weight per cubic foot, which predicts how long the foam keeps its shape) and <b>IFD</b> (how many pounds it takes to press it down 25%, which is how firm it feels).</p>
{table(["Layer", "Density", "IFD", "Job", "What goes wrong if it's cheaper"], FOAM_ROWS)}
<div class="grid"><div class="card"><h3>Why not latex or springs?</h3><p>Latex is bouncier and sleeps cool but doesn't give the deep, slow hug people want from memory foam. Coils add edge support but make the mattress harder to repair and recycle. All-foam keeps the design simple, quiet and fully repairable.</p></div>
<div class="card"><h3>Plant-based foam?</h3><p>Some foams replace part of the petroleum polyol with soy or castor oil. It's worth testing in Layer 2 and 3, but only if it holds the same density, firmness and durability numbers.</p></div>
<div class="card"><h3>The "new foam" smell</h3><p>Fresh foam releases a mild odor for a day or two. Choosing low-VOC, CertiPUR-US foam and letting each bun cure fully before we cut it keeps this to a minimum.</p></div></div></section>

<section class="sec" id="cool"><p class="k">RESEARCH · SLEEPING COOL</p><h2>Memory foam sleeps warm. Here's how we fix it.</h2>
<p class="sub">Classic memory foam has small, partly closed cells and softens with heat, so it can trap warmth. We use every proven fix together, because no single one is enough.</p>
<div class="grid"><div class="card"><h3>Open-cell formula</h3><p>Foam made with mostly open cells lets air move through it instead of trapping it.</p></div>
<div class="card"><h3>Gel or graphite</h3><p>Infused particles pull heat away from the surface so it doesn't build up where you lie.</p></div>
<div class="card"><h3>Pinholes and channels</h3><p>Ventilation holes in Layer 1 and air channels cut under the core let the mattress breathe each time you move.</p></div>
<div class="card"><h3>Cool-touch, breathable cover</h3><p>A knit with a cool-feeling face and a 3D mesh border; an optional phase-change fabric that soaks up heat.</p></div>
<div class="card"><h3>Slatted platform</h3><p>Air flows up between the slats of the Lowline frame, which a solid board or the floor would block.</p></div>
<div class="card"><h3>Not too thick on top</h3><p>Only 2 in of memory foam, so you sink in for comfort without being wrapped in it.</p></div></div></section>

<section class="sec" id="safe"><p class="k">SAFETY AND CERTIFICATIONS</p><h2>Safe to sleep on, with no added flame-retardant chemicals.</h2>
{table(["Standard", "Applies to", "What it means"], CERTS)}</section>

<section class="sec" id="frame"><div class="split"><div><p class="k">THE FRAME · LOW PLATFORM</p><h2>Low, solid and easy to fix.</h2>
<p class="sub">A solid hardwood platform that sits close to the floor. With the 12 in mattress, the top of the bed is about 19 in high, a comfortable height to sit on and get in and out of.</p>
<ul class="t"><li><b>Solid wood only.</b> White oak or ash, no particle board or MDF to crack or swell.</li>
<li><b>Bolted, not glued.</b> 316 stainless steel M8 bolts and barrel nuts, like all our hardware. One wrench takes it apart for moving.</li>
<li><b>Slats about 2 in apart</b> (never more than 3 in), the spacing foam mattresses need for even support and airflow.</li>
<li><b>Center rail and center legs</b> on Full, Queen and King so the middle never sags.</li>
<li><b>Every part replaceable</b>, down to a single slat or leg.</li>
<li><b>No box spring needed.</b></li></ul></div>
{fig("bed-frame", "A bare low platform bed frame in light oak with evenly spaced slats, a center rail with two legs and visible bolts at the corners", "Concept image. The frame without the mattress.")}</div>
<div class="split" style="margin-top:28px">{fig("bed-drawers", "A low oak platform bed with a shallow wooden drawer on casters rolled out from underneath", "Concept image. Optional rolling under-bed drawers.")}
<div><h3>Made to work hard</h3><ul class="t"><li><b>Rolling under-bed drawers</b> (optional), sized to the 5 in clearance under the frame.</li>
<li><b>Headboard with a ledge</b> (optional) for a phone, book or glass, with a hidden channel for charging cables.</li>
<li><b>Hand-tight legs</b> that unscrew for moving or to lower the bed further.</li></ul>
<h3>Sizes</h3>{table(["Size", "Inches", "Centimeters"], SIZES)}</div></div></section>

<section class="sec" id="build"><p class="k">OPEN DESIGN · QUEEN FRAME CUT LIST AND HARDWARE</p><h2>Everything you need to build the frame.</h2>
<p class="sub">Queen size shown. For other sizes, change the end rail and slat lengths to the mattress width plus 1½ in, and the side rails to the mattress length plus 1 in.</p>
{table(["Part", "Qty", "Size", "Notes"], CUT)}
<h3>Assembly</h3><ol class="t"><li>Drill the side rail ends for the M8 bolts and the end rails for barrel nuts, 1½ in from each end, two per corner.</li>
<li>Screw the ledger cleats to the inside of each side rail, ¾ in below the top edge.</li>
<li>Set threaded inserts in the bottom of the rails and center rail for the legs.</li>
<li>Bolt the four rails into a rectangle, square it, and drop the center rail into its two brackets.</li>
<li>Screw on the legs, lay the slats on the cleats about 2 in apart, and screw each end down.</li>
<li>Finish with hardwax oil before assembly, and re-oil any scuff later.</li></ol>
<h3>Mattress bill of materials (queen)</h3>{table(["Part", "Size", "Volume", "Weight"], FOAM_BOM)}</section>

<section class="sec" id="make"><div class="split"><div><p class="k">MAKING IT IN THE USA</p><h2>Our own shop, in two steps.</h2>
<h3>Step 1: cut, build and finish in our own shop</h3>
<p>Foam is poured in huge blocks by specialist chemical plants. To start, we'll have CertiPUR-US certified foam poured to our exact spec by a US foam maker, then do everything else ourselves near Bradenton, Florida: cutting, zoning, ventilation, sewing, assembly, inspection and packing.</p>
<ul class="t"><li><b>Horizontal and vertical band-knife foam cutters</b> to slice buns into exact layers.</li>
<li><b>CNC contour cutter</b> for zoning the core and cutting the air channels.</li>
<li><b>Pin-punch press</b> for the ventilation holes in Layer 1.</li>
<li><b>Industrial sewing</b>: zipper, serger and quilting machines for covers, sleeves and barrier socks.</li>
<li><b>Roll-pack machine</b> that compresses, vacuum-seals and rolls each mattress so it ships in a box.</li>
<li><b>Test bench</b> for density, IFD and height checks on every bun.</li></ul>
<h3>Step 2: pour our own foam, later</h3>
<p>Pouring foam means handling isocyanates (MDI or TDI) and polyols, with strict worker-exposure limits, ventilation, air permits and fire-code storage. We'll only take this on once volume justifies it, and only with the safety systems in place first.</p></div>
{fig("bed-workshop", "A clean, bright foam workshop with a large horizontal band-knife cutter slicing a white foam block into layers", "Concept image. Cutting foam layers in our own shop.")}</div></section>

<section class="sec" id="tests"><p class="k">QUALITY · HOW WE TEST</p><h2>Measured, not guessed.</h2>
{table(["Check", "Method", "How often", "Pass"], TESTS)}
<div class="split" style="margin-top:20px">{fig("bed-cover", "Close-up of a hand unzipping a soft white knit mattress cover with a gray mesh border", "Concept image. The zip-off cover.")}
<div><h3>Made to be remade</h3><ul class="t"><li>Cover zips off to wash or replace.</li><li>Each foam layer is separate, so a tired layer is swapped, not the whole mattress.</li>
<li>Clean foam offcuts from cutting go to bonded-foam recycling instead of landfill.</li><li>At end of life, layers separate by hand for recycling.</li></ul></div></div></section>

<section class="sec" id="open"><p class="k">OPEN DESIGN · PUBLIC DOMAIN (CC0)</p><h2>Nothing here is secret.</h2>
<p class="sub">Everything on this page, the layer stack, foam specs, cut list, tests and plans, is free for anyone to use, copy, change and build on, with no permission needed. If you make a better version, we'd love to learn from it.</p>
<p><a class="btn" href="/bed/lowline-bed-open-design.md" download>Download the open design (text)</a></p>
<p class="status">Lowline bed and mattress are in development. These are concept images and target specs; prototypes, lab tests and certification are still ahead. Ordering is not open.</p></section>
</main>
<footer>&copy; {NAME} <span aria-hidden="true">·</span> <a href="/privacy/">Privacy</a> <span aria-hidden="true">·</span> <a href="/careers/">Careers</a></footer>
</div></body></html>"""

def md_table(head, rows):
    return "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "".join("| " + " | ".join(r) + " |\n" for r in rows)

md = f"""# Lowline bed and memory foam mattress: open design

Side Street Makers. Public domain (CC0): free to use, copy, change and build on. In development; target specs, not yet tested.

## Mattress (12 in / 30 cm, medium)

""" + "".join(f"- **{a}: {b}.** {c}\n" for a, b, c in LAYERS) + """
Layers are not glued. They sit in a fitted inner stretch sleeve so each can be replaced or recycled on its own.
Firmness: soft = 3 in L1, 1 in L2; firm = L2 at IFD 26-30 and a firmer core.

## Foam specs

""" + md_table(["Layer", "Density", "IFD", "Job", "Risk if cheaper"], FOAM_ROWS) + """
## Cooling

Open-cell memory foam; gel or graphite infusion; pinhole ventilation in L1; air channels under the core; cool-touch knit cover with 3D mesh border (optional phase-change fabric); slatted platform for airflow; only 2 in of memory foam.

## Safety and certifications

""" + md_table(["Standard", "Applies to", "Meaning"], CERTS) + """
## Frame (queen) cut list

""" + md_table(["Part", "Qty", "Size", "Notes"], CUT) + """
Other sizes: end rails and slats = mattress width + 1.5 in; side rails = mattress length + 1 in. Slat gaps about 2 in, never over 3 in.

Sizes: """ + "; ".join(f"{a} {b} in ({c} cm)" for a, b, c in SIZES) + """

## Mattress bill of materials (queen)

""" + md_table(["Part", "Size", "Volume", "Weight"], FOAM_BOM) + """
## Making it in the USA

Step 1: CertiPUR-US foam poured to spec by a US foam maker; we cut (horizontal/vertical band knives, CNC contour cutter), punch ventilation, sew covers/sleeves/barrier socks, assemble, inspect and roll-pack in our own shop near Bradenton, Florida.
Step 2 (later): pour our own foam only with isocyanate safety systems, ventilation, air permits and fire-code storage in place.

## Testing

""" + md_table(["Check", "Method", "How often", "Pass"], TESTS)

(site / "bed").mkdir(parents=True, exist_ok=True)
(site / "bed" / "index.html").write_text(body)
(site / "bed" / "lowline-bed-open-design.md").write_text(md)
print("built bed page")
