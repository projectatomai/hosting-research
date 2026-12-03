"""Builds roofwell.ai (multi-page). Run `python3 tools/sites-gen/roofwell.py`, then
`python3 tools/research-gen/build.py roofwell.ai`, `python3 tools/site-shell/apply.py` and
`python3 tools/careers-template/apply.py roofwell.ai`, push main.
Images: domain-sites/roofwell.ai/img/*.webp from tools/sites-gen/gen.py roofwell.ai (prompts.json).
Opening path: tools/sites-gen/roofwell_progress.json -> /progress/ (edit the JSON, re-run).
Shell, CSS, fair pay and careers come from grove.py (the shared multi-page template).

Roofwell (Brad 2026-12-03): installs Sunlaid solar roof systems in Bradenton, Florida, and nothing else.
No general roofing, no other products, no Tesla. Repairs only on roofs Roofwell installed.
Honest: not booking yet; Sunlaid designs are in testing (50-year goal is a design target).
/roofing/ and /powerwall/ are redirect stubs to /solar-roof/."""
import html as _html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Homegrove ----------")])  # esc, CSS, img, page, rel, write, fair_pay, careers, CAREERS_JS

ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#23364a"/>'
        '<path d="M8 25 24 11l16 14" fill="none" stroke="#f6f1e7" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M13 22.5V37h22V22.5" fill="none" stroke="#f6f1e7" stroke-width="3.2" stroke-linejoin="round"/>'
        '<circle cx="24" cy="29" r="4.2" fill="#f0a23b"/></svg>')

_img = img
def img(name, alt, prio=False):
    """Real photo when it exists; until then a clean drawn panel (never a broken image)."""
    if os.path.exists(os.path.join(ROOT, "roofwell.ai", "img", name + ".webp")):
        return _img(name, alt, prio)
    return ('<div class="ph" role="img" aria-label="' + esc(alt) + '"><svg viewBox="0 0 840 560" style="display:block;width:100%;height:auto">'
            '<defs><linearGradient id="g' + name + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--soft)"/><stop offset="1" stop-color="var(--line)"/></linearGradient></defs>'
            '<rect width="840" height="560" fill="url(#g' + name + ')"/>'
            '<g fill="none" stroke="var(--a)" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" opacity=".85">'
            '<path d="M190 330 420 140l230 190"/><path d="M260 290v150h320V290" opacity=".55"/></g>'
            '<circle cx="420" cy="360" r="34" fill="var(--a)"/></svg></div>')

S = dict(domain="roofwell.ai", name="Roofwell", icon=ICON,
    c=dict(bg="#f7f5f0", fg="#17212b", mut="#55606b", card="#ffffff", line="#e3ded3", a="#23364a", aT="#ffffff", soft="#ece7dc",
           dbg="#0f151c", dfg="#eef0f2", dmut="#a7b0ba", dcard="#17202a", dline="#26313d", da="#f0a23b", daT="#10161d", dsoft="#1c2631"),
    nav=[("/solar-roof/", "Solar roof"), ("/progress/", "Progress"), ("/designs/", "Open methods")],
    desc="Roofwell installs Sunlaid solar roofs in Bradenton, Florida: the whole roof system, solar shingles and battery array, and cares for every roof it installs.",
    careers=("We're building a solar roof install team in Bradenton, Florida: roofers and crew leads, electricians, battery installers, "
             "site surveyors, schedulers, and people who keep trucks, tools and materials moving. "
             "We're looking for sharp roofers who want to do more than roof. We install October through May; in the four hottest months, June through September, the same crew works indoors on sales, site surveys, planning, training and growing Roofwell, with the same pay. "
             "Open now: a Florida Certified Roofing Contractor and a Florida Certified Electrical Contractor to qualify our company with the state. "
             "Tell us what you do and how we can reach you."))

SUNLAID = '<a href="https://sunlaid.com/" rel="noopener">Sunlaid</a>'

PRE = ('<p class="notice"><b>Getting ready.</b> Roofwell is forming in Bradenton, Florida, and is not booking installs yet. '
       '</p>')
TM = ''

EXTRA_CSS = """<style>
.dz{border-top:1px solid var(--line);padding:56px 0}.dz:first-of-type{border-top:0}
.dz .split{align-items:start}.dz h2{margin-bottom:8px}.dz .tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.dz ul.ticks{grid-template-columns:1fr}.src{font-size:15px;color:var(--mut)}.src a{color:var(--a)}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}.jump a{padding:8px 16px;border-radius:999px;background:var(--soft);text-decoration:none;font-weight:600;font-size:15px}
.pg-sum{border:1px solid var(--line);border-radius:18px;padding:18px 22px;margin:8px 0 24px;background:var(--card)}.pg-sum p{margin:0 0 6px}
.pg-list{list-style:none;margin:0;padding:0;display:grid;gap:14px;counter-reset:pg}
.pg-item{border:1px solid var(--line);border-radius:18px;padding:18px 22px;background:var(--card);counter-increment:pg}
.pg-item h3{font-size:20px;margin:10px 0 6px}.pg-item h3:before{content:counter(pg) ". ";color:var(--mut)}.pg-item p{margin:0;color:var(--mut)}
.pg-meta{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.pg-pill{display:inline-flex;align-items:center;height:26px;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;padding:0 12px;border-radius:999px;border:1px solid var(--line)}
.pg-pill.done{background:#1f5131;border-color:#1f5131;color:#d9f5e1}.pg-pill.now{background:#f0a23b;border-color:#f0a23b;color:#1b1206}.pg-date{font-size:14px;color:var(--mut)}
.rs{list-style:none;margin:0;padding:0;display:grid;gap:12px}.rs li{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 20px}.rs h3{font-size:18px;margin:0 0 4px}.rs p{margin:0;color:var(--mut)}.rs .who{font-size:14px;margin:0 0 6px}
</style>"""

FOOT = ('<footer><span>Roofwell</span><a href="/progress/">Progress</a><a href="/designs/">Open methods</a><a href="/fair-pay/">Fair pay</a>'
        '<a href="/careers/">Careers</a><a href="/privacy/">Privacy</a></footer>')


def pg(title, desc, body, path):
    out = page(S, title, desc, body, path)
    out = out.replace("</head>", EXTRA_CSS + "</head>", 1)
    return re.sub(r"<footer>.*?</footer>", lambda _: rel(FOOT, path), out, count=1, flags=re.S)


def src(*links):
    return '<p class="src">Sources: ' + " · ".join(f'<a href="{u}" rel="noopener">{esc(t)}</a>' for t, u in links) + "</p>"


OUT = os.path.join(ROOT, S["domain"])

# ---------------------------------------------------------------- home
FEATS = [
    ("One product, done right", "We install Sunlaid solar roofs and nothing else: the whole roof system, from the deck up, plus the battery array."),
    ("Built for hurricanes", "Under every solar roof the deck is sealed and re-nailed to the FORTIFIED Roof method, so water stays out even in a storm."),
    ("Solar is the roof", "Glass solar shingles sit on a custom waterproof underlayment. No racks bolted through an old roof."),
    ("Power when the grid is down", "A battery array of stackable modules keeps the house running through outages. Add as many bays as the home needs."),
    ("Off the roof in summer", "We install October through May. In the four hottest months our crews work indoors on sales, planning and training, with the same pay."),
    ("We care for what we build", "We check and repair every roof we install, for its whole life. We don't repair roofs we didn't build."),
    ("Old roofs don't go to the landfill", "We send torn-off shingles and metal to recyclers wherever one is in reach."),
    ("Open, all of it", "Our install methods, checklists and research are public domain. Anyone can use them."),
]


def home():
    fc = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in FEATS)
    body = f"""<section class="hero"><div><span class="eyebrow">Roofwell · Bradenton, Florida</span><h1>A solar roof, installed right.</h1>
<p class="lede">We install {SUNLAID} solar roofs in and around Bradenton: the whole roof system, solar shingles and battery array. It is the only thing we install, and we care for every roof we build.</p>
{PRE}<div class="btns"><a class="btn" href="/solar-roof/">The solar roof</a><a class="btn ghost" href="/progress/">Our progress</a></div></div>
{img("hero", "A roofing crew in safety harnesses finishing a new roof on a Florida home at sunrise", True)}</section>
<section class="sec"><h2>What we do</h2><p class="sub">One product, installed carefully, and looked after for the life of the home.</p>
<div class="tiles">
<a class="d" href="/solar-roof/">{img("solar-roof", "A Florida home with a sleek dark glass solar roof")}<div class="t"><h3>The whole roof system</h3><p>Sealed deck, our waterproof underlayment and glass solar shingles.</p></div></a>
<a class="d" href="/solar-roof/#battery">{img("electrician", "An electrician wiring a battery system next to a home's main panel")}<div class="t"><h3>Battery array</h3><p>Stackable modules in bays, wired by licensed electricians.</p></div></a>
<a class="d" href="/solar-roof/#care">{img("repair", "A roofer checking flashing on a roof")}<div class="t"><h3>Care for our roofs</h3><p>Checks and repairs for every roof we install, for life.</p></div></a>
</div></section>
<section class="sec"><h2>Why we exist</h2><p class="sub">Florida has more sun and more hurricanes than almost anywhere, and most storm damage to homes starts at the roof. A solar roof has to be a great roof first. Research by IBHS, the insurance industry's storm lab, shows that a few extra steps when a roof goes on, like sealing the deck, make a big difference to what is left after the storm.</p>
<div class="cards">{fc}</div>
{src(("FORTIFIED Roof", "https://fortifiedhome.org/roof/"), ("Sealed roof decks and storm damage (JLC)", "https://www.jlconline.com/how-to/how-fortified-roof-sealed-roof-decks-may-help-reduce-storm-damage/"))}</section>
<section class="sec split"><div>{img("inspection", "A roof inspector photographing shingles and flashing on a Florida roof")}</div><div><h2>A site survey first</h2><p>Every install starts on the roof, not on the phone. We walk it, check the deck from the attic, look at shade, pitch and the electrical panel, and show you exactly what we found before we plan your solar roof.</p><a class="btn ghost" href="/solar-roof/">How we install</a></div></section>
<section class="sec split flip"><div>{img("training", "A roofing crew in a training session at a workbench with roofing materials")}</div><div><h2>Our path to opening, in public</h2><p>We post every step we take toward opening: forming the company, bringing licensed roofing and electrical qualifiers onto the team, insurance, training and our first solar roof. Anyone can follow the same path.</p><a class="btn" href="/progress/">See our progress</a></div></section>
<section class="sec split" id="seasons"><div><h2>We take the hottest months off the roof</h2>
<p>Florida roofs are dangerous in high summer: roof surfaces get far hotter than the air, and heat illness is a real risk for roofers. So we don't put crews on roofs during the four hottest months, June through September. We install from October through May.</p>
<p>Nobody is laid off. Our installers aren't only installers: in those months the same crew works indoors on everything else that grows Roofwell, like meeting homeowners, estimates and sales, planning next season's installs, training and improving our methods, with the same hourly pay and daily bonus.</p>
<p>Before June we check every roof we have installed and finish open jobs, so homes go into summer ready.</p>
{src(("OSHA: heat exposure", "https://www.osha.gov/heat-exposure"))}</div>{img("team", "A roofing crew taking a shaded water break beside their truck")}</section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Everyone at Roofwell works part-time and is paid by the hour, with a Bitcoin bonus every day for great work, funded by us.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{img("crew", "A roofing crew working safely with harnesses and roof anchors")}</div></section>"""
    write(os.path.join(OUT, "index.html"), pg("Roofwell | Solar roofs in Bradenton, Florida", S["desc"], body, "/"))


# ---------------------------------------------------------------- solar roof (the one product)
def solar_roof():
    body = f"""<section class="hero"><div><span class="eyebrow">Solar roof</span><h1 class="sm">The whole roof, and it makes power</h1>
<p class="lede">We install {SUNLAID} solar roofs: a complete new roof in which glass solar shingles sit on a custom waterproof underlayment, with a battery array to keep the house running. It is the only thing we install.</p>{PRE}
<div class="jump"><a href="#layers">The layers</a><a href="#install">How we install</a><a href="#battery">Battery array</a><a href="#care">Care</a><a href="#rules">Florida rules</a></div></div>
{img("solar-roof", "A Florida home with a sleek dark glass solar roof at golden hour", True)}</section>
<section class="sec" id="layers"><h2>Three layers, one roof</h2><p class="sub">A solar roof is a roof first. It has to keep out the same Florida rain and wind as any other roof.</p><div class="cards">
<div class="card"><h3>1. A sealed, re-nailed deck</h3><p>We tear off to the deck, replace soft wood, re-nail with ring-shank nails and seal every seam, following the FORTIFIED Roof method.</p></div>
<div class="card"><h3>2. Custom waterproof underlayment</h3><p>A full waterproof layer made for this roof system, so water stays out even if a shingle is ever damaged.</p></div>
<div class="card"><h3>3. Glass solar shingles</h3><p>Solar shingles make power across the roof. Matching shingles without solar cover the rest, so it looks like one surface.</p></div>
</div><p class="src">Both layers are designed to last 50 years. That is a design goal, not yet proven; long-term aging tests come first.</p>
{src(("2025 FORTIFIED Home Standard", "https://fortifiedhome.org/wp-content/uploads/2025-FORTIFIED-Home-Standard.pdf"), ("FORTIFIED Roof", "https://fortifiedhome.org/roof/"))}</section>
<section class="sec split" id="install"><div>{img("solar-install", "Roofers installing glass solar roof shingles on a sloped roof")}</div><div><h2>How we install</h2>
<ul class="ticks" style="grid-template-columns:1fr"><li>Site survey: roof shape, pitch, shade, deck and the main electrical panel</li><li>Design and permits for the roof and the electrical work</li><li>Tear-off and a hurricane-ready deck, photographed layer by layer</li><li>Underlayment, then solar and matching shingles, with flashing at every edge and opening</li><li>Wiring and battery array installed by licensed electricians</li><li>Building and electrical inspections, then the utility connection</li></ul>
{src(("Florida Statutes, Chapter 489", "https://flsenate.gov/Laws/Statutes/2025/Chapter489/All"), ("s. 553.844, F.S.", "https://www.flsenate.gov/Laws/Statutes/2025/553.844"))}</div></section>
<section class="sec split flip" id="battery"><div>{img("electrician", "An electrician wiring a battery system next to a home's main panel")}</div><div><h2>Battery array</h2>
<p>The battery is an array, not a single box: bays that each hold four battery modules. Homes add as many bays as they need. It stores what the roof makes at noon for the evening, and keeps the lights, fridge and fans on when the grid goes down.</p>
<p>A battery ties into the main electrical panel, so in Florida it needs a state-licensed electrical contractor, a permit and an inspection. We place it away from flood level, direct sun and car paths.</p></div></section>
<section class="sec split" id="care"><div>{img("repair", "A roofer checking flashing on a roof")}</div><div><h2>Care, for the life of the roof</h2>
<p>We check and repair every roof we install, for as long as it is on the house: after big storms, when a shingle or module needs replacing, or when something leaks. Every visit starts with photos of what we found.</p>
<p>We only repair roofs we installed. We don't do other roofing or other repairs.</p></div></section>
<section class="sec split flip" id="rules"><div>{img("meter", "An electrician checking a home's electrical panel and utility meter")}</div><div><h2>Selling power back</h2>
<p>In Florida, the big utilities connect home solar under the state's net metering rule. Power you send to the grid is credited on your bill, and the utility checks the system before it is turned on.</p>
<p>The federal tax credit for home solar and batteries ended for systems paid for after December 31, 2025, so we never count on it.</p>
{src(("Rule 25-6.065, F.A.C.", "https://www.flrules.org/gateway/ruleNo.asp?id=25-6.065"), ("26 U.S.C. 25D", "https://uscode.house.gov/us/usc/t26/s25D/"))}</div></section>
<section class="sec"><h2>Questions</h2>
<details><summary>Can I book a solar roof today?</summary><p>Not yet. We are forming the company and bringing state-certified roofing and electrical contractors onto the team. We will open once we are licensed and insured.</p></details>
<details><summary>Do you do regular roofs or repairs?</summary><p>No. We only install solar roofs, and we only repair the roofs we installed.</p></details>
<details><summary>Do you install in the summer?</summary><p>No. We don't put crews on roofs in June, July, August or September, the four hottest months. In those months our crew works indoors on sales, site surveys, planning and training. We install October through May.</p></details>
<details><summary>Can my roof take a solar roof?</summary><p>It depends on the roof's shape, pitch, shade and structure. A site survey answers that.</p></details>
<details><summary>What happens to my old roof?</summary><p>Where a shingle recycler is within reach, torn-off shingles go there to be made into paving instead of a landfill. Metal always goes to scrap recycling.</p></details></section>"""
    write(os.path.join(OUT, "solar-roof", "index.html"), pg("Solar roof | Roofwell", "How Roofwell installs Sunlaid solar roofs in Bradenton, Florida: a hurricane-ready deck, waterproof underlayment, glass solar shingles and a battery array, cared for for life.", body, "/solar-roof/"))


# ---------------------------------------------------------------- old pages (redirects)
def stub(path, to="/solar-roof/"):
    write(os.path.join(OUT, path, "index.html"), f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Solar roof | Roofwell</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={to}"></head><body><p><a href="{to}">Solar roof</a></p></body></html>\n')


def roofing():
    stub("roofing")


def powerwall():
    stub("powerwall")


# ---------------------------------------------------------------- progress (path to opening)
LABEL = {"done": "Done", "now": "In progress", "next": "Next", "todo": "Not started"}


def progress():
    D = json.load(open(os.path.join(HERE, "roofwell_progress.json")))
    steps = D["steps"]; done = sum(1 for x in steps if x[0] == "done")
    cur = next((x for x in steps if x[0] in ("now", "next")), None)
    items = []
    for st, date, title, text in steps:
        d = f'<span class="pg-date">{esc(date)}</span>' if date else ""
        items.append(f'<li class="pg-item"><div class="pg-meta"><span class="pg-pill {st}">{LABEL[st]}</span>{d}</div><h3>{esc(title)}</h3><p>{esc(text)}</p></li>')
    srcs = "".join(f'<li><h3><a href="{esc(u)}" rel="noopener">{esc(t)}</a></h3><p class="who">{esc(w)}</p><p>{esc(x)}</p></li>' for t, w, u, x in D["sources"])
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div class="prose"><span class="eyebrow">Progress</span><h1 class="sm">Our path to opening</h1>
<p class="lede">Roofwell is getting ready to open in Bradenton, Florida. We post every step here as it happens, and the whole plan is open so anyone can follow it.</p>
<div class="pg-sum"><p><b>{done} of {len(steps)} steps done.</b>{(" Next up: " + esc(cur[2]) + ".") if cur else ""}</p><p>Updated {esc(D["updated"])}.</p></div></div></section>
<section class="sec"><h2>The steps</h2><ol class="pg-list">{"".join(items)}</ol></section>
<section class="sec"><div class="band"><div><h2>We're hiring two qualifiers</h2><p>A Florida Certified Roofing Contractor and a Florida Certified Electrical Contractor, to qualify Roofwell with the state. Part-time, paid by the hour, with a daily Bitcoin bonus.</p><a class="btn" href="/careers/">Join our team</a></div>{img("crew", "A roofing crew working safely with harnesses and roof anchors")}</div></section>
<section class="sec"><div class="prose"><h2>Timeline</h2><p>{esc(D["timeline"])}</p><h2>If we open in Washington</h2><p>{esc(D["washington"])}</p></div></section>
<section class="sec"><h2>Sources</h2><p class="sub">Our summaries are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>): copy and share them freely. Each original source belongs to its authors. Nothing here is legal advice; rules change, so check each source before you act.</p>
<ul class="rs">{srcs}</ul>{TM}</section>"""
    write(os.path.join(OUT, "progress", "index.html"), pg("Our path to opening | Roofwell", "Every step Roofwell is taking toward opening in Bradenton, Florida, posted openly as it happens.", body, "/progress/"))


# ---------------------------------------------------------------- open methods
DESIGNS = [
    ("year", "team", "Our year: two seasons", "How we plan every year", [
        "October through May: install season. Crews install solar roofs and care for the roofs we installed, starting early on warm days.",
        "June through September, the four hottest months: no one works on a roof. Roof surfaces get far hotter than the air, heat illness is a top danger for roofers, afternoon storms stop work almost daily, and hot shingles scuff and tear underfoot.",
        "In May, before the break, we check every roof we built that year and finish every open job, so no house goes into summer half done.",
        "In the summer months the same crew works indoors: meeting homeowners, site surveys and estimates, sales, permits and scheduling, training and certifications (FORTIFIED, safety), truck and tool upkeep, and improving these methods.",
        "Pay does not change: the same hourly wage and the same daily bonus all year. Nobody is laid off or sent home.",
        "Why it works: jobs booked in summer fill the roofing season from day one, crews come back rested and trained, and people who sell and plan the work understand it better than anyone.",
        "Who we hire: sharp roofers and electricians who want to do more than one job. Everyone installs, sells, plans and learns."],
     "Check: a written plan each May for the summer work, and a booked schedule for October before the break ends.",
     [("OSHA: heat exposure", "https://www.osha.gov/heat-exposure"), ("OSHA: heat illness prevention", "https://www.osha.gov/heat/heat-index/heat-emergencies")]),
    ("roof", "deck", "Our hurricane roof deck", "Under every solar roof", [
        "Tear off to the deck. Replace damaged sheathing with plywood or OSB of matching thickness.",
        "Re-nail the deck with 8d ring-shank nails at 6 inches on center, edges and field, per the FORTIFIED Roof method.",
        "Seal the deck: self-adhered tape over every sheathing joint with synthetic underlayment over it, or a full self-adhered membrane.",
        "Drip edge at eaves and rakes, fastened at tight spacing; starter strip with sealant at every edge.",
        "Solar shingles, flashing and ridge installed to our high-wind instructions, with the fastener count and placement they call for.",
        "Photos of the deck, nailing, seal and edges before each layer is covered, kept with the home's records."],
     "Check: permit inspections at dry-in and final, plus our own photo checklist signed by the crew lead.",
     [("2025 FORTIFIED Home Standard", "https://fortifiedhome.org/wp-content/uploads/2025-FORTIFIED-Home-Standard.pdf"), ("FORTIFIED re-roofing checklist", "https://fortifiedhome.org/wp-content/uploads/re-roofing-checklist_high-wind-hail-2020.pdf")]),
    ("install", "solar-install", "Solar roof and battery install", "Every solar roof", [
        "Design first: roof plan, shade check, wire paths and the battery location, drawn and permitted before any work starts.",
        "Build the sealed hurricane deck below, then the underlayment, then the solar shingles in rows from the eaves up.",
        "Wire each row as it goes on; test every string before the next row covers it.",
        "Rapid shutdown on every circuit, so firefighters can make the roof safe from the ground.",
        "Battery array mounted in its bays, in a shaded, ventilated spot, with clearances from the electrical code and the battery maker.",
        "Inspection by the local building department, then the utility's interconnection approval before the system turns on.",
        "Walk the homeowner through the app, the shutoff and what to do in a storm."],
     "Check: electrical and building inspections passed, the utility's permission to operate on file, and a full photo record of every layer.",
     [("Rule 25-6.065, F.A.C.: net metering", "https://www.flrules.org/gateway/ruleNo.asp?id=25-6.065"), ("Florida Statutes, Chapter 489", "https://flsenate.gov/Laws/Statutes/2025/Chapter489/All")]),
    ("repair", "repair", "Leak repair, cause first", "Only on roofs we installed", [
        "Find the water path from the attic before going on the roof; mark stains, wet wood and daylight.",
        "On the roof, check flashing, pipe boots, valleys, skylights and fastener heads near the path.",
        "Photograph the cause before and after the fix.",
        "Replace soft deck wood under the repair, never patch over it.",
        "Match materials, and seal laps to the maker's instructions."],
     "Check: a water test on the repaired area when it is safe to do one, and a follow-up after the next heavy rain.",
     [("OSHA: reducing falls during roof repair", "https://obis.osha.gov/Publications/reducing-falls-roof-repair-factsheet.html")]),
    ("storm", "storm", "Storm prep and after-storm visits", "Our roofs, every hurricane season", [
        "Before the season: check edges, flashing, shingle clips and wiring paths; clear gutters and debris.",
        "Before a storm: secure open work, never leave a deck unsealed overnight, tie down materials.",
        "After a storm: check the battery array and the app readings, then from the ground and the attic, then the roof once it is safe.",
        "Tarp openings the same day, fastened with battens, not just weights.",
        "Photos and notes the homeowner can send to their insurer."],
     "Check: every tarp logged with a date and a return visit.",
     [("Florida OIR wind mitigation resources", "https://floir.gov/consumers/wind-mitigation-resources")]),
    ("safety", "crew", "Crew safety", "Every roof, every day", [
        "Fall protection on every roof: anchors, harnesses and lifelines, or guardrails, per OSHA's residential rules.",
        "Ladders tied off and extended above the roof edge.",
        "No roofing June through September, the four hottest months; crews work indoors on sales, planning and training. The rest of the year: water, shade and rest breaks on a schedule, early starts on warm days, and new crew members eased in over their first days.",
        "Stop work for lightning and high wind."],
     "Check: daily tailgate talk and a written fall protection plan for each job.",
     [("OSHA: fall protection in residential construction", "https://www.osha.gov/residential-fall-protection"), ("OSHA: heat exposure", "https://www.osha.gov/heat-exposure")]),
    ("recycle", "recycle", "Old roofs, recycled", "Every tear-off", [
        "Shingles go in their own clean container, free of wood, metal and trash, so a recycler will take them.",
        "Recycled shingles become asphalt for roads and paving.",
        "Metal flashing, drip edge and old metal roofs go to scrap recycling.",
        "Magnet sweep of the yard and driveway for nails at the end of every day."],
     "Check: weigh tickets from each recycler, kept with the job record.",
     [("Asphalt shingle recycling (ARMA)", "https://www.asphaltroofing.org/asphalt-shingle-recycling-2/"), ("Florida shingle recyclers", "https://shinglerecycling.org/content/florida-shingle-recyclers")]),
]


def designs():
    jump = "".join(f'<a href="#{k}">{esc(t)}</a>' for k, _, t, _, _, _, _ in DESIGNS)
    parts = []
    for n, (k, im, title, who, specs, test, links) in enumerate(DESIGNS):
        lis = "".join(f"<li>{esc(x)}</li>" for x in specs)
        flip = " flip" if n % 2 else ""
        parts.append(f"""<section class="dz" id="{k}"><div class="split{flip}"><div>{img(im, title)}</div><div><span class="tag">{esc(who)}</span><h2>{esc(title)}</h2>
<ul class="ticks">{lis}</ul><p>{esc(test)}</p>{src(*links)}</div></div></section>""")
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Open methods</span><h1 class="sm">How we build, in the open</h1>
<p class="lede">These are the methods and checklists our crews follow, written so any installer anywhere can use them. They are public domain: no license, no permission, no fee.</p>
<p class="notice"><b>Methods, not advice.</b> Building codes, maker's instructions and your local building department always come first. Roofing and electrical work need licenses and permits.</p>
<div class="jump">{jump}</div></div></section>
{''.join(parts)}
<section class="sec"><h2>Build on it</h2><p class="sub">Use these, change them and share what you learn. Our methods and summaries are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>).</p><a class="btn" href="/research/">See the research</a></section>"""
    write(os.path.join(OUT, "designs", "index.html"), pg("Open methods | Roofwell", "Roofwell's open methods: the hurricane roof deck under every solar roof, solar roof and battery install, leak repair on our roofs, storm visits, crew safety and recycling old roofs. Public domain.", body, "/designs/"))


# ---------------------------------------------------------------- shared pages
def shared():
    write(os.path.join(OUT, "fair-pay", "index.html"), pg("Fair pay and Bitcoin bonuses | Roofwell", "How Roofwell pays its team: part-time roles paid by the hour, $100 an hour with taxes included, daily Bitcoin bonuses, no tipping, and plain-language Bitcoin education.", fair_pay(S), "/fair-pay/"))
    write(os.path.join(OUT, "careers", "index.html"), pg("Careers | Roofwell", "Careers at Roofwell, a roofing team in Bradenton, Florida. Join our team.", careers(S), "/careers/"))
    write(os.path.join(OUT, "careers", "careers.js"), CAREERS_JS)
    open(os.path.join(OUT, "careers", "index.html"), "a").write('<script src="careers.js" defer></script>\n')
    priv = """<section class="priv"><h1 class="sm">Privacy</h1><p>Roofwell keeps this site simple. We use no cookies, no ads and no tracking scripts, and we never sell information.</p>
<h2>Visitor count</h2><p>The home page shows a simple visitor count. It stores a running total and a number in your own browser, nothing about who you are.</p>
<h2>What you send us</h2><p>If you send us a message through a form, we keep only your name, email and what you write, and use them only to reply.</p>
<h2>Sign-in</h2><p>This site has no accounts. Any sign-in we add later will use BioLock: your fingerprint or face, with no passwords.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></section>"""
    write(os.path.join(OUT, "privacy", "index.html"), pg("Privacy | Roofwell", "How Roofwell handles privacy.", priv, "/privacy/"))
    nf = '<section class="hero" style="grid-template-columns:1fr"><div><h1 class="sm">Page not found</h1><p class="lede">That page doesn’t exist.</p><a class="btn" href="/">Go home</a></div></section>'
    write(os.path.join(OUT, "404.html"), pg("Not found | Roofwell", S["desc"], nf, "/404"))
    write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\n")


if __name__ == "__main__":
    home(); roofing(); solar_roof(); powerwall(); progress(); designs(); shared()
    print("built roofwell.ai")
    import subprocess as _sp, sys as _sys, pathlib as _pl
    _sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
