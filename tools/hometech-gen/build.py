"""Home technology brand site (name pending; Swapwell): the home hardware we design and make.
Solar panels, a modular home battery, and an all-in-one electric pool system (pump + heat-pump heater).
Run: python3 tools/hometech-gen/build.py  (reuses tools/sites-gen/grove.py page shell). Open designs: every spec, diagram and repair note here is public domain.
Images: tech-*.webp from tools/sites-gen/gen.py (prompts.json)."""

STATUS = '<p class="notice"><b>In design.</b> These are open designs we are building and testing now. They are not for sale yet, and every spec below is a design target, not a tested rating.</p>'


def table(rows, head=("Part", "Design target")):
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table class="spec"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


TECH_CSS = """<style>
.tw{overflow-x:auto;margin:0 0 24px}table.spec{border-collapse:collapse;width:100%;background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;font-size:16px}
table.spec th{text-align:left;font-size:13px;text-transform:uppercase;letter-spacing:.08em;color:var(--mut);padding:12px 16px;border-bottom:1px solid var(--line);background:var(--soft)}
table.spec td{padding:12px 16px;border-bottom:1px solid var(--line);vertical-align:top}table.spec tr:last-child td{border-bottom:0}table.spec td:first-child{font-weight:700;min-width:150px}
.src{list-style:none;padding:0;margin:0;display:grid;gap:12px}.src li{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 20px}.src a{font-weight:700}.src span{display:block;color:var(--mut);font-size:14px}.src p{margin:6px 0 0;color:var(--mut);font-size:16px}
.diagram text{fill:currentColor;font:600 15px system-ui,sans-serif}.diagram .m{opacity:.7;font-weight:500;font-size:13px}
.cg{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:18px}.cg figure{margin:0}.cg .ph{border-radius:18px}.cg figcaption{font-size:15px;color:var(--mut);padding:8px 4px 0}.cg figcaption b{color:var(--fg);display:block}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}.fact{background:var(--card);border:1px solid var(--line);border-left:5px solid var(--a);border-radius:14px;padding:18px 20px}.fact b{display:block;font-size:19px;margin-bottom:4px}.fact p{margin:0;color:var(--mut);font-size:16px}
.open{background:var(--soft);border-radius:18px;padding:18px 22px;max-width:760px}.open p{margin:0;color:var(--fg)}
</style>"""


def gal(img, items):
    return '<div class="cg">' + "".join(f'<figure>{img(i, alt)}<figcaption><b>{t}</b> {alt}</figcaption></figure>' for i, t, alt in items) + "</div>"


def sources(items):
    return '<ul class="src">' + "".join(
        f'<li><a href="{u}" rel="noopener">{t}</a><span>{who}</span><p>{why}</p></li>' for t, who, u, why in items) + "</ul>"


OPEN_NOTE = '<div class="open"><p><b>Open design.</b> Everything on this page, including the drawings, specs and repair notes, is public domain (CC0). Anyone may copy, build, sell or improve it without asking us. Sources we cite belong to their authors.</p></div>'

# ---------- diagrams (inline SVG, theme-aware) ----------
SYSTEM_SVG = """<div class="diagram"><svg viewBox="0 0 960 360" role="img" aria-labelledby="sysT"><title id="sysT">How our solar panels, home battery, energy hub, home and pool system connect</title>
<g fill="none" stroke="currentColor" stroke-width="2">
<rect x="30" y="40" width="200" height="90" rx="16"/><rect x="380" y="135" width="200" height="90" rx="16" stroke="var(--a)" stroke-width="3"/>
<rect x="730" y="30" width="200" height="80" rx="16"/><rect x="730" y="140" width="200" height="80" rx="16"/><rect x="730" y="250" width="200" height="80" rx="16"/>
<rect x="30" y="230" width="200" height="90" rx="16"/>
<path d="M230 85h80v95h70"/><path d="M230 275h80v-60h70"/><path d="M580 165h70v-95h80"/><path d="M580 180h150"/><path d="M580 195h70v95h80"/></g>
<g fill="var(--a)"><circle cx="380" cy="180" r="5"/><circle cx="730" cy="70" r="5"/><circle cx="730" cy="180" r="5"/><circle cx="730" cy="290" r="5"/></g>
<text x="50" y="78">Solar panels</text><text class="m" x="50" y="100">power pod on every panel</text><text class="m" x="50" y="118">sun in, AC out</text>
<text x="400" y="173">Energy hub</text><text class="m" x="400" y="195">one open controller</text><text class="m" x="400" y="212">no cloud required</text>
<text x="50" y="268">Home battery</text><text class="m" x="50" y="290">stackable LFP modules</text><text class="m" x="50" y="308">backup when the grid fails</text>
<text x="750" y="65">Your home</text><text class="m" x="750" y="88">lights, AC, appliances</text>
<text x="750" y="175">Pool system</text><text class="m" x="750" y="198">runs on spare sun</text>
<text x="750" y="285">The grid</text><text class="m" x="750" y="308">import and export</text>
</svg></div>"""

PANEL_SVG = """<div class="diagram"><svg viewBox="0 0 960 420" role="img" aria-labelledby="pnT"><title id="pnT">Exploded view of our solar panel layers</title>
<g fill="none" stroke="currentColor" stroke-width="2">
<path d="M120 60l300-30 180 40-300 30z" fill="var(--soft)"/>
<path d="M120 120l300-30 180 40-300 30z"/>
<path d="M120 180l300-30 180 40-300 30z" stroke-dasharray="6 5"/>
<path d="M120 240l300-30 180 40-300 30z"/>
<path d="M120 300l300-30 180 40-300 30z" stroke-width="5"/>
<rect x="340" y="335" width="70" height="44" rx="8" fill="var(--a)" stroke="none"/></g>
<g fill="var(--a)" opacity=".5"><path d="M160 125l250-25 20 5-250 25z"/><path d="M190 140l250-25 20 5-250 25z"/></g>
<g stroke="currentColor" stroke-width="1.2"><path d="M600 70h40"/><path d="M600 130h40"/><path d="M600 190h40"/><path d="M600 250h40"/><path d="M600 310h40"/><path d="M410 357h230"/></g>
<text x="650" y="66">Front glass</text><text class="m" x="650" y="84">tempered, anti-reflective</text>
<text x="650" y="126">Solar cells</text><text class="m" x="650" y="144">n-type silicon, low-silver contacts</text>
<text x="650" y="186">Encapsulant</text><text class="m" x="650" y="204">thermoplastic, releases with heat for recycling</text>
<text x="650" y="246">Back glass</text><text class="m" x="650" y="264">no plastic backsheet, no fluoropolymers</text>
<text x="650" y="306">Bolted frame</text><text class="m" x="650" y="324">gasketed, no glue, unbolts in minutes</text>
<text x="650" y="353">Power pod</text><text class="m" x="650" y="371">snap-in micro-inverter, swaps without tools</text>
</svg></div>"""

BATTERY_SVG = """<div class="diagram"><svg viewBox="0 0 960 440" role="img" aria-labelledby="btT"><title id="btT">Front view of our home battery stack and what each part does</title>
<g fill="none" stroke="currentColor" stroke-width="2">
<rect x="160" y="30" width="240" height="70" rx="14" fill="var(--soft)"/>
<rect x="160" y="112" width="240" height="56" rx="12"/><rect x="160" y="176" width="240" height="56" rx="12"/><rect x="160" y="240" width="240" height="56" rx="12"/><rect x="160" y="304" width="240" height="56" rx="12"/>
<rect x="140" y="372" width="280" height="16" rx="6"/></g>
<g fill="var(--a)"><rect x="380" y="122" width="6" height="36" rx="3"/><rect x="380" y="186" width="6" height="36" rx="3"/><rect x="380" y="250" width="6" height="36" rx="3"/><rect x="380" y="314" width="6" height="36" rx="3"/></g>
<g stroke="currentColor" stroke-width="1.2" fill="none"><path d="M400 65h120"/><path d="M400 140h120"/><path d="M400 268h120"/><path d="M420 380h100"/><path d="M160 204H80v120"/></g>
<text x="530" y="60">Inverter and hub unit</text><text class="m" x="530" y="80">its own module, swaps separately</text>
<text x="530" y="135">Battery module</text><text class="m" x="530" y="155">LFP cells, own safety board and fuse</text><text class="m" x="530" y="173">two handles, one person can lift it</text>
<text x="530" y="263">Add or remove modules</text><text class="m" x="530" y="283">grow from a small stack to a large one</text>
<text x="530" y="377">Wall bracket</text><text class="m" x="530" y="397">mounts high, above flood level</text>
<text x="20" y="345">Fan cartridge</text><text class="m" x="20" y="363">slides out the side</text>
</svg></div>"""

POOL_SVG = """<div class="diagram"><svg viewBox="0 0 960 470" role="img" aria-labelledby="plT"><title id="plT">Front view of our all-in-one pool system with its slide-out drawers, and how water flows through it</title>
<g fill="none" stroke="currentColor" stroke-width="2">
<rect x="60" y="30" width="420" height="400" rx="22"/>
<rect x="85" y="55" width="370" height="60" rx="10" fill="var(--soft)"/>
<rect x="85" y="125" width="180" height="140" rx="10"/><rect x="275" y="125" width="180" height="140" rx="10"/>
<rect x="85" y="275" width="180" height="65" rx="10"/><rect x="275" y="275" width="180" height="65" rx="10"/>
<rect x="85" y="350" width="370" height="55" rx="10"/></g>
<g fill="var(--a)"><circle cx="175" cy="222" r="26" opacity=".35"/><circle cx="365" cy="200" r="26" opacity=".35"/></g>
<text x="105" y="92">Controller and sensors</text>
<text x="105" y="152">Pump</text><text class="m" x="105" y="172">variable speed</text>
<text x="295" y="152">Heat-pump heater</text><text class="m" x="295" y="240">heats or cools</text>
<text x="105" y="303">Spa boost</text><text class="m" x="105" y="323">optional electric</text>
<text x="295" y="303">Sanitizer</text><text class="m" x="295" y="323">salt cell + UV</text>
<text x="105" y="385">Filter</text><text class="m" x="200" y="385">cartridge, slides out the front</text>
<g stroke="var(--a)" stroke-width="5" fill="none" stroke-linecap="round"><path d="M560 400h60v-330h140"/><path d="M900 120v160H660v80h-40"/></g>
<g stroke="currentColor" stroke-width="2" fill="none"><rect x="760" y="40" width="160" height="70" rx="14"/></g>
<text x="780" y="70">Pool</text><text class="m" x="780" y="92">warm, clean water</text>
<text class="m" x="640" y="140">return</text><text class="m" x="680" y="300">from the pool</text>
<text x="560" y="440">One pad. Two pipes. One power feed.</text>
</svg></div>"""

# ---------- sources ----------
SRC_SOLAR = [
 ("Photovoltaic degradation rates: an analytical review", "Jordan and Kurtz, NREL", "https://www.nrel.gov/docs/fy11osti/51664.pdf",
  "A review of about 2,000 field measurements found most silicon panels lose roughly half a percent of their output per year. That is why we design for decades, and why the parts around the glass should be replaceable."),
 ("PV module design for recycling guidelines", "IEA PVPS Task 12 (via OSTI)", "https://www.osti.gov/biblio/1832877",
  "Guidelines for panels that come apart cleanly at end of life: avoid hard-to-separate glues and fluorinated backsheets and favor materials that can be recovered. Our bolted frame and glass back follow this."),
 ("Long-lived, highly recyclable: priorities for solar panels in a circular economy", "National Renewable Energy Laboratory", "https://www.nrel.gov/grid/news/program/2022/long-lived-highly-recyclable-priorities-for-solar-panels-in-a-circular-economy",
  "NREL researchers argue that panels should last longer and be easier to recycle, and that repair and reuse matter as much as recycling."),
 ("Solar panel recycling", "U.S. Environmental Protection Agency", "https://www.epa.gov/hw/solar-panel-recycling",
  "The EPA explains what is in a solar panel, how panels are recycled today and the rules that apply when they are thrown away."),
 ("Improving recycling of renewable energy waste: universal waste rules for solar panels", "U.S. Environmental Protection Agency", "https://epa.gov/hw/improving-recycling-and-management-renewable-energy-wastes-universal-waste-regulations-solar",
  "The EPA's work on simpler rules for collecting and recycling old solar panels and batteries, which would make take-back programs like ours easier to run."),
]
SRC_BATTERY = [
 ("Residential energy storage system regulations", "National Fire Protection Association", "https://nfpa.org/news-blogs-and-articles/blogs/2021/10/01/residential-energy-storage-system-regulations",
  "NFPA explains the home battery rules in NFPA 855 and the residential codes: where a battery may go, how big it may be and what safety testing it needs."),
 ("Energy storage siting and battery safety", "Pacific Northwest National Laboratory", "https://www.pnnl.gov/sites/default/files/media/file/EED_4059_FLYER_EnergyStorageSiting_battery_safety_final_web.pdf",
  "A plain overview of how battery systems are tested and sited safely, including thermal runaway testing such as UL 9540A."),
 ("Residential solar plus storage in long power outages", "Lawrence Berkeley National Laboratory", "https://emp.lbl.gov/news/study-provides-first-its-kind-nationwide",
  "A nationwide study of how well home solar with a battery keeps essential loads running during real outages. Small batteries cover essentials; solar recharging stretches them for days."),
 ("A new paradigm for battery recycling (ReCell)", "Argonne National Laboratory", "https://www.anl.gov/article/a-new-paradigm-for-battery-recycling",
  "Argonne's ReCell center works on recovering battery materials directly, so old cells become new ones with less energy and waste. Our bolted, unglued modules are built to make that easier."),
 ("Removability and replaceability of batteries (guidance)", "European Commission, EUR-Lex", "https://eur-lex.europa.eu/eli/C/2025/214/oj/eng",
  "Europe now requires many batteries to be removable and replaceable with ordinary tools. We follow the same idea for every module in our home battery."),
 ("SunSpec Modbus", "SunSpec Alliance", "https://sunspec.org/sunspec-modbus/",
  "An open, free standard for how inverters and batteries share data. Our hub speaks it, so our hardware works with other brands and never needs our cloud."),
]
SRC_POOL = [
 ("Dedicated-purpose pool pump motors: energy standards", "U.S. Department of Energy", "https://www.energy.gov/cmei/buildings/dedicated-purpose-pool-pump-motors",
  "Federal efficiency rules for pool pumps and their motors, which in practice push most new pumps to variable-speed, permanent-magnet designs like ours."),
 ("Replacing single-speed pool pumps with variable-speed pumps", "U.S. DOE Building America (via OSTI)", "https://www.osti.gov/servlets/purl/1046268",
  "Field-tested guidance from Florida homes: running a variable-speed pump slower and longer cut pump energy use dramatically compared with single-speed pumps."),
 ("ENERGY STAR pool pumps", "U.S. EPA and DOE", "https://www.energystar.gov/products/pool_pumps",
  "ENERGY STAR explains why efficient variable-speed pool pumps save so much electricity: pump energy rises steeply with speed, so slower is far better."),
 ("Heat pump swimming pool heaters", "U.S. Department of Energy, Energy Saver", "https://www.energy.gov/energysaver/heat-pump-swimming-pool-heaters",
  "How heat-pump pool heaters move heat from the air into the water, why they cost far less to run than gas or plain electric heaters, and how to size one."),
 ("Natural refrigerant policy white paper", "Bonneville Power Administration", "https://www.bpa.gov/-/media/Aep/energy-efficiency/emerging-technologies/202401_e3t_natural_refrigerant_policy_whitepaper_final.pdf",
  "A review of natural refrigerants such as propane (R-290), which have very low climate impact. Our heater module is designed around a small, sealed R-290 circuit."),
]

# ---------- pages ----------
def build(s, out, page, img, esc, write, os):
    N = s["name"]
    paths = []
    tiles = f"""<div class="tiles">
<a class="d" href="/solar/">{img("tech-panel", f"The {N} solar panel")}<div class="t"><h3>Solar panels</h3><p>Glass-on-glass panels with a power pod you can swap by hand.</p></div></a>
<a class="d" href="/battery/">{img("tech-battery", f"The {N} home battery on a garage wall")}<div class="t"><h3>Home battery</h3><p>Stackable modules you can add, lift and replace one at a time.</p></div></a>
<a class="d" href="/pool/">{img("tech-pool-core", f"The {N} all-in-one pool system beside a pool")}<div class="t"><h3>Pool system</h3><p>Pump, electric heater, filter and sanitizer in one quiet cabinet.</p></div></a></div>"""

    hub = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">Solar. Battery. Pool.</span><h1>Home hardware built to be repaired, not replaced</h1>
<p class="lede">We design and make the technology that powers a home: solar panels for the roof, a battery for the garage, and an all-in-one electric pool system. Every one of them is modular. When a part wears out, you swap that part, not the whole thing.</p>
{STATUS}<div class="btns"><a class="btn" href="#lines">See the products</a><a class="btn ghost" href="/open-specs/">Open specs</a></div></div>
{img("tech-hero", "A Florida home with black solar panels on the roof, a pool and a slim equipment cabinet", True)}</section>
<section class="sec" id="lines"><h2>Three products. One idea.</h2><p class="sub">Most home equipment is sealed shut and thrown out when one part fails. Ours is built from modules with standard connectors, so a technician, or you, can replace just the part that broke.</p>{tiles}</section>
<section class="sec"><h2>How it fits together</h2><p class="sub">Each product works on its own and with other brands. Together, they share one open energy hub that sends the sun where it is needed most: the house first, then the battery, then the pool.</p>{SYSTEM_SVG}</section>
<section class="sec"><h2>Our design rules</h2><div class="cards">
<div class="card"><h3>Modular</h3><p>Every product is a set of modules. Each one slides, snaps or bolts in and out.</p></div>
<div class="card"><h3>Standard parts</h3><p>Common fasteners, common connectors and common tools. No glue where a bolt will do.</p></div>
<div class="card"><h3>Parts for life</h3><p>We plan to keep making spare modules for as long as our products are in use.</p></div>
<div class="card"><h3>Repair guides for everyone</h3><p>Step-by-step repair guides are public, for homeowners, technicians and other companies.</p></div>
<div class="card"><h3>Works without our cloud</h3><p>Everything runs locally on open standards. If we disappeared tomorrow, your equipment would keep working.</p></div>
<div class="card"><h3>Comes apart at the end</h3><p>Old modules come back to us to be rebuilt or recycled, and every product is designed to separate cleanly.</p></div></div></section>
<section class="sec split"><div>{img("tech-bench", "A technician rebuilding a pool pump motor next to battery and solar modules")}</div><div><h2>Fixed on a bench, not in a landfill</h2>
<p>When a module comes out of a home, a fresh one goes in right away. The old one comes back to our workshop, where we test it, rebuild it and send it back out, or recover its materials.</p>
<p>Our own technicians care for this equipment, and we publish everything they know so any technician, installer or homeowner can do the same.</p>
<a class="btn ghost" href="/open-specs/">Specs and repair notes</a></div></section>
<section class="sec split flip"><div>{img("c-team", "Our team of engineers and technicians around prototypes")}</div><div><h2>Made to be copied</h2><p>Every drawing, spec, test and repair note we make is public domain. We want other companies to build compatible parts, and we want any technician to be able to fix what we make.</p><div class="btns"><a class="btn" href="/how-swapping-works/">How swapping works</a><a class="btn ghost" href="/concepts/">See every concept</a></div></div></section>
<section class="sec"><h2>What we are designing next</h2><div class="cards">
<div class="card"><h3>Heat-pump water heater module</h3><p>A water heater that plugs into the same hub and heats water when the sun is strongest.</p></div>
<div class="card"><h3>Solar lanai panels</h3><p>See-through solar panels sized to fit the top of a screen enclosure, for shade and power.</p></div>
<div class="card"><h3>Storm mode</h3><p>When a storm is forecast, the hub fills the battery, cools the house and pauses the pool.</p></div>
<div class="card"><h3>Smart breaker panel</h3><p>A panel that can switch circuits on and off so a battery lasts longer in an outage.</p></div>
<div class="card"><h3>EV charger module</h3><p>A charger that fills the car from extra sun and can power the house in a pinch.</p></div>
<div class="card"><h3>Pool robot dock</h3><p>A cleaning robot that charges from the pool system and parks out of sight.</p></div></div></section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "index.html"), page(s, f"{N} | Home technology built to be repaired", f"{N} designs modular home technology built to be repaired: solar panels, a stackable home battery and an all-in-one electric pool system. Open designs.", hub, "/"))
    paths.append("/")

    solar = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">{N} solar panel</span><h1 class="sm">A solar panel you can fix</h1>
<p class="lede">A tough glass-on-glass panel that should make power for decades, with the parts that fail most often moved outside the glass where you can reach them. The power electronics live in a pod on the back that swaps by hand.</p>
{STATUS}<div class="btns"><a class="btn ghost" href="/">All products</a></div></div>{img("tech-panel", "The all-black {N} glass-on-glass solar panel", True)}</section>
<section class="sec"><h2>What's inside</h2><p class="sub">Five layers and a pod. Nothing is glued that could be bolted, and nothing is plastic that could be glass.</p>{PANEL_SVG}</section>
<section class="sec split"><div><h2>The power pod</h2><p>In most systems, the small electronics that turn the panel's power into household power are bolted under the panel or hidden in a box on the wall. They are also the part most likely to fail.</p>
<p>Ours snap into a cradle on the back of each panel. A technician can slide one out and a new one in without tools and without taking the panel off its rails. Each pod also handles the fast shut-off that firefighters need.</p></div>{img("tech-panel-back", "A gloved hand sliding the power pod out of the back of the panel")}</section>
<section class="sec"><h2>What the research tells us</h2><div class="facts">
<div class="fact"><b>Panels age slowly</b><p>Field data from thousands of systems show most silicon panels lose about half a percent of output a year. The glass can outlive the electronics on it.</p></div>
<div class="fact"><b>Electronics fail first</b><p>Junction boxes, diodes, connectors and inverters cause a large share of real-world failures. So we moved them where hands can reach.</p></div>
<div class="fact"><b>Glass on glass lasts</b><p>Glass on both sides keeps moisture out and resists cracking better than a plastic back sheet, and makes recycling cleaner.</p></div>
<div class="fact"><b>Glue blocks recycling</b><p>Recycling studies agree: panels that are glued and laminated with mixed plastics are the hardest to take apart. Bolts and heat-release layers help.</p></div></div>
<p style="margin-top:18px"><a class="btn ghost" href="/research/">All solar research</a></p></section>
<section class="sec"><h2>Concept drawings</h2><p class="sub">Concept images of the parts we are designing. Final parts will change as we test them.</p>{gal(img, [
 ("c-panel-exploded", "Every layer, apart", "The panel's layers, frame pieces and power pod, pulled apart."),
 ("c-power-pod", "The power pod", "A book-sized micro-inverter with a spring latch and a status light."),
 ("c-junction-box", "Open junction box", "Diodes sit in clips under a screwed lid, not sealed in resin."),
 ("c-frame-corner", "Bolted corner", "Stainless bolts and a gasket hold the glass. No glue."),
 ("c-lab-test", "Hail testing", "Every design will be shot with ice balls and storm-tested before sale."),
 ("c-roof-tile", "On a tile roof", "Low rails keep the panels neat on Florida tile roofs."),
 ("c-roof-metal", "On a metal roof", "Clamps grip standing seams with no holes in the roof."),
 ("c-carport", "As a carport", "Glass-on-glass panels let soft light through when used as a roof over a car."),
])}</section>
<section class="sec"><h2>Design targets</h2>{table([
 ("Cells", "N-type monocrystalline silicon, half-cut, all black, with reduced silver contacts"),
 ("Construction", "Glass on glass, no plastic backsheet, no fluoropolymers, lead-free solder"),
 ("Size class", "Standard residential size, about 1.7 m by 1.1 m, so it fits common racks"),
 ("Power class", "About 430 to 450 watts per panel"),
 ("Bifacial", "Yes. Light hitting the back adds output on bright roofs and ground mounts"),
 ("Aging", "Designed to lose no more than about 0.4% of its output per year"),
 ("Frame", "Anodized aluminum, bolted with stainless hardware and gaskets"),
 ("Power pod", "Plug-in micro-inverter with rapid shutdown, sealed to IP67"),
 ("Storm rating", "Designed for Florida wind zones and hail testing"),
 ("Standards", "Built to pass UL 61730 and IEC 61215, and code rules for rapid shutdown"),
])}</section>
<section class="sec"><h2>What can be replaced</h2>{table([
 ("Power pod", "Slides out of its cradle. No tools. A few minutes per panel."),
 ("Bypass diodes", "Live in a small bolted junction box, not sealed in resin."),
 ("Cables and connectors", "Standard connectors that plug into the pod, not into the glass."),
 ("Frame pieces", "Unbolt and replace a bent corner without touching the glass."),
 ("The glass itself", "Lasts for decades. At end of life it comes apart for recycling."),
], ("Part", "How it is replaced"))}</section>
<section class="sec split flip"><div>{img("tech-roof", "Installers clipping an all-black solar panel onto low rails")}</div><div><h2>Made for real roofs</h2><p>The panel fits standard racking, so licensed solar installers can mount it on tile, shingle or metal roofs, on carports, or on the ground.</p><p>Because the power pod is on every panel, one shaded panel never drags the others down, and the system can grow one panel at a time.</p></div></section>
<section class="sec split"><div><h2>At the end of its life</h2><p>Most panels today are laminated with glue and plastic and are hard to take apart. Ours unbolt. The frame comes off as clean aluminum, the glass layers release with heat because the layer between them is a thermoplastic, and the cells can be sent for material recovery.</p><p>Old panels and pods come back to us. Working pods are tested and reused.</p></div>{img("tech-recycle", "A worker unbolting the frame from an old solar panel at a recycling station")}</section>
<section class="sec"><h2>Research behind this design</h2>{sources(SRC_SOLAR)}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "solar", "index.html"), page(s, f"Solar panels | {N}", f"The {N} solar panel: glass-on-glass, bolted not glued, with a power pod that swaps by hand. Open design, specs and research.", solar, "/solar/"))
    paths.append("/solar/")

    batt = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">{N} home battery</span><h1 class="sm">A home battery that grows and gets fixed</h1>
<p class="lede">Slim modules stack on a wall bracket. Start small and add more later. If one module ever has a problem, it slides out on its own, and the rest keep your lights on.</p>
{STATUS}<div class="btns"><a class="btn ghost" href="/">All products</a></div></div>{img("tech-battery", f"The {N} modular home battery on a garage wall", True)}</section>
<section class="sec"><h2>How the stack works</h2><p class="sub">The inverter, the battery modules and the cooling are separate parts. Each one can be replaced without touching the others.</p>{BATTERY_SVG}</section>
<section class="sec split"><div><h2>Safe chemistry, safe place</h2><p>We use lithium iron phosphate (LFP) cells. They store a little less energy for their size than the cells in most phones and cars, but they are far more stable when hot, they last for thousands of cycles, and they contain no cobalt or nickel.</p>
<p>In Florida, the bracket mounts the stack high on the wall, above the level that flood water usually reaches in a garage, and the whole system is designed to meet the home battery rules in NFPA 855.</p></div>{img("tech-battery-swap", "A technician sliding one module out of the battery stack")}</section>
<section class="sec"><h2>What the research tells us</h2><div class="facts">
<div class="fact"><b>LFP is the calmer chemistry</b><p>Lab tests show iron phosphate cells release far less heat and gas in a failure than nickel-rich cells. That is why we chose them.</p></div>
<div class="fact"><b>Heat ages batteries</b><p>Batteries kept hot wear out faster. Our modules keep air moving with a fan you can swap, and the hub avoids sitting at full charge in summer heat.</p></div>
<div class="fact"><b>Flood water and batteries don't mix</b><p>Salt water can short battery packs. Codes and storm guides say to mount equipment above expected flood levels, so our bracket sits high.</p></div>
<div class="fact"><b>A little goes a long way</b><p>National outage studies find a modest battery with solar keeps essential loads running for days, if the home uses power wisely.</p></div></div>
<p style="margin-top:18px"><a class="btn ghost" href="/research/">All battery research</a></p></section>
<section class="sec"><h2>Concept drawings</h2><p class="sub">Concept images of the battery we are designing. Final parts will change as we test them.</p>{gal(img, [
 ("c-battery-exploded", "Inside a module", "Cells in a bolted carrier, a safety board, a fuse and two handles."),
 ("c-battery-module", "One module", "Light enough for one person, with one sturdy connector."),
 ("c-battery-stack", "A full stack", "Eight modules, an inverter unit on top and a side fan cartridge."),
 ("c-colorways", "Three finishes", "Warm white, graphite and sage, so it fits any garage or utility room."),
 ("c-battery-flood", "Mounted high", "Above the floor, out of the way of flood water."),
 ("c-install", "Simple to mount", "One wall bracket, level and secure, then modules click in."),
])}</section>
<section class="sec"><h2>Design targets</h2>{table([
 ("Chemistry", "Lithium iron phosphate (LFP). No cobalt, no nickel"),
 ("Module", "About 2.5 kWh each, light enough for one person with two handles"),
 ("Stack", "From 4 to 12 modules on one bracket, about 10 to 30 kWh"),
 ("Inverter", "Hybrid, about 11.5 kW continuous, in its own swappable unit"),
 ("Solar input", "Direct solar input plus AC coupling to any existing solar system"),
 ("Backup", "Switches to backup automatically and can restart a home without the grid"),
 ("Cooling", "Quiet fan cartridge that slides out the side for cleaning or replacement"),
 ("Cell life", "Designed for at least 6,000 full cycles"),
 ("Connectivity", "Local open API and SunSpec Modbus. Works fully offline"),
 ("Standards", "Built to pass UL 9540, UL 9540A, UL 1973 and UL 1741 SB"),
])}</section>
<section class="sec"><h2>What can be replaced</h2>{table([
 ("Battery module", "Slides out of the stack after its breaker is switched off. Minutes."),
 ("Module safety board", "Each module has its own board and fuse, replaced at our workshop."),
 ("Cell groups", "Cells sit in bolted carriers, not glued blocks, so worn cell groups can be swapped."),
 ("Inverter unit", "Lifts off the top of the stack as one unit. No battery work needed."),
 ("Fan cartridge", "Slides out the side. No tools."),
 ("Display and buttons", "A small front panel that unclips."),
], ("Part", "How it is replaced"))}</section>
<section class="sec"><h2>Smart, but only for you</h2><div class="cards">
<div class="card"><h3>Storm ready</h3><p>Before a storm, the battery fills to the top so it is ready if the power goes out.</p></div>
<div class="card"><h3>Sun first</h3><p>Extra solar power fills the battery before it goes to the grid.</p></div>
<div class="card"><h3>Essentials first</h3><p>In a long outage, you choose which circuits stay on, like the fridge and the fans.</p></div>
<div class="card"><h3>Your data stays home</h3><p>The battery runs with no account and no cloud. You can connect it to any app that speaks open standards.</p></div></div></section>
<section class="sec split flip"><div>{img("tech-bench", "A repair workshop with battery and pool modules on the bench")}</div><div><h2>Second life, then recycling</h2><p>Modules that come back are tested cell by cell. Healthy ones are rebuilt and reused. Worn cells go to recyclers who recover the lithium, iron, phosphate, copper and aluminum to make new cells.</p></div></section>
<section class="sec"><h2>Research behind this design</h2>{sources(SRC_BATTERY)}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "battery", "index.html"), page(s, f"Home battery | {N}", f"The {N} home battery: stackable LFP modules you can add, lift and replace one at a time, with a swappable inverter. Open design, specs and research.", batt, "/battery/"))
    paths.append("/battery/")

    pool = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">{N} pool system</span><h1 class="sm">Your whole pool pad in one quiet cabinet</h1>
<p class="lede">A typical pool pad is a tangle of pump, filter, heater, salt cell, timers and pipes from different makers. We redesigned it as one all-electric system: a variable-speed pump, a heat-pump heater, a filter, a sanitizer and one controller, each in its own slide-out drawer.</p>
{STATUS}<div class="btns"><a class="btn ghost" href="/">All products</a></div></div>{img("tech-pool-core", f"The {N} all-in-one pool system cabinet beside a pool", True)}</section>
<section class="sec"><h2>Six drawers, two pipes</h2><p class="sub">Water comes in, gets filtered, cleaned and warmed, and goes back to the pool. Every drawer slides out on rails and connects with hand-tightened unions, so a technician can swap one in minutes.</p>{POOL_SVG}</section>
<section class="sec split"><div><h2>The pump</h2><p>A permanent-magnet, variable-speed motor that runs slow and quiet most of the day and speeds up only when it has to, like when the cleaner is running or the spa jets are on.</p>
<p>Because pump power rises steeply with speed, running slower and longer uses a small fraction of the energy of an old single-speed pump. The motor and the wet end separate, so a worn seal never means a new motor.</p></div>{img("tech-pump", f"The {N} pool pump module on its slide-out tray")}</section>
<section class="sec split flip"><div>{img("tech-heater", f"The {N} heat-pump pool heater module")}</div><div><h2>The electric heater</h2><p>Instead of burning gas, a heat pump pulls warmth out of the air and puts it into the water, so it delivers several times more heat than the electricity it uses. It can also run in reverse to cool the pool on hot summer days.</p>
<p>It is designed around a small, sealed circuit of propane refrigerant (R-290), which has almost no climate impact, and a titanium heat exchanger that stands up to salt water. For spas, an optional electric boost drawer heats water fast.</p></div></section>
<section class="sec split"><div><h2>Runs on the sun</h2><p>The controller talks to the energy hub. On sunny days, it runs the pump and heater when the solar panels are making extra power, and it backs off when the house or the battery needs it. With no solar, it simply runs on the best schedule for the pool.</p>
<p>It also watches water flow, pressure, temperature and water balance, and tells you when the filter needs cleaning, before the water turns.</p></div>{img("tech-pool-night", "A warm pool at blue hour with a family relaxing")}</section>
<section class="sec"><h2>Design targets</h2>{table([
 ("Pump", "Permanent-magnet variable-speed motor, about 1.5 to 3 total horsepower class"),
 ("Heater", "Heat pump with R-290 refrigerant, titanium exchanger, heats and cools"),
 ("Heater efficiency", "Designed to deliver about 6 units of heat per unit of electricity in warm, humid air"),
 ("Spa boost", "Optional electric drawer for fast spa heat-up"),
 ("Filter", "Large reusable cartridge in a slide-out drawer. No backwashing, saves water"),
 ("Sanitizer", "Salt chlorine cell with a UV stage, so less chlorine is needed"),
 ("Sensors", "Flow, pressure, water temperature, air temperature, pH and ORP"),
 ("Plumbing", "Two connections, sized for common 2-inch and 2.5-inch pool lines"),
 ("Power", "One electrical feed for the whole cabinet"),
 ("Sound", "Designed to be quieter than a normal conversation at a few steps away"),
 ("Standards", "Built to meet federal pool pump efficiency rules and UL 1081 and UL 1995 safety standards"),
])}</section>
<section class="sec split flip"><div>{img("tech-pool-open", "A technician pulling the pump drawer out of the open pool system cabinet")}</div><div><h2>What can be replaced</h2>{table([
 ("Pump wet end", "Separates from the motor. Seals and impeller swap on site."),
 ("Pump motor", "Drawer slides out. Isolation valves keep the pool full."),
 ("Heater fan", "Lifts out of the top of the heater drawer."),
 ("Heater compressor", "Whole sealed cassette is exchanged and rebuilt at our shop."),
 ("Filter cartridge", "Slides out the front for rinsing. No tools."),
 ("Salt cell and UV lamp", "Twist-lock fittings. Minutes."),
 ("Controller and sensors", "Plug-in boards and probes with standard connectors."),
], ("Part", "How it is replaced"))}</div></section>
<section class="sec"><h2>What the research tells us</h2><div class="facts">
<div class="fact"><b>Half the speed, a fraction of the power</b><p>Pump power drops steeply as speed drops. Running a pump at half speed for longer uses a small fraction of the energy and still turns the water over.</p></div>
<div class="fact"><b>Florida homes proved it</b><p>Metered Florida homes cut pump energy by about two-thirds after switching to variable-speed pumps.</p></div>
<div class="fact"><b>Covers matter most</b><p>Most pool heat escapes through evaporation. A cover can cut heating energy roughly in half or more, so our controller plans around one.</p></div>
<div class="fact"><b>Propane has limits today</b><p>Current U.S. safety rules cap how much propane refrigerant this kind of equipment may hold. We are designing a very small sealed circuit, and where it can't fit the rules, we'll use the lowest-impact refrigerant that does.</p></div>
<div class="fact"><b>UV helps, honestly</b><p>Field studies show UV can break down some of the chlorine byproducts that cause the "pool smell", though results vary from pool to pool.</p></div>
<div class="fact"><b>Pumps can follow the sun</b><p>Studies of flexible pool pumps show they can shift run time to sunny hours and still keep water clean.</p></div></div>
<p style="margin-top:18px"><a class="btn ghost" href="/research/">All pool research</a></p></section>
<section class="sec"><h2>Concept drawings</h2><p class="sub">Concept images of the pool system we are designing. Final parts will change as we test them.</p>{gal(img, [
 ("c-pool-exploded", "Every drawer, out", "The cabinet shell lifted off and every drawer pulled out on its rails."),
 ("c-pool-drawer", "Filter drawer", "A reusable cartridge filter with hand-tightened unions."),
 ("c-pool-sanitizer", "Salt and UV", "A clear salt cell and a UV lamp on one small tray, with twist-lock fittings."),
 ("c-pool-old-new", "Before and after", "A cluttered old pad next to one tidy cabinet."),
 ("c-pool-spa", "Spa nights", "The spa boost drawer heats a spa fast; the heat pump keeps the pool warm."),
 ("c-pool-cooling", "Cool on hot days", "Run in reverse, the heater cools the water in a Florida summer."),
])}</section>
<section class="sec"><h2>Retrofits, too</h2><p class="sub">The cabinet fits on a typical existing equipment pad and connects to the pipes already there. Old gas heaters, single-speed pumps and timer boxes come out, and one cabinet goes in.</p></section>
<section class="sec"><h2>Research behind this design</h2>{sources(SRC_POOL)}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "pool", "index.html"), page(s, f"Pool system | {N}", f"The {N} all-in-one electric pool system: variable-speed pump, heat-pump heater, filter, sanitizer and controller in slide-out drawers. Open design, specs and research.", pool, "/pool/"))
    paths.append("/pool/")

    specs = f"""{TECH_CSS}<section class="hero" style="grid-template-columns:1fr"><div class="prose"><span class="eyebrow">Open specs</span><h1 class="sm">Everything we know, in public</h1>
<p class="lede">Our hardware designs belong to everyone. This page collects the shared rules every {N} product follows, so anyone can build compatible parts, repair our equipment or make their own version.</p>{STATUS}</div></section>
<section class="sec"><h2>Shared module rules</h2>{table([
 ("Fasteners", "Metric stainless hex and Torx only. No security screws. No glue where a fastener works"),
 ("Electrical connectors", "Standard, keyed, rated for outdoor use, with the same pinout on every product line"),
 ("Water connections", "Hand-tightened unions with O-rings, sized for common pool pipe"),
 ("Labels", "Every module carries a plain-language label and a scannable code that opens its repair guide"),
 ("Diagnostics", "Every module reports its health and fault codes to the hub"),
 ("Firmware", "Updates are optional, can be rolled back, and never remove features"),
 ("Data", "Local first. No account is required to use any product"),
 ("Spare parts", "Every module is sold as a spare, to anyone, for as long as the product is in use"),
], ("Rule", "What it means"))}</section>
<section class="sec"><h2>Energy hub protocol</h2>{table([
 ("Device data", "SunSpec Modbus for inverters, power pods and batteries"),
 ("Grid programs", "IEEE 2030.5 support for utility programs where they exist"),
 ("Local API", "Open, documented local web API on the home network"),
 ("Priorities", "House first, then battery, then pool and other flexible loads, set by the owner"),
 ("Storm mode", "Fill battery, pre-cool the home and pause the pool when a storm is forecast"),
 ("Offline", "Every function keeps working with no internet connection"),
], ("Part", "Design"))}</section>
<section class="sec"><h2>Repair guides</h2><p class="sub">Each product page lists what can be replaced and how. Full step-by-step guides with photos will be published here as each design is tested. They are written for homeowners and technicians alike, and anyone may copy them.</p>
<div class="tiles">
<a class="d" href="/solar/">{img("tech-panel-back", "Removing the power pod from a solar panel")}<div class="t"><h3>Solar panel</h3><p>Power pod, junction box, cables and frame.</p></div></a>
<a class="d" href="/battery/">{img("tech-battery-swap", "Swapping a battery module")}<div class="t"><h3>Home battery</h3><p>Modules, inverter unit, fans and cell groups.</p></div></a>
<a class="d" href="/pool/">{img("tech-pool-open", "Pulling a drawer from the pool system")}<div class="t"><h3>Pool system</h3><p>Pump, heater, filter, sanitizer and controller.</p></div></a></div></section>
<section class="sec"><h2>How we plan to make them</h2><div class="steps">
<div class="step"><h3>Design in the open</h3><p>Drawings, specs and test results go public as they are made.</p></div>
<div class="step"><h3>Prototype and test</h3><p>Small batches built and tested in real homes and real Florida weather.</p></div>
<div class="step"><h3>Certify</h3><p>Independent safety testing for every product before any sale.</p></div>
<div class="step"><h3>Build in the U.S.</h3><p>Final assembly and module rebuilds in our own U.S. workshop, using the best cells and parts we can source.</p></div>
<div class="step"><h3>Install and care</h3><p>Licensed installers fit our products, and our own technicians maintain and rebuild them.</p></div></div></section>
<section class="sec"><h2>All research</h2><h3>Solar panels</h3>{sources(SRC_SOLAR)}<h3 style="margin-top:28px">Home battery</h3>{sources(SRC_BATTERY)}<h3 style="margin-top:28px">Pool system</h3>{sources(SRC_POOL)}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "open-specs", "index.html"), page(s, f"Open specs | {N}", f"Open specs for {N} home technology: shared module rules, the energy hub protocol, repair guides, manufacturing plan and research. Public domain.", specs, "/open-specs/"))
    paths.append("/open-specs/")
    hub_pg = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">{N} energy hub</span><h1 class="sm">One small box that runs it all, at home</h1>
<p class="lede">The hub is the brain that ties our panels, battery and pool system together. It decides where the sun's power goes, keeps your home running in an outage, and does it all on your own network, with no account and no cloud.</p>
{STATUS}<div class="btns"><a class="btn ghost" href="/">All products</a></div></div>{img("c-hub", "The energy hub on a wall", True)}</section>
<section class="sec"><h2>How it decides</h2><p class="sub">You set the order. By default, the sun powers the house first, then fills the battery, then runs the pool, and only then flows to the grid.</p>{SYSTEM_SVG}</section>
<section class="sec split"><div><h2>Storm mode</h2><p>When a tropical storm or hurricane is forecast, the hub fills the battery to the top, cools the house a little extra, and pauses the pool, so you start the outage with as much stored power as possible.</p><p>When the power goes out, it switches to backup on its own and keeps your chosen circuits on.</p></div>{img("c-storm", "A home with its lights on before a storm while nearby homes are dark")}</section>
<section class="sec split flip"><div>{img("c-hub-phone", "A homeowner glancing at a simple energy view on a phone")}</div><div><h2>Simple to read</h2><p>A plain view shows where your power is coming from and going right now. It runs from the hub itself in any browser on your home network, so it works even when the internet doesn't.</p></div></section>
<section class="sec"><h2>Open by design</h2>{table([
 ("Device data", "SunSpec Modbus, the free open standard for inverters and batteries"),
 ("Utility programs", "IEEE 2030.5 where utilities use it"),
 ("Your apps", "An open, documented local API"),
 ("Security", "Local accounts only, signed updates you can roll back, no open ports to the internet"),
 ("Offline", "Every feature works with no internet"),
], ("Part", "Design"))}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "hub", "index.html"), page(s, f"Energy hub | {N}", f"The {N} energy hub: one local, open controller for solar, battery and pool, with storm mode and no cloud.", hub_pg, "/hub/"))
    paths.append("/hub/")

    swap = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">How swapping works</span><h1 class="sm">Replace the part, not the machine</h1>
<p class="lede">Every {N} product is made of modules. When one wears out, it is swapped in minutes, the rest keeps working, and the old one comes back to be rebuilt.</p>
{STATUS}</div>{img("tech-battery-swap", "A technician sliding a battery module out of the stack", True)}</section>
<section class="sec"><h2>Five steps</h2><div class="steps">
<div class="step"><h3>The hub notices</h3><p>Every module reports its health. The hub spots a problem early and tells you which part it is.</p></div>
<div class="step"><h3>The right part ships</h3><p>A fresh or rebuilt module is sent in a reusable crate, or brought by a technician.</p></div>
<div class="step"><h3>Swap in minutes</h3><p>Slide out, slide in. Most swaps need no tools at all, and the others use common ones.</p></div>
<div class="step"><h3>The old one goes back</h3><p>It returns in the same crate. Nothing goes in the trash.</p></div>
<div class="step"><h3>Rebuilt or recovered</h3><p>We test it, rebuild it and send it out again, or recover its materials.</p></div></div></section>
<section class="sec split"><div><h2>Anyone can do it</h2><p>Repair guides, part numbers and wiring are public. A homeowner can swap a filter cartridge or a fan. A technician can swap a battery module or a pump. Another company can build compatible parts.</p><p>We will sell every module as a spare, to anyone, for as long as our products are in use.</p></div>{img("c-install", "An installer mounting a battery bracket")}</section>
<section class="sec">{gal(img, [
 ("c-return-box", "The return crate", "Reusable, padded and sent back with every swap."),
 ("c-workshop", "Our workshop", "Returned modules are tested and rebuilt in the U.S."),
 ("tech-pool-open", "A pool drawer swap", "Isolation valves keep the pool full while a drawer is out."),
])}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "how-swapping-works", "index.html"), page(s, f"How swapping works | {N}", f"How {N} modules are diagnosed, swapped in minutes and rebuilt: parts for life and public repair guides.", swap, "/how-swapping-works/"))
    paths.append("/how-swapping-works/")

    rec = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">Take-back and recycling</span><h1 class="sm">Everything comes back</h1>
<p class="lede">Every panel, battery module and pool drawer we make has a way home. First we try to reuse it, then rebuild it, and only then recover its materials.</p>
{STATUS}</div>{img("tech-recycle", "A worker unbolting the frame from an old solar panel", True)}</section>
<section class="sec"><h2>Reuse, rebuild, recover</h2><div class="cards">
<div class="card"><h3>Reuse</h3><p>Modules that test healthy go back into service as tested spares.</p></div>
<div class="card"><h3>Rebuild</h3><p>Worn parts inside, like seals, fans or cell groups, are replaced and the module is tested like new.</p></div>
<div class="card"><h3>Recover</h3><p>At the true end, aluminum, glass, copper, silicon, lithium and iron go to recyclers who make new material from them.</p></div></div></section>
<section class="sec split"><div><h2>Designed to come apart</h2><p>Recycling research is clear: the hardest products to recycle are the ones glued together. Our panels are bolted, with a layer that releases with heat. Our battery cells sit in bolted carriers. Our pool drawers use unions, not glued pipe.</p></div>{img("c-workshop", "A workshop where returned modules are rebuilt")}</section>
<section class="sec"><h2>Research behind this</h2>{sources([x for x in SRC_SOLAR + SRC_BATTERY if any(k in x[0].lower() for k in ("recycl", "removab", "circular", "battery recycling"))])}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "recycling", "index.html"), page(s, f"Take-back and recycling | {N}", f"How {N} takes back every product to reuse, rebuild or recycle it.", rec, "/recycling/"))
    paths.append("/recycling/")

    conc = f"""{TECH_CSS}<section class="hero" style="grid-template-columns:1fr"><div class="prose"><span class="eyebrow">Concepts</span><h1 class="sm">Every concept we are working on</h1>
<p class="lede">These are concept images, made to show ideas while we design and test. They are not photos of finished products. Like everything here, they are public domain.</p></div></section>
<section class="sec"><h2>Solar</h2>{gal(img, [("tech-panel","The panel","All black, glass on glass."),("c-panel-exploded","Layers","Each layer, apart."),("c-power-pod","Power pod","Swaps by hand."),("tech-panel-back","Pod swap","Slides out of its cradle."),("c-junction-box","Junction box","Diodes in clips."),("c-frame-corner","Corner","Bolted, gasketed."),("c-carport","Carport","Light through the glass."),("c-lab-test","Hail test","Tested before sale.")])}</section>
<section class="sec"><h2>Battery</h2>{gal(img, [("tech-battery","On the wall","Slim and high."),("c-battery-stack","Full stack","Up to 12 modules."),("c-battery-module","Module","One-person lift."),("c-battery-exploded","Inside","Bolted cell carrier."),("c-colorways","Finishes","White, graphite, sage."),("c-battery-flood","Flood smart","Mounted above the floor.")])}</section>
<section class="sec"><h2>Pool</h2>{gal(img, [("tech-pool-core","The cabinet","One quiet box."),("c-pool-exploded","Drawers out","Six modules."),("tech-pump","Pump","Variable speed."),("tech-heater","Heater","Heat pump, heats and cools."),("c-pool-drawer","Filter","Reusable cartridge."),("c-pool-sanitizer","Sanitizer","Salt and UV."),("c-pool-old-new","Before and after","From clutter to one cabinet."),("tech-pool-night","Warm nights","Heated by the air.")])}</section>
<section class="sec"><h2>What we are designing next</h2>{gal(img, [("c-hub","Energy hub","The local brain."),("c-waterheater","Heat-pump water heater","Same hub, same modules."),("c-lanai-solar","Solar lanai roof","Shade and power over a pool."),("c-ev-charger","EV charger","Charges from extra sun."),("c-smart-panel","Smart breaker panel","Stretches a battery in an outage."),("c-robot-dock","Pool robot dock","Charges from the pool system.")])}</section>
<section class="sec"><h2>The people and the place</h2>{gal(img, [("c-team","Our team","Engineers and technicians."),("c-workshop","Workshop","Rebuilds in the U.S."),("tech-bench","Repair bench","Fixed, not thrown away."),("c-return-box","Return crate","Everything comes back.")])}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "concepts", "index.html"), page(s, f"Concepts | {N}", f"Concept images of every {N} product and idea: solar panel, home battery, pool system, energy hub and what comes next.", conc, "/concepts/"))
    paths.append("/concepts/")
    return paths




# ---------- site ----------
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "sites-gen"))
import grove as G  # noqa: E402  (page shell, CSS, careers/fair-pay/privacy helpers)

NAME = os.environ.get("HT_NAME", "Swapwell")
DOMAIN = os.environ.get("HT_DOMAIN", "swapwell.ai")
IMGS = ["tech-hero", "tech-panel", "tech-panel-back", "tech-roof", "tech-battery", "tech-battery-swap", "tech-pool-core",
        "tech-pool-open", "tech-pool-night", "tech-pump", "tech-heater", "tech-bench", "tech-recycle"]
ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#24303a"/>'
        '<path d="M10 24 24 12l14 12" fill="none" stroke="#f6f3ec" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<rect x="15" y="25" width="18" height="12" rx="2" fill="none" stroke="#f6f3ec" stroke-width="3"/>'
        '<path d="M21 25v12M27 25v12M15 31h18" stroke="#f6f3ec" stroke-width="1.6"/><circle cx="36" cy="12" r="4" fill="#e39a3b"/></svg>')


def main():
    s = dict(domain=DOMAIN, name=NAME, icon=ICON,
             c=dict(bg="#f6f3ec", fg="#1d252c", mut="#5b6268", card="#fffdf8", line="#e3ded3", a="#b5562a", aT="#fffaf3", soft="#ece6da",
                    dbg="#11161a", dfg="#eef0f1", dmut="#a6adb3", dcard="#182027", dline="#28323a", da="#eba06a", daT="#11161a", dsoft="#1c252c"),
             nav=[("/solar/", "Solar"), ("/battery/", "Battery"), ("/pool/", "Pool"), ("/hub/", "Hub"), ("/how-swapping-works/", "Swapping"), ("/open-specs/", "Open specs")],
             desc=f"{NAME} designs modular home technology built to be repaired: solar panels, a stackable home battery and an all-in-one electric pool system.",
             careers="We're building a team of electrical, mechanical and firmware engineers, battery and solar technicians, pool technicians, repair techs and builders. Tell us what you do and how we can reach you.",
             llms=f"{NAME} designs and will make modular home technology built to be repaired: a glass-on-glass solar panel with a swappable power pod, a stackable LFP home battery with a swappable inverter, and an all-in-one electric pool system (variable-speed pump, R-290 heat-pump heater, filter, salt and UV sanitizer, controller) in slide-out drawers, tied together by an open, local energy hub. All designs are open (CC0). In design; not for sale yet.")
    out = os.path.join(G.ROOT, DOMAIN)
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    src = os.path.join(G.ROOT, "homegrove.ai", "img")
    for n in IMGS:  # images were first generated into homegrove.ai/img; move them to this brand
        a, b = os.path.join(src, n + ".webp"), os.path.join(out, "img", n + ".webp")
        if os.path.exists(a) and not os.path.exists(b):
            os.replace(a, b)
    hero = os.path.join(out, "img", "tech-hero.webp")
    og = os.path.join(out, "img", "og.jpg")
    if os.path.exists(hero) and not os.path.exists(og):
        from PIL import Image
        im = Image.open(hero).convert("RGB"); w, h = im.size; t = int(w / 1.905)
        im.crop((0, (h - t) // 2, w, (h - t) // 2 + t)).resize((1200, 630)).save(og, quality=85)
    paths = build(s, out, G.page, G.img, G.esc, G.write, os)
    G.common(s, out, paths)
    # footer: add Concepts, Recycling and Research links on every page (relative paths already applied)
    import re, glob
    for f in glob.glob(os.path.join(out, "**", "*.html"), recursive=True):
        t = open(f).read()
        m = re.search(r'<footer><span>&copy; [^<]+</span><a href="([^"]*)fair-pay/">', t)
        if m and "concepts/\">Concepts" not in t:
            pre = m.group(1)
            t = t.replace(m.group(0), m.group(0)[:m.group(0).index("<a ")] + f'<a href="{pre}concepts/">Concepts</a><a href="{pre}recycling/">Recycling</a><a href="{pre}research/">Research</a>' + m.group(0)[m.group(0).index("<a "):], 1)
            open(f, "w").write(t)
    print("built", DOMAIN, len(paths) + 3, "pages")


if __name__ == "__main__":
    main()
