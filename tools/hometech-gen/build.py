"""Home technology brand site (name pending; Swapwell): the home hardware we design and make.
All-in-one electric pool system (pump + heat-pump heater), an open home hub, and other home tech. Solar panels and home batteries moved to Sunlaid (tools/hometech-gen/sunlaid_parts.py) 2026-12-02.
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
SYSTEM_SVG = """<div class="diagram"><svg viewBox="0 0 960 360" role="img" aria-labelledby="sysT"><title id="sysT">How the home hub connects the pool system, water heater, EV charger, any solar or battery, and the home</title>
<g fill="none" stroke="currentColor" stroke-width="2">
<rect x="30" y="40" width="210" height="90" rx="16"/><rect x="380" y="135" width="200" height="90" rx="16" stroke="var(--a)" stroke-width="3"/>
<rect x="730" y="30" width="200" height="80" rx="16"/><rect x="730" y="140" width="200" height="80" rx="16"/><rect x="730" y="250" width="200" height="80" rx="16"/>
<rect x="30" y="230" width="210" height="90" rx="16"/>
<path d="M240 85h70v95h70"/><path d="M240 275h70v-60h70"/><path d="M580 165h70v-95h80"/><path d="M580 180h150"/><path d="M580 195h70v95h80"/></g>
<g fill="var(--a)"><circle cx="380" cy="180" r="5"/><circle cx="730" cy="70" r="5"/><circle cx="730" cy="180" r="5"/><circle cx="730" cy="290" r="5"/></g>
<text x="50" y="78">Your power</text><text class="m" x="50" y="100">grid, plus any solar</text><text class="m" x="50" y="118">or battery you already have</text>
<text x="400" y="173">Home hub</text><text class="m" x="400" y="195">one open controller</text><text class="m" x="400" y="212">no cloud required</text>
<text x="50" y="268">Weather and rates</text><text class="m" x="50" y="290">storm warnings and</text><text class="m" x="50" y="308">cheaper hours, if offered</text>
<text x="750" y="65">Pool system</text><text class="m" x="750" y="88">pump, heater, filter</text>
<text x="750" y="175">Water heater</text><text class="m" x="750" y="198">heats when power is cheap</text>
<text x="750" y="285">EV charger</text><text class="m" x="750" y="308">charges on your schedule</text>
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

SRC_LOCK = [
 ("Introducing Aliro 1.0: a unified standard for the access control ecosystem", "Connectivity Standards Alliance", "https://csa-iot.org/newsroom/introducing-aliro-1-0-a-unified-standard-to-transform-the-access-control-ecosystem/",
  "The new shared standard, released in 2026, that lets a phone or watch wallet key open locks from many makers over NFC, Bluetooth and ultra-wideband. Our lock is designed to support it from day one."),
 ("CSA Aliro 1.0: standardized access control between mobile device and door lock", "Samsung Research", "https://research.samsung.com/blog/CSA-Aliro-1-0-Standardized-Access-Control-between-Mobile-Device-and-Door-Lock",
  "An engineer's walk-through of how Aliro works inside: how the phone and lock prove who they are to each other, and how keys are shared."),
 ("Aliro 1.0 is out: here's everything integrators need to know", "CE Pro", "https://www.cepro.com/news/what-is-aliro-everything-you-need-to-know/625600/",
  "A plain summary of what Aliro does and does not cover yet, and which phone makers and lock makers back it."),
 ("Aliro is tackling one of the smart home's dumbest problems", "PCWorld", "https://www.pcworld.com/article/3048547/aliro-is-tackling-one-of-the-smartest-homes-dumbest-problems.html",
  "Why every lock brand needing its own app has held smart locks back, and how a shared standard fixes it. It is the same reason our lock needs no app at all."),
 ("Nuki Smart Lock and Keypad 2 NFC review", "MacRumors", "https://www.macrumors.com/review/nuki-keypad-2-nfc/",
  "A hands-on review of one of the first Aliro-ready products. It shows phone-tap unlocking already works today with wallet keys."),
 ("Aqara U400 review: HomeKit's futuristic smart lock has arrived", "9to5Mac", "https://9to5mac.com/2026/04/20/aqara-u400-review-homekits-futuristic-smart-lock-has-arrived/",
  "A review of a lock that unlocks hands-free as you walk up, using ultra-wideband. It shows what good, fast phone unlocking feels like."),
 ("Physical badge access meets BioLock keys: a technical guide", "Corbado", "https://corbado.com/blog/physical-badge-access-passkeys",
  "Explains how BioLock keys (the FIDO2 sign-in standard) can be used to open doors, and the real limits today. Phones do not yet act as tap-to-open BioLock key cards on their own, so our design uses the phone's normal BioLock key prompt instead."),
 ("Device-bound vs. synced credentials", "SciTePress (academic paper)", "https://scitepress.org/publishedPapers/2025/133806/pdf/index.html",
  "Compares BioLock keys that stay on one device with BioLock keys that sync across a person's devices, and the security trade-offs of each. It shaped how our hub decides which BioLock keys to trust for a door."),
 ("No key, no problem: vulnerabilities in Master Lock smart locks", "USENIX WOOT 2025", "https://www.usenix.org/conference/woot25/presentation/diao",
  "Researchers found ways into popular smart locks through weak app and cloud design. It is why our lock has no cloud account and no lock-maker app."),
 ("NFCGate: opening the door for NFC security research with a smartphone", "TU Darmstadt (arXiv)", "https://arxiv.org/pdf/2008.03913",
  "Shows how tap-to-open systems can be attacked by relaying the radio signal. Our lock checks distance and timing and asks the phone owner to confirm with their face or fingerprint."),
]

SRC_BOLT = [
 ("ANSI/BHMA A156.40 Residential Deadbolts", "Builders Hardware Manufacturers Association", "https://buildershardware.com/ANSI-BHMA-Standards/Hardware-Highlights/A15640-2025-Residential-Deadbolts",
  "The U.S. standard that grades home deadbolts for strength, wear and security, including how far the bolt must reach into the frame. Our bolt and its sensor tip are designed to meet the top grade."),
 ("Door lock grades explained", "IPVM", "https://ipvm.com/reports/door-lock-quality-ratings-explained",
  "A plain guide to what Grade 1, 2 and 3 mean for locks and why bolt throw and strength matter. It is why we start from a Grade 1 deadbolt body."),
 ("Using Intelligent Auto-Lock with DoorSense", "August Home", "https://support.august.com/en_us/intelligent-auto-lock-with-doorsensetm-S1mg1DI1A_f.md",
  "How one of the first smart locks uses a magnet and sensor to know the door is shut before auto-locking. It proves the idea works; we move the sensor into the bolt tip so it also checks alignment."),
 ("How you'll benefit from the new Nuki door sensor", "Nuki", "https://nuki.io/nl/blog-nl/how-youll-benefit-from-the-new-nuki-door-sensor/",
  "Explains door-open, door-closed and left-open alerts in a shipping smart lock. Most such sensors sit on the frame as a separate piece; ours is built into the bolt and strike."),
 ("Tedee door sensor", "Tedee", "https://tedee.com/product-info/door-sensor/",
  "Another frame-mounted door sensor that tells a smart lock when the door is shut. Useful for comparing size, battery life and how owners install them."),
 ("Hall-effect sensors for position sensing (application note)", "Texas Instruments", "https://ti.com/lit/SBOA196",
  "How a tiny Hall-effect sensor and a magnet measure position without touching, using very little power. This is the sensor type in our bolt tip."),
 ("Low-power magnetic sensing for door and window position", "Texas Instruments", "https://ti.com/lit/SLYA057",
  "Design guidance for battery-powered door and window sensors using magnets. It shaped our sensor's power budget so it can check the door many times a day on batteries."),
 ("Matter Door Lock cluster: door state", "Matter specification (Google Home developer reference)", "https://developers.home.google.com/reference/kotlin/com/google/home/matter/standard/DoorLockTrait.DoorStateEnum",
  "The shared smart home standard already has states for door open, door closed, door jammed and door ajar. Our lock reports exactly these, so any Matter app understands it."),
]

BOLT_SVG = """<div class="diagram"><svg viewBox="0 0 960 400" role="img" aria-labelledby="bsT"><title id="bsT">Top view of the deadbolt tip sensor lining up with the magnet in the strike plate</title>
<g fill="none" stroke="currentColor" stroke-width="2">
<rect x="40" y="120" width="320" height="160" rx="14"/>
<rect x="360" y="170" width="200" height="60" rx="8" fill="var(--soft)"/>
<rect x="520" y="180" width="30" height="40" rx="4" fill="var(--a)" stroke="none"/>
<rect x="600" y="90" width="40" height="220" rx="4"/>
<rect x="640" y="160" width="120" height="80" rx="6" stroke-dasharray="6 5"/>
<rect x="645" y="185" width="18" height="30" rx="3" fill="currentColor" stroke="none"/>
<path d="M560 200h40" stroke="var(--a)" stroke-width="3" stroke-dasharray="4 4"/></g>
<g fill="none" stroke="currentColor" stroke-width="1.2"><path d="M535 180v-84h-25"/><path d="M654 185v-95h120"/><path d="M460 230v70"/><path d="M700 240v60"/></g>
<text x="60" y="150">Lock body</text><text class="m" x="60" y="170">motor, gears, secure chip</text>
<text x="300" y="88">Bolt-tip sensor</text><text class="m" x="300" y="106">Hall-effect, sealed in the tip</text>
<text x="780" y="86">Strike magnet</text><text class="m" x="780" y="104">set in the strike plate</text>
<text x="400" y="318">Stainless deadbolt</text><text class="m" x="400" y="336">1 inch throw</text>
<text x="660" y="318">Strike hole</text><text class="m" x="660" y="336">the bolt must line up with it</text>
<text x="40" y="380" class="m">Strong, centered signal = door shut and lined up, so the bolt throws. Weak or off-center = door open or shifted, so it stays put and alerts you.</text>
</svg></div>"""

SRC_CARD = [
 ("MIFARE DESFire EV3: high-security contactless IC", "NXP Semiconductors", "https://www.nxp.com/products/MF3DHx3",
  "The secure NFC card chip our cards and fobs use. It proves itself with strong AES encryption and secure messaging, so it cannot be copied the way old cards can."),
 ("Secure credentials with MIFARE DESFire EV3", "Verkada", "https://verkada.com/blog/secure-credentials-with-verkada-mifare-desfire-ev3",
  "A plain explanation of why access control systems are moving to DESFire EV3 cards and what makes them hard to clone."),
 ("HID: stop selling cracked 125 kHz credentials", "IPVM", "https://ipvm.com/reports/hid-125",
  "Shows that the old 125 kHz proximity cards still common in buildings can be read and copied in seconds. Our lock will not accept them."),
 ("RFID proximity cloning attacks", "Black Hills Information Security", "https://www.blackhillsinfosec.com/rfid-proximity-cloning-attacks/",
  "Security testers show how they copy badges from a short distance. It is why every card tap on our lock is a fresh encrypted challenge, not a fixed number."),
 ("How secure is your security badge?", "Krebs on Security", "https://krebsonsecurity.com/2014/08/how-secure-is-your-security-badge/",
  "An early, widely read look at how easily cheap badges are cloned, and how slowly the industry moved to secure cards."),
]

SRC_OPEN = [
 ("BioLock keys", "FIDO Alliance", "https://fidoalliance.org/passkeys/",
  "The open, industry-wide BioLock key standard. BioLock keys belong to no single company: any phone, computer or security key that follows FIDO can open our lock."),
 ("Web Authentication (WebAuthn) Level 3", "W3C", "https://www.w3.org/TR/webauthn-3/",
  "The public web standard for BioLock keys. Our hub's invite and sign-in pages use it, so they work in any modern browser on any phone."),
 ("Client to Authenticator Protocol (CTAP 2.2)", "FIDO Alliance", "https://fidoalliance.org/specifications/",
  "The open protocol a phone or key fob uses to talk to a BioLock key device over NFC or Bluetooth. The lock speaks it directly."),
 ("OpenSK: open-source security key firmware", "Google (Apache 2.0)", "https://github.com/google/OpenSK",
  "Open firmware written in Rust that implements FIDO2. A proven open base we can study and build our lock's BioLock key code on, with no closed parts."),
 ("libfido2", "Yubico (BSD)", "https://github.com/Yubico/libfido2",
  "An open library for talking to FIDO2 keys. We use it on the hub and in our test bench to check every BioLock key path."),
 ("FIDO Certified program", "FIDO Alliance", "https://fidoalliance.org/certification/",
  "Independent testing that proves a device follows the FIDO standard. We plan to certify the lock's BioLock key and NFC key paths."),
 ("Matter", "Connectivity Standards Alliance", "https://csa-iot.org/all-solutions/matter/",
  "The open smart-home standard. Our lock is a Matter door lock, so the hub, or any Matter controller you already own, can run it with no cloud."),
 ("Aliro", "Connectivity Standards Alliance", "https://csa-iot.org/all-solutions/aliro/",
  "The open standard for phone and wallet door keys, written by many companies together. We add it as an option so wallet keys work without tying the lock to any one phone maker."),
 ("Thread", "Thread Group", "https://www.threadgroup.org/",
  "The low-power mesh radio Matter runs on. It keeps the battery lasting months and keeps the lock off your Wi-Fi and the internet."),
 ("47 CFR Part 15: radio frequency devices", "U.S. FCC (eCFR)", "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15",
  "The U.S. rules every radio product must pass before sale. The lock has Thread, Bluetooth and NFC radios, so it must be tested and authorized."),
 ("ISO/IEC 30107-3: presentation attack detection testing", "ISO", "https://www.iso.org/standard/79520.html",
  "The international method for testing whether a face system can be fooled by photos, screens or masks. Face Unlock must pass it in an outside lab."),
 ("Face Recognition Technology Evaluation (FRTE)", "NIST", "https://pages.nist.gov/frvt/",
  "Ongoing public U.S. government testing of face matching accuracy, including across ages and skin tones. We will pick and tune our matching model against it."),
 ("UL 437: key locks", "UL Standards & Engagement", "https://standardscatalog.ul.com/standards/en/standard_437",
  "The high-security lock standard for picking, drilling and forcing resistance. Our goal for the mechanical deadbolt and key cylinder."),
 ("ANSI/BHMA A156.40 residential deadbolts", "Builders Hardware Manufacturers Association", "https://www.buildershardware.com/",
  "The residential deadbolt grades for strength, cycles and finish. We target Grade A (AAA where we can) and the commercial Grade 1 bolt strength."),
 ("UL 294: access control system units", "UL Standards & Engagement", "https://standardscatalog.ul.com/standards/en/standard_294",
  "The safety and performance standard for electronic access control. It covers the reader, controller and power parts of the lock."),
 ("IEC 62368-1 and UN 38.3: safety and battery shipping", "IEC / United Nations", "https://unece.org/transport/dangerous-goods",
  "The electrical product safety standard, and the test every lithium battery pack must pass before it can ship. Both apply to our swappable packs and dock."),
]

# ---------- pages ----------
def build(s, out, page, img, esc, write, os):
    N = s["name"]
    paths = []
    tiles = f"""<div class="tiles">
<a class="d" href="/lock/">{img("c-lock-hero", f"The {N} Lock on a front door")}<div class="t"><h3>Smart Lock</h3><p>One of our first products. Face Unlock opens it as you walk up, and it locks itself when you leave. Share access without handing out codes.</p></div></a>
<a class="d" href="/pool/">{img("tech-pool-core", f"The {N} all-in-one pool system beside a pool")}<div class="t"><h3>Pool system</h3><p>Pump, electric heater, filter and sanitizer in one quiet cabinet.</p></div></a>
<a class="d" href="/hub/">{img("c-hub", f"The {N} home hub on a wall")}<div class="t"><h3>Home hub</h3><p>One small, open controller that runs your equipment at home, with no cloud.</p></div></a>
<a class="d" href="/concepts/">{img("c-waterheater", "A heat-pump water heater concept")}<div class="t"><h3>What comes next</h3><p>A heat-pump water heater, an EV charger and a pool robot dock, built the same way.</p></div></a></div>"""

    hub = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">Taylor, Texas</span><h1>Home equipment built to be repaired, not replaced</h1>
<p class="lede">Based in Taylor, Texas, we design and make the equipment that keeps a home running. Our first products are the BioLock door lock, a front door lock that unlocks with Face Unlock as you walk up, locks itself when you walk away, and also opens with the BioLock key on your phone, and an all-in-one electric pool system. Every product is modular. When a part wears out, you swap that part, not the whole thing.</p>
{STATUS}<div class="btns"><a class="btn" href="#lines">See the products</a><a class="btn ghost" href="/open-specs/">Open specs</a></div></div>
{img("tech-pool-night", "A warm pool at blue hour beside a home", True)}</section>
<section class="sec" id="lines"><h2>One idea, room by room</h2><p class="sub">Most home equipment is sealed shut and thrown out when one part fails. Ours is built from modules with standard connectors, so a technician, or you, can replace just the part that broke.</p>{tiles}</section>
<section class="sec"><h2>How it fits together</h2><p class="sub">Each product works on its own and with other brands. Together, they share one open home hub that runs each machine at the best time: when power is cheapest, when your own solar has extra, or before a storm.</p>{SYSTEM_SVG}</section>
<section class="sec"><h2>Our design rules</h2><div class="cards">
<div class="card"><h3>Modular</h3><p>Every product is a set of modules. Each one slides, snaps or bolts in and out.</p></div>
<div class="card"><h3>Standard parts</h3><p>Common fasteners, common connectors and common tools. No glue where a bolt will do.</p></div>
<div class="card"><h3>Parts for life</h3><p>We plan to keep making spare modules for as long as our products are in use.</p></div>
<div class="card"><h3>Repair guides for everyone</h3><p>Step-by-step repair guides are public, for homeowners, technicians and other companies.</p></div>
<div class="card"><h3>Works without our cloud</h3><p>Everything runs locally on open standards. If we disappeared tomorrow, your equipment would keep working.</p></div>
<div class="card"><h3>Comes apart at the end</h3><p>Old modules come back to us to be rebuilt or recycled, and every product is designed to separate cleanly.</p></div></div></section>
<section class="sec split"><div>{img("tech-pool-open", "A technician pulling the pump drawer out of the pool system cabinet")}</div><div><h2>Fixed on a bench, not in a landfill</h2>
<p>When a module comes out of a home, a fresh one goes in right away. The old one comes back to our workshop, where we test it, rebuild it and send it back out, or recover its materials.</p>
<p>Our own technicians care for this equipment, and we publish everything they know so any technician or homeowner can do the same.</p>
<a class="btn ghost" href="/open-specs/">Specs and repair notes</a></div></section>
<section class="sec split flip"><div>{img("c-workshop", "Our workshop where returned modules are rebuilt")}</div><div><h2>Made to be copied</h2><p>Every drawing, spec, test and repair note we make is public domain. We want other companies to build compatible parts, and we want any technician to be able to fix what we make.</p><div class="btns"><a class="btn" href="/how-swapping-works/">How swapping works</a><a class="btn ghost" href="/concepts/">See every concept</a></div></div></section>
<section class="sec"><h2>What we are designing next</h2><div class="cards">
<div class="card"><h3>Heat-pump water heater</h3><p>A water heater with the same slide-out modules, heating water when power is cheapest.</p></div>
<div class="card"><h3>EV charger module</h3><p>A charger with a swappable power unit that charges the car on your schedule.</p></div>
<div class="card"><h3>Pool robot dock</h3><p>A cleaning robot that charges from the pool system and parks out of sight.</p></div>
<div class="card"><h3>Storm mode</h3><p>When a storm is forecast, the hub heats water, cools the house, pauses the pool and checks every door is locked.</p></div></div></section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "index.html"), page(s, f"{N} | Home technology built to be repaired", f"{N}, based in Taylor, Texas, designs modular home equipment built to be repaired, starting with the BioLock door lock and an all-in-one electric pool system. Open designs.", hub, "/"))
    paths.append("/")

    pool = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">{N} pool system</span><h1 class="sm">Your whole pool pad in one quiet cabinet</h1>
<p class="lede">A typical pool pad is a tangle of pump, filter, heater, salt cell, timers and pipes from different makers. We redesigned it as one all-electric system: a variable-speed pump, a heat-pump heater, a filter, a sanitizer and one controller, each in its own slide-out drawer.</p>
{STATUS}<div class="btns"><a class="btn ghost" href="/">All products</a></div></div>{img("tech-pool-core", f"The {N} all-in-one pool system cabinet beside a pool", True)}</section>
<section class="sec"><h2>Six drawers, two pipes</h2><p class="sub">Water comes in, gets filtered, cleaned and warmed, and goes back to the pool. Every drawer slides out on rails and connects with hand-tightened unions, so a technician can swap one in minutes.</p>{POOL_SVG}</section>
<section class="sec split"><div><h2>The pump</h2><p>A permanent-magnet, variable-speed motor that runs slow and quiet most of the day and speeds up only when it has to, like when the cleaner is running or the spa jets are on.</p>
<p>Because pump power rises steeply with speed, running slower and longer uses a small fraction of the energy of an old single-speed pump. The motor and the wet end separate, so a worn seal never means a new motor.</p></div>{img("tech-pump", f"The {N} pool pump module on its slide-out tray")}</section>
<section class="sec split flip"><div>{img("tech-heater", f"The {N} heat-pump pool heater module")}</div><div><h2>The electric heater</h2><p>Instead of burning gas, a heat pump pulls warmth out of the air and puts it into the water, so it delivers several times more heat than the electricity it uses. It can also run in reverse to cool the pool on hot summer days.</p>
<p>It is designed around a small, sealed circuit of propane refrigerant (R-290), which has almost no climate impact, and a titanium heat exchanger that stands up to salt water. For spas, an optional electric boost drawer heats water fast.</p></div></section>
<section class="sec split"><div><h2>Runs at the right time</h2><p>The controller talks to the home hub. It runs the pump and heater when power is cheapest, or when a home's own solar is making extra, from any brand, and it backs off when the house needs the power. With none of that, it simply runs on the best schedule for the pool.</p>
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
 ("Device data", "SunSpec Modbus to read any brand of solar inverter or battery a home already has"),
 ("Grid programs", "IEEE 2030.5 support for utility programs where they exist"),
 ("Local API", "Open, documented local web API on the home network"),
 ("Priorities", "House first, then water heating, pool and other flexible loads, set by the owner"),
 ("Storm mode", "Heat water, pre-cool the home and pause the pool when a storm is forecast"),
 ("Offline", "Every function keeps working with no internet connection"),
], ("Part", "Design"))}</section>
<section class="sec"><h2>Repair guides</h2><p class="sub">Each product page lists what can be replaced and how. Full step-by-step guides with photos will be published here as each design is tested. They are written for homeowners and technicians alike, and anyone may copy them.</p>
<div class="tiles">
<a class="d" href="/pool/">{img("tech-pool-open", "Pulling a drawer from the pool system")}<div class="t"><h3>Pool system</h3><p>Pump, heater, filter, sanitizer and controller.</p></div></a>
<a class="d" href="/hub/">{img("c-hub", "The home hub")}<div class="t"><h3>Home hub</h3><p>Plug-in boards, sensors and a local web page.</p></div></a></div></section>
<section class="sec"><h2>How we plan to make them</h2><div class="steps">
<div class="step"><h3>Design in the open</h3><p>Drawings, specs and test results go public as they are made.</p></div>
<div class="step"><h3>Prototype and test</h3><p>Small batches built and tested in real homes, in Texas heat and Florida storms.</p></div>
<div class="step"><h3>Certify</h3><p>Independent safety testing for every product before any sale.</p></div>
<div class="step"><h3>Build in the U.S.</h3><p>Final assembly and module rebuilds in our own U.S. workshop, using the best cells and parts we can source.</p></div>
<div class="step"><h3>Install and care</h3><p>Licensed installers fit our products, and our own technicians maintain and rebuild them.</p></div></div></section>
<section class="sec"><h2>All research</h2>{sources(SRC_POOL)}<p style="margin-top:18px"><a class="btn ghost" href="/research/">Full research library</a></p></section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "open-specs", "index.html"), page(s, f"Open specs | {N}", f"Open specs for {N} home technology: shared module rules, the energy hub protocol, repair guides, manufacturing plan and research. Public domain.", specs, "/open-specs/"))
    paths.append("/open-specs/")
    lock = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">The {N} Lock</span><h1 class="sm">A front door that knows your face</h1>
<p class="lede">Walk up and the door unlocks with Face Unlock. Walk away and it locks itself. A small camera on the lock recognizes your face, right on the lock, with nothing sent to the internet. Your phone's BioLock key works too. To let someone in, you send an invite and they add their own face or BioLock key. No codes to share, no app to download.</p>
{STATUS}<div class="btns"><a class="btn" href="/lock/requirements/">Requirements and research</a><a class="btn ghost" href="#share">How sharing works</a></div></div>{img("c-lock-hero", f"The {N} Lock on a front door", True)}</section>
<section class="sec"><h2>Face Unlock: walk up, walk in</h2><div class="steps">
<div class="step"><h3>Walk up</h3><p>A motion sensor wakes the lock as you reach the door. No phone needed, even with full hands.</p></div>
<div class="step"><h3>It checks it's really you</h3><p>A camera with a depth sensor and infrared light checks the shape of a real face, so a photo, a screen or a mask does not fool it, day or night.</p></div>
<div class="step"><h3>The bolt turns</h3><p>Matching happens on a chip inside the lock in under a second. Your face is stored only as a protected math pattern on that chip, never as a photo and never in any cloud.</p></div></div></section>
<section class="sec"><h2>Locks itself when you leave</h2><div class="steps">
<div class="step"><h3>Door shut and lined up</h3><p>A tiny sensor in the tip of the deadbolt reads a small magnet in the strike plate. It knows the door is fully closed and the bolt is lined up with the strike hole. If it isn't, the bolt never throws, so it can't jam or lock against the frame.</p></div>
<div class="step"><h3>You walk away</h3><p>Once the door is closed and no one is in front of it, a short timer starts. You choose the time on the hub page, 30 seconds by default.</p></div>
<div class="step"><h3>It locks</h3><p>The bolt turns and the sensor confirms it went all the way into the strike. If the door has sagged or anything blocks the bolt, it pulls back, stays unlocked and sends an alert to the hub so you can fix the door.</p></div></div>
<p class="sub" style="margin-top:14px">You can't be locked out by it: Face Unlock and your BioLock still open the door, the inside thumb turn always works, and an easy switch on the inside of the door turns auto-lock on or off.</p></section>
<section class="sec split"><div><h2>One switch for auto-lock</h2><p>Right beside the thumb turn on the inside of the door is a simple slide switch. Up means auto-lock is on. Down means it's off, for a party, moving day or carrying groceries in. A small light shows which way it's set, and the hub page shows it too.</p><p>The switch is a real switch, not a menu. Anyone in the house can use it without a phone.</p></div>{img("c-lock-switch", "The inside of the lock with a thumb turn and an auto-lock slide switch")}</section>
<section class="sec"><h2>The sensor in the deadbolt</h2><p class="sub">Most smart locks guess the door is shut from a separate sensor stuck to the frame. Ours checks at the one spot that matters: where the bolt meets the strike.</p>{BOLT_SVG}</section>
<section class="sec split"><div><h2>How it decides to lock</h2><p>A tiny sealed sensor in the tip of the deadbolt reads a small magnet set into the strike plate. When the door is closed, the magnet sits right in front of the bolt and the signal is strong and centered. When the door is open, there is no signal. When the door has sagged or swollen, the signal is there but off-center.</p>
<p>The lock only throws the bolt on a strong, centered signal. After throwing, it checks again that the bolt reached all the way into the strike. If not, it pulls the bolt back, stays unlocked and tells you, so it never strains the motor or leaves you thinking you are locked when you are not.</p></div>{img("c-lock-bolt-sensor", "Close-up of a deadbolt tip with a tiny sensor lined up with a magnet in the strike plate")}</section>
<section class="sec"><h2>What the lock tells you</h2>{table([
 ("Door closed, lined up", "Auto-lock runs after you walk away."),
 ("Door open", "Never locks. If left open longer than you choose, the hub lets you know."),
 ("Door closed, out of line", "Stays unlocked and alerts you, showing which way the door has shifted, so it can be adjusted."),
 ("Bolt blocked", "Pulls back at once, stays unlocked and reports the door as jammed."),
 ("Bolt fully seated", "Confirms locked. This is the only time the hub shows the door as secure."),
], ("What the sensor sees", "What the lock does"))}</section>
<section class="sec">{gal(img, [
 ("c-lock-bolt-sensor", "Bolt-tip sensor", "A sealed sensor in the end of the deadbolt."),
 ("c-lock-strike", "Strike plate magnet", "A small magnet set into a standard strike plate."),
 ("c-lock-misalign", "Caught out of line", "A sagging door: the bolt and strike don't match, so it won't lock."),
])}</section>
<section class="sec"><h2>Research behind the bolt sensor</h2>{sources(SRC_BOLT)}</section>
<section class="sec"><h2>Or open it with your phone</h2><div class="steps">
<div class="step"><h3>Tap</h3><p>Hold your phone near the lock, or just walk up if your phone supports hands-free.</p></div>
<div class="step"><h3>Confirm</h3><p>Your phone asks for your face, fingerprint or phone code, like any BioLock sign-in.</p></div>
<div class="step"><h3>Open</h3><p>The lock checks the signature and turns the bolt. Nothing secret ever leaves your phone.</p></div></div></section>
<section class="sec split" id="share"><div><h2>Give someone access with a link</h2><p>Open your home hub's page in any browser and choose "Add a person." The hub makes a one-time invite link. You send it however you like. Your guest can add their face, their BioLock key, an NFC card, or any mix.</p>
<p>Your guest opens the link and their phone makes a new BioLock key for your door, with their face or fingerprint. Only the public half of that BioLock key is sent to your lock. To add a face, the guest stands at the door once while the invite is open, and the lock learns it on the spot. Their face never leaves the lock. You pick when it works: always, weekdays from 9 to 5, or just this Saturday. Remove it any time and it stops working at once.</p></div>{img("c-lock-share", "A homeowner adding a guest's BioLock key from a simple web page")}</section>
<section class="sec split"><div><h2>Tap a card or a key fob</h2><p>Not everyone wants to use a phone. Kids, grandparents, dog walkers and cleaners can carry a small NFC card or key fob instead. Tap it on the round reader and the door opens.</p>
<p>Our cards use secure chips (MIFARE DESFire EV3) that answer a fresh encrypted challenge every time, so they can't be copied the way old building badges can. Security keys that speak FIDO2 over NFC work too. Old 125 kHz cards are not accepted.</p>
<p>Add a card by tapping it once while the hub's "Add a card" page is open. Lost a card? Remove it from the hub page and it stops working at once, from anywhere.</p></div>{img("c-lock-card", "A hand tapping a small NFC key fob on the round reader of the lock")}</section>
<section class="sec"><h2>Why BioLock keys are safer than codes</h2><div class="facts">
<div class="fact"><b>Your face stays on the door</b><p>Face patterns are kept in a secure chip in the lock, encrypted, and can be wiped from the hub page in one tap. You can turn Face Unlock off at any time.</p></div>
<div class="fact"><b>Nothing to steal</b><p>A door code can be watched, guessed or passed on. A BioLock key's secret never leaves the phone, and the lock only stores the public half.</p></div>
<div class="fact"><b>Every person is separate</b><p>Each guest has their own BioLock key, so you can see who came in and remove one person without changing anyone else's access.</p></div>
<div class="fact"><b>Locked to the owner</b><p>A BioLock key needs the phone owner's face, fingerprint or phone code, so a lost phone does not open your door.</p></div>
<div class="fact"><b>No cloud to break into</b><p>Researchers keep finding smart locks opened through weak apps and cloud accounts. Ours has neither. It talks only to your hub at home.</p></div></div></section>
<section class="sec"><h2>Where things stand today, honestly</h2><p class="sub">Phones can already open some locks. In 2026 the industry released Aliro 1.0, a shared standard that lets a key in your phone's wallet open locks from many brands, and the first Aliro locks and keypads are on sale. Some locks on sale already unlock by face, usually tied to the maker's app and account. What no lock does yet is accept the ordinary BioLock keys people already use to sign in, keep Face Unlock fully local with no account at all, or let an owner share access with a simple invite link. That is the part we are building. Our lock will also support Aliro wallet keys, so it works with what phones already do.</p></section>
<section class="sec"><h2>Built only on open standards</h2><p class="sub">Nothing in this lock depends on any one phone company. It does not use Apple Home Key, Apple Wallet or HomeKit, or any other company's private system. Every part runs on public standards anyone can use:</p>{table([
 ("BioLock keys", "FIDO2 and WebAuthn, open standards from the FIDO Alliance and the W3C, built into every major phone and browser"),
 ("Face Unlock", "Our own on-lock face matching, with open-source models we publish"),
 ("NFC cards and fobs", "ISO 14443 NFC, the open contactless standard"),
 ("Home network", "Matter over Thread, open standards from the Connectivity Standards Alliance"),
 ("Wallet keys (optional)", "Aliro, the alliance's open lock standard, so phones of any brand can use their built-in wallet"),
 ("Our code", "Lock firmware and the hub page are public and free to copy"),
], ("Part", "Open standard"))}</section>
<section class="sec"><h2>How it is built</h2>{table([
 ("Face Unlock", "Unlocks automatically for a known face as you walk up. Depth camera with infrared light and liveness checks, matched on a secure chip inside the lock in under a second, works in the dark"),
 ("Bolt sensor", "Hall-effect sensor in the deadbolt tip and a magnet in the strike plate: confirms the door is closed and the bolt lines up with the strike hole before throwing, and that the bolt fully seated after"),
 ("Auto-lock", "Only when the bolt sensor says the door is closed and aligned, plus a timer (30 seconds by default) after you walk away; never throws the bolt while the door is open"),
 ("Misalignment", "If the bolt and strike don't line up, it doesn't lock and alerts the hub, showing which way the door has shifted"),
 ("Face privacy", "Stored only as an encrypted pattern on the lock, never a photo, never in a cloud; wipe or turn off any time"),
 ("Face sharing", "Guests enroll their own face at the door with a one-time invite from the hub"),
 ("NFC cards and fobs", "Secure MIFARE DESFire EV3 cards and fobs with AES challenge on every tap, plus FIDO2 NFC security keys; 125 kHz cards refused"),
 ("Card sharing", "Add a card by tapping it once from the hub page; remove it from anywhere and it stops at once"),
 ("BioLock key path", "Tap the lock's NFC tag or scan its small screen; the phone's normal BioLock key prompt (WebAuthn) signs a fresh challenge from the lock"),
 ("Wallet keys", "Optional: Aliro, the open multi-brand standard, over NFC, Bluetooth and ultra-wideband. No Apple Home Key or HomeKit dependency"),
 ("Who can enter", "Stored as public keys in a secure chip inside the lock, with schedules for each person"),
 ("Sharing", "Invite links from the home hub's local web page. No app, no account with us"),
 ("Home network", "Matter over Thread to the hub. Works with other Matter controllers too"),
 ("Offline", "The lock checks BioLock keys itself, so it opens even if the hub, Wi-Fi or internet is down"),
 ("Relay protection", "Distance and timing checks on every unlock, plus owner confirmation on the phone"),
 ("Power", "Rechargeable battery pack that slides into the inside of the lock. Comes with two packs: one in the lock, one charging on the USB-C dock"),
 ("Battery life", "Designed for about 3 months per pack with Face Unlock on, longer with it off; the hub warns you about a week ahead"),
 ("Swapping", "Pull the low pack, push in the charged one. The lock keeps its settings and keeps locked while you swap"),
 ("Charging dock", "Small USB-C dock for the spare pack, with a light that turns green when full"),
 ("Wired option", "Optional low-voltage wire from a doorbell transformer, so the pack only serves as backup"),
 ("Auto-lock switch", "Slide switch on the inside, with an on/off light; the hub shows its position"),
 ("Dead battery", "A USB-C point outside wakes the lock, plus a standard key cylinder that any locksmith can rekey"),
 ("Hardware", "Grade 1 deadbolt, stainless bolt, fits standard U.S. door holes, rated for storms, heat and salt air"),
 ("Log", "Who came in and when, kept on the hub at home, never in our cloud"),
])}</section>
<section class="sec"><h2>Modular, like everything we make</h2>{table([
 ("Battery pack", "Two come with the lock. Swap in seconds, no tools. Standard cells inside, so packs can be rebuilt."),
 ("Charging dock", "Plugs into any USB-C charger. Replaceable on its own."),
 ("Auto-lock switch", "Part of the inside cover. Unclips and swaps in minutes."),
 ("Reader front", "The outside face with the camera, tag, screen and antenna unclips and swaps in minutes."),
 ("Motor and gear pack", "One module, replaced without taking the deadbolt out of the door."),
 ("Bolt sensor and strike magnet", "The sensor tip and the magnet in the strike plate are standard parts that swap with a screwdriver."),
 ("Key cylinder", "Standard size. Any locksmith can rekey or replace it."),
 ("Secure chip board", "Plug-in board. Your BioLock keys move to a new one only with your approval."),
], ("Part", "How it is replaced"))}</section>
<section class="sec"><h2>Concept drawings</h2><p class="sub">Concept images of the lock we are designing. Final parts will change as we test them.</p>{gal(img, [
 ("c-lock-hero", "On the door", "A slim deadbolt with a face camera, a small screen and a tap spot."),
 ("c-lock-tap", "Tap to open", "Hold a phone near the lock and confirm with your face."),
 ("c-lock-share", "Add a person", "A simple page on the home hub makes a one-time invite link."),
 ("c-lock-exploded", "Every part, apart", "Reader front, secure chip board, motor pack, battery tray and key cylinder."),
 ("c-lock-inside", "Inside the door", "A thumb turn, the auto-lock switch and the battery pack."),
 ("c-lock-card", "Card or fob", "Tap a secure NFC card or key fob on the reader."),
 ("c-lock-switch", "Auto-lock switch", "Slide up for on, down for off, with a small light."),
 ("c-lock-packs", "Two battery packs", "One in the lock, one charging on the USB-C dock."),
 ("c-lock-swap", "Swap in seconds", "Pull out the low pack, push in the charged one."),
 ("c-lock-guest", "A guest arrives", "A visitor opens the door with their own phone, during the hours you set."),
])}</section>
<section class="sec"><h2>Our build plan</h2><div class="steps">
<div class="step"><h3>Prove face and BioLock key</h3><p>A bench prototype where a face, checked on the lock with liveness tests, or a phone's BioLock key prompt opens a bolt, with no internet.</p></div>
<div class="step"><h3>Add Aliro and Matter</h3><p>Join the standards groups, add wallet keys and Thread, and pass interop testing.</p></div>
<div class="step"><h3>Build the lock body</h3><p>Start from a proven Grade 1 deadbolt and design our reader front, motor pack, battery tray and bolt-tip sensor around it.</p></div>
<div class="step"><h3>Prove the bolt sensor</h3><p>Test the bolt-tip sensor and strike magnet on doors that sag, swell in humid weather and get slammed, until it never locks with the door open and always catches a misaligned bolt.</p></div>
<div class="step"><h3>Break it on purpose</h3><p>Independent security researchers attack it, including relay and radio attacks, and we publish what they find.</p></div>
<div class="step"><h3>Certify and test in homes</h3><p>Lock safety and durability testing, then a small run on real doors in Taylor, Texas homes.</p></div></div></section>
<section class="sec"><h2>Research behind this design</h2><p class="sub">The full list of what the lock must do, every standard it must pass and all our research is on one page.</p><p><a class="btn" href="/lock/requirements/">Lock requirements and all research</a></p>{sources(SRC_LOCK)}<h3 style="margin-top:28px">NFC cards</h3>{sources(SRC_CARD)}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "lock", "index.html"), page(s, f"Smart Lock | {N}", f"The {N} Lock: your door unlocks with Face Unlock or the BioLock key on your phone, matched locally, shared by invite link. No codes, no app, no cloud. Open design.", lock, "/lock/"))
    paths.append("/lock/")

    R = lambda rows: table(rows, ("Requirement", "What it must do"))
    req = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">The {N} Lock</span><h1 class="sm">Requirements and research</h1>
<p class="lede">Everything the lock must do, every standard it must pass, and all the research behind it. Built only on open standards that no single company owns.</p>
{STATUS}<div class="btns"><a class="btn" href="/lock/">Back to the lock</a><a class="btn ghost" href="#research">Jump to research</a></div></div>{img("c-lock-exploded", "Every part of the BioLock door lock laid out", True)}</section>
<section class="sec"><h2>Open BioLock keys, explained simply</h2><div class="facts">
<div class="fact"><b>What a BioLock key is</b><p>A secret key made on your phone or key fob. It never leaves the device. The lock sends a fresh challenge, your device signs it after you confirm with your face or fingerprint, and the lock checks the signature. Nothing reusable is ever sent.</p></div>
<div class="fact"><b>Who owns the standard</b><p>No one company. BioLock keys are FIDO2, written by the FIDO Alliance, and WebAuthn, a W3C web standard. Hundreds of companies built them together, and any device can follow them.</p></div>
<div class="fact"><b>Nothing from Apple</b><p>We use no Apple Home Key, Wallet or HomeKit. Any phone that supports FIDO BioLock keys works, Android or iPhone, through the open standard alone.</p></div>
<div class="fact"><b>Open code we build on</b><p>OpenSK (Rust, Apache 2.0) for the BioLock key code on the lock and libfido2 (BSD) for the hub and test bench. Our own code will be public domain.</p></div>
</div></section>
<section class="sec"><h2>Functional requirements</h2>{R([
 ("F1 Face Unlock", "Wakes on approach, checks a live face with depth and infrared, and unlocks in under 1 second. Works day or night. Up to 20 faces per lock."),
 ("F2 Hands-free entry", "Unlocks as an approved person walks up, with no phone, card or button."),
 ("F3 BioLock key unlock", "Opens with any FIDO2 BioLock key on a phone or key fob, over NFC or Bluetooth, after the person confirms on their device."),
 ("F4 NFC cards and fobs", "Accepts MIFARE DESFire EV3 cards and FIDO2 NFC keys only. Never accepts 125 kHz proximity cards or plain card ID numbers."),
 ("F5 Bolt-tip sensor", "A Hall sensor in the deadbolt tip and a magnet in the strike plate confirm the door is fully shut and lined up before the bolt moves."),
 ("F6 Auto-lock", "Locks after the door is shut and no one is in front of it, after a delay the owner sets (30 seconds by default, 10 seconds to 10 minutes)."),
 ("F7 Misalignment stop", "If the door is not lined up, the bolt does not throw. If the bolt meets resistance, it pulls back, stays unlocked and alerts the hub within 5 seconds."),
 ("F8 Lock confirmed", "After locking, the sensor confirms the bolt is fully seated in the strike. A half-thrown bolt counts as a fault and sends an alert."),
 ("F9 Auto-lock switch", "A physical slide switch on the inside turns auto-lock on or off, with a small light and the same state shown on the hub."),
 ("F10 Sharing by link", "The owner makes a one-time invite link on the hub. The guest makes their own BioLock key with it. Access can be always, a schedule or one visit, and can be removed at any time."),
 ("F11 Inside exit", "The inside thumb turn always works by hand, with no power and no sign-in. No one can ever be locked inside."),
 ("F12 Key backup", "A standard key cylinder that any locksmith can rekey."),
 ("F13 Entry log", "Every unlock, lock, fault and access change is logged on the lock and hub, kept at home and readable by the owner."),
 ("F14 No app, no account", "Set up and managed from the home hub's web page. No phone app, no online account, no cloud."),
])}</section>
<section class="sec"><h2>Security and privacy requirements</h2>{R([
 ("S1 Keys stay in a secure chip", "BioLock and card keys live in a certified secure element (Common Criteria EAL5+ or better) and can't be read out."),
 ("S2 Face data stays on the lock", "Faces are stored only as an encrypted pattern inside the secure chip. No photos, no upload, no cloud, ever. Deleting a person wipes it."),
 ("S3 Spoof resistance", "Face Unlock must pass ISO/IEC 30107-3 presentation attack testing (photos, screens, masks) at an outside lab. False accept rate 1 in 1,000,000 or better."),
 ("S4 Fair matching", "Matching accuracy checked across ages, genders and skin tones against NIST methods, with results published."),
 ("S5 Relay protection", "Distance checks and tight timing on NFC and Bluetooth, so an attacker can't relay a phone or card from far away."),
 ("S6 No shared secrets", "No PIN codes, no fixed card numbers, no master keys. Every unlock is a fresh signed challenge."),
 ("S7 Signed firmware", "Only firmware signed by us installs. Updates come from the hub over the home network, and the owner approves each one."),
 ("S8 Open to testing", "Full source and designs public. Independent researchers attack each version before release, and we publish what they find."),
 ("S9 Tamper alert", "Removing the outside reader or forcing the bolt sends an alert and wipes nothing a thief could use."),
 ("S10 Owner control", "Only the owner can add or remove people. Every change needs the owner's own BioLock key."),
])}</section>
<section class="sec"><h2>Power requirements</h2>{R([
 ("P1 Two packs", "Ships with 2 rechargeable lithium packs: one in the lock, one charging on the dock."),
 ("P2 USB-C dock", "The dock charges a pack over USB-C in about 3 hours."),
 ("P3 Battery life", "At least 3 months per pack with 20 entries a day and Face Unlock on. 12 months with Face Unlock off."),
 ("P4 Tool-free swap", "Pull the low pack out from the inside and push in the charged one in under 10 seconds, with no tools and no lost settings."),
 ("P5 Low warnings", "Warns on the lock light and the hub at 20%, then each day at 10%."),
 ("P6 Dead battery", "The key and the inside thumb turn always work. A USB-C port on the outside can power the lock long enough to open it."),
 ("P7 Wired option", "Can run from a low-voltage doorbell or 12 to 24 V wire, keeping a pack as backup."),
 ("P8 Battery safety", "Packs pass UN 38.3 for shipping and the lock and dock meet IEC 62368-1 safety."),
])}</section>
<section class="sec"><h2>Mechanical requirements</h2>{R([
 ("M1 Strength", "Deadbolt meets ANSI/BHMA Grade 1 bolt strength and 250,000 cycle test."),
 ("M2 Fits standard doors", "Fits 1 3/8 to 2 1/4 inch doors with standard 2 3/8 or 2 3/4 inch backsets."),
 ("M3 Weather", "Outside part rated IP65 and works from -30 to 60 C (-22 to 140 F), including humid Texas summers."),
 ("M4 Modular parts", "Reader front, motor pack, bolt sensor, strike magnet, secure chip board and key cylinder each swap with a screwdriver."),
 ("M5 Quiet motor", "Locks and unlocks in under 1.5 seconds and quieter than 45 dB at 1 meter."),
])}</section>
<section class="sec"><h2>Connectivity requirements</h2>{R([
 ("C1 Matter over Thread", "A certified Matter door lock on Thread. Works with our hub or any Matter controller."),
 ("C2 Works offline", "Face, BioLock key, card, key and auto-lock all work with no internet and with the hub turned off."),
 ("C3 Optional wallet keys", "Aliro wallet keys as an option. No Apple Home Key, Wallet or HomeKit."),
 ("C4 Door state", "Reports door open, shut, aligned, locked and fault using the Matter door lock states."),
])}</section>
<section class="sec"><h2>Certifications we must pass</h2>{table([
 ("UL 437", "Key lock picking, drilling and forcing resistance", "Deadbolt and key cylinder"),
 ("ANSI/BHMA A156.40 Grade 1", "Residential deadbolt strength, cycles and finish", "Whole lock"),
 ("UL 294", "Access control safety and performance", "Reader, controller, power"),
 ("FCC Part 15", "Radio rules for Thread, Bluetooth and NFC", "All radios, before sale in the U.S."),
 ("ISED (Canada)", "Radio rules for sale in Canada", "All radios"),
 ("Matter certification", "Interop as a Matter door lock", "Firmware and Thread radio"),
 ("FIDO Certified", "Follows the FIDO2 standard", "BioLock key and NFC key paths"),
 ("ISO/IEC 30107-3", "Face spoof (presentation attack) resistance", "Face Unlock camera and model"),
 ("UN 38.3", "Lithium battery shipping safety", "Each battery pack"),
 ("IEC 62368-1", "Electrical product safety", "Lock, dock and packs"),
 ("IP65", "Dust and water resistance", "Outside reader"),
], ("Standard", "What it proves", "Applies to"))}</section>
<section class="sec" id="research"><h2>All research</h2><h3>Open standards: FIDO2, Matter, radios, face testing and lock grades</h3>{sources(SRC_OPEN)}
<h3 style="margin-top:28px">Smart locks and BioLock keys</h3>{sources(SRC_LOCK)}
<h3 style="margin-top:28px">Deadbolt sensor and auto-lock</h3>{sources(SRC_BOLT)}
<h3 style="margin-top:28px">NFC cards and fobs</h3>{sources(SRC_CARD)}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "lock", "requirements", "index.html"), page(s, f"Smart Lock requirements and research | {N}", f"Every requirement for the {N} Lock: functional, security, power, mechanical, connectivity and certifications (UL 437, BHMA Grade 1, FCC, Matter, FIDO), plus all research. Open standards only.", req, "/lock/requirements/"))
    paths.append("/lock/requirements/")

    hub_pg = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">{N} home hub</span><h1 class="sm">One small box that runs it all, at home</h1>
<p class="lede">The hub is the brain that runs our pool system and the equipment that comes after it. It picks the best time for each machine to run, gets the home ready for storms, and does it all on your own network, with no account and no cloud.</p>
{STATUS}<div class="btns"><a class="btn ghost" href="/">All products</a></div></div>{img("c-hub", "The home hub on a wall", True)}</section>
<section class="sec"><h2>How it decides</h2><p class="sub">You set the order. By default, the house comes first, then water heating, then the pool and other equipment that can wait. If the home already has solar or a battery from any brand, the hub reads it over open standards and uses the extra power.</p>{SYSTEM_SVG}</section>
<section class="sec split"><div><h2>Storm mode</h2><p>When a tropical storm or hurricane is forecast, the hub heats the water tank, cools the house a little extra, and pauses the pool, so the home is ready if the power goes out.</p><p>When power comes back, it restarts each machine one at a time, so nothing trips.</p></div>{img("c-storm", "A home with its lights on before a storm while nearby homes are dark")}</section>
<section class="sec split flip"><div>{img("c-hub-phone", "A homeowner glancing at a simple energy view on a phone")}</div><div><h2>Simple to read</h2><p>A plain view shows where your power is coming from and going right now. It runs from the hub itself in any browser on your home network, so it works even when the internet doesn't.</p></div></section>
<section class="sec"><h2>Open by design</h2>{table([
 ("Other equipment", "SunSpec Modbus, the free open standard, to read any brand of solar or battery"),
 ("Utility programs", "IEEE 2030.5 where utilities use it"),
 ("Your apps", "An open, documented local API"),
 ("Security", "Local accounts only, signed updates you can roll back, no open ports to the internet"),
 ("Offline", "Every feature works with no internet"),
], ("Part", "Design"))}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "hub", "index.html"), page(s, f"Home hub | {N}", f"The {N} home hub: one local, open controller for the pool system and other home equipment, with storm mode and no cloud.", hub_pg, "/hub/"))
    paths.append("/hub/")

    swap = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">How swapping works</span><h1 class="sm">Replace the part, not the machine</h1>
<p class="lede">Every {N} product is made of modules. When one wears out, it is swapped in minutes, the rest keeps working, and the old one comes back to be rebuilt.</p>
{STATUS}</div>{img("tech-pool-open", "A technician sliding the pump drawer out of the pool system", True)}</section>
<section class="sec"><h2>Five steps</h2><div class="steps">
<div class="step"><h3>The hub notices</h3><p>Every module reports its health. The hub spots a problem early and tells you which part it is.</p></div>
<div class="step"><h3>The right part ships</h3><p>A fresh or rebuilt module is sent in a reusable crate, or brought by a technician.</p></div>
<div class="step"><h3>Swap in minutes</h3><p>Slide out, slide in. Most swaps need no tools at all, and the others use common ones.</p></div>
<div class="step"><h3>The old one goes back</h3><p>It returns in the same crate. Nothing goes in the trash.</p></div>
<div class="step"><h3>Rebuilt or recovered</h3><p>We test it, rebuild it and send it out again, or recover its materials.</p></div></div></section>
<section class="sec split"><div><h2>Anyone can do it</h2><p>Repair guides, part numbers and wiring are public. A homeowner can swap a filter cartridge or a fan. A technician can swap a pump or a heater cassette. Another company can build compatible parts.</p><p>We will sell every module as a spare, to anyone, for as long as our products are in use.</p></div>{img("tech-pump", "The pool pump module on its slide-out tray")}</section>
<section class="sec">{gal(img, [
 ("c-return-box", "The return crate", "Reusable, padded and sent back with every swap."),
 ("c-workshop", "Our workshop", "Returned modules are tested and rebuilt in the U.S."),
 ("tech-pool-open", "A pool drawer swap", "Isolation valves keep the pool full while a drawer is out."),
])}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "how-swapping-works", "index.html"), page(s, f"How swapping works | {N}", f"How {N} modules are diagnosed, swapped in minutes and rebuilt: parts for life and public repair guides.", swap, "/how-swapping-works/"))
    paths.append("/how-swapping-works/")

    rec = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">Take-back and recycling</span><h1 class="sm">Everything comes back</h1>
<p class="lede">Every drawer, board and module we make has a way home. First we try to reuse it, then rebuild it, and only then recover its materials.</p>
{STATUS}</div>{img("c-workshop", "Our workshop where returned modules are rebuilt", True)}</section>
<section class="sec"><h2>Reuse, rebuild, recover</h2><div class="cards">
<div class="card"><h3>Reuse</h3><p>Modules that test healthy go back into service as tested spares.</p></div>
<div class="card"><h3>Rebuild</h3><p>Worn parts inside, like seals, fans or bearings, are replaced and the module is tested like new.</p></div>
<div class="card"><h3>Recover</h3><p>At the true end, aluminum, steel, copper, titanium and plastics go to recyclers who make new material from them.</p></div></div></section>
<section class="sec split"><div><h2>Designed to come apart</h2><p>Recycling research is clear: the hardest products to recycle are the ones glued together. Our pool drawers use unions, not glued pipe. Motors unbolt from pump ends. The heater's sealed refrigerant cassette comes back whole so the refrigerant is recovered, never vented.</p></div>{img("c-pool-exploded", "The pool cabinet with every drawer pulled out")}</section>

<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "recycling", "index.html"), page(s, f"Take-back and recycling | {N}", f"How {N} takes back every product to reuse, rebuild or recycle it.", rec, "/recycling/"))
    paths.append("/recycling/")

    conc = f"""{TECH_CSS}<section class="hero" style="grid-template-columns:1fr"><div class="prose"><span class="eyebrow">Concepts</span><h1 class="sm">Every concept we are working on</h1>
<p class="lede">These are concept images, made to show ideas while we design and test. They are not photos of finished products. Like everything here, they are public domain.</p></div></section>
<section class="sec"><h2>Pool</h2>{gal(img, [("tech-pool-core","The cabinet","One quiet box."),("c-pool-exploded","Drawers out","Six modules."),("tech-pump","Pump","Variable speed."),("tech-heater","Heater","Heat pump, heats and cools."),("c-pool-drawer","Filter","Reusable cartridge."),("c-pool-sanitizer","Sanitizer","Salt and UV."),("c-pool-old-new","Before and after","From clutter to one cabinet."),("tech-pool-night","Warm nights","Heated by the air.")])}</section>
<section class="sec"><h2>What we are designing next</h2>{gal(img, [("c-lock-hero","Smart Lock","Opens with your phone."),("c-lock-exploded","Lock parts","Every module, apart."),("c-hub","Home hub","The local brain."),("c-waterheater","Heat-pump water heater","Same hub, same modules."),("c-ev-charger","EV charger","Charges on your schedule."),("c-robot-dock","Pool robot dock","Charges from the pool system.")])}</section>
<section class="sec"><h2>The people and the place</h2>{gal(img, [("c-team","Our team","Engineers and technicians."),("c-workshop","Workshop","Rebuilds in the U.S."),("c-return-box","Return crate","Everything comes back.")])}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    write(os.path.join(out, "concepts", "index.html"), page(s, f"Concepts | {N}", f"Concept images of every {N} product and idea: the pool system, the home hub and what comes next.", conc, "/concepts/"))
    paths.append("/concepts/")
    return paths




# ---------- site ----------
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "sites-gen"))
import grove as G  # noqa: E402  (page shell, CSS, careers/fair-pay/privacy helpers)

NAME = os.environ.get("HT_NAME", "Swapwell")
DOMAIN = os.environ.get("HT_DOMAIN", "swapwell.ai")
IMGS = ["tech-pool-core", "tech-pool-open", "tech-pool-night", "tech-pump", "tech-heater"]
ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#24303a"/>'
        '<path d="M10 24 24 12l14 12" fill="none" stroke="#f6f3ec" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<rect x="15" y="25" width="18" height="12" rx="2" fill="none" stroke="#f6f3ec" stroke-width="3"/>'
        '<path d="M21 25v12M27 25v12M15 31h18" stroke="#f6f3ec" stroke-width="1.6"/><circle cx="36" cy="12" r="4" fill="#e39a3b"/></svg>')


def main():
    s = dict(domain=DOMAIN, name=NAME, icon=ICON,
             c=dict(bg="#f6f3ec", fg="#1d252c", mut="#5b6268", card="#fffdf8", line="#e3ded3", a="#b5562a", aT="#fffaf3", soft="#ece6da",
                    dbg="#11161a", dfg="#eef0f1", dmut="#a6adb3", dcard="#182027", dline="#28323a", da="#eba06a", daT="#11161a", dsoft="#1c252c"),
             nav=[("/lock/", "Smart Lock"), ("/pool/", "Pool"), ("/hub/", "Hub"), ("/how-swapping-works/", "Swapping"), ("/recycling/", "Recycling"), ("/concepts/", "Concepts"), ("/open-specs/", "Open specs")],
             desc=f"{NAME}, based in Taylor, Texas, designs modular home equipment built to be repaired, starting with the BioLock door lock and an all-in-one electric pool system.",
             careers="We're looking for people to join our team in Taylor, Texas: electrical, mechanical and firmware engineers, security engineers, pool and HVAC technicians, repair techs and builders. Tell us what you do and how we can reach you.",
             llms=f"{NAME} (Taylor, Texas) designs and will make modular home equipment built to be repaired: an all-in-one electric pool system (variable-speed pump, R-290 heat-pump heater, filter, salt and UV sanitizer, controller) in slide-out drawers, the BioLock door lock (unlocks with local Face Unlock with depth/IR liveness checks, or a phone BioLock key via WebAuthn; owners share access by enrolling a guest's BioLock key from the hub; also Aliro wallet keys; Matter over Thread; no app, no cloud), and an open, local home hub; next a heat-pump water heater, EV charger and pool robot dock. All designs are open (CC0). In design; not for sale yet.")
    out = os.path.join(G.ROOT, DOMAIN)
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    src = os.path.join(G.ROOT, "homegrove.ai", "img")
    for n in IMGS:  # images were first generated into homegrove.ai/img; move them to this brand
        a, b = os.path.join(src, n + ".webp"), os.path.join(out, "img", n + ".webp")
        if os.path.exists(a) and not os.path.exists(b):
            os.replace(a, b)
    hero = os.path.join(out, "img", "tech-pool-night.webp")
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
        m = re.search(r'<footer><span>[^<]+</span><a href="([^"]*)fair-pay/">', t)
        if m and "concepts/\">Concepts" not in t:
            pre = m.group(1)
            t = t.replace(m.group(0), m.group(0)[:m.group(0).index("<a ")] + f'<a href="{pre}concepts/">Concepts</a><a href="{pre}recycling/">Recycling</a><a href="{pre}research/">Research</a>' + m.group(0)[m.group(0).index("<a "):], 1)
            open(f, "w").write(t)
    print("built", DOMAIN, len(paths) + 3, "pages")


if __name__ == "__main__":
    main()
