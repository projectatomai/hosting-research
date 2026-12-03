"""Builds stormwell.ai (multi-page). Run `python3 tools/sites-gen/stormwell.py`, then
`python3 tools/research-gen/build.py stormwell.ai`, `python3 tools/site-shell/apply.py stormwell.ai` and
`python3 tools/careers-template/apply.py stormwell.ai`, push main.
Images: domain-sites/stormwell.ai/img/*.webp from tools/sites-gen/gen.py stormwell.ai (prompts.json).
Until an image exists, img() draws a clean shutter panel so the page never shows a broken image.
Shell, CSS, fair pay and careers come from grove.py (the shared multi-page template).

Stormwell: hurricane shutters, impact windows and doors, and garage door hardening in Bradenton, Florida.
Honest: not booking yet; no product brands; every product we install carries Florida Product Approval."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Homegrove ----------")])  # esc, CSS, img, page, rel, write, fair_pay, careers, CAREERS_JS

D = "stormwell.ai"
ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#1e3a4c"/>'
        '<rect x="12" y="11" width="24" height="26" rx="2.5" fill="none" stroke="#f4f1ea" stroke-width="3"/>'
        '<path d="M15 17h18M15 22h18M15 27h18M15 32h18" stroke="#f4f1ea" stroke-width="2.2" stroke-linecap="round"/>'
        '<circle cx="36" cy="12" r="4" fill="#f2b441"/></svg>')

_img = img
def img(name, alt, prio=False):
    """Real photo when it exists; until then a clean drawn shutter panel (never a broken image)."""
    if os.path.exists(os.path.join(ROOT, D, "img", name + ".webp")):
        return _img(name, alt, prio)
    slats = "".join(f'<path d="M300 {y}h240" />' for y in range(170, 400, 34))
    return ('<div class="ph" role="img" aria-label="' + esc(alt) + '"><svg viewBox="0 0 840 560" style="display:block;width:100%;height:auto">'
            '<defs><linearGradient id="g' + name + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--soft)"/><stop offset="1" stop-color="var(--line)"/></linearGradient></defs>'
            '<rect width="840" height="560" fill="url(#g' + name + ')"/>'
            '<rect x="280" y="140" width="280" height="280" rx="14" fill="none" stroke="var(--a)" stroke-width="14" opacity=".85"/>'
            '<g stroke="var(--a)" stroke-width="10" stroke-linecap="round" opacity=".55">' + slats + '</g></svg></div>')

S = dict(domain=D, name="Stormwell", icon=ICON,
    c=dict(bg="#f5f4ef", fg="#16222b", mut="#56616a", card="#ffffff", line="#e0ddd3", a="#1e3a4c", aT="#ffffff", soft="#e6ebec",
           dbg="#0e1419", dfg="#edf1f3", dmut="#a5b0b8", dcard="#162029", dline="#25313b", da="#f2b441", daT="#10161c", dsoft="#1b2730"),
    nav=[("/shutters/", "Shutters"), ("/impact-windows/", "Impact windows and doors"), ("/garage-doors/", "Garage doors"), ("/codes/", "Hurricane codes"), ("/designs/", "Open methods")],
    desc="Stormwell protects homes in Bradenton, Florida from hurricanes: hurricane shutters, impact windows and doors, and wind-rated garage doors, installed to Florida's building code.",
    careers=("Join our team in Bradenton, Florida. We're building a crew of shutter and window installers, crew leads, measure technicians, "
             "service technicians, estimators, schedulers, and people who keep trucks, tools and materials moving. "
             "Open now: a Florida-licensed contractor to qualify our company with the state. "
             "Tell us what you do and how we can reach you."))

PRE = ('<p class="notice"><b>Getting ready.</b> Stormwell is forming in Bradenton, Florida, and is not booking jobs yet. '
       'We will open for work once we are licensed and insured.</p>')

EXTRA_CSS = """<style>
.dz{border-top:1px solid var(--line);padding:56px 0}.dz:first-of-type{border-top:0}
.dz .split{align-items:start}.dz h2{margin-bottom:8px}.dz .tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.dz ul.ticks{grid-template-columns:1fr}.src{font-size:15px;color:var(--mut)}.src a{color:var(--a)}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}.jump a{padding:8px 16px;border-radius:999px;background:var(--soft);text-decoration:none;font-weight:600;font-size:15px}
</style>"""

FOOT = ('<footer><span>Stormwell · Bradenton,&nbsp;Florida</span><a href="/codes/">Hurricane codes</a><a href="/designs/">Open methods</a><a href="/research/">Research</a><a href="/fair-pay/">Fair pay</a>'
        '<a href="/careers/">Careers</a><a href="/privacy/">Privacy</a></footer>')


def pg(title, desc, body, path):
    out = page(S, title, desc, body, path)
    out = out.replace("</head>", EXTRA_CSS + "</head>", 1)
    return re.sub(r"<footer>.*?</footer>", lambda _: rel(FOOT, path), out, count=1, flags=re.S)


def src(*links):
    return '<p class="src">Sources: ' + " · ".join(f'<a href="{u}" rel="noopener">{esc(t)}</a>' for t, u in links) + "</p>"


OUT = os.path.join(ROOT, D)

U = dict(
    fdem="https://apps.floridadisaster.org/hrg/content/openings/debris_impact_standards.asp",
    fdem_open="https://apps.floridadisaster.org/hrg/content/openings/openings_index.asp",
    fema26="https://apps.floridadisaster.org/hrg/downloads/FEMA_hgcc_fact26_Shutter_Alternatives.pdf",
    fema62="https://basc.pnnl.gov/library/protection-openings-shutters-and-glazing-fema-technical-fact-sheet-no-62",
    basc_win="https://basc.pnnl.gov/resource-guides/windows-have-impact-rated-glass-or-protective-coverings",
    basc_gar="https://basc.pnnl.gov/resource-guides/garage-doors-pressure-rated",
    fh_gar="https://fortifiedhome.org/wp-content/uploads/FH-2024-04-Garage-Doors-in-High-Wind-Designations-v2.pdf",
    fh_std="https://fortifiedhome.org/wp-content/uploads/2025-FORTIFIED-Home-Standard.pdf",
    dasma="https://dasma.com/wp-content/uploads/2024/09/InstallingTheProperDoorForYourRegion_Fall2024.pdf",
    fpa="https://floridabuilding.org/pr/pr_default.aspx",
    s553="https://www.flsenate.gov/Laws/Statutes/2025/553.844",
    s215="https://www.flsenate.gov/Laws/Statutes/2025/215.5586",
    s627="https://www.flsenate.gov/Laws/Statutes/2025/627.711",
    oir="https://floir.gov/consumers/wind-mitigation-resources",
    ch489="https://flsenate.gov/Laws/Statutes/2025/Chapter489/All",
    nhc="https://www.nhc.noaa.gov/prepare/ready.php",
    osha_fall="https://www.osha.gov/residential-fall-protection",
    osha_heat="https://www.osha.gov/heat-exposure",
)

# ---------------------------------------------------------------- home
FEATS = [
    ("Every window, every door", "A house is only as strong as its weakest opening. We protect all of them: windows, entry doors, sliders and the garage door."),
    ("Tested, approved products only", "Everything we install passes the large-missile impact test and carries Florida Product Approval for your home's wind zone."),
    ("Shutters you can close alone", "Roll-down and accordion shutters that one person can close in minutes, and storm panels with permanent anchors already in the wall."),
    ("Impact windows and doors", "Laminated glass that stays in the frame when it is hit, so the house stays closed even if no one is home."),
    ("The garage door first", "The garage is the biggest opening on most homes. A wind-rated door, or bracing for the one you have, comes first."),
    ("Paperwork for your insurer", "Photos and product approvals for every opening, ready for Florida's wind mitigation form and the discounts it can bring."),
    ("Open, all of it", "Our install methods, checklists and research are public domain. Any installer can use them."),
]


def home():
    fc = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in FEATS)
    body = f"""<section class="hero"><div><span class="eyebrow">Stormwell · Bradenton, Florida</span><h1>Close up before the&nbsp;storm.</h1>
<p class="lede">Based in Bradenton, Florida. We install hurricane shutters, impact windows and doors, and wind-rated garage doors, so every opening in your home holds when the wind and debris&nbsp;come.</p>
{PRE}<div class="btns"><a class="btn" href="/shutters/">Shutters</a><a class="btn ghost" href="/impact-windows/">Impact windows and doors</a></div></div>
{img("hero", "Closed white roll-down hurricane shutters on a Florida home under a dark storm sky with palm trees bending", True)}</section>
<section class="sec"><h2>What we do</h2><p class="sub">When a window or door breaks in a hurricane, wind rushes in and pushes up on the roof from inside. Protecting the openings protects the whole house.</p>
<div class="tiles">
<a class="d" href="/shutters/">{img("rolldown", "A homeowner lowering a roll-down hurricane shutter over a sliding glass door")}<div class="t"><h3>Hurricane shutters</h3><p>Roll-down, accordion, storm panels and more, all impact tested.</p></div></a>
<a class="d" href="/impact-windows/">{img("windows", "New impact windows with slim white frames on a Florida home")}<div class="t"><h3>Impact windows and doors</h3><p>Protection that is always in place, with no shutters to close.</p></div></a>
<a class="d" href="/garage-doors/">{img("garage", "A new wind-rated garage door on a Florida home with palm trees")}<div class="t"><h3>Garage doors</h3><p>Wind-rated doors and bracing for the biggest opening on the house.</p></div></a>
</div></section>
<section class="sec"><h2>Why it matters</h2><p class="sub">Florida's building code requires windows and doors near the coast to stand up to flying debris. The test is simple and hard to pass: a 9-pound 2x4 fired end-first at 34 miles an hour.</p>
<div class="cards">{fc}</div>
{src(("Debris impact standards (Florida Division of Emergency Management)", U["fdem"]), ("Shutter alternatives (FEMA fact sheet 26)", U["fema26"]))}</section>
<section class="sec split"><div>{img("measure", "An installer measuring a window opening on a Florida home with a tape measure and tablet")}</div><div><h2>Measured, not guessed</h2><p>Every job starts at your house. We measure each opening, check the walls the anchors go into, and show you which protection fits each window and door, and why. Then you get one plan for the whole house.</p><a class="btn ghost" href="/designs/">How we install</a></div></section>
<section class="sec split flip"><div>{img("panels", "An installer fastening clear storm panels onto permanent wall anchors around a window")}</div><div><h2>Ready before the cone</h2><p>When a storm is coming, everyone calls at once. We would rather you be ready in June. Shutters that close in minutes, panels labeled for each window, and a plan for who closes what.</p>{src(("Get ready for hurricane season (National Hurricane Center)", U["nhc"]))}</div></section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Everyone at Stormwell works part-time and is paid by the hour, with a Bitcoin bonus every day for great work, funded by us.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{img("team", "An installation crew taking a shaded water break beside their work van")}</div></section>"""
    write(os.path.join(OUT, "index.html"), pg("Stormwell | Hurricane shutters and impact windows in Bradenton, Florida", S["desc"], body, "/"))


# ---------------------------------------------------------------- shutters
SHUTTERS = [
    ("rolldown", "Roll-down shutters", "Slats roll up into a box above the window and come down with a crank or a motor. The fastest to close, and nothing to store."),
    ("accordion", "Accordion shutters", "Folding blades stay at the sides of the window and slide across to lock. Always there, and closed by hand in a few minutes."),
    ("panels", "Storm panels", "Clear or metal panels that bolt onto anchors already in the wall. The lowest cost, stored in the garage between storms."),
    ("bahama", "Bahama and colonial shutters", "Hinged shutters that shade the window every day and close and lock over it before a storm."),
    ("fabric", "Fabric screens", "Strong woven fabric that anchors over a window or a wide lanai opening. Light, and easy to store."),
]


def shutters():
    tiles = "".join(f'<div class="d">{img(k, t)}<div class="t"><h3>{esc(t)}</h3><p>{esc(x)}</p></div></div>' for k, t, x in SHUTTERS)
    body = f"""<section class="hero"><div><span class="eyebrow">Shutters</span><h1 class="sm">Hurricane shutters for every&nbsp;opening</h1>
<p class="lede">Shutters cover your windows and doors when a storm is coming and open again when it has passed. Every kind we install has passed the large-missile impact test and is approved for use in&nbsp;Florida.</p>{PRE}
<div class="jump"><a href="#kinds">Kinds of shutters</a><a href="#choose">How to choose</a><a href="#rules">Florida rules</a></div></div>
{img("rolldown", "A homeowner lowering a roll-down hurricane shutter over a sliding glass door", True)}</section>
<section class="sec" id="kinds"><h2>Kinds of shutters</h2><div class="tiles">{tiles}</div>
{src(("Shutter types (Florida Division of Emergency Management)", U["fdem_open"]), ("Protection of openings: shutters and glazing (FEMA fact sheet 6.2)", U["fema62"]))}</section>
<section class="sec split" id="choose"><div><h2>How to choose</h2>
<ul class="ticks" style="grid-template-columns:1fr"><li>Who will close them? If it may be one person, or someone older, choose shutters that close from inside or with a motor.</li><li>Where are the openings? Second-floor windows are hard to reach with panels, so they suit roll-down or accordion shutters.</li><li>Where will you store them? Panels need garage space; roll-down and accordion shutters stay on the house.</li><li>Are you often away in storm season? Then think about impact windows, which are always in place.</li></ul>
<p>Plywood can work in a pinch, but it has to be cut, fitted and fastened right, and it is the slowest to put up when a storm is close.</p>
{src(("Shutter alternatives (FEMA fact sheet 26)", U["fema26"]))}</div>{img("accordion", "Closed accordion hurricane shutters across a row of windows on a Florida home")}</section>
<section class="sec" id="rules"><h2>Florida rules, plainly</h2><div class="cards">
<div class="card"><h3>Impact rated near the coast</h3><p>In wind-borne debris regions, windows and doors must be impact resistant or covered by impact-resistant protection.</p></div>
<div class="card"><h3>Florida Product Approval</h3><p>Shutters, windows and doors sold for Florida homes carry a state product approval number for the wind pressures they are rated for. We check it for every opening.</p></div>
<div class="card"><h3>Permits and inspections</h3><p>Permanent shutters and window or door replacements need a permit and an inspection. We handle both.</p></div>
<div class="card"><h3>Wind mitigation discounts</h3><p>Florida insurers must offer discounts for opening protection, proven on the state's wind mitigation form. We document every opening for it.</p></div>
</div>
{src(("Florida Product Approval", U["fpa"]), ("s. 553.844, F.S.", U["s553"]), ("s. 627.711, F.S.", U["s627"]), ("Florida OIR wind mitigation resources", U["oir"]))}</section>
<section class="sec"><h2>Questions</h2>
<details><summary>Can I book shutters today?</summary><p>Not yet. We are forming the company and bringing a Florida-licensed contractor onto the team. We will open for jobs once we are licensed and insured.</p></details>
<details><summary>Do I need shutters if I have impact windows?</summary><p>No. Impact windows are the protection. Shutters can still make sense for a door or opening that is not impact rated.</p></details>
<details><summary>Will tape on the windows help?</summary><p>No. Tape does nothing to stop debris or keep glass in the frame.</p></details></section>"""
    write(os.path.join(OUT, "shutters", "index.html"), pg("Hurricane shutters | Stormwell", "Roll-down, accordion, storm panel, Bahama and fabric hurricane shutters for Bradenton homes, all impact tested and approved for Florida.", body, "/shutters/"))


# ---------------------------------------------------------------- impact windows and doors
def windows():
    body = f"""<section class="hero"><div><span class="eyebrow">Impact windows and doors</span><h1 class="sm">Protection that is always in&nbsp;place</h1>
<p class="lede">Impact windows and doors use laminated glass: two panes bonded to a tough inner layer. When debris hits, the glass may crack, but it stays in the frame and the house stays closed. Nothing to put up, even if you are away.</p>{PRE}</div>
{img("windows", "New impact windows with slim white frames on a Florida home", True)}</section>
<section class="sec"><h2>What we install</h2><div class="tiles">
<div class="d">{img("window-close", "Close-up of a laminated impact glass window corner and frame")}<div class="t"><h3>Impact windows</h3><p>Single-hung, casement, picture and horizontal sliding windows, sized to each opening.</p></div></div>
<div class="d">{img("slider", "A wide impact-rated sliding glass door opening onto a Florida lanai")}<div class="t"><h3>Sliding glass doors</h3><p>Big sliders are one of the most exposed openings on a Florida home. Impact-rated sliders keep them closed.</p></div></div>
<div class="d">{img("entry", "An impact-rated front entry door on a Florida home")}<div class="t"><h3>Entry and French doors</h3><p>Impact-rated doors with the hardware and anchoring their approval calls for.</p></div></div>
</div>
{src(("Windows with impact-rated glass or protective coverings (Building America Solution Center)", U["basc_win"]), ("Debris impact standards (Florida Division of Emergency Management)", U["fdem"]))}</section>
<section class="sec split"><div>{img("install", "Installers setting an impact window into a masonry opening with anchors and sealant")}</div><div><h2>Installed the way it was tested</h2>
<p>An impact window is only as strong as its install. The product approval lists the anchors, spacing and wall types it was tested with, and we follow it exactly.</p>
<ul class="ticks" style="grid-template-columns:1fr"><li>Check the approval for the home's wind pressure before we order</li><li>Anchor type, size and spacing as the approval lists</li><li>Seal and flash every opening so rain stays out</li><li>Permit and inspection, with photos of every opening</li></ul>
{src(("Florida Product Approval", U["fpa"]), ("Protection of openings: shutters and glazing (FEMA fact sheet 6.2)", U["fema62"]))}</div></section>
<section class="sec split flip"><div>{img("quiet", "A calm Florida living room with large impact windows and afternoon light")}</div><div><h2>Every day, too</h2><p>Laminated glass also cuts outside noise and blocks most of the sun's ultraviolet light, which fades floors and furniture. Many impact windows come with low-emissivity coatings that help keep a Florida house cooler.</p></div></section>
<section class="sec"><h2>Paying for it</h2><p class="sub">Florida's My Safe Florida Home program can pay for a hurricane inspection and, for eligible homes, offers grants for opening protection, including windows, exterior doors, garage doors and skylights. Insurers must also offer wind mitigation discounts for protected openings.</p>
{src(("My Safe Florida Home (s. 215.5586, F.S.)", U["s215"]), ("s. 627.711, F.S.", U["s627"]))}</section>"""
    write(os.path.join(OUT, "impact-windows", "index.html"), pg("Impact windows and doors | Stormwell", "Impact windows, sliding glass doors and entry doors for Bradenton homes, installed to their Florida Product Approval.", body, "/impact-windows/"))


# ---------------------------------------------------------------- garage doors
def garage():
    body = f"""<section class="hero"><div><span class="eyebrow">Garage doors</span><h1 class="sm">The biggest opening on the&nbsp;house</h1>
<p class="lede">When a garage door blows in, wind fills the garage and pushes up on the roof from inside. That is why storm researchers treat the garage door as one of the most important openings to protect.</p>{PRE}</div>
{img("garage", "A new wind-rated garage door on a Florida home with palm trees", True)}</section>
<section class="sec"><h2>What we do</h2><div class="cards">
<div class="card"><h3>Wind-rated doors</h3><p>New garage doors rated for the wind pressure at your home, with impact-rated glass if the door has windows.</p></div>
<div class="card"><h3>Bracing</h3><p>Approved bracing kits for doors that are sound but not rated, where the maker offers one.</p></div>
<div class="card"><h3>Tracks and anchors</h3><p>A rated door needs rated tracks, hinges and anchors into a solid frame. We check and fix all of them.</p></div>
<div class="card"><h3>The label</h3><p>Rated doors carry a label with their design pressure. We photograph it for your wind mitigation form.</p></div>
</div>
{src(("Garage doors in high wind designations (FORTIFIED Home)", U["fh_gar"]), ("Garage doors are pressure rated (Building America Solution Center)", U["basc_gar"]), ("Installing the proper door for your region (DASMA)", U["dasma"]))}</section>"""
    write(os.path.join(OUT, "garage-doors", "index.html"), pg("Garage doors | Stormwell", "Wind-rated garage doors, bracing, tracks and anchors for Bradenton homes, so the biggest opening holds in a hurricane.", body, "/garage-doors/"))


# ---------------------------------------------------------------- open methods
DESIGNS = [
    ("survey", "measure", "Whole-house survey", "Every home", [
        "List every opening: windows, entry doors, sliders, garage doors, skylights and lanai openings.",
        "Measure each one and note the wall it sits in: block, frame or stucco over frame.",
        "Find the home's design wind pressure and whether it is in a wind-borne debris region.",
        "Recommend protection for each opening, with one plan for the whole house.",
        "Photograph every opening before work starts."],
     "Check: the plan covers every opening, and no opening is left unprotected.",
     [("Openings (Florida Division of Emergency Management)", U["fdem_open"])]),
    ("shutter", "panels", "Shutter install", "Every shutter", [
        "Confirm the product approval covers the opening size, wind pressure and wall type.",
        "Anchors, embedment and spacing exactly as the approval lists.",
        "Storm panels labeled for their opening and stored with their fasteners.",
        "Show the homeowner how to close every shutter, and leave written steps.",
        "Keep one protected exit door that opens from inside."],
     "Check: permit inspection, plus a test close of every shutter with the homeowner.",
     [("Florida Product Approval", U["fpa"]), ("Shutter alternatives (FEMA fact sheet 26)", U["fema26"])]),
    ("window", "install", "Impact window and door install", "Every window and door", [
        "Remove the old unit without damaging the wall; repair any rotten framing or loose block.",
        "Set the new unit plumb and square on its approved anchors and shims.",
        "Seal and flash the opening so water drains out, not in.",
        "Finish inside and out, and haul away the old glass and frames for recycling where we can.",
        "Photograph the anchors and the product label before trim covers them."],
     "Check: permit inspection and a water test on a sample of openings.",
     [("Protection of openings: shutters and glazing (FEMA fact sheet 6.2)", U["fema62"])]),
    ("garage", "garage", "Garage door hardening", "Every garage", [
        "Check the door's label for a design pressure rating.",
        "Replace or brace the door to match the home's wind pressure.",
        "Rated tracks, hinges and anchors into a solid frame.",
        "Impact-rated glass, or none, in the door's windows."],
     "Check: photos of the label and anchors for the wind mitigation form.",
     [("Garage doors in high wind designations (FORTIFIED Home)", U["fh_gar"])]),
    ("safety", "team", "Crew safety", "Every job, every day", [
        "Fall protection for any work six feet or more above the ground.",
        "Two people for every large window, door and panel lift.",
        "Heat plan: water, shade and rest breaks on a schedule, and new crew members eased in over their first days.",
        "Stop work for lightning and high wind."],
     "Check: daily tailgate talk and a written plan for each job.",
     [("OSHA: fall protection in residential construction", U["osha_fall"]), ("OSHA: heat exposure", U["osha_heat"])]),
]


def designs():
    jump = "".join(f'<a href="#{k}">{esc(t)}</a>' for k, _, t, _, _, _, _ in DESIGNS)
    parts = []
    for n, (k, im, title, who, specs, test, links) in enumerate(DESIGNS):
        lis = "".join(f"<li>{esc(x)}</li>" for x in specs)
        flip = " flip" if n % 2 else ""
        parts.append(f"""<section class="dz" id="{k}"><div class="split{flip}"><div>{img(im, title)}</div><div><span class="tag">{esc(who)}</span><h2>{esc(title)}</h2>
<ul class="ticks">{lis}</ul><p>{esc(test)}</p>{src(*links)}</div></div></section>""")
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Open methods</span><h1 class="sm">How we install, in the&nbsp;open</h1>
<p class="lede">These are the methods and checklists our crews follow, written so any installer anywhere can use them. They are public domain: no license, no permission, no fee.</p>
<p class="notice"><b>Methods, not advice.</b> Building codes, product approvals and your local building department always come first. Shutter, window and door work needs a license and a permit.</p>
<div class="jump">{jump}</div></div></section>
{''.join(parts)}
<section class="sec"><h2>Build on it</h2><p class="sub">Use these, change them and share what you learn. Our methods and summaries are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>).</p><a class="btn" href="/research/">See the research</a></section>"""
    write(os.path.join(OUT, "designs", "index.html"), pg("Open methods | Stormwell", "Stormwell's open methods for hurricane shutters, impact windows and doors, garage door hardening and crew safety. Public domain.", body, "/designs/"))


L_HRG = ("Debris impact standards (Florida Division of Emergency Management)", "https://apps.floridadisaster.org/hrg/content/openings/debris_impact_standards.asp")
L_FEMA = ("FEMA P-2181 Fact Sheet 3.2: wall openings", "https://www.fema.gov/sites/default/files/documents/fema_p-2181-fact-sheet-3-2-wall-openings.pdf")
L_NOA = ("Miami-Dade product control: shutters", "https://www.miamidade.gov/building/library/checklists/shutters.pdf")
L_FPA = ("Rule 61G20-3, Florida Product Approval", "https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-61G20-3-007")
L_MAN = ("Manatee County door, window and shutter disclosure", "https://www.mymanatee.org/media/docs/default-source/development-services-department-documents/permitting/door-window-shutter-disclosure-2025.pdf")
L_MSFH = ("My Safe Florida Home (s. 215.5586, F.S.)", "https://www.flsenate.gov/Laws/Statutes/2025/215.5586")
L_1802 = ("Opening protection ratings on Form 1802", "https://mysafeflhome.freshdesk.com/en/support/solutions/articles/156000024225-understanding-opening-protection-ratings-on-the-uniform-mitigation-verification-inspection-form-1802")
L_489 = ("Florida Statutes, Chapter 489", "https://flsenate.gov/Laws/Statutes/2025/Chapter489/All")
L_FBC9 = ("New Florida Building Code edition takes effect Dec. 31, 2026 (Greenberg Traurig)", "https://www.gtlaw.com/ar/insights/2026/11/new-florida-building-code-edition-takes-effect-dec-31-2026-permitting-implications-and-key-changes")
L_OIR = ("Florida OIR wind mitigation resources", "https://floir.gov/consumers/wind-mitigation-resources")

# ---------------------------------------------------------------- hurricane codes
CODES = [
    ("Florida Building Code", "Florida has one statewide building code. The 8th Edition (2023) is in force now, and the 9th Edition (2026) takes effect on December 31, 2026: permit applications submitted on or after that day must follow it. Wind design follows ASCE 7, the national standard for wind loads.",
     [L_FBC9, ("ASCE 7-22 wind loads fact sheet (Florida Building Commission)", "https://www.floridabuilding.org/fbc/thecode/2023_Code_Development/2023_Code_Resources/ASCE-7-22_Wind_Loads_Fact_Sheet.pdf")]),
    ("Wind-borne debris regions", "In wind-borne debris regions, glazed openings on new homes must be impact resistant or protected by tested shutters. These regions cover areas within one mile of the coast where the design wind speed is 130 mph or more, and anywhere the design wind speed is 140 mph or more. Much of coastal Southwest Florida falls in them. Your county's wind map and building department give the exact answer for an address.",
     [L_HRG, ("Manatee County wind map (Florida Building Commission)", "https://floridabuilding.org/FBC/WindMaps/manatee2007.pdf")]),
    ("Impact tests", "Outside Miami-Dade and Broward, products are tested to ASTM E1886 and ASTM E1996. The large missile test fires a 9-pound 2x4 board end-first at the product, about 34 mph, then puts it through thousands of cycles of wind pressure, pushing and pulling, to see if it stays closed.",
     [L_HRG, ("ASTM E1996", "https://store.astm.org/e1996-23.html")]),
    ("High-Velocity Hurricane Zone", "Miami-Dade and Broward counties are the High-Velocity Hurricane Zone. Products used there must pass Florida's own TAS 201, 202 and 203 tests and hold a Miami-Dade Notice of Acceptance (NOA). Many installers outside South Florida choose NOA products anyway, because they passed the toughest tests.",
     [L_HRG, L_NOA]),
    ("Product approval", "Every shutter, window and door used on a Florida permit needs a Florida Product Approval (an FL number) or a Miami-Dade NOA. The approval lists the sizes, design pressures and anchoring that were tested. Installing outside those limits voids the approval.",
     [L_FPA, ("Florida Product Approval (Florida Building Commission)", "https://www.floridabuilding.org/fbc/committees/product_approval/8_product_approval.htm")]),
    ("Permits in Manatee County", "Manatee County asks for each door, window, shutter and garage door on the permit, whether it is impact rated, and its FL or NOA number, with a licensed contractor of record.",
     [L_MAN]),
    ("Who may install", "In Florida, installing permanent shutters, windows and doors is contracting under Chapter 489 of the Florida Statutes, done by a state-certified or county-registered contractor with a permit. A company works through a licensed qualifier. Homeowners can put up removable panels on tracks already installed.",
     [L_489, ("DBPR: services requiring a license", "https://www2.myfloridalicense.com/services-requiring-a-dbpr-license/")]),
    ("Insurance discounts", "Florida insurers must offer discounts for hurricane mitigation, including opening protection, shown on the state's Uniform Mitigation Verification Inspection Form (OIR-B1-1802). The best rating needs every opening protected for large missile impact, including entry and garage doors.",
     [L_OIR, L_1802, ("FORTIFIED: completing the Florida OIR form", "https://fortifiedhome.org/wp-content/uploads/FH-2026-02-Completing-FL-OIR-Form.pdf")]),
    ("State help", "My Safe Florida Home offers free hurricane inspections and, when funded, matching grants for opening protection: exterior doors, garage doors, windows and skylights. Work must be permitted and done by licensed contractors.",
     [L_MSFH]),
]


def codes():
    parts = "".join(f'<div class="card"><h3>{esc(t)}</h3><p>{esc(d)}</p>{src(*l)}</div>' for t, d, l in CODES)
    body = f"""<section class="hero"><div><span class="eyebrow">Hurricane codes</span><h1 class="sm">Florida's hurricane rules, in plain words</h1>
<p class="lede">What the building code asks of windows, doors and shutters, how products are tested, and what it means for a home near the Gulf. Every point links to its source.</p>
<p class="notice"><b>Not legal advice.</b> Codes change and every address is different. Your building department and the product's approval always have the final word.</p></div>
{img("window-close", "Close-up of an impact-rated window frame and glass on a Florida home", True)}</section>
<section class="sec"><div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(320px,1fr))">{parts}</div></section>
<section class="sec"><h2>Read more</h2><p class="sub">The full list of what we read, summarized in our own words, is on our research page. Our summaries are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>).</p><a class="btn" href="/research/">See the research</a></section>"""
    write(os.path.join(OUT, "codes", "index.html"), pg("Hurricane codes | Stormwell", "Florida's hurricane rules for windows, doors and shutters in plain words: the Florida Building Code, wind-borne debris regions, impact tests, Miami-Dade NOA, product approval, permits and insurance discounts.", body, "/codes/"))


# ---------------------------------------------------------------- shared pages
def shared():
    write(os.path.join(OUT, "fair-pay", "index.html"), pg("Fair pay and Bitcoin bonuses | Stormwell", "How Stormwell pays its team: part-time roles paid by the hour, $100 an hour with taxes included, daily Bitcoin bonuses, no tipping, and plain-language Bitcoin education.", fair_pay(S), "/fair-pay/"))
    write(os.path.join(OUT, "careers", "index.html"), pg("Careers | Stormwell", "Careers at Stormwell, a hurricane shutter and impact window team in Bradenton, Florida. Join our team.", careers(S), "/careers/"))
    write(os.path.join(OUT, "careers", "careers.js"), CAREERS_JS)
    open(os.path.join(OUT, "careers", "index.html"), "a").write('<script src="careers.js" defer></script>\n')
    priv = """<section class="priv"><h1 class="sm">Privacy</h1><p>Stormwell keeps this site simple. We use no cookies, no ads and no tracking scripts, and we never sell information.</p>
<h2>Visitor count</h2><p>The home page shows a simple visitor count. It stores a running total and a number in your own browser, nothing about who you are.</p>
<h2>What you send us</h2><p>If you send us a message through a form, we keep only your name, email and what you write, and use them only to reply.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></section>"""
    write(os.path.join(OUT, "privacy", "index.html"), pg("Privacy | Stormwell", "How Stormwell handles privacy.", priv, "/privacy/"))
    nf = '<section class="hero" style="grid-template-columns:1fr"><div><h1 class="sm">Page not found</h1><p class="lede">That page doesn’t exist.</p><a class="btn" href="/">Go home</a></div></section>'
    write(os.path.join(OUT, "404.html"), pg("Not found | Stormwell", S["desc"], nf, "/404"))
    write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\n")


if __name__ == "__main__":
    home(); shutters(); windows(); garage(); codes(); designs(); shared()
    print("built stormwell.ai")
    import subprocess as _sp, sys as _sys, pathlib as _pl
    _sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
