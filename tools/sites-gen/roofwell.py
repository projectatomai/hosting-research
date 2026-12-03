"""Builds roofwell.ai (multi-page). Run `python3 tools/sites-gen/roofwell.py`, then
`python3 tools/research-gen/build.py roofwell.ai`, `python3 tools/site-shell/apply.py` and
`python3 tools/careers-template/apply.py roofwell.ai`, push main.
Images: domain-sites/roofwell.ai/img/*.webp from tools/sites-gen/gen.py roofwell.ai (prompts.json).
Opening path: tools/sites-gen/roofwell_progress.json -> /progress/ (edit the JSON, re-run).
Shell, CSS, fair pay and careers come from grove.py (the shared multi-page template).

Roofwell: our roofing company in Bradenton, Florida. Regular roofs (shingle, metal, tile),
repairs and storm hardening. Roofs only: no outside products or partner programs (Brad 2026-12-03).
Honest: not booking yet. /solar-roof/ and /powerwall/ are redirect stubs to /roofing/."""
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
    nav=[("/roofing/", "Roofing"), ("/progress/", "Progress"), ("/designs/", "Open methods")],
    desc="Roofwell is a roofing company in Bradenton, Florida: new roofs, repairs and storm hardening, built to the strongest standards.",
    careers=("We're building a roofing team in Bradenton, Florida: roofers and crew leads, roof repair technicians, "
             "roof inspectors, estimators, schedulers, and people who keep trucks, tools and materials moving. "
             "We're looking for sharp roofers who want to do more than roof. We roof October through May; in the four hottest months, June through September, the same crew works indoors on sales, estimates, planning, training and growing Roofwell, with the same pay. "
             "Open now: a Florida Certified Roofing Contractor to qualify our company with the state. "
             "Tell us what you do and how we can reach you."))

PRE = ('<p class="notice"><b>Getting ready.</b> Roofwell is forming in Bradenton, Florida, and is not booking jobs yet. '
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
    ("Roofs built for hurricanes", "We build every new roof to the FORTIFIED Roof method: a sealed roof deck, ring-shank nails, stronger edges. It is the extra work that keeps water out when shingles blow off."),
    ("Every kind of roof", "Shingle, standing-seam metal, concrete and clay tile, and low-slope roofs, installed by our own crews."),
    ("Off the roof in summer", "We roof October through May. In the four hottest months our crews work indoors on sales, planning and training, with the same pay."),
    ("Repairs that last", "Leaks, flashing, vents, soft decking and storm damage, fixed at the cause, with photos of what we found."),
    ("Old roofs don't go to the landfill", "We send torn-off shingles and metal to recyclers wherever one is in reach."),
    ("Open, all of it", "Our install methods, checklists and research are public domain. Any roofer can use them."),
]


def home():
    fc = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in FEATS)
    body = f"""<section class="hero"><div><span class="eyebrow">Roofwell · Bradenton, Florida</span><h1>A roof that stays on.</h1>
<p class="lede">We build new roofs, fix old ones and harden homes against storms. One crew, one roof, done right.</p>
{PRE}<div class="btns"><a class="btn" href="/roofing/">Roofing</a><a class="btn ghost" href="/progress/">Our progress</a></div></div>
{img("hero", "A roofing crew in safety harnesses finishing a new shingle roof on a Florida home at sunrise", True)}</section>
<section class="sec"><h2>What we do</h2><p class="sub">A roof is the one part of a house that takes every storm head-on. We do two things, and we do them carefully.</p>
<div class="tiles">
<a class="d" href="/roofing/">{img("reroof", "Roofers laying underlayment over a sealed roof deck")}<div class="t"><h3>New roofs</h3><p>Shingle, metal and tile, built to the FORTIFIED Roof method.</p></div></a>
<a class="d" href="/roofing/#repair">{img("repair", "A roofer replacing flashing around a vent on a shingle roof")}<div class="t"><h3>Repairs and storm hardening</h3><p>Leaks, storm damage, inspections and upgrades.</p></div></a>
</div></section>
<section class="sec"><h2>Why we exist</h2><p class="sub">Florida gets more hurricanes than any other state, and most storm damage to homes starts at the roof. Research by IBHS, the insurance industry's storm lab, shows that a few extra steps when a roof goes on, like sealing the deck, make a big difference to what is left after the storm.</p>
<div class="cards">{fc}</div>
{src(("FORTIFIED Roof", "https://fortifiedhome.org/roof/"), ("Sealed roof decks and storm damage (JLC)", "https://www.jlconline.com/how-to/how-fortified-roof-sealed-roof-decks-may-help-reduce-storm-damage/"))}</section>
<section class="sec split"><div>{img("inspection", "A roof inspector photographing shingles and flashing on a Florida roof")}</div><div><h2>Photos first, then a plan</h2><p>Every job starts on the roof, not on the phone. We walk it, photograph every problem, check the deck from the attic and show you exactly what we saw. Then we tell you plainly whether you need a repair or a new roof.</p><a class="btn ghost" href="/roofing/">How we roof</a></div></section>
<section class="sec split flip"><div>{img("training", "A roofing crew in a training session at a workbench with roofing materials")}</div><div><h2>Our path to opening, in public</h2><p>We post every step we take toward opening: forming the company, bringing a licensed qualifier onto the team, insurance, training and our first roof. Anyone can follow the same path.</p><a class="btn" href="/progress/">See our progress</a></div></section>
<section class="sec split" id="seasons"><div><h2>We take the hottest months off the roof</h2>
<p>Florida roofs are dangerous in high summer: roof surfaces get far hotter than the air, and heat illness is a real risk for roofers. So we don't put crews on roofs during the four hottest months, June through September. We roof from October through May.</p>
<p>Nobody is laid off. Our roofers aren't only roofers: in those months the same crew works indoors on everything else that grows Roofwell, like meeting homeowners, estimates and sales, planning next season's jobs, training and improving our methods, with the same hourly pay and daily bonus.</p>
<p>Before June we check every roof we have built and finish open jobs, so homes go into summer ready.</p>
{src(("OSHA: heat exposure", "https://www.osha.gov/heat-exposure"))}</div>{img("team", "A roofing crew taking a shaded water break beside their truck")}</section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Everyone at Roofwell works part-time and is paid by the hour, with a Bitcoin bonus every day for great work, funded by us.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{img("crew", "A roofing crew working safely with harnesses and roof anchors")}</div></section>"""
    write(os.path.join(OUT, "index.html"), pg("Roofwell | Roofing in Bradenton, Florida", S["desc"], body, "/"))


# ---------------------------------------------------------------- roofing
def roofing():
    body = f"""<section class="hero"><div><span class="eyebrow">Roofing</span><h1 class="sm">New roofs, repairs and storm hardening</h1>
<p class="lede">Shingle, metal, tile and low-slope roofs for homes in and around Bradenton. Every new roof is built to the FORTIFIED Roof method, with permits and inspections every time.</p>{PRE}
<div class="jump"><a href="#new">New roofs</a><a href="#types">Roof types</a><a href="#repair">Repairs</a><a href="#storm">Storm hardening</a><a href="#rules">Florida rules</a></div></div>
{img("reroof", "Roofers laying underlayment over a sealed roof deck", True)}</section>
<section class="sec split" id="new"><div>{img("deck", "Close-up of taped seams on plywood roof sheathing and ring-shank nails")}</div><div><h2>How we build a new roof</h2>
<p>A roof fails at its weakest point, usually the edges, the seams in the deck, or the nails. So that is where we spend the extra time.</p>
<ul class="ticks" style="grid-template-columns:1fr"><li>Tear off to the deck and replace any soft or rotten wood</li><li>Re-nail the deck with ring-shank nails at a tight spacing</li><li>Seal every deck seam, so water stays out even if the roof covering blows off</li><li>Drip edge and starter strips sealed at every edge</li><li>Underlayment and flashing installed to the maker's high-wind instructions</li><li>Permit, inspections and photos of every layer before it is covered</li></ul>
{src(("2025 FORTIFIED Home Standard", "https://fortifiedhome.org/wp-content/uploads/2025-FORTIFIED-Home-Standard.pdf"), ("IBHS: Florida codes and FORTIFIED", "https://ibhs.org/wp-content/uploads/member_docs/fl-codes-and-fortified.pdf"))}</div></section>
<section class="sec" id="types"><h2>Roof types we install</h2><div class="tiles">
<div class="d">{img("shingle", "A new architectural shingle roof on a Florida ranch home")}<div class="t"><h3>Shingle</h3><p>High-wind rated architectural shingles. Quick to install and easy to repair.</p></div></div>
<div class="d">{img("metal", "A standing-seam metal roof on a coastal Florida home")}<div class="t"><h3>Standing-seam metal</h3><p>Hidden fasteners and a long life.</p></div></div>
<div class="d">{img("tile", "A concrete tile roof on a Florida home with palm trees")}<div class="t"><h3>Concrete and clay tile</h3><p>Heavy and long-lived, set with foam or fasteners to the maker's wind rules.</p></div></div>
</div></section>
<section class="sec split flip" id="repair"><div>{img("repair", "A roofer replacing flashing around a vent on a shingle roof")}</div><div><h2>Repairs</h2>
<p>Most leaks start at flashing, vents, valleys or a few lifted shingles, not in the middle of the roof. We find the cause, show you a photo of it, and fix that, not just the stain on the ceiling.</p>
<ul class="ticks" style="grid-template-columns:1fr"><li>Leaks, flashing, valleys, vents and skylights</li><li>Missing or lifted shingles and cracked tiles</li><li>Soft deck sections</li><li>After-storm checks with photos you can send your insurer</li><li>Emergency tarping after a storm, October through May</li></ul></div></section>
<section class="sec" id="storm"><h2>Storm hardening</h2><p class="sub">The upgrades that do the most for a roof in a hurricane, and that Florida insurers ask about.</p><div class="cards">
<div class="card"><h3>Sealed roof deck</h3><p>A secondary water barrier that keeps rain out if the roof covering is torn away.</p></div>
<div class="card"><h3>Stronger roof-to-wall ties</h3><p>Hurricane clips and straps that hold the roof onto the walls.</p></div>
<div class="card"><h3>Edges that stay put</h3><p>Sealed drip edge and starter strips, where wind lifts a roof first.</p></div>
<div class="card"><h3>Wind mitigation paperwork</h3><p>We document every upgrade so an inspector can fill out Florida's wind mitigation form, which insurers use for discounts.</p></div>
</div>
{src(("Florida OIR wind mitigation resources", "https://floir.gov/consumers/wind-mitigation-resources"), ("My Safe Florida Home (s. 215.5586, F.S.)", "https://www.flsenate.gov/Laws/Statutes/2025/215.5586"), ("Premium discounts for hurricane loss mitigation (Florida CFO)", "https://www.myfloridacfo.com/docs-sf/consumer-services-libraries/consumerservices-documents/understanding-coverage/consumer-guides/premium-discounts-for-hurricane-loss-mitigation.pdf?sfvrsn=cf7d1fb8_15"))}</section>
<section class="sec split" id="rules"><div><h2>Florida rules, plainly</h2>
<p>Roofing in Florida takes a state roofing license and a permit for each re-roof. Since 2022, if a roof built to the 2007 Florida Building Code or later is damaged, only the damaged part has to be brought up to today's code, not the whole roof.</p>
<p>Florida also asks for some storm upgrades during a re-roof, like a secondary water barrier on many homes. We handle the permit, the upgrades and the inspections.</p>
{src(("Florida Statutes, Chapter 489", "https://flsenate.gov/Laws/Statutes/2025/Chapter489/All"), ("s. 553.844, F.S.", "https://www.flsenate.gov/Laws/Statutes/2025/553.844"), ("Re-roof inspections (Hillsborough County)", "https://hcfl.gov/businesses/hillsgovhub/submittal-requirements-and-checklists/miscellaneous-checklists-and-submittal-requirements/re-roof-inspection-information"))}</div>{img("crew", "A roofing crew working safely with harnesses and roof anchors")}</section>
<section class="sec"><h2>Questions</h2>
<details><summary>Can I book a roof today?</summary><p>Not yet. We are forming the company and bringing a state-certified roofing contractor onto the team. We will open for jobs once we are licensed and insured.</p></details>
<details><summary>Do you roof in the summer?</summary><p>No. We don't put crews on roofs in June, July, August or September, the four hottest months. In those months our roofers work indoors on sales, planning and training instead. We roof October through May.</p></details>
<details><summary>Repair or replace?</summary><p>If the deck is sound and the damage is limited, a repair is usually right. We show you photos and tell you plainly which one we would choose for our own home.</p></details>
<details><summary>What happens to my old roof?</summary><p>Where a shingle recycler is within reach, torn-off shingles go there to be made into paving instead of a landfill. Metal always goes to scrap recycling.</p></details></section>"""
    write(os.path.join(OUT, "roofing", "index.html"), pg("Roofing | Roofwell", "Roofwell builds new shingle, metal and tile roofs to the FORTIFIED Roof method, fixes leaks and storm damage, and hardens Florida homes against hurricanes.", body, "/roofing/"))


# ---------------------------------------------------------------- old solar pages (redirects)
def stub(path):
    to = "/roofing/"
    write(os.path.join(OUT, path, "index.html"), f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Roofing | Roofwell</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="https://roofwell.ai{to}"></head><body><p><a href="{to}">Roofing</a></p></body></html>\n')


def solar_roof():
    stub("solar-roof")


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
<section class="sec"><div class="band"><div><h2>We're hiring a qualifier</h2><p>A Florida Certified Roofing Contractor, to qualify Roofwell with the state. Part-time, paid by the hour, with a daily Bitcoin bonus.</p><a class="btn" href="/careers/">Join our team</a></div>{img("crew", "A roofing crew working safely with harnesses and roof anchors")}</div></section>
<section class="sec"><div class="prose"><h2>Timeline</h2><p>{esc(D["timeline"])}</p><h2>If we open in Washington</h2><p>{esc(D["washington"])}</p></div></section>
<section class="sec"><h2>Sources</h2><p class="sub">Our summaries are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>): copy and share them freely. Each original source belongs to its authors. Nothing here is legal advice; rules change, so check each source before you act.</p>
<ul class="rs">{srcs}</ul>{TM}</section>"""
    write(os.path.join(OUT, "progress", "index.html"), pg("Our path to opening | Roofwell", "Every step Roofwell is taking toward opening in Bradenton, Florida, posted openly as it happens.", body, "/progress/"))


# ---------------------------------------------------------------- open methods
DESIGNS = [
    ("year", "team", "Our year: two seasons", "How we plan every year", [
        "October through May: roofing season. Crews build and repair roofs, starting early on warm days.",
        "June through September, the four hottest months: no one works on a roof. Roof surfaces get far hotter than the air, heat illness is a top danger for roofers, afternoon storms stop work almost daily, and hot shingles scuff and tear underfoot.",
        "In May, before the break, we check every roof we built that year and finish every open job, so no house goes into summer half done.",
        "In the summer months the same crew works indoors: meeting homeowners, booking fall inspections, estimates and sales, permits and scheduling, training and certifications (FORTIFIED, safety), truck and tool upkeep, and improving these methods.",
        "Pay does not change: the same hourly wage and the same daily bonus all year. Nobody is laid off or sent home.",
        "Why it works: jobs booked in summer fill the roofing season from day one, crews come back rested and trained, and people who sell and plan the work understand it better than anyone.",
        "Who we hire: sharp roofers who want to do more than roof. Everyone installs, sells, plans and learns."],
     "Check: a written plan each May for the summer work, and a booked schedule for October before the break ends.",
     [("OSHA: heat exposure", "https://www.osha.gov/heat-exposure"), ("OSHA: heat illness prevention", "https://www.osha.gov/heat/heat-index/heat-emergencies")]),
    ("roof", "deck", "Our hurricane roof", "Every new roof", [
        "Tear off to the deck. Replace damaged sheathing with plywood or OSB of matching thickness.",
        "Re-nail the deck with 8d ring-shank nails at 6 inches on center, edges and field, per the FORTIFIED Roof method.",
        "Seal the deck: self-adhered tape over every sheathing joint with synthetic underlayment over it, or a full self-adhered membrane.",
        "Drip edge at eaves and rakes, fastened at tight spacing; starter strip with sealant at every edge.",
        "Roof covering installed to the maker's high-wind instructions, with the nail count and placement it calls for.",
        "Photos of the deck, nailing, seal and edges before each layer is covered, kept with the home's records."],
     "Check: permit inspections at dry-in and final, plus our own photo checklist signed by the crew lead.",
     [("2025 FORTIFIED Home Standard", "https://fortifiedhome.org/wp-content/uploads/2025-FORTIFIED-Home-Standard.pdf"), ("FORTIFIED re-roofing checklist", "https://fortifiedhome.org/wp-content/uploads/re-roofing-checklist_high-wind-hail-2020.pdf")]),
    ("repair", "repair", "Leak repair, cause first", "Every repair", [
        "Find the water path from the attic before going on the roof; mark stains, wet wood and daylight.",
        "On the roof, check flashing, pipe boots, valleys, skylights and fastener heads near the path.",
        "Photograph the cause before and after the fix.",
        "Replace soft deck wood under the repair, never patch over it.",
        "Match materials, and seal laps to the maker's instructions."],
     "Check: a water test on the repaired area when it is safe to do one, and a follow-up after the next heavy rain.",
     [("OSHA: reducing falls during roof repair", "https://obis.osha.gov/Publications/reducing-falls-roof-repair-factsheet.html")]),
    ("storm", "storm", "Storm prep and after-storm visits", "Hurricane season", [
        "Before the season: check edges, flashing and loose tiles or shingles; clear gutters and debris.",
        "Before a storm: secure open work, never leave a deck unsealed overnight, tie down materials.",
        "After a storm: check from the ground and the attic first, then the roof once it is safe.",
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
<p class="lede">These are the methods and checklists our crews follow, written so any roofer anywhere can use them. They are public domain: no license, no permission, no fee.</p>
<p class="notice"><b>Methods, not advice.</b> Building codes, maker's instructions and your local building department always come first. Roofing work needs licenses and permits.</p>
<div class="jump">{jump}</div></div></section>
{''.join(parts)}
<section class="sec"><h2>Build on it</h2><p class="sub">Use these, change them and share what you learn. Our methods and summaries are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>).</p><a class="btn" href="/research/">See the research</a></section>"""
    write(os.path.join(OUT, "designs", "index.html"), pg("Open methods | Roofwell", "Roofwell's open roofing methods: our hurricane roof, leak repair, storm visits, crew safety and recycling old roofs. Public domain.", body, "/designs/"))


# ---------------------------------------------------------------- shared pages
def shared():
    write(os.path.join(OUT, "fair-pay", "index.html"), pg("Fair pay and Bitcoin bonuses | Roofwell", "How Roofwell pays its team: part-time roles paid by the hour, a guaranteed wage, daily Bitcoin bonuses, no tipping, and plain-language Bitcoin education.", fair_pay(S), "/fair-pay/"))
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
