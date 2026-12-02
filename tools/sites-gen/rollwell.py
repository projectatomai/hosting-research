"""Builds rollwell.ai (multi-page). Run `python3 tools/sites-gen/rollwell.py`, then
`python3 tools/research-gen/build.py rollwell.ai`, `python3 tools/branch-gen/build.py rollwell.ai`,
`python3 tools/site-shell/apply.py` and `python3 tools/careers-template/apply.py rollwell.ai`, push main.
Images: domain-sites/rollwell.ai/img/*.webp from tools/sites-gen/gen.py rollwell.ai (prompts.json), run on the Mac.
Shell, CSS, fair pay and careers come from grove.py (the shared multi-page template).
Rollwell (Brad 2026-12-02): our electric car company, based in Taylor, Texas. Builds on the earlier open car
concept: affordable, repairable electric cars, an open battery pack and drive unit, free fast charging, big
screens with phone integration, no proprietary lock-ins, everything public domain."""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Homegrove ----------")])  # esc, CSS, img, page, rel, write, fair_pay, careers, CAREERS_JS

ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#123b4a"/>'
        '<circle cx="24" cy="24" r="13" fill="none" stroke="#eaf6f4" stroke-width="3.6"/>'
        '<circle cx="24" cy="24" r="4.4" fill="#3fd2b0"/>'
        '<path d="M24 11v8.6M24 28.4V37M11 24h8.6M28.4 24H37" stroke="#eaf6f4" stroke-width="2.6" stroke-linecap="round"/></svg>')

_img = img
def img(name, alt, prio=False):
    """Real photo when it exists; until then a clean drawn panel (never a broken image)."""
    if os.path.exists(os.path.join(ROOT, "rollwell.ai", "img", name + ".webp")):
        return _img(name, alt, prio)
    return ('<div class="ph" role="img" aria-label="' + esc(alt) + '"><svg viewBox="0 0 840 560" style="display:block;width:100%;height:auto">'
            '<rect width="840" height="560" fill="var(--soft)"/>'
            '<g fill="none" stroke="var(--a)" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" opacity=".85">'
            '<path d="M150 360h540M190 360c0-40 30-70 80-80l90-60h160l90 70c40 6 70 30 70 70"/></g>'
            '<g fill="var(--a)"><circle cx="270" cy="370" r="44"/><circle cx="580" cy="370" r="44"/></g></svg></div>')

S = dict(domain="rollwell.ai", name="Rollwell", icon=ICON,
    c=dict(bg="#f6f8f8", fg="#0f1d22", mut="#4d5f66", card="#ffffff", line="#dde6e8", a="#0f6f78", aT="#ffffff", soft="#e6f1f1",
           dbg="#0b1417", dfg="#e8f1f2", dmut="#9fb3b8", dcard="#121e22", dline="#21333a", da="#5fd6c4", daT="#0b1417", dsoft="#16262b"),
    nav=[("/cars/", "Cars"), ("/self-driving/", "Self-driving"), ("/platform/", "Platform"), ("/charging/", "Charging"), ("/repair/", "Repair"), ("/future/", "Future"), ("/open-specs/", "Open specs")],
    desc="Rollwell designs affordable electric cars in Taylor, Texas, built to drive themselves with a steering wheel kept: simple to own, built to be repaired, with free fast charging planned and every design, spec and test published in the open.",
    careers="We're building a team of battery, motor, power electronics, software, safety, body, interior and manufacturing engineers, technicians, mechanics, designers and people who simply love cars. Tell us what you do and how we can reach you.",
    llms="Rollwell is an electric car company based in Taylor, Texas, USA. It is designing a family of affordable, repairable electric cars on one shared platform: Rollwell One (compact hatchback), Rollwell Roam (family crossover wagon) and Rollwell Haul (compact pickup), every one built to drive itself (12 cameras, 5 radars, lidar, two computers, steering wheel kept), plus an open battery pack, an open drive unit, a free fast-charging network and open service information. Everything is in design; no car is built, certified or for sale. Designs, specs and research are public domain (CC0). Websites only, no apps of its own; cars work with the phone apps people already use.")

PRE = '<p class="notice"><b>In design.</b> No Rollwell car is built, crash-tested, certified or for sale yet. We are designing in the open and publishing everything as we go.</p>'

EXTRA_CSS = """<style>
.dz{border-top:1px solid var(--line);padding:56px 0}.dz:first-of-type{border-top:0}
.dz .split{align-items:start}.dz h2{margin-bottom:8px}.tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.dz ul.ticks{grid-template-columns:1fr}.src{font-size:15px;color:var(--mut)}.src a{color:var(--a)}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}.jump a{padding:8px 16px;border-radius:999px;background:var(--soft);text-decoration:none;font-weight:600;font-size:15px}
.tw{overflow-x:auto;margin:0 0 24px;border:1px solid var(--line);border-radius:18px;background:var(--card)}
table.spec{border-collapse:collapse;width:100%;min-width:640px;font-size:16px}table.spec th,table.spec td{padding:12px 16px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
table.spec thead th{background:var(--soft);font-size:14px;letter-spacing:.04em;text-transform:uppercase}table.spec tbody th{font-weight:600;color:var(--mut);width:28%}
table.spec tr:last-child td,table.spec tr:last-child th{border-bottom:0}
.trio{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}@media (max-width:900px){.trio{grid-template-columns:1fr}}
</style>"""


def pg(title, desc, body, path, ld=None):
    out = page(S, title, desc, body, path, ld)
    out = out.replace("</head>", EXTRA_CSS + "</head>", 1)
    foot = ('<footer><span>Rollwell</span><a href="/designs/">Open designs</a><a href="/open-specs/">Open specs</a><a href="/self-driving/library/">Self-driving library</a><a href="/future/">Future</a><a href="/factory/">Factory</a>'
            '<a href="/fair-pay/">Fair pay</a><a href="/careers/">Careers</a><a href="/privacy/">Privacy</a></footer>')
    out = re.sub(r"<footer>.*?</footer>", lambda _: rel(foot, path), out, count=1, flags=re.S)
    return out


def src(*links):
    return '<p class="src">Sources: ' + " · ".join(f'<a href="{u}" rel="noopener">{esc(t)}</a>' for t, u in links) + "</p>"


OUT = os.path.join(ROOT, S["domain"])

# ---------------------------------------------------------------- the cars (one platform, three bodies)
CARS = [
    dict(key="one", name="Rollwell One", kind="Compact hatchback", img="one",
         alt="The Rollwell One, a compact five-door electric hatchback in sage green, parked on a quiet Texas street",
         line="The everyday car. Five doors, five seats, easy to park, easy to own.",
         body="Rollwell One is the car most people need most days: room for five, a big hatch, a tight turning circle and enough range for a week of commuting on one charge. It is the first car we plan to build.",
         ticks=["Five seats, five doors, fold-flat rear seats", "Rear motor, rear-wheel drive", "Full self-driving hardware: cameras, radar and lidar all around, steering wheel kept", "Long-life LFP battery pack", "One charging port that works at most U.S. fast chargers", "Big center screen plus a small driver display", "Real buttons for the things you touch while driving"]),
    dict(key="roam", name="Rollwell Roam", kind="Family crossover wagon", img="roam",
         alt="The Rollwell Roam, a longer electric crossover wagon in deep blue with roof rails, on a Hill Country highway",
         line="The road-trip car. More room, more range, all-wheel drive.",
         body="Rollwell Roam stretches the same platform for families and long trips: a longer roof, a bigger cargo floor, a larger battery and a second motor in front for all-wheel drive.",
         ticks=["Five seats with a large cargo floor, roof rails", "Two motors, all-wheel drive", "Full self-driving hardware, plus side lidars", "Larger LFP pack, same modules as One", "Tow hitch rated for a small trailer or bikes", "Bidirectional charging: power your home in an outage", "Same screens, seats and parts as One wherever possible"]),
    dict(key="haul", name="Rollwell Haul", kind="Compact pickup", img="haul",
         alt="The Rollwell Haul, a compact electric pickup in sand color with tools in its bed at a Texas ranch",
         line="The work truck. A real bed, outlets everywhere, built for jobs.",
         body="Rollwell Haul puts a cab and an open bed on the same platform for trades, farms and weekends. It keeps the small footprint of the original compact pickups, with power outlets in the bed for tools.",
         ticks=["Two seats or a four-door crew cab", "Open bed sized for a sheet of plywood with the tailgate down", "120 V and 240 V outlets in the bed and cab", "Two motors, all-wheel drive", "Full self-driving hardware, with trailer-aware side lidars", "Flatbed and van bodies planned on the same base", "Steel bed liner that can be unbolted and replaced"]),
]

FEATS = [
    ("Built to drive itself", "Twelve cameras, five radars, lidar and two computers on every car, and a steering wheel in every one. Self-driving turns on step by step as it is proven safe."),
    ("Affordable to own", "One platform, three bodies, shared parts, and no paid feature unlocks. Every feature the car has works on day one, for as long as you own it."),
    ("Built to be repaired", "Service manuals, wiring diagrams, parts lists and diagnostics are public for owners and every independent shop. Parts are sold on their own, battery modules included."),
    ("Free fast charging", "We are planning a network of fast chargers that are free to use, with the plug most U.S. chargers now use."),
    ("Screens you already know", "A big center screen with phone integration, so your own maps, music and messages are there the moment you get in."),
    ("No lock-ins", "Open, standard connections throughout: the charging plug, the diagnostics port, the in-car apps and the data your car makes."),
    ("Safety first", "Every car is designed to the U.S. federal safety standards and to earn top independent crash-test ratings before anyone drives one."),
    ("Built in Texas", "Designed and built in Taylor, Texas, with American parts wherever we can find or make them."),
    ("Open, all of it", "Every design, spec, test and source we use is public domain. Anyone can build on it, without asking."),
]


def home():
    fc = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in FEATS)
    tiles = "".join(f'<a class="d" href="/cars/#{c["key"]}">{img(c["img"], c["alt"])}<div class="t"><h3>{esc(c["name"])}</h3><p>{esc(c["kind"])}. {esc(c["line"])}</p></div></a>' for c in CARS)
    body = f"""<section class="hero"><div><span class="eyebrow">Rollwell</span><h1>Electric cars for everyone.</h1>
<p class="lede">We are designing affordable electric cars in Taylor, Texas: simple to own, easy to repair, with free fast charging planned and every design published in the open.</p>
{PRE}<div class="btns"><a class="btn" href="/cars/">See the cars</a><a class="btn ghost" href="/open-specs/">Open specs</a></div></div>
{img("hero", "A sage-green Rollwell One electric hatchback driving down a two-lane Texas road at golden hour", True)}</section>
<section class="sec"><h2>One platform, three cars</h2><p class="sub">Every Rollwell shares the same flat battery floor, motors, electronics, screens and seats. Sharing parts is how we keep cars affordable and repairs simple.</p>
<div class="tiles">{tiles}</div></section>
<section class="sec"><h2>What makes a Rollwell</h2><p class="sub">The car we want to drive ourselves: honest, useful, and still on the road twenty years from now.</p>
<div class="cards">{fc}</div></section>
<section class="sec split"><div>{img("platform", "The bare Rollwell platform: a flat battery floor with motors at each axle and four wheels, in a bright workshop")}</div><div><h2>The platform underneath</h2><p>A flat battery floor with a motor at each axle, the same for every body we build. The battery is made of modules you can test and replace one at a time, and the drive unit is our own open design.</p><a class="btn ghost" href="/platform/">How the platform works</a></div></section>
<section class="sec split flip"><div>{img("sd-hero", "A sage-green Rollwell One on a highway at dusk with a slim sensor bar at the top of its windshield")}</div><div><h2>Built to drive itself</h2><p>Every Rollwell carries cameras, radar and lidar all around, and two independent driving computers. The steering wheel stays, so you can always drive or take over. Self-driving features turn on one at a time, only when proven safe.</p><a class="btn ghost" href="/self-driving/">How self-driving works</a></div></section>
<section class="sec split"><div>{img("charge", "Electric cars charging at a bright, shaded fast-charging plaza beside a Texas highway")}</div><div><h2>Charging that just works</h2><p>Charge at home overnight, and on the road at fast chargers that are free to use. Our cars use the charging plug most of the country has moved to, so most public fast chargers work too.</p><a class="btn ghost" href="/charging/">How charging works</a></div></section>
<section class="sec split flip"><div>{img("repair", "An independent mechanic replacing one battery module in an electric car on a lift in a small neighborhood garage")}</div><div><h2>Fix it anywhere</h2><p>Routine service should never need a dealer. Every manual, diagram, part number and diagnostic code is public, for owners and every independent shop.</p><a class="btn ghost" href="/repair/">How repair works</a></div></section>
<section class="sec split"><div>{img("factory", "A clean, bright electric car assembly line in Texas with workers fitting doors to car bodies")}</div><div><h2>Made in Taylor, Texas</h2><p>We are planning to design, build and test our cars in Taylor, Texas, northeast of Austin, with American-made parts wherever we can find or make them.</p><a class="btn ghost" href="/factory/">Our factory plan</a></div></section>
<section class="sec split flip"><div>{img("future-hero", "Future electric vehicle concepts on one platform in a bright design studio")}</div><div><h2>Where this goes next</h2><p>A two-seat city pod, a self-driving shuttle, a camper, a ranch hauler and robots that plug cars in by themselves: our future concepts, all on the same platform and all open.</p><a class="btn ghost" href="/future/">Future concepts</a></div></section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Everyone at Rollwell works part-time for a guaranteed hourly wage plus a Bitcoin bonus every day, funded by us.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{img("team", "Engineers and designers gathered around a full-size car clay model in a bright Texas design studio")}</div></section>"""
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Rollwell", "url": "https://rollwell.ai/",
          "slogan": "Electric cars for everyone.", "logo": "https://rollwell.ai/img/og.jpg", "description": S["desc"],
          "address": {"@type": "PostalAddress", "addressLocality": "Taylor", "addressRegion": "TX", "addressCountry": "US"}}
    write(os.path.join(OUT, "index.html"), pg("Rollwell | Affordable, repairable electric cars", S["desc"], body, "/", ld))


# ---------------------------------------------------------------- cars
def cars():
    jump = "".join(f'<a href="#{c["key"]}">{esc(c["name"])}</a>' for c in CARS)
    parts = []
    for n, c in enumerate(CARS):
        lis = "".join(f"<li>{esc(x)}</li>" for x in c["ticks"])
        flip = " flip" if n % 2 else ""
        parts.append(f"""<section class="sec split{flip}" id="{c['key']}"><div>{img(c['img'], c['alt'])}</div><div><span class="tag">{esc(c['kind'])}</span><h2>{esc(c['name'])}</h2>
<p><b>{esc(c['line'])}</b></p><p>{esc(c['body'])}</p><ul class="ticks">{lis}</ul><a class="btn ghost" href="/open-specs/#{c['key']}">{esc(c['name'])} specs</a></div></section>""")
    body = f"""<section class="hero"><div><span class="eyebrow">Cars</span><h1 class="sm">Three cars, one platform</h1>
<p class="lede">Rollwell One, Rollwell Roam and Rollwell Haul share one battery floor, one set of motors, one set of electronics and as many parts as we can. You pick the body; the parts underneath are the same.</p>{PRE}
<div class="jump">{jump}</div></div>
{img("lineup", "Three Rollwell electric vehicles side by side: a sage-green compact hatchback, a deep-blue crossover wagon and a sand-colored compact pickup", True)}</section>
{''.join(parts)}
<section class="sec split"><div>{img("cabin", "Inside a Rollwell: a calm cabin with a large center touchscreen, a small driver display, physical climate knobs and light fabric seats")}</div><div><h2>Inside every Rollwell</h2>
<p>A calm cabin with a big center screen and a small display in front of the driver. Phone integration comes standard, so your maps, music and messages appear the moment your phone connects.</p>
<ul class="ticks"><li>Designed for Apple CarPlay and Android Auto, wireless and wired</li><li>Physical buttons and knobs for climate, volume, hazards and wipers</li><li>Washable seat covers that zip off</li><li>USB-C power at every seat</li><li>No subscriptions to unlock features the car already has</li><li>Software updates over the air, with release notes in plain words</li></ul></div></section>
<section class="sec"><h2>Questions</h2>
<details><summary>Can I buy a Rollwell?</summary><p>Not yet. Every car here is in design. A car has to be built, crash-tested and certified before anyone can drive it on public roads, and we will say so plainly when that happens.</p></details>
<details><summary>Which car comes first?</summary><p>Rollwell One. It is the simplest body on the platform and the car most people need most days. Roam and Haul follow on the same base.</p></details>
<details><summary>Will it drive itself?</summary><p>Every Rollwell is built for it: cameras, radar and lidar all around and two driving computers, with a steering wheel and pedals kept. On day one it has strong driver assistance with you watching the road. Self-driving features turn on one at a time as they are proven safe and allowed where you live. <a href="/self-driving/">How self-driving works</a>.</p></details>
<details><summary>Do I need an app?</summary><p>No. Your car works without any app from us. Everything you need is in the car and on this website, and your phone connects through the standard phone integration.</p></details></section>"""
    write(os.path.join(OUT, "cars", "index.html"), pg("Cars | Rollwell", "Rollwell One (compact hatchback), Rollwell Roam (family crossover wagon) and Rollwell Haul (compact pickup): three affordable electric cars on one shared platform.", body, "/cars/"))


# ---------------------------------------------------------------- platform
def platform():
    body = f"""<section class="hero"><div><span class="eyebrow">Platform</span><h1 class="sm">What's under every Rollwell</h1>
<p class="lede">A flat battery floor, a motor at each axle and one set of electronics. Simple parts, standard connections, and every one of them documented in the open.</p>{PRE}
<div class="jump"><a href="#base">Base</a><a href="#pack">Battery pack</a><a href="#drive">Drive unit</a><a href="#brain">Electronics</a><a href="#assist">Self-driving</a><a href="#sim">Simulation</a></div></div>
{img("platform", "The bare Rollwell platform: flat battery floor, motors at each axle, four wheels", True)}</section>
<section class="sec split" id="base"><div>{img("base", "A cutaway drawing-style view of an electric car platform showing the battery floor between the axles")}</div><div><h2>Rollwell Base</h2>
<p>The battery sits flat between the axles, low in the car, which keeps the car steady and opens up the cabin floor. Crash structures at the front, rear and sides protect the pack. Three wheelbases fit three bodies: One, Roam and Haul.</p>
<ul class="ticks"><li>Flat floor, battery between the axles</li><li>Steel and aluminum crash structures around the pack</li><li>Front and rear subframes that bolt on and off</li><li>Three wheelbases from one set of tooling</li></ul></div></section>
<section class="sec">{d_platform()}</section>
<section class="sec split flip" id="pack"><div>{img("pack", "An open electric car battery pack on a workbench showing rows of identical gray modules, cooling plates and orange high-voltage cables")}</div><div><h2>Rollwell Pack</h2>
<p>Our battery uses lithium iron phosphate (LFP) cells: no cobalt or nickel, long life, and a lower risk of fire than many other chemistries. Cells are grouped into identical modules that can be tested and replaced one at a time, so a single bad module never means a whole new battery.</p>
<ul class="ticks"><li>LFP cells, no cobalt or nickel</li><li>Identical, replaceable modules shared by every car</li><li>Liquid cooling and heating for fast charging in Texas heat and northern winters</li><li>Open battery management software; every reading visible to the owner</li><li>A clear health report: how much capacity is left, module by module</li><li>Designed for second life as home storage, then recycling</li></ul>
{src(("IEA Global EV Outlook 2025", "https://www.iea.org/reports/global-ev-outlook-2025"), ("UL 2580", "https://www.shopulstandards.com/ProductDetail.aspx?productId=UL2580"), ("ReCell Center", "https://recellcenter.org/"))}</div></section>
<section class="sec split" id="drive"><div>{img("drive", "A compact electric car drive unit on a stand: motor, inverter and gearbox in one aluminum housing, with the inverter cover off")}</div><div><h2>Rollwell Drive</h2>
<p>Motor, inverter and gearbox in one compact unit. One car gets one at the rear; all-wheel-drive cars get a second at the front. The inverter, gearbox oil and motor bearings are serviceable without replacing the whole unit.</p>
<ul class="ticks"><li>Permanent-magnet motor at the rear, induction motor at the front on dual-motor cars</li><li>Silicon carbide inverter for efficiency</li><li>Single-speed gearbox with a drain plug and fill plug</li><li>Open motor control software</li></ul></div></section>
<section class="sec split flip" id="brain"><div>{img("brain", "A tidy electric car wiring harness and a few labeled control modules laid out on a lab bench")}</div><div><h2>Fewer computers, open wiring</h2>
<p>Instead of dozens of small control boxes, a few zone controllers run the car, linked by a simple network. Fewer parts, less wire, and one wiring diagram anyone can read.</p>
<ul class="ticks"><li>A few zone controllers instead of dozens of modules</li><li>Standard diagnostics port, open fault codes</li><li>Your car's data belongs to you: export it any time</li><li>Built to the automotive functional safety and cybersecurity standards</li></ul>
{src(("ISO 26262", "https://www.iso.org/standard/68383.html"), ("UN Regulation 155", "https://unece.org/transport/documents/2021/03/standards/un-regulation-no-155-cyber-security-and-cyber-security"))}</div></section>
<section class="sec split" id="assist"><div>{img("assist", "A test driver on an empty closed test track in an electric hatchback with a slim sensor bar at the top of the windshield")}</div><div><h2>Built to drive itself</h2>
<p>Every Rollwell carries the full self-driving hardware: 12 cameras, 5 radars, lidar in a slim bar at the top of the windshield, and two independent driving computers. The steering wheel and pedals stay.</p>
<p>On day one the car helps you drive, with adaptive cruise, lane centering, automatic emergency braking and parking help. Self-driving features turn on one at a time, tested in simulation first, then on a closed course, then on public roads with safety drivers. No Rollwell drives itself today.</p><a class="btn ghost" href="/self-driving/">How self-driving works</a>
{src(("NHTSA: automated vehicles", "https://www.nhtsa.gov/vehicle-safety/automated-vehicles-safety"), ("NHTSA: automatic emergency braking rule", "https://www.nhtsa.gov/press-releases/nhtsa-fmvss-127-automatic-emergency-braking-reduce-crashes"))}</div></section>
<section class="sec split flip" id="sim"><div>{img("sim", "Engineers in a bright room reviewing a virtual car driving through a simulated city on large monitors")}</div><div><h2>Built in software first</h2>
<p>Before we cut metal, each car is built and driven in simulation: crash loads, battery heat, range on real Texas roads, and how the driver assistance handles rain, glare and a failed sensor. The best AI models help us design, simulate and test. Physical prototypes then prove what the simulation predicts.</p></div></section>"""
    write(os.path.join(OUT, "platform", "index.html"), pg("Platform | Rollwell", "The Rollwell platform: a flat LFP battery floor with replaceable modules, an open drive unit, zone electronics, full self-driving sensors and simulation-first engineering.", body, "/platform/"))


# ---------------------------------------------------------------- charging
def charging():
    body = f"""<section class="hero"><div><span class="eyebrow">Charging</span><h1 class="sm">Plug in, drive on</h1>
<p class="lede">Most charging happens at home while you sleep. For road trips, we are planning fast chargers that are free to use, and our cars use the plug most of the country's fast chargers now share.</p>{PRE}</div>
{img("charge", "Electric cars charging at a shaded fast-charging plaza beside a Texas highway", True)}</section>
<section class="sec"><h2>Three ways to charge</h2><div class="trio">
<div class="card"><h3>At home</h3><p>Any regular outlet works for a slow top-up. A 240-volt home charger, the kind a dryer plug uses, refills a typical day of driving overnight. Our home charger design is open, so any electrician can install and service it.</p></div>
<div class="card"><h3>On the road, free</h3><p>We are planning Rollwell Charge: ultra-fast chargers along highways and in towns, free to use. Stations are shaded, well lit, open all day and night, with restrooms nearby.</p></div>
<div class="card"><h3>Anywhere else</h3><p>Our cars use the SAE J3400 plug, the standard most U.S. carmakers and charging networks have moved to, so most public fast chargers work too. Adapters cover the rest.</p></div></div>
{src(("SAE J3400", "https://www.sae.org/standards/content/j3400/"), ("U.S. DOE: charging at home", "https://afdc.energy.gov/fuels/electricity-charging-home"), ("U.S. DOE station locator", "https://afdc.energy.gov/stations"))}</section>
<section class="sec">{d_charge()}</section>
<section class="sec split"><div>{img("home-charge", "A wall-mounted home EV charger in a tidy garage plugged into a sage-green hatchback at night")}</div><div><h2>Your car can power your home</h2>
<p>Rollwell Roam and Haul are designed for bidirectional charging. In a storm outage, the car can run the essentials in your home: the fridge, lights, a fan and your phone chargers. Haul has outlets in the bed for tools at a job site.</p>
<ul class="ticks"><li>Power tools and appliances from outlets in the car</li><li>Backup power for your home through an approved transfer switch</li><li>Charging schedules for cheaper overnight power</li></ul></div></section>
<section class="sec split flip"><div>{img("charge-night", "A brightly lit, empty fast-charging station at night with a canopy, benches and a single car charging")}</div><div><h2>Stations people want to stop at</h2>
<p>Charging should feel safe at 2 a.m. and pleasant at noon. Every Rollwell Charge site is planned with a canopy against the Texas sun, bright lights, pull-through spaces for trailers, space for wheelchairs at every charger, and working chargers checked every day.</p>
<p>Federal rules for public chargers ask for high uptime, open payment and open data. We plan to meet them, and to publish each station's uptime openly.</p>
{src(("23 CFR 680: national EV charging standards", "https://www.ecfr.gov/current/title-23/chapter-I/subchapter-G/part-680"), ("NREL charging research", "https://www.nrel.gov/transportation/charging-infrastructure.html"))}</div></section>
<section class="sec"><h2>Questions</h2>
<details><summary>Is charging really free?</summary><p>That is the plan for Rollwell Charge stations. No Rollwell Charge station exists yet; we will publish where each one opens.</p></details>
<details><summary>How long does a fast charge take?</summary><p>Our target is from a low battery to about 80 percent in around half an hour on a fast charger. Real times depend on the charger, the temperature and the battery's state.</p></details>
<details><summary>Can other cars use Rollwell Charge?</summary><p>Yes, that is the plan. Any car with the same plug, or an adapter, should be able to charge.</p></details></section>"""
    write(os.path.join(OUT, "charging", "index.html"), pg("Charging | Rollwell", "How Rollwell cars charge: at home overnight, at free Rollwell Charge fast chargers (planned), and at most public fast chargers through the SAE J3400 plug.", body, "/charging/"))


# ---------------------------------------------------------------- repair
def repair():
    body = f"""<section class="hero"><div><span class="eyebrow">Repair</span><h1 class="sm">Your car, your choice of mechanic</h1>
<p class="lede">Every Rollwell is designed to be serviced by its owner, a friend with the right skills or any independent shop, with the same information and parts we use ourselves.</p>{PRE}</div>
{img("repair", "An independent mechanic replacing a battery module in an electric car on a lift", True)}</section>
<section class="sec"><h2>What's open</h2><div class="cards">
<div class="card"><h3>Service manuals</h3><p>Full step-by-step manuals for every car, free on this website, with torque values, fluids and safety steps.</p></div>
<div class="card"><h3>Wiring diagrams</h3><p>Every connector, wire color and pin, for every car and every year.</p></div>
<div class="card"><h3>Parts catalog</h3><p>Every part with its own number, sold on its own, for older models too. Safe substitutes documented.</p></div>
<div class="card"><h3>Diagnostics</h3><p>Standard diagnostics port, open fault codes and free diagnostic software. No dealer-only unlocks.</p></div>
<div class="card"><h3>Battery modules</h3><p>Replace one module, not the whole pack. Module health is shown in the car and in the diagnostic tool.</p></div>
<div class="card"><h3>Body panels</h3><p>Bolt-on bumpers and fenders, and a parts list for every panel, to keep collision repairs simple.</p></div></div>
{src(("FTC: Nixing the Fix", "https://www.ftc.gov/reports/nixing-fix-ftc-report-congress-repair-restrictions"), ("U.S. Copyright Office: Section 1201 exemptions", "https://www.copyright.gov/1201/"))}</section>
<section class="sec split"><div>{img("parts", "Clearly labeled electric car replacement parts on open shelves in a parts room: brake pads, a drive unit, battery modules, a bumper")}</div><div><h2>Designed for the wrench</h2>
<p>We count how long routine jobs take, in the design stage, and change the design until they are fast: cabin filter in minutes, a 12-volt battery without removing trim, brakes with common tools, the drive unit out in an afternoon.</p>
<ul class="ticks"><li>Common metric fasteners, no special bits</li><li>Wear parts separate from larger assemblies</li><li>Clear labels on every high-voltage part</li><li>Parts for every model kept in stock for years</li></ul></div></section>
<section class="sec split flip"><div>{img("training", "An instructor teaching a small group of mechanics high-voltage safety on an electric car training stand")}</div><div><h2>Safety still comes first</h2>
<p>High-voltage batteries, brakes, steering and airbags need training and the right protective gear. We publish free high-voltage safety training and mark every job in the manual by the skill it needs.</p></div></section>"""
    write(os.path.join(OUT, "repair", "index.html"), pg("Repair | Rollwell", "Rollwell cars are designed to be repaired anywhere: free service manuals, wiring diagrams, parts catalog, open diagnostics and replaceable battery modules.", body, "/repair/"))


# ---------------------------------------------------------------- factory
def factory():
    body = f"""<section class="hero"><div><span class="eyebrow">Factory</span><h1 class="sm">Made in Taylor, Texas</h1>
<p class="lede">Rollwell is based in Taylor, northeast of Austin. We plan to design, build and test our cars there, with American-made parts wherever we can find or make them.</p>{PRE}</div>
{img("factory", "A bright electric car assembly line with workers fitting doors to car bodies", True)}</section>
<section class="sec"><h2>How we plan to build</h2><div class="steps">
<div class="step"><h3>Simulate</h3><p>Every car and every station on the line is built in software first.</p></div>
<div class="step"><h3>Prototype</h3><p>A first battery pack and drive unit on the bench, then a rolling chassis, then a full car.</p></div>
<div class="step"><h3>Test</h3><p>Crash tests, battery abuse tests, heat and cold, and long durability drives.</p></div>
<div class="step"><h3>Certify</h3><p>Federal safety standards, emissions and efficiency certification, and independent crash ratings.</p></div>
<div class="step"><h3>Build small</h3><p>A small line first, so we learn before we grow.</p></div>
<div class="step"><h3>Grow</h3><p>More bodies on the same platform, the same line and the same parts.</p></div></div>{d_factory()}</section>
<section class="sec split"><div><h2>What "Made in USA" means</h2>
<p>The U.S. Federal Trade Commission says a product can be called "Made in USA" only when all or virtually all of it is made here. Most cars today have many parts made in other countries, and every new car sold in the U.S. carries a label showing how much of it is American-made.</p>
<p>Our goal is a car we can honestly call Made in USA. Until we get there, we will show our parts content openly and claim only what is true.</p>
{src(("FTC: Made in USA standard", "https://www.ftc.gov/business-guidance/resources/complying-made-usa-standard"), ("NHTSA: American Automobile Labeling Act", "https://www.nhtsa.gov/part-583-american-automobile-labeling-act-reports"))}</div>{img("taylor", "A wide view of a clean modern factory building under a big blue sky on the Texas prairie")}</section>
<section class="sec split flip"><div>{img("team", "Engineers and designers around a full-size car clay model in a bright design studio")}</div><div><h2>Before the first car</h2>
<p>A car must meet the Federal Motor Vehicle Safety Standards before it can be sold, and must be certified for efficiency by the EPA. We design to those rules from the first sketch, and we aim for top independent crash-test ratings as well.</p>
{src(("NHTSA: FMVSS", "https://www.nhtsa.gov/laws-regulations/fmvss"), ("NHTSA: New Car Assessment Program", "https://www.nhtsa.gov/ratings"), ("IIHS ratings", "https://www.iihs.org/ratings"), ("EPA vehicle certification", "https://www.epa.gov/ve-certification"))}</div></section>"""
    write(os.path.join(OUT, "factory", "index.html"), pg("Factory | Rollwell", "Rollwell plans to design, build and test its electric cars in Taylor, Texas, with American-made parts wherever possible and honest Made in USA claims.", body, "/factory/"))


# ---------------------------------------------------------------- open designs
DESIGNS = [
    ("base", "platform", "Rollwell Base", "Shared platform", [
        "Flat battery floor between the axles; front and rear bolt-on subframes.",
        "Three wheelbases (One, Roam, Haul) from one set of stamping and casting tooling.",
        "Front and rear crush zones, side sills that carry side-impact loads around the pack.",
        "Steel for crash rails, aluminum for subframes and closures where it saves weight and cost.",
        "Every fastener and joint documented with torque values and repair procedures."],
     "Test plan: crash simulation to FMVSS 208, 214 and 301 and to independent rating protocols; then physical sled and full-vehicle crash tests; durability on rough-road courses.",
     [("NHTSA: FMVSS", "https://www.nhtsa.gov/laws-regulations/fmvss"), ("IIHS test protocols", "https://www.iihs.org/ratings/about-our-tests")]),
    ("pack", "pack", "Rollwell Pack", "Battery", [
        "Lithium iron phosphate (LFP) prismatic cells, no cobalt or nickel.",
        "Identical modules shared by every car; small pack for One, large pack for Roam and Haul.",
        "Each module removable on its own, with its own sensing board and a documented swap procedure.",
        "Liquid cooling plate under the modules; heater for cold-weather fast charging.",
        "Fuse, contactors and a manual service disconnect, all labeled and reachable.",
        "Open battery management software; per-module health report for the owner and any shop.",
        "Second life: retired modules reused as home or station storage, then recycled."],
     "Test plan: cell and module abuse tests, thermal propagation tests, pack tests to UL 2580 and the federal battery safety rules; cycle-life testing in heat and cold.",
     [("UL 2580", "https://www.shopulstandards.com/ProductDetail.aspx?productId=UL2580"), ("NHTSA: FMVSS 305", "https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-571/subpart-B/section-571.305"), ("ReCell Center", "https://recellcenter.org/")]),
    ("drive", "drive", "Rollwell Drive", "Motor, inverter, gearbox", [
        "Rear: permanent-magnet motor. Front (all-wheel drive): induction motor that freewheels when not needed.",
        "Silicon carbide inverter in its own serviceable housing.",
        "Single-speed reduction gearbox with drain and fill plugs.",
        "One drive unit design across all three cars.",
        "Open motor-control firmware with documented parameters."],
     "Test plan: dynamometer efficiency maps, thermal limits, noise and vibration, end-of-line tests, and long durability cycles.",
     [("U.S. DOE: electric drive technologies", "https://www.energy.gov/eere/vehicles/electric-drive-systems-research"), ("IEA Global EV Outlook 2025", "https://www.iea.org/reports/global-ev-outlook-2025")]),
    ("charge", "charge", "Rollwell Charge", "Charging", [
        "SAE J3400 inlet on every car.",
        "Onboard charger for home AC charging; bidirectional on Roam and Haul.",
        "Open home charger design any electrician can install and service.",
        "Fast-charging stations: canopy, lighting, pull-through bays for trailers, accessible spaces, daily checks.",
        "Open station data: location, live availability and uptime, published for anyone."],
     "Test plan: charge-curve tests across temperatures, interoperability tests with public chargers, and published station uptime.",
     [("SAE J3400", "https://www.sae.org/standards/content/j3400/"), ("23 CFR 680", "https://www.ecfr.gov/current/title-23/chapter-I/subchapter-G/part-680")]),
    ("cabin", "cabin", "Cabin and screens", "Inside", [
        "Large center touchscreen and a small driver display.",
        "Designed for Apple CarPlay and Android Auto, wireless and wired.",
        "Physical controls for climate, volume, hazards, wipers and lights.",
        "Zip-off washable seat covers; replaceable trim clips.",
        "No paid feature unlocks and no required subscriptions."],
     "Test plan: driver distraction testing against federal guidelines; glare, heat and durability tests on screens and controls.",
     [("NHTSA driver distraction guidelines", "https://www.nhtsa.gov/risky-driving/distracted-driving")]),
    ("assist", "sensor-bar", "Self-driving system", "Autonomy", [
        "12 cameras, 5 radars (imaging radar in front), 1 to 3 lidars, driver camera, GNSS and IMU.",
        "Two independent driving computers with separate power; either can stop the car safely.",
        "Steering wheel and pedals kept in every car; a firm touch always hands control back.",
        "Day one: automatic emergency braking, adaptive cruise, lane centering, parking help.",
        "Then self-driving step by step: highways first, then mapped city areas, only when proven safe.",
        "Open software, open safety case, open test scenarios and results."],
     "Test plan: simulation of billions of miles of scenarios including sensor failures, closed-course tests under a reviewed safety plan, and the federal automatic emergency braking requirements.",
     [("NHTSA: automated vehicles", "https://www.nhtsa.gov/vehicle-safety/automated-vehicles-safety"), ("openpilot (open driver assistance)", "https://github.com/commaai/openpilot"), ("Autoware (open self-driving software)", "https://github.com/autowarefoundation/autoware"), ("Our self-driving library", "/self-driving/library/")]),
]


def designs():
    jump = "".join(f'<a href="#{k}">{esc(t)}</a>' for k, _, t, _, _, _, _ in DESIGNS)
    parts = []
    for n, (k, im, title, who, specs, test, links) in enumerate(DESIGNS):
        lis = "".join(f"<li>{esc(x)}</li>" for x in specs)
        flip = " flip" if n % 2 else ""
        parts.append(f"""<section class="dz" id="{k}"><div class="split{flip}"><div>{img(im, title)}</div><div><span class="tag">{esc(who)}</span><h2>{esc(title)}</h2>
<ul class="ticks">{lis}</ul><p>{esc(test)}</p>{src(*links)}</div></div></section>""")
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Open designs</span><h1 class="sm">Every design, in the open</h1>
<p class="lede">These are the designs we are working on, written so an engineer, a mechanic or a small workshop anywhere can understand them, build on them and improve them. They are public domain: no license, no permission, no fee.</p>
<p class="notice"><b>Designs, not cars.</b> Nothing here has been built, crash-tested or certified. Anyone building a vehicle must meet the safety and emissions rules where they are.</p>
<div class="jump">{jump}</div></div></section>
{''.join(parts)}
<section class="sec"><h2>Build on it</h2><p class="sub">Drawings, specs, test results and code will be posted here as each design matures. Use them, change them and share what you learn. Our designs and summaries are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>).</p><div class="btns"><a class="btn" href="/open-specs/">Open specs</a><a class="btn ghost" href="/research/">Research</a></div></section>"""
    write(os.path.join(OUT, "designs", "index.html"), pg("Open designs | Rollwell", "Rollwell's open designs: the shared platform, LFP battery pack, drive unit, charging, cabin and self-driving system. Public domain.", body, "/designs/"))


# ---------------------------------------------------------------- open specs (target specs; JSON download)
SPEC = {
    "status": "Design targets only. No Rollwell car has been built or tested; every number may change.",
    "license": "CC0 1.0 (public domain)",
    "company": {"name": "Rollwell", "based": "Taylor, Texas, USA"},
    "platform": {
        "battery_chemistry": "LFP (lithium iron phosphate), no cobalt or nickel",
        "battery_layout": "Identical replaceable modules in a flat floor pack",
        "charging_inlet": "SAE J3400",
        "fast_charge_target": "10 to 80 percent in about 30 minutes",
        "home_charging": "120 V outlet or 240 V home charger; open home charger design",
        "drive_units": "Rear permanent-magnet motor; front induction motor on all-wheel-drive cars",
        "inverter": "Silicon carbide",
        "electronics": "Zone controllers; standard diagnostics port; open fault codes",
        "software": "Open; over-the-air updates with plain-language release notes",
        "phone_integration": "Designed for Apple CarPlay and Android Auto",
        "subscriptions": "None required; no paid feature unlocks",
    },
    "cars": {
        "one": {"name": "Rollwell One", "body": "Compact five-door hatchback", "seats": 5, "drive": "Rear-wheel drive, one motor",
                "battery": "Standard pack", "range_target_miles": 250, "length_target_in": 165, "turning_circle_target_ft": 35,
                "cargo": "Hatch with fold-flat rear seats", "bidirectional": "Outlets in cabin"},
        "roam": {"name": "Rollwell Roam", "body": "Crossover wagon with roof rails", "seats": 5, "drive": "All-wheel drive, two motors",
                 "battery": "Large pack", "range_target_miles": 320, "length_target_in": 185, "towing": "Small trailer or bike rack hitch",
                 "cargo": "Long cargo floor", "bidirectional": "Home backup through an approved transfer switch"},
        "haul": {"name": "Rollwell Haul", "body": "Compact pickup, regular or crew cab; flatbed and van planned", "seats": "2 or 5",
                 "drive": "All-wheel drive, two motors", "battery": "Large pack", "range_target_miles": 280, "length_target_in": 195,
                 "bed": "Fits a 4 x 8 ft sheet with the tailgate down", "outlets": "120 V and 240 V in bed and cab",
                 "bidirectional": "Home backup through an approved transfer switch"},
    },
    "self_driving": {
        "status": "Hardware on every car; features turn on step by step only when proven safe and legal",
        "steering_wheel_and_pedals": "Kept in every car",
        "cameras": "12 (8 driving, 4 close-range surround), heated and washed",
        "radar": "5 (1 long-range imaging radar in front, 4 corner radars)",
        "lidar": "1 long-range forward lidar in the windshield sensor bar; Roam and Haul add 2 short-range side lidars",
        "driver_monitoring": "Infrared driver camera; images never leave the car",
        "positioning": "Dual-band GNSS, IMU and wheel speeds",
        "computers": "2 independent driving computers with separate power",
        "day_one": "SAE level 2 driver assistance (driver watches the road)",
        "goal": "SAE level 3 on highways, level 4 in mapped areas, step by step",
        "data": "Clip sharing off unless the owner turns it on; faces and plates blurred",
    },
    "safety": ["FMVSS (all applicable)", "Automatic emergency braking", "Adaptive cruise and lane centering", "Driver monitoring",
               "Target: top NCAP and IIHS ratings", "ISO 26262 functional safety", "ISO 21448 (SOTIF)", "UL 4600 safety case for self-driving", "UN R155 cybersecurity"],
    "repair": ["Free service manuals", "Wiring diagrams", "Parts catalog with every part sold separately",
               "Open diagnostics", "Battery modules replaceable one at a time", "Bolt-on bumpers and fenders"],
}

ROWS = [
    ("Body", "body"), ("Seats", "seats"), ("Drive", "drive"), ("Battery", "battery"), ("Range target", "range_target_miles"),
    ("Length target", "length_target_in"),
]


def specs():
    c = SPEC["cars"]
    def fmt(k, v):
        if k == "range_target_miles": return f"About {v} miles (EPA estimate target)"
        if k == "length_target_in": return f"About {v} in"
        return str(v)
    head = "<tr><th></th>" + "".join(f'<th scope="col">{esc(c[k]["name"])}</th>' for k in ("one", "roam", "haul")) + "</tr>"
    rows = "".join(f'<tr><th scope="row">{esc(lbl)}</th>' + "".join(f"<td>{esc(fmt(key, c[k].get(key, '')))}</td>" for k in ("one", "roam", "haul")) + "</tr>" for lbl, key in ROWS)
    extra = {"one": [("Turning circle target", f"About {c['one']['turning_circle_target_ft']} ft"), ("Cargo", c["one"]["cargo"]), ("Power out", c["one"]["bidirectional"])],
             "roam": [("Cargo", c["roam"]["cargo"]), ("Towing", c["roam"]["towing"]), ("Power out", c["roam"]["bidirectional"])],
             "haul": [("Bed", c["haul"]["bed"]), ("Outlets", c["haul"]["outlets"]), ("Power out", c["haul"]["bidirectional"])]}
    per = "".join(f'<div class="card" id="{k}"><h3>{esc(c[k]["name"])}</h3><table class="spec" style="min-width:0">' + "".join(f'<tr><th scope="row">{esc(a)}</th><td>{esc(b)}</td></tr>' for a, b in extra[k]) + "</table></div>" for k in ("one", "roam", "haul"))
    sd = "".join(f'<tr><th scope="row">{esc(k.replace("_", " ").capitalize())}</th><td>{esc(v)}</td></tr>' for k, v in SPEC["self_driving"].items())
    plat = "".join(f'<tr><th scope="row">{esc(k.replace("_", " ").capitalize())}</th><td>{esc(v)}</td></tr>' for k, v in SPEC["platform"].items())
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Open specs</span><h1 class="sm">Every spec, in the open</h1>
<p class="lede">Our design targets for every Rollwell, in plain words and as a file anyone can download and use. Public domain, no permission needed.</p>
<p class="notice"><b>Targets, not results.</b> No Rollwell has been built or tested yet. Every number here is a goal and may change. We will publish measured results next to each target as testing begins.</p>
<div class="btns"><a class="btn" href="/rollwell-spec.json" download>Download specs (JSON)</a><a class="btn ghost" href="/designs/">Open designs</a></div></div></section>
<section class="sec"><h2>The three cars</h2><div class="tw"><table class="spec"><thead>{head}</thead><tbody>{rows}</tbody></table></div>
<div class="trio">{per}</div></section>
<section class="sec"><h2>Shared platform</h2><div class="tw"><table class="spec"><tbody>{plat}</tbody></table></div></section>
<section class="sec" id="self-driving"><h2>Self-driving hardware</h2><div class="tw"><table class="spec"><tbody>{sd}</tbody></table></div></section>
<section class="sec"><h2>Safety and repair</h2><div class="cards"><div class="card"><h3>Safety</h3><ul class="ticks" style="grid-template-columns:1fr;margin:8px 0 0">{''.join(f'<li>{esc(x)}</li>' for x in SPEC['safety'])}</ul></div>
<div class="card"><h3>Repair</h3><ul class="ticks" style="grid-template-columns:1fr;margin:8px 0 0">{''.join(f'<li>{esc(x)}</li>' for x in SPEC['repair'])}</ul></div></div>
<p class="src">Our specs and summaries are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>).</p></section>"""
    write(os.path.join(OUT, "open-specs", "index.html"), pg("Open specs | Rollwell", "Open design targets for Rollwell One, Rollwell Roam and Rollwell Haul the shared Rollwell platform and its self-driving hardware, with a public-domain JSON download.", body, "/open-specs/"))
    write(os.path.join(OUT, "rollwell-spec.json"), json.dumps(SPEC, indent=2) + "\n")


# ---------------------------------------------------------------- shared pages
ALLP = ["/", "/cars/", "/platform/", "/charging/", "/repair/", "/factory/", "/designs/", "/open-specs/", "/self-driving/", "/self-driving/library/", "/future/", "/fair-pay/", "/careers/", "/privacy/"]


def shared():
    write(os.path.join(OUT, "fair-pay", "index.html"), pg("Fair pay and Bitcoin bonuses | Rollwell", "How Rollwell pays its team: part-time roles, a guaranteed wage, daily Bitcoin bonuses, no tipping, and plain-language Bitcoin education.", fair_pay(S), "/fair-pay/"))
    write(os.path.join(OUT, "careers", "index.html"), pg("Careers | Rollwell", "Careers at Rollwell. Join our team building affordable, repairable electric cars in Taylor, Texas.", careers(S), "/careers/"))
    write(os.path.join(OUT, "careers", "careers.js"), CAREERS_JS)
    open(os.path.join(OUT, "careers", "index.html"), "a").write('<script src="careers.js" defer></script>\n')
    priv = """<section class="priv"><h1 class="sm">Privacy</h1><p>Rollwell keeps this site simple. We use no cookies, no ads and no tracking scripts, and we never sell information.</p>
<h2>Visitor count</h2><p>The home page shows a simple visitor count. It stores a running total and a number in your own browser, nothing about who you are.</p>
<h2>What you send us</h2><p>If you send a careers request, we keep only what you write, and use it only to reply.</p>
<h2>Your car's data</h2><p>When Rollwell cars exist, the data a car makes will belong to its owner, who can see it, export it and switch off anything that isn't needed for safety.</p>
<h2>Sign-in</h2><p>This site has no accounts. Any sign-in we add later will use BioLock only: your fingerprint or face, with no passwords.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></section>"""
    write(os.path.join(OUT, "privacy", "index.html"), pg("Privacy | Rollwell", "How Rollwell handles privacy.", priv, "/privacy/"))
    nf = '<section class="hero" style="grid-template-columns:1fr"><div><h1 class="sm">Page not found</h1><p class="lede">That page doesn’t exist.</p><a class="btn" href="/">Go home</a></div></section>'
    write(os.path.join(OUT, "404.html"), pg("Not found | Rollwell", S["desc"], nf, "/404"))
    write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\nSitemap: https://rollwell.ai/sitemap.xml\n")
    write(os.path.join(OUT, "sitemap.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://rollwell.ai{p}</loc></url>" for p in ALLP + ["/research/"]) + "</urlset>\n")
    write(os.path.join(OUT, "llms.txt"), f"# Rollwell\n\n> {S['llms']}\n\n" + "".join(f"- https://rollwell.ai{p}\n" for p in ALLP + ["/research/", "/rollwell-spec.json"]))


if __name__ == "__main__":
    exec(open(os.path.join(HERE, "rollwell_sd.py")).read())
    home(); cars(); platform(); charging(); repair(); factory(); designs(); specs(); selfdriving(); library(); future(); shared()
    print("built rollwell.ai")
    import subprocess as _sp, sys as _sys, pathlib as _pl
    _sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
