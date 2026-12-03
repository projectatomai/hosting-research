"""Builds four brand sites Brad named on 2026-12-03: stockley.ai, storewell.ai, crewwell.ai, mailley.ai.

Run `python3 tools/sites-gen/newbrands.py [domain ...]`, then for each domain
`python3 tools/research-gen/build.py <domain>` (runs start-gen, branch-gen and site-shell),
`python3 tools/careers-template/apply.py <domain>`, `python3 tools/no-brands/sweep.py <domain>`, push main.

- Stockley (Austin, TX): a smart robotic warehouse. It stores the products our organizations make and sell,
  and anyone can rent space in it: a bin, a shelf or a pallet spot. Robots move the shelves; people run the place.
- Storewell (Seattle, WA): private self-storage facilities we own. Units of every size, BioLock gate and door entry.
- Crewwell (Bradenton, FL): field crews our organizations need: crews for ships and boats, road and site crews,
  and storm-response crews. Trained, equipped crews that go out as one team.
- Mailley (Austin, TX): mail and package delivery across the country first, then the world. Honest about the law:
  in the U.S., only the public postal service may deliver ordinary letters or use mailboxes, so we start with
  packages and urgent documents delivered to the door.
Rules: no outside brand names, no credits or outbound links, no prices, no SEO, "organization model" wording,
footer = Research · Source (middleware), careers from the one template, BioLock sign-in wording.
Images are drawn diagrams (inline SVG), so nothing can break. Public domain (Unlicense)."""
import os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Homegrove ----------")])  # esc, CSS, page, rel, write, fair_pay, careers, CAREERS_JS, ROOT

EXTRA_CSS = """<style>
.dz{border-top:1px solid var(--line);padding:56px 0}.dz:first-of-type{border-top:0}
.dz h2{margin-bottom:10px}.tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.prose ul,.prose ol{padding-left:22px}.prose li{margin:0 0 8px}.prose b{color:var(--fg)}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px;margin:8px 0 28px}
.facts div{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px}.facts b{display:block;font-size:22px;letter-spacing:-.01em;color:var(--a);line-height:1.2;margin-bottom:4px}.facts span{color:var(--mut);font-size:15px}
.kv{display:grid;grid-template-columns:minmax(150px,260px) 1fr;border:1px solid var(--line);border-radius:16px;overflow:hidden;background:var(--card);margin:12px 0 24px;max-width:880px}
.kv div{padding:12px 16px;border-bottom:1px solid var(--line)}.kv div:nth-child(odd){font-weight:700}.kv div:nth-child(even){color:var(--mut)}
.kv div:nth-last-child(-n+2){border-bottom:0}
@media (max-width:620px){.kv{grid-template-columns:1fr}.kv div:nth-child(odd){border-bottom:0;padding-bottom:2px}}
.hero-art{border-radius:28px;overflow:hidden;background:var(--soft)}.hero-art svg{display:block;width:100%;height:auto}
.diagram svg{display:block;width:100%;height:auto}
.gl dt{font-weight:700;margin-top:18px;font-size:18px}.gl dd{margin:4px 0 0;color:var(--mut);font-size:17px}
</style>"""

ODO = '<link rel="stylesheet" href="/assets/visitor-odometer.v1.css"><script defer src="/assets/visitor-odometer.v1.js"></script>'


def ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def kv(rows):
    return '<div class="kv">' + "".join(f"<div>{esc(k)}</div><div>{v}</div>" for k, v in rows) + "</div>"


def facts(rows):
    return '<div class="facts">' + "".join(f"<div><b>{esc(a)}</b><span>{esc(b)}</span></div>" for a, b in rows) + "</div>"


def cards(rows):
    return '<div class="cards">' + "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{b}</p></div>' for a, b in rows) + "</div>"


def steps(rows):
    return '<div class="steps">' + "".join(f'<div class="step"><h3>{esc(a)}</h3><p>{b}</p></div>' for a, b in rows) + "</div>"


def hero(eyebrow, h1, lede, extra=""):
    return (f'<section class="hero" style="grid-template-columns:1fr"><div class="prose"><span class="eyebrow">{esc(eyebrow)}</span>'
            f'<h1 class="sm">{esc(h1)}</h1><p class="lede">{lede}</p>{extra}</div></section>')


def sec(id_, tag, h2, inner):
    return f'<section class="dz" id="{id_}"><div class="prose"><span class="tag">{esc(tag)}</span><h2>{esc(h2)}</h2>{inner}</div></section>'


def wide(id_, tag, h2, sub, inner):
    return f'<section class="sec" id="{id_}"><span class="tag">{esc(tag)}</span><h2>{esc(h2)}</h2><p class="sub">{sub}</p>{inner}</section>'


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
    return f'<figure class="diagram" role="img" aria-label="{esc(" then ".join(labels))}" style="margin:8px 0 28px">{"".join(parts)}</figure>'


class Site:
    def __init__(self, S, site_id):
        self.S, self.id = S, site_id
        self.out = os.path.join(ROOT, S["domain"])

    def pg(self, title, desc, body, path):
        out = page(self.S, title, desc, body, path)
        head = EXTRA_CSS + (ODO if path == "/" else "")
        return out.replace("</head>", head + "</head>", 1)

    def W(self, path, title, desc, body):
        dest = os.path.join(self.out, "index.html") if path == "/" else os.path.join(self.out, path.strip("/"), "index.html")
        write(dest, self.pg(title, desc, body, path))

    def finish(self, roles, priv_extra=""):
        S, n = self.S, self.S["name"]
        self.W("/fair-pay/", f"Fair pay and Bitcoin bonuses | {n}", f"How {n} pays its team: part-time roles paid by the hour, daily Bitcoin bonuses, no tipping.", fair_pay(S))
        body = hero("Careers", "Join our team", esc(S["careers"])) + f'<section class="dz"><div class="prose"><p class="ct-roles">{esc(roles)}</p></div></section>'
        self.W("/careers/", f"Careers | {n}", f"Join our team at {n}. We look for builders, or those aspiring to become one.", body)
        write(os.path.join(self.out, "careers", "careers.js"), CAREERS_JS)
        open(os.path.join(self.out, "careers", "index.html"), "a").write('<script src="careers.js" defer></script>\n')
        priv = hero("Privacy", "Privacy", "This site has no ads and no tracking cookies.") + f"""<section class="priv"><div class="prose">
<h2>Visitor count</h2><p>The home page shows a simple visitor count. It stores a running total and a number in your own browser, nothing about who you are.</p>
<h2>What you send us</h2><p>If you send us a careers message, we keep only what you write, and use it only to reply.</p>{priv_extra}
<h2>Sign-in</h2><p>Any sign-in we add will use BioLock only: your fingerprint or face, with no passwords.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></div></section>"""
        self.W("/privacy/", f"Privacy | {n}", f"How {n} handles privacy.", priv)
        nf = hero("Not found", "This page doesn't exist", 'Try the <a href="/">home page</a>.')
        write(os.path.join(self.out, "404.html"), self.pg(f"Not found | {n}", "Page not found.", nf, "/404"))
        write(os.path.join(self.out, "robots.txt"), "User-agent: *\nAllow: /\n")
        os.makedirs(os.path.join(self.out, "assets"), exist_ok=True)
        for f in ("visitor-odometer.v1.css", "visitor-odometer.v1.js"):
            shutil.copy(os.path.join(ROOT, "..", "tools", "visitor-welcome", f), os.path.join(self.out, "assets", f))
        print(S["domain"], "built")


def icon(bg, inner):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="{bg}"/>{inner}</svg>'


def colors(a, bg, fg, mut, soft, da, dbg, dsoft):
    return dict(bg=bg, fg=fg, mut=mut, card="#ffffff", line="#dfe3e8", a=a, aT="#ffffff", soft=soft,
                dbg=dbg, dfg="#eef1f4", dmut="#a3adb8", dcard="#151a20", dline="#26303a", da=da, daT=dbg, dsoft=dsoft)


def status(text):
    return f'<p class="notice">{text}</p>'


# ====================================================================== STOCKLEY
def stockley():
    S = dict(domain="stockley.ai", name="Stockley",
        icon=icon("#17325c", '<rect x="11" y="13" width="26" height="22" rx="3" fill="none" stroke="#e8eef8" stroke-width="3"/>'
                  '<path d="M11 24h26M24 13v22" stroke="#e8eef8" stroke-width="3"/><circle cx="31" cy="30" r="4" fill="#6fb3ff"/>'),
        c=colors("#2457a6", "#f4f6f9", "#111a26", "#4f5b6b", "#e4ebf5", "#8dbbff", "#0b1018", "#141e2c"),
        nav=[("/how-it-works/", "How it works"), ("/rent-space/", "Rent space"), ("/robots/", "The robots"), ("/safety/", "Safety"), ("/building/", "The building")],
        desc="Stockley is a smart robotic warehouse in Austin, Texas. It stores what our organizations make and sell, and anyone can rent space: a bin, a shelf or a pallet spot.",
        careers=("We're looking for builders, or those aspiring to become one. At Stockley that means people who keep a robotic warehouse running: "
                 "receiving and packing, robot care and repair, software and data, safety and facilities. We are not open yet, so this is the team we are getting ready to build."))
    s = Site(S, "stockley")
    art = ('<svg viewBox="0 0 840 560" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="840" height="560" fill="var(--soft)"/>'
           '<path d="M0 470 H840 V560 H0Z" fill="var(--a)" opacity=".12"/>'
           + "".join(f'<g transform="translate({70 + c * 150} 120)"><rect width="110" height="300" rx="8" fill="var(--card)" stroke="var(--a)" stroke-width="3"/>'
                     + "".join(f'<rect x="10" y="{14 + r * 58}" width="90" height="44" rx="6" fill="var(--a)" opacity="{.18 + ((r + c) % 3) * .2:.2f}"/>' for r in range(5))
                     + '</g>' for c in range(5))
           + '<g transform="translate(372 400)"><rect width="96" height="34" rx="10" fill="var(--a)"/><circle cx="22" cy="40" r="9" fill="var(--fg)"/><circle cx="74" cy="40" r="9" fill="var(--fg)"/>'
           '<circle cx="48" cy="17" r="6" fill="#6fb3ff"/></g>'
           '<path d="M420 400 V430" stroke="var(--a)" stroke-width="3" stroke-dasharray="4 6"/>'
           '<path d="M100 470 C260 440 380 500 520 460 S720 450 780 470" fill="none" stroke="var(--a)" stroke-width="5" stroke-dasharray="2 14" stroke-linecap="round"/></svg>')
    st = status("<b>Not open yet.</b> Stockley is in design. We have no building and store nothing yet. "
                "This site is our plan, our organization model and the public research behind it, in our own words.")
    home = f"""<section class="hero"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="stockley"></div>
<span class="eyebrow">Smart robotic storage</span><h1>The warehouse that brings the shelf to you.</h1>
<p class="lede">Stockley is a robotic warehouse in Austin, Texas. It stores the products our organizations make and sell, and anyone can rent space in it: one bin, a whole shelf or a pallet spot.</p>
<div class="btns"><a class="btn" href="/rent-space/">Rent space</a><a class="btn ghost" href="/how-it-works/">How it works</a></div></div>
<div class="hero-art">{art}</div></section>
{st}
<section class="sec"><h2>What makes it different</h2><p class="sub">Robots do the walking. People do the thinking. Everything we learn is public.</p>
{cards([("Robots carry the shelves", "Small floor robots lift a whole shelf and bring it to a packing station, so nobody walks miles of aisles."),
        ("Counted every day", "Cameras and scales at every station check each item as it goes in and out, so counts stay right without a yearly count."),
        ("Space for anyone", "Rent one bin, a shelf or a pallet spot. Send things in, ask for them back, and see what you have from any browser."),
        ("Our own products first", "Stockley holds what our organizations make, so goods are close to where they are needed."),
        ("Safe by design", "Robots work in their own fenced area. People step in only when the robots in that zone have stopped."),
        ("Open everything", "Our designs, layouts, software and safety rules are public domain, free for anyone to copy.")])}</section>
<section class="sec"><h2>From the dock to the door</h2>{flow(["Arrive", "Check", "Store", "Bring", "Pack", "Out"], ["Truck at the|dock", "Count, weigh,|photo", "Robots slot it|where it fits", "Shelf comes to|a station", "A person packs|by hand", "Picked up or|sent on"])}</section>"""
    s.W("/", "Stockley | Smart robotic storage in Austin, Texas", S["desc"], home)

    how = hero("How it works", "How Stockley works", "Goods come in at the dock, get checked, and robots put them away. When something is needed, its shelf comes to a person who packs it.")
    how += sec("receive", "Receiving", "Everything is checked on the way in",
               ul(["Each delivery is booked ahead, so the dock is never jammed.", "Every item is counted, weighed and photographed at a receiving station.",
                   "Anything damaged is set aside and the owner sees photos the same day.", "Each item gets a label tied to its owner, its place and its history."]))
    how += sec("store", "Storing", "The robots decide where things go",
               "<p>Shelves stand in a dense grid with narrow lanes. Our software places fast-moving items near the stations and slow ones farther back, and moves them as demand changes. "
               "Pallets go in a separate pallet area served by people driving electric lifts.</p>")
    how += sec("pick", "Picking and packing", "The shelf comes to the person",
               "<p>When an order comes in, a robot drives under the right shelf, lifts it and brings it to a station. A light shows the person which bin to pick from, a scale checks the weight, and the robot takes the shelf away. "
               "People pack by hand, with paper and reused boxes, never plastic air pillows.</p>")
    how += sec("out", "Out the door", "Picked up or sent on", "<p>Packed orders wait in lanes by pickup time. Owners can collect in person, or we hand them to the carrier they choose.</p>")
    s.W("/how-it-works/", "How it works | Stockley", "How Stockley receives, stores, picks and packs with robots and people working together.", how)

    rent = hero("Rent space", "Rent space at Stockley", "Anyone can store things with us: makers, shops, families and organizations of every size. We'll publish how to sign up when we open.")
    rent += f'<section class="dz"><div class="prose">{kv([("A bin", "Small things: parts, books, crafts, small products."), ("A shelf", "Five or six bins on one robot shelf, kept together."), ("A pallet spot", "One full pallet in the pallet area, for big or heavy goods."), ("Cold room", "Planned for a later phase, for food and plants.")])}</div></section>'
    rent += sec("you", "What you get", "What renters get",
                ul(["See every item you store, with photos and its count, from any browser.", "Ask for anything back, or ask us to pack and hand it to a carrier.",
                    "Sign in with BioLock: your fingerprint or face, no passwords.", "A record of every change: in, out, moved or damaged.", "No long contracts. Take everything back any time."]))
    rent += sec("not", "What we can't store", "What we can't store",
                ul(["Anything illegal, stolen or counterfeit.", "Fuel, explosives, fireworks, compressed gas or other hazardous materials.", "Weapons and ammunition.", "Anything alive, and fresh food until the cold room opens.", "Cash, gold and other valuables we can't insure."]))
    s.W("/rent-space/", "Rent space | Stockley", "Rent a bin, a shelf or a pallet spot in Stockley's robotic warehouse.", rent)

    rob = hero("The robots", "The robots", "Our robots are small, battery powered and built to be repaired. We plan to design and build them ourselves.")
    rob += sec("floor", "Floor robots", "Floor robots that lift shelves",
               ul(["Low, flat robots that drive under a shelf, lift it a few centimeters and carry it.", "Floor markers and cameras guide them; no tracks to install.",
                   "They charge themselves at docking pads between jobs.", "Every part is swappable by hand in a few minutes."]))
    rob += sec("stations", "Stations", "Stations built for people",
               ul(["Shelves arrive at waist height, so nobody bends or climbs.", "A light shows which bin; a scale checks the weight.", "Breaks whenever anyone wants one. The robots wait."]))
    rob += sec("software", "Software", "Software we write and publish",
               "<p>The software that plans robot routes, places items and keeps counts is written in Rust and published as public domain. AI helps plan where things go; people make every decision about people.</p>")
    s.W("/robots/", "The robots | Stockley", "Stockley's floor robots, packing stations and open software.", rob)

    saf = hero("Safety", "Safety first, always", "A warehouse with robots is only good if it is safe for the people inside it.")
    saf += sec("zones", "Zones", "Robots and people work apart",
               ul(["Robots drive only inside a fenced robot field. People stay outside it.", "To enter the field, a person locks the zone from a panel; every robot in it stops.",
                   "Emergency stop buttons at every station and every gate.", "Robots slow down and stop when their sensors see anything unexpected."]))
    saf += sec("work", "Work", "Safe work for people",
               ul(["Lifting aids for heavy items, and two-person lifts above set weights.", "Electric lifts only, driven by trained team members.", "Clear aisles, good light, cool air in Texas summers.", "Anyone can stop work if something looks unsafe."]))
    saf += sec("fire", "Fire", "Fire and batteries",
               "<p>Sprinklers cover the whole building, robot batteries charge on fire-safe pads, and hazardous goods are never stored.</p>")
    s.W("/safety/", "Safety | Stockley", "How Stockley keeps people safe around robots, lifts and batteries.", saf)

    bld = hero("The building", "The building", "One tall, simple building near Austin, built for robots on the inside and good work for people.")
    bld += f'<section class="dz"><div class="prose">{facts([("Austin, TX", "Our first warehouse"), ("Robot field", "Dense shelves, narrow lanes"), ("Pallet area", "For big and heavy goods"), ("Solar roof", "Power for robots and lights")])}</div></section>'
    bld += sec("plan", "The plan", "How the building is laid out",
               ul(["Docks on one side for trucks coming in and going out.", "The robot field in the middle: shelves, lanes and charging pads.", "Stations along the edge, with daylight and windows.", "A pallet area, a repair shop for robots, and a break room with real food."]))
    s.W("/building/", "The building | Stockley", "The plan for Stockley's first robotic warehouse near Austin, Texas.", bld)
    s.finish("Receiving and packing, robot care and repair, software and data, safety and facilities. Every role is part-time and paid by the hour.",
             "<h2>What renters store</h2><p>When we open, we'll keep only what we need to store and return your things. Photos of your items are yours, and we never sell them.</p>")


# ====================================================================== STOREWELL
def storewell():
    S = dict(domain="storewell.ai", name="Storewell",
        icon=icon("#6b3a1f", '<rect x="10" y="15" width="28" height="22" rx="3" fill="none" stroke="#fbeee4" stroke-width="3"/>'
                  '<path d="M10 22h28" stroke="#fbeee4" stroke-width="3"/><path d="M15 27h18M15 32h18" stroke="#f0a96b" stroke-width="2.4"/>'),
        c=colors("#9a4a1f", "#faf6f2", "#21160f", "#62554b", "#f2e6dc", "#f0a96b", "#120d0a", "#21170f"),
        nav=[("/units/", "Units"), ("/access/", "Getting in"), ("/care/", "Care and safety"), ("/rules/", "What you can store")],
        desc="Storewell runs private self-storage facilities we own, starting in the Seattle area. Clean units in every size, entry with BioLock, and people on site who care.",
        careers=("We're looking for builders, or those aspiring to become one. At Storewell that means people who run a storage facility well: "
                 "keeping it clean and safe, helping people move in and out, fixing doors and lights, and looking after every unit as if it were their own. We are not open yet."))
    s = Site(S, "storewell")
    art = ('<svg viewBox="0 0 840 560" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="840" height="560" fill="var(--soft)"/>'
           '<circle cx="700" cy="110" r="46" fill="#f0a96b" opacity=".8"/><path d="M0 460 H840 V560 H0Z" fill="var(--a)" opacity=".14"/>'
           '<rect x="80" y="200" width="680" height="260" rx="10" fill="var(--card)" stroke="var(--a)" stroke-width="3"/>'
           '<path d="M60 205 L420 120 L780 205" fill="none" stroke="var(--a)" stroke-width="5" stroke-linejoin="round"/>'
           + "".join(f'<g transform="translate({110 + i * 130} 270)"><rect width="100" height="190" rx="6" fill="var(--a)" opacity="{.25 + (i % 2) * .25}"/>'
                     + "".join(f'<path d="M8 {14 + k * 16} H92" stroke="var(--card)" stroke-width="2" opacity=".6"/>' for k in range(11)) + '</g>' for i in range(5))
           + '<rect x="380" y="225" width="80" height="26" rx="6" fill="var(--a)"/></svg>')
    st = status("<b>Not open yet.</b> Our first Storewell is planned for the Seattle area. We don't own a facility yet and can't rent units yet. "
                "This site is our plan and our organization model.")
    home = f"""<section class="hero"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="storewell"></div>
<span class="eyebrow">Private self-storage</span><h1>A safe, clean place for your things.</h1>
<p class="lede">Storewell runs self-storage facilities that we own, starting in the Seattle area. Units in every size, entry with your fingerprint or face, and people on site who care.</p>
<div class="btns"><a class="btn" href="/units/">See the units</a><a class="btn ghost" href="/access/">Getting in</a></div></div>
<div class="hero-art">{art}</div></section>
{st}
<section class="sec"><h2>Why Storewell</h2>
{cards([("Every size", "From a locker for a few boxes to a drive-up unit for a whole home."),
        ("Clean and dry", "Climate-controlled indoor units keep out heat, cold and damp."),
        ("No keys, no codes", "Open the gate and your unit with BioLock: your fingerprint or face. Nothing to lose or copy."),
        ("People on site", "Our team is on site every day to help you move in, find a cart or fix a problem."),
        ("Free moving help", "Carts, dollies and a loading dock, free to use."),
        ("Owned, not leased", "We own every facility, so we can take care of it for the long run.")])}</section>
<section class="sec"><h2>Moving in</h2>{flow(["Choose", "Sign in", "Move in", "Come back"], ["Pick a size online|or at the counter", "BioLock at the|kiosk, once", "Free carts and|a loading dock", "Any day, your|fingerprint or face"])}</section>"""
    s.W("/", "Storewell | Private self-storage in the Seattle area", S["desc"], home)

    units = hero("Units", "Units for every need", "Every unit is clean, dry and lit, with smooth floors and a solid door.")
    units += f'<section class="dz"><div class="prose">{kv([("Locker", "About the size of a closet. A few boxes, seasonal things, files."), ("Small", "Like a walk-in closet. A studio apartment's worth of boxes and small furniture."), ("Medium", "Like a small bedroom. A one-bedroom home."), ("Large", "Like a one-car garage. A two- or three-bedroom home."), ("Drive-up", "Pull your truck to the door. A whole house, tools or a workshop."), ("Vehicle", "Covered spots for a car, boat or trailer, planned for some sites.")])}</div></section>'
    units += sec("climate", "Climate", "Climate control", "<p>Indoor units stay within a steady temperature and humidity range all year, which protects wood, paper, photos, electronics and fabric. Drive-up units are dry and sealed but not heated or cooled.</p>")
    units += sec("help", "Help choosing", "Not sure what size?", "<p>Our team can help you pick, and you can switch to a bigger or smaller unit any time it's free.</p>")
    s.W("/units/", "Units | Storewell", "Storewell unit sizes, from lockers to drive-up units, with climate control.", units)

    acc = hero("Getting in", "Getting in", "No keys to lose, no codes to share, no app to download.")
    acc += sec("biolock", "BioLock", "Your fingerprint or face opens the gate and your unit",
               ul(["Sign in once at our kiosk with BioLock. It stays on our kiosk; you never need your phone.", "At the gate and at your unit's door, a reader opens for you and only you.",
                   "Add family or helpers you trust, and remove them any time.", "Every opening is logged, so you can see who came and when."]))
    acc += sec("hours", "Hours", "Hours", "<p>The gate opens early and closes late every day. Our team is on site during the day for help, and the facility is watched day and night.</p>")
    acc += sec("pay", "Paying", "Paying", "<p>You pay at the counter kiosk, with no paper receipts. Paying runs on Paywell, the pay platform our organizations share.</p>")
    s.W("/access/", "Getting in | Storewell", "How you get into Storewell with BioLock, our hours, and how paying works.", acc)

    care = hero("Care and safety", "We look after the building, so your things are safe", "Good storage is mostly good care: dry roofs, bright halls, working doors and people who notice.")
    care += sec("watch", "Watching", "Watched, not snooped on", ul(["Cameras cover gates, halls and the yard. There are never cameras inside units.", "Bright lights everywhere, all night.", "Every door is alarmed and every entry is logged."]))
    care += sec("pests", "Clean", "Clean and pest-free", ul(["Halls cleaned daily, units cleaned between renters.", "Pest prevention by sealing gaps and keeping food out, using the gentlest methods that work.", "Leaks fixed the same day."]))
    care += sec("fire", "Fire", "Fire safety", ul(["Sprinklers and smoke detection in every building.", "No fuel, propane or chemicals allowed inside.", "Fire lanes kept clear at all times."]))
    s.W("/care/", "Care and safety | Storewell", "How Storewell keeps your things safe: cameras outside units only, clean halls, fire safety.", care)

    rules = hero("What you can store", "What you can and can't store", "Most things are welcome. A few aren't, to keep everyone safe.")
    rules += sec("yes", "Welcome", "Welcome", ul(["Furniture, boxes, clothes and books.", "Tools, bikes and sports gear.", "Business stock and files.", "Cars, boats and trailers in vehicle spots."]))
    rules += sec("no", "Not allowed", "Not allowed", ul(["People or animals. Nobody can live or sleep in a unit.", "Food and anything that rots.", "Fuel, propane, paint thinner, fireworks and other hazardous materials.", "Weapons and ammunition.", "Anything illegal or stolen."]))
    rules += sec("leaving", "Leaving", "If you can't pay", "<p>Life happens. If you fall behind, we talk with you first and give you time and choices. We follow every state rule about notices before anything else happens to a unit.</p>")
    s.W("/rules/", "What you can store | Storewell", "What Storewell welcomes, what isn't allowed, and how we handle late payments.", rules)
    s.finish("Facility care, moving-day help, door and building repair, cleaning, and the counter. Every role is part-time and paid by the hour.",
             "<h2>Entry logs</h2><p>When we open, the log of who opened your unit is yours to see. BioLock keeps no image of your face or fingerprint, only what it needs to know it's you.</p>")


# ====================================================================== CREWWELL
def crewwell():
    S = dict(domain="crewwell.ai", name="Crewwell",
        icon=icon("#13385a", '<circle cx="17" cy="20" r="5" fill="#ffd27a"/><circle cx="31" cy="20" r="5" fill="#ffd27a"/>'
                  '<path d="M9 36c1-6 5-9 8-9s7 3 8 9M23 36c1-6 5-9 8-9s7 3 8 9" fill="none" stroke="#e9f0f7" stroke-width="3" stroke-linecap="round"/>'),
        c=colors("#1d5b8f", "#f4f7fa", "#0f1b26", "#4b5a68", "#e2ecf5", "#8cc4f2", "#0a1118", "#122130"),
        nav=[("/crews/", "Our crews"), ("/marine/", "Ship and boat crews"), ("/road/", "Road and site crews"), ("/storm/", "Storm crews"), ("/training/", "Training")],
        desc="Crewwell builds and sends out trained field crews: crews for ships and boats, road and site crews, and storm-response crews. Based in Bradenton, Florida.",
        careers=("We're looking for builders, or those aspiring to become one. At Crewwell that means people who like real work outside: "
                 "deckhands and engine crew, cooks at sea, road and site crews, equipment operators and storm-response crews. We train you. We are just starting, so this is the team we are building."))
    s = Site(S, "crewwell")
    art = ('<svg viewBox="0 0 840 560" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="840" height="560" fill="var(--soft)"/>'
           '<path d="M0 360 Q210 330 420 360 T840 350 V560 H0Z" fill="var(--a)" opacity=".22"/>'
           '<path d="M120 330 h300 l-40 50 h-220z" fill="var(--card)" stroke="var(--a)" stroke-width="4" stroke-linejoin="round"/>'
           '<rect x="210" y="270" width="120" height="60" rx="6" fill="var(--card)" stroke="var(--a)" stroke-width="4"/>'
           '<path d="M270 270 V200" stroke="var(--a)" stroke-width="4"/><path d="M270 205 l40 18 -40 18" fill="#ffd27a"/>'
           '<path d="M460 470 L840 420" stroke="var(--fg)" stroke-width="40" opacity=".18"/>'
           '<path d="M470 466 L830 418" stroke="#ffd27a" stroke-width="4" stroke-dasharray="26 22"/>'
           '<g transform="translate(560 360)"><rect width="110" height="44" rx="8" fill="#ffd27a"/><rect x="70" y="-26" width="40" height="30" rx="5" fill="#ffd27a"/>'
           '<circle cx="22" cy="50" r="12" fill="var(--fg)"/><circle cx="90" cy="50" r="12" fill="var(--fg)"/></g>'
           + "".join(f'<path d="M{700 + i * 34} 440 l12 -30 12 30z" fill="#ff8a3d"/>' for i in range(3)) + '</svg>')
    st = status("<b>Just starting.</b> Crewwell has no crews in the field yet. We are writing our training and safety plans and getting ready to hire. "
                "Every crew will hold the licenses and credentials its work requires before it goes out.")
    home = f"""<section class="hero"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="crewwell"></div>
<span class="eyebrow">Field crews</span><h1>Trained crews, ready to go.</h1>
<p class="lede">Crewwell builds and sends out crews for the work that happens outside: on ships and boats, on roads and building sites, and after storms. Based in Bradenton, Florida.</p>
<div class="btns"><a class="btn" href="/crews/">Our crews</a><a class="btn ghost" href="/training/">Training</a></div></div>
<div class="hero-art">{art}</div></section>
{st}
<section class="sec"><h2>Three kinds of crews</h2>
{cards([("Ship and boat crews", "Deck, engine and galley crews for ships and electric boats, from harbor runs to long voyages."),
        ("Road and site crews", "Crews that build and repair roads, paths, drainage and building sites, with their own equipment."),
        ("Storm crews", "Crews that clear roads, tarp roofs and get power and water back after hurricanes and floods.")])}</section>
<section class="sec"><h2>How a crew goes out</h2>{flow(["Ask", "Plan", "Gear up", "Work", "Wrap up"], ["The job comes|in", "Crew, safety plan|and equipment", "Checked tools,|trucks and boats", "One crew, one|job, done right", "Photos, notes,|lessons learned"])}</section>
<section class="sec"><h2>What every crew shares</h2>
{cards([("Safety before speed", "A written safety plan for every job, a briefing every morning, and anyone can stop work."),
        ("Trained and credentialed", "Every crew member holds the training and licenses their work needs, and we pay for it."),
        ("Self-organized", "No bosses. Each crew plans its own work and the person closest to a problem fixes it."),
        ("Home on time", "Part-time hours, real rest between shifts, and days off whenever you want.")])}</section>"""
    s.W("/", "Crewwell | Field crews for ships, roads and storms", S["desc"], home)

    crews = hero("Our crews", "Our crews", "A crew is a small team that trains together and works together, with the gear it needs.")
    crews += sec("size", "Size", "Small teams that stay together", "<p>Most crews are four to eight people. Staying together means everyone knows the work, the gear and each other, which is safer and faster.</p>")
    crews += sec("who", "Who we serve", "Who we work for", "<p>Our crews work first for the organizations we run alongside: building, shipping, marine and storm work. Over time, they'll work for towns, neighbors and anyone who needs a good crew.</p>")
    crews += sec("gear", "Gear", "Our own gear", ul(["Electric trucks and tools where they can do the job.", "Boats and marine safety gear for crews at sea.", "Equipment kept in our own yard in Bradenton and checked before every job."]))
    s.W("/crews/", "Our crews | Crewwell", "How Crewwell crews are built, who they work for, and the gear they use.", crews)

    mar = hero("Ship and boat crews", "Crews for ships and boats", "Deck, engine and galley crews for harbor boats, electric boats and ships at sea.")
    mar += sec("roles", "Roles", "The work", ul(["Deckhands: lines, anchoring, cargo and keeping the boat clean and safe.", "Engine crew: running and fixing motors, batteries and pumps.", "Galley crew: cooking real meals for everyone on board.", "Captains and mates with the licenses their vessel needs."]))
    mar += sec("credentials", "Credentials", "Licenses and training", ul(["Every crew member at sea holds the merchant mariner credential and basic safety training their vessel requires.", "First aid, firefighting and survival training before the first voyage.", "We pay for every course and the time spent in it."]))
    mar += sec("life", "Life aboard", "Life aboard", "<p>Watches are short, rest is protected, and nobody works past their limits. Food is good and real, and everyone gets time ashore.</p>")
    s.W("/marine/", "Ship and boat crews | Crewwell", "Crewwell deck, engine and galley crews for ships and boats, with the credentials they need.", mar)

    road = hero("Road and site crews", "Road and site crews", "Crews that build and repair roads, paths, drainage and building sites.")
    road += sec("work", "The work", "The work", ul(["Road and path repair, patching and resurfacing.", "Drainage, ditches and culverts that keep water off roads.", "Site prep for buildings: clearing, grading and foundations.", "Work-zone setup that keeps drivers and walkers safe."]))
    road += sec("safety", "Safety", "Work-zone safety", ul(["Every crew follows the national rules for traffic control in work zones.", "Bright gear, barriers and flaggers trained to keep traffic away from the crew.", "Hydration, shade and rest breaks in the Florida heat."]))
    road += sec("quiet", "Neighbors", "Good neighbors", "<p>We tell neighbors before we start, keep noise and dust down, and leave every site cleaner than we found it.</p>")
    s.W("/road/", "Road and site crews | Crewwell", "Crewwell road and site crews: repair, drainage, site prep and safe work zones.", road)

    storm = hero("Storm crews", "Storm crews", "When a hurricane or flood hits, our crews help a town get back on its feet.")
    storm += sec("before", "Before", "Before a storm", ul(["Trucks, chainsaws, tarps and pumps staged and checked.", "Crews rested and briefed, families looked after first."]))
    storm += sec("after", "After", "After a storm", ul(["Clearing roads so help can get through.", "Tarping roofs to keep rain out.", "Pumping water and pulling out wet drywall and flooring.", "Helping neighbors who can't do it themselves."]))
    storm += sec("safe", "Safety", "Staying safe", "<p>Downed power lines are always treated as live, and only trained, equipped crew members cut storm-damaged trees.</p>")
    s.W("/storm/", "Storm crews | Crewwell", "How Crewwell storm crews prepare before hurricanes and help towns recover after.", storm)

    tr = hero("Training", "We train you", "Most of our crew members learn on the job with us. We pay for every course and every hour of training.")
    tr += sec("paths", "Paths", "Training paths", kv([("Marine", "Basic safety, first aid, firefighting, then the credential your vessel needs."), ("Road and site", "Workplace safety, traffic control, equipment operation."), ("Storm", "Chainsaw safety, electrical hazard awareness, water damage cleanup."), ("Everyone", "First aid, heat safety and how to stop work when something is wrong.")]))
    tr += sec("how", "How", "How we teach", "<p>Short lessons, then practice with an experienced crew member beside you. When you're ready, you lead.</p>")
    s.W("/training/", "Training | Crewwell", "How Crewwell trains crew members for marine, road, site and storm work.", tr)
    s.finish("Deckhands, engine crew and galley crew, road and site crews, equipment operators and storm-response crews. Every role is part-time and paid by the hour, and we pay for your training.")


# ====================================================================== MAILLEY
def mailley():
    S = dict(domain="mailley.ai", name="Mailley",
        icon=icon("#7a1f1f", '<rect x="10" y="15" width="28" height="19" rx="3" fill="none" stroke="#fdecec" stroke-width="3"/>'
                  '<path d="M11 17l13 10 13-10" fill="none" stroke="#fdecec" stroke-width="3" stroke-linejoin="round"/><circle cx="36" cy="33" r="4" fill="#ffb4a8"/>'),
        c=colors("#b0302e", "#fbf7f6", "#231312", "#62504e", "#f6e5e3", "#ff9d92", "#140b0a", "#24120f"),
        nav=[("/how-it-works/", "How it works"), ("/sending/", "Sending"), ("/receiving/", "Receiving"), ("/coverage/", "Where we go"), ("/the-law/", "What we can carry")],
        desc="Mailley is a delivery service for packages and urgent documents, starting in Austin, Texas and growing across the country, then the world.",
        careers=("We're looking for builders, or those aspiring to become one. At Mailley that means people who get things where they need to go: "
                 "carriers on foot, bike and electric van, sorters, route planners and the people who keep our vans running. We are just starting, so this is the team we are building."))
    s = Site(S, "mailley")
    art = ('<svg viewBox="0 0 840 560" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="840" height="560" fill="var(--soft)"/>'
           '<path d="M0 450 H840 V560 H0Z" fill="var(--a)" opacity=".14"/>'
           '<path d="M90 300 C220 140 420 120 560 200 S760 330 780 250" fill="none" stroke="var(--a)" stroke-width="5" stroke-dasharray="3 14" stroke-linecap="round"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="var(--a)"/>' for x, y in [(90, 300), (330, 150), (560, 200), (780, 250)])
           + '<g transform="translate(300 330)"><rect width="220" height="110" rx="14" fill="var(--card)" stroke="var(--a)" stroke-width="4"/>'
           '<rect x="150" y="18" width="56" height="44" rx="8" fill="var(--a)" opacity=".35"/><circle cx="48" cy="118" r="18" fill="var(--fg)"/><circle cx="172" cy="118" r="18" fill="var(--fg)"/>'
           '<path d="M24 34 h96 M24 56 h70" stroke="var(--a)" stroke-width="6" stroke-linecap="round"/></g>'
           '<g transform="translate(600 360)"><rect width="110" height="76" rx="6" fill="#ffb4a8"/><path d="M0 4 l55 40 55-40" fill="none" stroke="var(--a)" stroke-width="4"/></g></svg>')
    st = status("<b>Just starting.</b> Mailley does not deliver anything yet. We are planning our first routes in Austin, Texas. "
                "In the U.S., only the public postal service may deliver ordinary letters or put anything in a mailbox, so we start with packages and urgent documents, delivered to your door. "
                '<a href="/the-law/">Read what we can carry</a>.')
    home = f"""<section class="hero"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="mailley"></div>
<span class="eyebrow">Delivery, done kindly</span><h1>Your package, carried by people who care.</h1>
<p class="lede">Mailley delivers packages and urgent documents. We start in Austin, Texas, grow across the country, and then go worldwide.</p>
<div class="btns"><a class="btn" href="/how-it-works/">How it works</a><a class="btn ghost" href="/coverage/">Where we go</a></div></div>
<div class="hero-art">{art}</div></section>
{st}
<section class="sec"><h2>How we're different</h2>
{cards([("Electric and quiet", "Electric vans and cargo bikes, and carriers on foot in dense neighborhoods."),
        ("Handed to you", "We hand packages to a person or leave them somewhere safe you choose, with a photo."),
        ("No phone needed", "Send from a counter kiosk near you. No app, no account, no paper receipt."),
        ("Steady routes", "The same carrier on your route each day, who knows your street and your neighbors."),
        ("Careful with your data", "We keep only the address and what we need to deliver, and delete it after."),
        ("Open everything", "Our routes, software and methods are public domain, free for anyone to copy.")])}</section>
<section class="sec"><h2>A package's trip</h2>{flow(["Drop off", "Sort", "Route", "Carry", "Deliver"], ["At a counter|kiosk", "Scanned and|sorted by street", "Planned for the|shortest trip", "Electric van,|bike or on foot", "Handed over,|with a photo"])}</section>"""
    s.W("/", "Mailley | Package and document delivery, starting in Austin", S["desc"], home)

    how = hero("How it works", "How Mailley works", "Drop it off, we sort it, plan the route and carry it to the door.")
    how += sec("hubs", "Hubs", "Sorting hubs", "<p>Each city gets a sorting hub where packages are scanned and sorted by street. Software plans every route each morning for the fewest miles, and carriers adjust it with what they know about their streets.</p>")
    how += sec("between", "Between cities", "Between cities", "<p>Packages travel between our hubs overnight in our own electric trucks where the distance allows, and by rail or air for long trips as our network grows.</p>")
    how += sec("door", "At the door", "At the door", ul(["We hand it to you, or leave it in the safe spot you chose.", "A photo shows where we left it.", "If nobody's home and there's no safe spot, we try again the next day or hold it at a nearby counter."]))
    s.W("/how-it-works/", "How it works | Mailley", "How Mailley sorts, routes and delivers packages and urgent documents.", how)

    send = hero("Sending", "Sending with Mailley", "Bring it to a counter kiosk. We'll do the rest.")
    send += sec("kiosk", "Kiosk", "At the counter kiosk", ul(["Weigh and measure your package right at the kiosk.", "Type the address on the kiosk screen; it checks it for you.", "Pay at the kiosk. Payments run on Paywell. No paper receipt."]))
    send += sec("pack", "Packing", "Packing tips", ul(["Use a sturdy box with room for padding.", "Paper padding is best; we recycle it.", "Seal every seam and write the address clearly too, just in case."]))
    send += sec("no", "Not allowed", "What we won't carry", ul(["Anything illegal.", "Hazardous materials: fuel, batteries that aren't installed in a device, chemicals, fireworks.", "Weapons and ammunition.", "Live animals.", "Cash and other valuables we can't insure."]))
    s.W("/sending/", "Sending | Mailley", "How to send a package with Mailley at a counter kiosk, packing tips and what we won't carry.", send)

    rec = hero("Receiving", "Receiving a delivery", "Most deliveries need nothing from you. Here's what to expect.")
    rec += sec("safe", "Safe spot", "Choose your safe spot", "<p>Tell your carrier, or the kiosk, where you'd like packages left: a porch, a side door or a neighbor. We'll stick to it.</p>")
    rec += sec("sign", "Signing", "When we need you", "<p>For urgent documents and anything the sender asks to be signed for, we hand it to you in person. Confirm with BioLock on the carrier's device: your fingerprint or face, no pen and no phone.</p>")
    rec += sec("missed", "Missed it", "If you miss us", "<p>We try again the next day, or you can pick it up at the nearest counter.</p>")
    s.W("/receiving/", "Receiving | Mailley", "What to expect when Mailley delivers: safe spots, signing with BioLock and missed deliveries.", rec)

    cov = hero("Where we go", "Where we go", "One city first, done well. Then the country. Then the world.")
    cov += f'<section class="dz"><div class="prose">{kv([("First", "Austin, Texas: our first hub and routes."), ("Next", "Other cities in Texas, linked by our own electric trucks."), ("Then", "Cities across the country, one hub at a time."), ("Later", "Other countries, following each country's own postal laws.")])}</div></section>'
    cov += sec("why", "Why slow", "Why we grow one city at a time", "<p>A delivery network is only as good as its worst route. Each new city opens when its hub, its carriers and its routes are ready, not before.</p>")
    s.W("/coverage/", "Where we go | Mailley", "Mailley starts in Austin, Texas, then grows across the country and the world.", cov)

    law = hero("What we can carry", "What we can carry, honestly", "Mail is one of the most regulated things there is. Here is what that means for us.")
    law += sec("letters", "Letters", "Ordinary letters belong to the public postal service",
               "<p>In the U.S., federal law gives the public postal service the sole right to carry ordinary letters, with a few exceptions. One exception covers extremely urgent letters, which may be carried privately when they meet strict delivery-time or charge conditions. Packages and parcels are not covered by this rule.</p>")
    law += sec("mailboxes", "Mailboxes", "We never use your mailbox",
               "<p>Federal law also says only the public postal service may put things in a home or office mailbox. So we never use mailboxes. We hand deliveries to you or leave them in the safe spot you choose.</p>")
    law += sec("start", "Our start", "So we start with",
               ul(["Packages and parcels of every size we can carry safely.", "Urgent documents that meet the legal conditions for private carriage.", "Deliveries between organizations and from shops to homes."]))
    law += sec("world", "Abroad", "Other countries", "<p>Every country has its own postal laws. We'll learn and follow each one before we deliver there.</p>")
    s.W("/the-law/", "What we can carry | Mailley", "What the law lets a private delivery service carry in the U.S., and how Mailley follows it.", law)
    s.finish("Carriers on foot, bike and electric van, sorters, route planners, van care and the counter. Every role is part-time and paid by the hour.",
             "<h2>Delivery details</h2><p>When we deliver, we keep the names, addresses and photos we need to deliver and answer questions, then delete them. We never sell or share them.</p>")


BUILDERS = {"stockley": stockley, "storewell": storewell, "crewwell": crewwell, "mailley": mailley}

if __name__ == "__main__":
    want = [a.replace(".ai", "") for a in sys.argv[1:]] or list(BUILDERS)
    for k in want:
        shutil.rmtree(os.path.join(ROOT, k + ".ai"), ignore_errors=True)
        BUILDERS[k]()
