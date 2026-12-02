"""Builds platewell.ai (multi-page). Run `python3 tools/sites-gen/platewell.py`, then
`python3 tools/research-gen/build.py platewell.ai`, `python3 tools/site-shell/apply.py`, `python3 tools/bonus-diagram/apply.py`, push main.
Images: domain-sites/platewell.ai/img/*.webp from tools/sites-gen/gen.py platewell.ai (prompts.json).
Until an image exists, img() draws a clean plate panel so the page never shows a broken image.
Shell, CSS, fair pay and careers come from grove.py (the shared multi-page template)."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Homegrove ----------")])  # esc, CSS, img, page, rel, write, fair_pay, careers, CAREERS_JS

ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#2e6b3f"/>'
        '<circle cx="24" cy="25" r="13" fill="none" stroke="#fbf6ea" stroke-width="3.4"/>'
        '<circle cx="24" cy="25" r="6.5" fill="none" stroke="#fbf6ea" stroke-width="2" opacity=".6"/>'
        '<path d="M27 8c5 0 8 3 8 7-5 0-8-3-8-7z" fill="#f2b950"/></svg>')

_img = img
def img(name, alt, prio=False):
    """Real photo when it exists; until then a clean drawn plate panel (never a broken image)."""
    if os.path.exists(os.path.join(ROOT, "platewell.ai", "img", name + ".webp")):
        return _img(name, alt, prio)
    return ('<div class="ph" role="img" aria-label="' + esc(alt) + '"><svg viewBox="0 0 840 560" style="display:block;width:100%;height:auto">'
            '<defs><linearGradient id="g' + name + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--soft)"/><stop offset="1" stop-color="var(--line)"/></linearGradient></defs>'
            '<rect width="840" height="560" fill="url(#g' + name + ')"/>'
            '<circle cx="420" cy="290" r="170" fill="var(--card)" stroke="var(--a)" stroke-width="10" opacity=".95"/>'
            '<circle cx="420" cy="290" r="110" fill="none" stroke="var(--a)" stroke-width="4" opacity=".35"/>'
            '<path d="M470 120c50 0 80 30 80 70-50 0-80-30-80-70z" fill="var(--a)" opacity=".75"/></svg></div>')

S = dict(domain="platewell.ai", name="Platewell", icon=ICON,
    c=dict(bg="#fbf8f1", fg="#1d2018", mut="#5d6355", card="#ffffff", line="#e7e2d4", a="#2e6b3f", aT="#ffffff", soft="#eff0e2",
           dbg="#11140f", dfg="#eef0e8", dmut="#a9b0a0", dcard="#191d16", dline="#2a3025", da="#8fd19e", daT="#11140f", dsoft="#20261c"),
    nav=[("/menu/", "Menu"), ("/restaurant/", "Dining room"), ("/drive-through/", "Drive-through"), ("/delivery/", "Delivery"), ("/farms/", "Farms"), ("/designs/", "Open designs")],
    desc="Platewell is a restaurant chain with sit-down dining, a drive-through and our own delivery. Real food cooked from scratch, sourced locally from our partner farms, made and delivered by our own team. Nothing is outsourced.",
    careers="We're building a team of cooks, bakers, servers, hosts, drive-through crew, delivery drivers, dishwashers, farm partners, food safety leads and restaurant managers. Every one of them works for Platewell. Tell us what you do and how we can reach you.",
    llms="Platewell is a restaurant chain in planning, with three ways to eat: a sit-down dining room, a drive-through and its own delivery. Every cook, server, drive-through crew member and delivery driver is a Platewell employee; nothing is outsourced and we do not use third-party delivery apps. All food is made by Platewell or our partners and grown by our partner farms, sourced locally. Nothing is imported. Cooked from scratch on electric induction kitchens, with no tipping. The first restaurant is not open yet. Designs, recipes, plans and research are public domain (CC0).")

PRE = '<p class="notice"><b>Coming soon.</b> Platewell is in planning. Our first restaurant is not open yet. We are writing the menu, designing the restaurant and drive-through, signing up partner farms and publishing everything as we go.</p>'
OWN = '<p class="notice"><b>All Platewell, all the way.</b> Every cook, server, drive-through crew member and delivery driver works for Platewell. We do not outsource anything, and we do not use delivery apps. All our food is made by Platewell or our partners, grown by our partner farms and sourced locally. Nothing is imported, and nothing is made or grown overseas.</p>'

EXTRA_CSS = """<style>
.dz{border-top:1px solid var(--line);padding:56px 0}.dz:first-of-type{border-top:0}
.dz .split{align-items:start}.dz h2{margin-bottom:8px}.tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.dz ul.ticks{grid-template-columns:1fr}.src{font-size:15px;color:var(--mut)}.src a{color:var(--a)}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}.jump a{padding:8px 16px;border-radius:999px;background:var(--soft);text-decoration:none;font-weight:600;font-size:15px}
.dish{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px;margin-top:20px}
.dish .card h3{margin-bottom:4px}.dish .card p.in{font-size:15px;margin-top:8px}.dish .card .al{display:block;font-size:13px;color:var(--a);font-weight:700;margin-top:10px;letter-spacing:.02em}
.menu-sec{padding:56px 0;border-top:1px solid var(--line)}.menu-sec .split{align-items:center;margin-bottom:8px}
.diagram svg text{font:600 15px system-ui,sans-serif;fill:var(--fg)}.diagram svg .m{fill:var(--mut);font-weight:500;font-size:13px}
.diagram svg .z{fill:var(--soft);stroke:var(--line);stroke-width:2}.diagram svg .k{fill:var(--a);opacity:.16;stroke:var(--a);stroke-width:2}
.diagram svg .ln{fill:none;stroke:var(--a);stroke-width:4;stroke-linecap:round;stroke-dasharray:2 10}.diagram figcaption{color:var(--mut);font-size:15px;padding:10px 4px 0}
</style>"""


def pg(title, desc, body, path, ld=None):
    out = page(S, title, desc, body, path, ld)
    out = out.replace("</head>", EXTRA_CSS + "</head>", 1)
    foot = ('<footer><span>&copy; Platewell</span><a href="/designs/">Open designs</a><a href="/fair-pay/">Fair pay</a>'
            '<a href="/careers/">Careers</a><a href="/privacy/">Privacy</a></footer>')
    out = re.sub(r"<footer>.*?</footer>", lambda _: rel(foot, path), out, count=1, flags=re.S)
    return out


def src(*links):
    return '<p class="src">Sources: ' + " · ".join(f'<a href="{u}" rel="noopener">{esc(t)}</a>' for t, u in links) + "</p>"


OUT = os.path.join(ROOT, S["domain"])

# ---------------------------------------------------------------- sources used inline
SRC_UPF = ("Hall et al., Cell Metabolism 2019 (NIH)", "https://www.nih.gov/news-events/news-releases/nih-study-finds-heavily-processed-foods-cause-overeating-weight-gain")
SRC_PLATE = ("Harvard Healthy Eating Plate", "https://nutritionsource.hsph.harvard.edu/healthy-eating-plate/")
SRC_DGA = ("Dietary Guidelines for Americans 2020-2025", "https://www.dietaryguidelines.gov/sites/default/files/2020-12/Dietary_Guidelines_for_Americans_2020-2025.pdf")
SRC_SALT = ("WHO: salt reduction", "https://www.who.int/news-room/fact-sheets/detail/salt-reduction")
SRC_PREDIMED = ("Estruch et al., NEJM 2018 (PREDIMED)", "https://pubmed.ncbi.nlm.nih.gov/29549354/")
SRC_ALLERGY = ("FDA: food allergies", "https://www.fda.gov/food/food-labeling-nutrition/food-allergies")
SRC_SESAME = ("FDA: sesame, the ninth major allergen", "https://www.fda.gov/food/food-allergies/faster-act-sesame-ninth-major-food-allergen")
SRC_CODE = ("FDA Food Code 2022", "https://www.fda.gov/food/fda-food-code/food-code-2022")
SRC_HACCP = ("FDA: HACCP principles", "https://www.fda.gov/food/hazard-analysis-critical-control-point-haccp/haccp-principles-application-guidelines")
SRC_RETAILHACCP = ("FDA: managing food safety at retail", "https://www.fda.gov/food/hazard-analysis-critical-control-point-haccp/managing-food-safety-manual-voluntary-use-haccp-principles-operators-food-service-and-retail")
SRC_CDC = ("CDC: food poisoning facts", "https://www.cdc.gov/food-safety/data-research/facts-stats/index.html")
SRC_MENU = ("FDA: menu labeling requirements", "https://www.fda.gov/food/food-labeling-nutrition/menu-labeling-requirements")
SRC_PFAS = ("FDA: PFAS grease-proofing phase-out", "https://www.fda.gov/food/process-contaminants-food/market-phase-out-grease-proofing-substances-containing-pfas")
SRC_WASTE = ("EPA Wasted Food Scale", "https://www.epa.gov/sustainable-management-food/wasted-food-scale")
SRC_HUB = ("USDA Regional Food Hub Resource Guide", "https://www.ams.usda.gov/sites/default/files/media/Regional%20Food%20Hub%20Resource%20Guide.pdf")
SRC_LOCAL = ("USDA ERS: local foods", "https://www.ers.usda.gov/topics/food-markets-prices/local-foods")
SRC_GAS = ("Stanford: pollution in commercial kitchens with gas stoves, 2026", "https://news.stanford.edu/stories/2026/10/pollution-levels-commercial-kitchens-gas-stoves")
SRC_GASEOS = ("Eos: cooking with gas and work environments", "https://eos.org/articles/cooking-with-gas-creates-unhealthy-work-environments")
SRC_QSR = ("QSR 2024 Drive-Thru Report", "https://www.qsrmagazine.com/growth/fast-casual/the-2024-qsr-drive-thru-report/")
SRC_INTOUCH = ("Intouch Insight drive-thru study", "https://intouchinsight.com/resources/studies/drive-thru")
SRC_ELEV = ("Chick-fil-A elevated drive-thru, 2024", "https://www.chick-fil-a.com/press-room/chick-fil-a-opens-first-elevated-drive-thru-concept")
SRC_FACE = ("Chick-fil-A: behind the scenes of the drive-thru", "https://www.chick-fil-a.com/press-room/drive-thru-behind-the-scenes")
SRC_QSR17 = ("QSR 2017 Drive-Thru Study", "https://www.qsrmagazine.com/reports/drive-thru-2017-chickfila/")
SRC_IPAD = ("9to5Mac: handheld ordering in drive-through lanes, 2021", "https://9to5mac.com/2021/02/22/chick-fil-a-ipad-ordering-system/")
SRC_MQTT = ("OASIS MQTT 5.0 standard", "https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html")
SRC_SW = ("MDN: using service workers", "https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers")
SRC_OFFLINE = ("web.dev: the offline cookbook", "https://web.dev/articles/offline-cookbook")
SRC_WEBAUTHN = ("W3C Web Authentication (passkeys) Level 3", "https://www.w3.org/TR/webauthn-3/")
SRC_IP = ("IEC 60529: degrees of protection (IP code)", "https://law.resource.org/pub/us/cfr/ibr/inc/iec/iec.60529.2013.pdf")
SRC_RUGGED = ("Zebra: understanding ruggedness", "https://www.zebra.com/content/dam/zebra_new_ia/en-us/solutions-verticals/product/Mobile_Computers/guide/mobile-computers-guide-understanding-ruggedness.pdf")
SRC_CELL = ("IEC 62133-2: safety of lithium cells", "https://webstore.iec.ch/en/publication/32662")
SRC_EUBATT = ("EU Batteries Regulation 2023/1542", "https://eur-lex.europa.eu/eli/reg/2023/1542")
SRC_WPA3 = ("Wi-Fi Alliance: WPA3 specification", "https://www.wi-fi.org/system/files/WPA3%20Specification%20v3.4.pdf")
SRC_PCI = ("PCI Security Standards Council: PCI DSS v4.0", "https://blog.pcisecuritystandards.org/pci-dss-v4-0-resource-hub")
SRC_CM5 = ("Raspberry Pi Compute Module 5", "https://www.raspberrypi.com/products/compute-module-5/")
SRC_PMOS = ("postmarketOS", "https://postmarketos.org/")
SRC_KICAD = ("KiCad: open circuit board design", "https://www.kicad.org/about/kicad/")
SRC_OSHWA = ("OSHWA open hardware certification", "https://certification.oshwa.org/requirements.html")
SRC_PROP22 = ("CalMatters: Prop 22 upheld, 2024", "https://calmatters.org/economy/2024/07/prop-22-california-gig-work-law-upheld/")
SRC_DELIVTEMP = ("Alameda County: delivery food safety", "https://deh.acgov.org/deh-assets/docs/DeliveryFoodSafety.pdf")
SRC_CARGO = ("Seattle zero-emission delivery pilot report", "https://www.seattle.gov/documents/departments/sdot/parkingprogram/curbside%20climate/seattle%20c40_zef_final%20report_layout.pdf")
SRC_ADA = ("ADA Title III primer", "https://www.ada.gov/resources/title-iii-primer")
SRC_QUITS = ("BLS: quits in accommodation and food services, 2026", "https://www.bls.gov/opub/ted/2026/quits-rate-3-5-percent-in-accommodation-and-food-services-august-2026.htm")

# ---------------------------------------------------------------- home
FEATS = [
    ("Cooked from scratch", "Stocks, sauces, dressings, breads and desserts are made in our own kitchens every day. If a dish needs it, we make it."),
    ("Sourced locally", "Our vegetables, fruit, grains, eggs, dairy and meat are grown and raised by our partner farms, sourced locally. Nothing is imported and nothing comes from far away."),
    ("Our own team, every step", "The cook who makes your food, the server who brings it, the crew at the window and the driver at your door all work for Platewell. Nothing is outsourced."),
    ("No delivery apps", "We deliver our own food in our own vehicles with our own drivers. We never hand your meal to an app or a stranger."),
    ("Three ways to eat", "Sit down in the dining room, drive through on the way somewhere, or have it brought to your door, hot."),
    ("No tipping", "Our team is paid a guaranteed wage plus daily bonuses. You will never see a tip screen."),
    ("Open, all of it", "Our recipes, restaurant plans, kitchen layouts and research are public domain. Anyone can use them."),
]


def home():
    fc = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in FEATS)
    body = f"""<section class="hero"><div><span class="eyebrow">Platewell</span><h1>Real food, three ways.</h1>
<p class="lede">Sit down with us, drive through, or let our own drivers bring it home. Cooked from scratch, sourced locally, made by people who all work for Platewell.</p>
{PRE}<div class="btns"><a class="btn" href="/menu/">See the menu</a><a class="btn ghost" href="/restaurant/">Our restaurant</a></div></div>
{img("hero", "A warm, bright Platewell dining room at golden hour with wood tables, plants and an open kitchen", True)}</section>
<section class="sec"><h2>Three ways to eat</h2><p class="sub">One kitchen in the middle of every restaurant feeds all three. The same food, the same cooks, the same care, whether you sit down, drive through or stay home.</p>
<div class="tiles">
<a class="d" href="/restaurant/">{img("dining", "Friends sharing plates at a long wooden table in the Platewell dining room")}<div class="t"><h3>Dining room</h3><p>Sit down, slow down. Real plates, real glasses, a server who knows the farm.</p></div></a>
<a class="d" href="/drive-through/">{img("drive", "A covered two-lane drive-through with a wood canopy and plants at a Platewell restaurant")}<div class="t"><h3>Drive-through</h3><p>Two lanes under one covered roof, with crew who take your order face to face. Hot food in your hand, fast.</p></div></a>
<a class="d" href="/delivery/">{img("delivery", "A Platewell delivery driver handing a sealed, insulated bag to a neighbor at a front door")}<div class="t"><h3>Delivery</h3><p>Our own drivers, our own electric vehicles. Close enough to arrive hot.</p></div></a>
</div></section>
<section class="sec split"><div>{img("bowl", "A Platewell harvest bowl with roasted vegetables, grains, greens, a soft egg and herb sauce")}</div><div><h2>Food that is mostly food</h2>
<p>Most of what we serve is vegetables, fruit, whole grains, beans, eggs, fish, chicken and meat, cooked simply in olive oil with herbs and spices. Plates built the way nutrition researchers suggest: half vegetables and fruit, a quarter whole grains, a quarter protein.</p>
<p>A tightly controlled NIH study found that people ate about 500 more calories a day on a diet of heavily processed food than on a diet of whole foods matched for sugar, fat and salt. So we cook from whole foods, and we go easy on salt.</p>
{src(SRC_UPF, SRC_PLATE, SRC_SALT)}<a class="btn" href="/menu/">See the menu</a></div></section>
<section class="sec"><h2>Why Platewell</h2><p class="sub">We want a restaurant where the food is good for you, the people who make it are treated well, and nobody in the chain is a stranger.</p>
<div class="cards">{fc}</div></section>
<section class="sec split flip"><div>{img("farm", "A farmer and a Platewell chef walking a row of greens on a small local farm in the morning")}</div><div><h2>Grown by our partner farms</h2><p>Every Platewell restaurant is matched with partner farms close by. We plan menus around what they grow, commit to buying ahead of the season, and share our plans with them openly.</p><p>All our food is made by Platewell or our partners, and it is all sourced locally. We do not import anything.</p><a class="btn ghost" href="/farms/">Meet the farms</a></div></section>
<section class="sec split"><div>{img("ebike", "A Platewell delivery driver riding an electric cargo bike with an insulated food box down a quiet street")}</div><div><h2>Our drivers work for us</h2><p>Every Platewell delivery driver is a Platewell employee, trained in food safety, driving our own electric bikes and small electric cars. We only deliver as far as food stays hot, and we never hand an order to a delivery app.</p><a class="btn ghost" href="/delivery/">How delivery works</a></div></section>
<section class="sec split flip"><div>{img("kitchen", "Cooks working an open induction kitchen line in a bright restaurant")}</div><div><h2>Open plans, anywhere</h2><p>Our recipes, floor plans, drive-through layout, kitchen line, delivery system and food safety plan are published in full and free to use. A cook with a dream in any town can build on them, with no license and no permission needed.</p><a class="btn" href="/designs/">See the open designs</a></div></section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Everyone at Platewell works part-time for a guaranteed wage plus Bitcoin bonuses for great work, funded by us.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{img("team", "A Platewell kitchen and service team standing together in a bright restaurant before opening")}</div></section>"""
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Platewell", "url": "https://platewell.ai/",
          "slogan": "Real food, three ways.", "logo": "https://platewell.ai/img/og.jpg", "description": S["desc"]}
    write(os.path.join(OUT, "index.html"), pg("Platewell | Real food, three ways: dine in, drive through, delivered", S["desc"], body, "/", ld))


# ---------------------------------------------------------------- menu
AL = lambda s: f'<span class="al">Contains: {esc(s)}</span>' if s else '<span class="al">Free of the nine major allergens</span>'
MENU = [
    ("breakfast", "breakfast", "Breakfast", "Served from opening until late morning, in the dining room, at the window and by delivery.", [
        ("Farm egg plate", "Two soft-scrambled eggs from our partner farms, roasted potatoes, sautéed greens and a slice of our sourdough.", "Eggs, wheat, milk"),
        ("Oat and berry bowl", "Steel-cut oats cooked slowly, berries in season, toasted seeds and a spoon of honey on the side.", ""),
        ("Morning wrap", "Eggs, black beans, peppers, cheddar and green salsa in a whole-wheat tortilla. Built for one hand, made for the drive-through.", "Eggs, wheat, milk"),
        ("Yogurt and fruit", "Thick plain yogurt, fruit from our farms and our own toasted oat granola.", "Milk, tree nuts"),
        ("Sweet potato hash", "Roasted sweet potato, onions, peppers and kale, topped with a fried egg or crispy chickpeas.", "Eggs"),
    ]),
    ("bowls", "bowl", "Bowls", "Our everyday meal. Half vegetables, a quarter whole grains, a quarter protein, and a sauce we make that morning.", [
        ("Harvest bowl", "Roasted seasonal vegetables, farro, greens, a soft egg and green herb sauce.", "Wheat, eggs"),
        ("Chicken and rice bowl", "Herb-roasted chicken, brown rice, charred broccoli, pickled onions and lemon tahini.", "Sesame"),
        ("Salmon bowl", "Seared salmon, sushi rice, cucumber, carrot, avocado, sesame and a ginger dressing.", "Fish, sesame, soy"),
        ("Bean and grain bowl", "Black beans, quinoa, roasted corn, tomatoes, greens and a smoky pepper sauce.", ""),
        ("Steak and greens bowl", "Grass-fed steak from our partner ranches, potatoes, greens, roasted mushrooms and chimichurri.", ""),
    ]),
    ("plates", "plate", "Plates", "Sit-down dinners, also packed for the window and delivery.", [
        ("Roast chicken plate", "Half a chicken roasted on the bone, seasonal vegetables, mashed potatoes and pan juices.", "Milk"),
        ("Fish of the day", "Whatever our partners catch or raise that week, simply cooked with lemon, olive oil and herbs, with grains and greens.", "Fish"),
        ("Braised beef", "Beef slowly braised with root vegetables and herbs, served over polenta.", "Milk"),
        ("Stuffed peppers", "Peppers filled with rice, beans, tomatoes and herbs, baked and finished with cheese or without.", "Milk (optional)"),
        ("Pasta of the season", "Pasta made in our kitchen with whatever vegetables are best that week, olive oil, garlic and parmesan.", "Wheat, eggs, milk"),
    ]),
    ("handhelds", "sandwich", "Sandwiches and wraps", "Made to eat with one hand, at the table or on the road. Bread baked in our own kitchens.", [
        ("Chicken sandwich", "Oven-crisped chicken, slaw, pickles and herb mayo on our soft whole-wheat bun.", "Wheat, eggs"),
        ("Burger", "A grass-fed beef patty from our partner ranches, lettuce, tomato, onion and house sauce on our bun.", "Wheat, eggs, milk"),
        ("Veggie burger", "A patty of beans, grains and roasted vegetables we make in house, with all the same fixings.", "Wheat"),
        ("Turkey and greens wrap", "Roasted turkey, greens, tomato, cucumber and lemon yogurt sauce in a whole-wheat wrap.", "Wheat, milk"),
        ("Grilled cheese and soup", "Our sourdough, sharp cheddar and a cup of tomato soup.", "Wheat, milk"),
    ]),
    ("soups", "soup", "Soups and salads", "Soups made from our own stocks. Salads cut the morning we serve them.", [
        ("Tomato soup", "Roasted tomatoes, onion, garlic and a little cream.", "Milk"),
        ("Chicken and vegetable soup", "Our own stock, chicken, carrots, celery, greens and rice.", ""),
        ("Lentil soup", "Red lentils, carrots, cumin and lemon.", ""),
        ("Big green salad", "Lettuces, herbs, cucumber, radish, seeds and lemon vinaigrette. Add chicken, salmon, egg or beans.", ""),
        ("Grain salad", "Farro, roasted squash, apples, greens, goat cheese and toasted walnuts.", "Wheat, milk, tree nuts"),
    ]),
    ("kids", "kids", "For kids", "Small plates of real food, with a fruit and a vegetable on every one.", [
        ("Little chicken plate", "Oven-crisped chicken strips, carrot sticks, apple slices and yogurt dip.", "Wheat, eggs, milk"),
        ("Pasta with butter or tomato", "Our pasta with butter and parmesan, or tomato sauce, plus cucumbers.", "Wheat, eggs, milk"),
        ("Bean and cheese roll-up", "Black beans and cheese in a warm tortilla, with fruit.", "Wheat, milk"),
        ("Breakfast for dinner", "A scrambled egg, a pancake made with oats and fruit.", "Eggs, wheat, milk"),
    ]),
    ("sides", "sides", "Sides", "", [
        ("Roasted potatoes", "Crispy from the oven, with rosemary and olive oil.", ""),
        ("Seasonal vegetables", "Whatever our farms brought in, roasted or steamed.", ""),
        ("Sourdough and butter", "Baked in our kitchen each morning.", "Wheat, milk"),
        ("Slaw", "Cabbage, carrot and a light vinegar dressing.", ""),
        ("Fruit cup", "Cut fruit from our partner farms.", ""),
    ]),
    ("sweets", "sweets", "Sweets", "Small and made in house, with less sugar than most.", [
        ("Fruit crisp", "Fruit in season under an oat and butter crumble.", "Wheat, milk"),
        ("Dark chocolate pudding", "Smooth, rich and a small cup.", "Milk"),
        ("Oat cookie", "Oats, raisins and a little brown sugar.", "Wheat, eggs, milk"),
        ("Yogurt and honey", "Thick yogurt, local honey and toasted seeds.", "Milk"),
    ]),
    ("drinks", "drinks", "Drinks", "No soda fountains. Water is always free to ask for, and always first.", [
        ("Filtered water, still or sparkling", "Poured at every table, handed out at every window.", ""),
        ("Fresh lemonade", "Lemons, water and a little cane sugar.", ""),
        ("Iced tea", "Brewed every morning, unsweetened.", ""),
        ("Coffee and tea", "Brewed coffee and loose-leaf tea, with milk from our partner dairies.", "Milk (optional)"),
        ("Milk", "Whole or low-fat, from our partner dairies.", "Milk"),
    ]),
]


def menu():
    jump = "".join(f'<a href="#{k}">{esc(t)}</a>' for k, _, t, _, _ in MENU)
    parts = []
    for n, (k, im, title, intro, dishes) in enumerate(MENU):
        cards = "".join(f'<div class="card"><h3>{esc(a)}</h3><p class="in">{esc(b)}</p>{AL(c)}</div>' for a, b, c in dishes)
        flip = " flip" if n % 2 else ""
        intro_p = f"<p>{esc(intro)}</p>" if intro else ""
        parts.append(f"""<section class="menu-sec" id="{k}"><div class="split{flip}"><div>{img(im, title + " at Platewell")}</div><div><span class="tag">Menu</span><h2>{esc(title)}</h2>{intro_p}</div></div>
<div class="dish">{cards}</div></section>""")
    body = f"""<section class="hero"><div><span class="eyebrow">Menu</span><h1 class="sm">The Platewell menu</h1>
<p class="lede">A short menu, cooked from scratch, that changes with what our partner farms grow. These are the dishes we are developing now. No prices yet, and the list will change as we test.</p>{PRE}
<div class="jump">{jump}</div></div>
{img("table", "A spread of Platewell dishes on a wooden table: a bowl, a roast chicken plate, a salad, soup and lemonade", True)}</section>
{''.join(parts)}
<section class="sec split"><div><h2>How we cook</h2>
<ul class="ticks" style="grid-template-columns:1fr"><li>Whole foods first: vegetables, fruit, whole grains, beans, eggs, fish and meat</li><li>Olive oil for cooking and dressings</li><li>Oven-crisped instead of deep-fried; our kitchens have no deep fryers</li><li>Salt kept low, with herbs, citrus and spice doing the work</li><li>Sauces, stocks, breads and desserts made in our own kitchens</li><li>Water first at every table; no soda fountains</li></ul>
<p>Most adults eat far more salt than the World Health Organization advises, and most of it comes from processed and restaurant food. A large Spanish trial found that a Mediterranean diet rich in olive oil and nuts lowered heart attacks and strokes compared with a low-fat diet.</p>
{src(SRC_SALT, SRC_PREDIMED, SRC_DGA)}</div>
<div><h2>Allergies, plainly</h2><p>Every dish lists the major food allergens it contains. The law names nine major allergens: milk, eggs, fish, shellfish, tree nuts, peanuts, wheat, soy and sesame. Our kitchens are planned to be peanut-free and shellfish-free from day one.</p>
<p>We share kitchens, so we cannot promise a dish is free of traces. If you have a serious allergy, tell us, and a manager will walk you through what is safe.</p>
<p>Calories will be posted on every menu board and online, as federal law requires for chains, and full nutrition for every dish will be published here.</p>
{src(SRC_ALLERGY, SRC_SESAME, SRC_MENU)}</div></section>"""
    write(os.path.join(OUT, "menu", "index.html"), pg("Menu | Platewell", "The Platewell menu: breakfast, bowls, plates, sandwiches, soups, salads, kids' plates, sides, sweets and drinks, cooked from scratch with locally sourced food from our partner farms.", body, "/menu/"))


# ---------------------------------------------------------------- dining room
def floor_svg():
    return """<figure class="diagram" aria-label="Floor plan of a Platewell restaurant"><svg viewBox="0 0 1000 560" role="img">
<rect class="z" x="20" y="20" width="960" height="520" rx="22"/>
<rect class="k" x="380" y="40" width="300" height="250" rx="16"/><text x="530" y="150" text-anchor="middle">Open kitchen</text><text class="m" x="530" y="174" text-anchor="middle">induction line, ovens, bakery</text>
<rect class="z" x="700" y="40" width="260" height="120" rx="14"/><text x="830" y="96" text-anchor="middle">Prep and cold rooms</text><text class="m" x="830" y="120" text-anchor="middle">farm deliveries in back</text>
<rect class="z" x="700" y="175" width="260" height="115" rx="14"/><text x="830" y="226" text-anchor="middle">Delivery bay</text><text class="m" x="830" y="250" text-anchor="middle">pickup shelves, e-bike chargers</text>
<rect class="z" x="40" y="40" width="320" height="250" rx="14"/><text x="200" y="150" text-anchor="middle">Drive-through window side</text><text class="m" x="200" y="174" text-anchor="middle">two lanes outside this wall</text>
<rect class="z" x="40" y="310" width="640" height="210" rx="14"/><text x="360" y="400" text-anchor="middle">Dining room</text><text class="m" x="360" y="424" text-anchor="middle">tables, booths, a long shared table, kids' corner</text>
<rect class="z" x="700" y="310" width="120" height="210" rx="14"/><text x="760" y="410" text-anchor="middle">Restrooms</text><text class="m" x="760" y="432" text-anchor="middle">step-free</text>
<rect class="z" x="840" y="310" width="120" height="210" rx="14"/><text x="900" y="410" text-anchor="middle">Entry</text><text class="m" x="900" y="432" text-anchor="middle">host stand</text>
<path class="ln" d="M530 290 V360"/><path class="ln" d="M380 165 H360"/><path class="ln" d="M680 230 H700"/>
</svg><figcaption>One kitchen in the middle feeds the dining room, the drive-through window and the delivery bay. About 4,000 to 5,000 square feet on a corner lot. Not to scale.</figcaption></figure>"""


def restaurant():
    body = f"""<section class="hero"><div><span class="eyebrow">Dining room</span><h1 class="sm">A place to sit down and eat well</h1>
<p class="lede">Warm light, wood tables, plants, real plates and glasses, and an open kitchen where you can watch your food being made. Built for families, friends, a quick lunch alone or a long dinner.</p>{PRE}</div>
{img("dining", "Friends sharing plates at a long wooden table in the Platewell dining room", True)}</section>
<section class="sec"><h2>The room</h2><div class="cards">
<div class="card"><h3>Open kitchen</h3><p>The kitchen sits in the middle with a counter to the dining room, so you see who cooks your food and how.</p></div>
<div class="card"><h3>Every kind of table</h3><p>Booths, two-tops, round tables for families and one long shared table for anyone who wants company.</p></div>
<div class="card"><h3>Quiet enough to talk</h3><p>Sound-absorbing ceilings and panels keep the room calm. You should not have to shout.</p></div>
<div class="card"><h3>Welcoming to all</h3><p>Step-free from the parking lot to the restroom, wide aisles, tables at wheelchair height and large-print menus on request.</p></div>
<div class="card"><h3>A kids' corner</h3><p>A small, visible corner with books and drawing tables, close to the family tables.</p></div>
<div class="card"><h3>A covered patio</h3><p>Where the weather allows, a shaded patio with heaters and fans and lots of green.</p></div></div>
{src(SRC_ADA)}</section>
<section class="sec">{floor_svg()}</section>
<section class="sec split"><div>{img("counter", "A Platewell server bringing plates from the open kitchen counter to a table")}</div><div><h2>Service that knows the food</h2>
<p>Our servers and hosts are Platewell employees who taste every dish and visit our partner farms. Ask where the carrots came from, and they will tell you.</p>
<p>There is no tip line on our bill and no tip screen at the counter. Our team earns a guaranteed wage and a daily bonus. If someone made your meal better, you can say so with a free rating.</p>
<a class="btn ghost" href="/fair-pay/">How our pay works</a></div></section>
<section class="sec split flip"><div>{img("patio", "A shaded Platewell patio with plants, wood tables and string lights in the evening")}</div><div><h2>Built to last and to run clean</h2>
<ul class="ticks" style="grid-template-columns:1fr"><li>All-electric building: induction cooking, heat pumps, no gas lines</li><li>Big windows and daylight, warm LED light at night</li><li>Real plates, glasses and cutlery in the dining room</li><li>Food scraps composted with our partner farms</li><li>Solar on the roof and canopy where the site allows</li></ul>
<p>Researchers measuring commercial kitchens have found high levels of pollution from gas cooking, so our kitchens are electric from the start.</p>
{src(SRC_GAS, SRC_GASEOS, SRC_WASTE)}</div></section>
<section class="sec split"><div>{img("night", "A Platewell restaurant on a corner lot at dusk, with warm windows, a wood canopy over the drive-through and plants")}</div><div><h2>Where we will open</h2><p>We are looking at neighborhoods where good sit-down food is hard to find and where partner farms are close. Each restaurant sits on a corner lot with room for the drive-through lanes, parking, the delivery bay and a patio. We will announce the first location here when it is chosen.</p></div></section>"""
    write(os.path.join(OUT, "restaurant", "index.html"), pg("Dining room | Platewell", "The Platewell dining room: an open kitchen, every kind of table, quiet, step-free and welcoming to all, with no tipping. Plus the restaurant floor plan.", body, "/restaurant/"))


# ---------------------------------------------------------------- drive-through
def drive_svg():
    crew = "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="var(--a)"/><circle cx="{x}" cy="{y}" r="20" fill="none" stroke="var(--a)" stroke-width="2" opacity=".45"/>' for x, y in [(330, 406), (520, 406), (710, 406), (330, 514), (520, 514)])
    return f"""<figure class="diagram" aria-label="Plan of the Platewell two-lane drive-through with a covered order lane"><svg viewBox="0 0 1000 600" role="img">
<rect class="z" x="20" y="20" width="960" height="560" rx="22"/>
<rect class="k" x="400" y="150" width="300" height="160" rx="16"/><text x="550" y="222" text-anchor="middle">Restaurant and kitchen</text><text class="m" x="550" y="246" text-anchor="middle">kitchen screens at every station</text>
<rect x="220" y="370" width="640" height="180" rx="18" fill="var(--a)" opacity=".1" stroke="var(--a)" stroke-width="2" stroke-dasharray="8 8"/>
<text x="540" y="392" text-anchor="middle" class="m">Covered order lane: roof, shade, heaters and fans for the crew</text>
<path d="M60 460 H880 Q940 460 940 400 V130 Q940 70 880 70 H330" fill="none" stroke="var(--line)" stroke-width="54" stroke-linecap="round"/>
<path d="M60 460 H880 Q940 460 940 400 V130 Q940 70 880 70 H330" fill="none" stroke="var(--a)" stroke-width="3" stroke-dasharray="14 12" opacity=".7"/>
<path d="M60 520 H900 Q960 520 960 460" fill="none" stroke="var(--line)" stroke-width="44" stroke-linecap="round"/>
{crew}
<text x="60" y="432" class="m">Lane 1</text><text x="60" y="552" class="m">Lane 2</text>
<path class="ln" d="M520 395 V310"/><path class="ln" d="M710 395 Q720 340 690 310"/>
<text x="740" y="352" class="m">orders reach the kitchen by Wi-Fi</text>
<text x="400" y="62">Pay and pick up windows</text><text class="m" x="400" y="120">food handed out by the crew who packed it</text>
<rect x="180" y="40" width="140" height="60" rx="12" class="z"/><text x="250" y="76" text-anchor="middle">Wait bay</text>
<path class="ln" d="M550 150 V100"/>
</svg><figcaption>Two lanes run side by side under a covered order lane. Crew members (green dots) walk the cars and take each order face to face on an Order Pad, and the order reaches the kitchen screens in about a second. The lanes merge at the windows, and a short wait bay keeps the line moving. Not to scale.</figcaption></figure>"""


def drive():
    body = f"""<section class="hero"><div><span class="eyebrow">Drive-through</span><h1 class="sm">Real food, through the window</h1>
<p class="lede">The same kitchen, the same cooks and the same food as the dining room, packed for the road. Two lanes under one roof, a person to talk to, and food you can eat with one hand.</p>{PRE}</div>
{img("drive", "A covered two-lane drive-through with a wood canopy and plants at a Platewell restaurant", True)}</section>
<section class="sec"><h2>How it works</h2><div class="steps">
<div class="step"><h3>Pull in</h3><p>Choose a lane: order at the board, or the ordered-ahead lane if you ordered on our site.</p></div>
<div class="step"><h3>Talk to a person</h3><p>A crew member under the covered order lane comes to your window and takes your order face to face on an <a href="/order-pad/">Order Pad</a>. No crackly speaker.</p></div>
<div class="step"><h3>We cook</h3><p>The order reaches the kitchen screens in about a second, and cooks start while you are still in line.</p></div>
<div class="step"><h3>Pick up</h3><p>The person who packed your order hands it to you, checks it with you and sends you on your way.</p></div></div></section>
<section class="sec">{drive_svg()}</section>
<section class="sec split"><div>{img("orderlane", "Platewell crew in rain jackets under a long covered canopy taking orders face to face from drivers on handheld devices")}</div><div><h2>The covered order lane</h2>
<p>Instead of a speaker box, our crew walk the line and take orders face to face. A long roof runs over both lanes, so the people taking orders stay dry, shaded and comfortable all shift, with heaters for cold days and fans for hot ones.</p>
<p>Each crew member carries an Order Pad, a tough handheld that sends the order to the kitchen screens the moment you finish. When the line is long, more crew step out and the line keeps moving. Talking to a person means fewer mistakes, a real smile, and help for anyone with questions about allergens.</p>
<ul class="ticks" style="grid-template-columns:1fr"><li>One roof over both lanes, from the menu board to the windows</li><li>Painted spots for crew, with safe walkways away from moving cars</li><li>Bright lights at night, heaters and fans, a rest bench and water</li><li>Up to four crew taking orders at once in the busiest hours</li><li>No card payments at the car: guests pay at the window</li></ul>
{src(SRC_FACE, SRC_QSR17, SRC_IPAD)}<a class="btn" href="/order-pad/">See the Order Pad</a></div></section>
<section class="sec split"><div>{img("window", "A smiling Platewell crew member handing a bag and a drink through a drive-through window")}</div><div><h2>Fast, without cutting corners</h2>
<p>Drive-through studies show that order accuracy, friendliness and speed all matter, and that two lanes and ordering ahead help most when a restaurant is busy. We design for all three, and we time and publish our own results.</p>
<ul class="ticks" style="grid-template-columns:1fr"><li>Two lanes, one for ordered-ahead pickups</li><li>A short "road menu" of dishes that travel well and eat with one hand</li><li>A dedicated drive-through station on the line</li><li>Every bag checked at the window, every time</li><li>A covered order lane so crew stay dry and shaded</li></ul>
{src(SRC_QSR, SRC_INTOUCH, SRC_ELEV)}</div></section>
<section class="sec split flip"><div>{img("bag", "A Platewell paper drive-through bag and fiber bowls with snap lids on a car seat")}</div><div><h2>Packed to travel</h2>
<p>Our bags and bowls are fiber and paper with no PFAS grease-proofing, sealed with a paper tab so you know nobody opened them after the kitchen. Hot food and cold food are packed apart, and every bag has a list of what is inside.</p>
{src(SRC_PFAS)}</div></section>
<section class="sec"><h2>The road menu</h2><p class="sub">Every dish on our menu can be ordered at the window. These are the ones built to eat in a car.</p>
<div class="pills"><span class="pill">Morning wrap</span><span class="pill">Oat and berry bowl</span><span class="pill">Chicken sandwich</span><span class="pill">Burger and veggie burger</span><span class="pill">Turkey and greens wrap</span><span class="pill">Harvest bowl</span><span class="pill">Chicken and rice bowl</span><span class="pill">Fruit cup</span><span class="pill">Oat cookie</span><span class="pill">Lemonade and iced tea</span></div></section>"""
    write(os.path.join(OUT, "drive-through", "index.html"), pg("Drive-through | Platewell", "The Platewell drive-through: two lanes under one roof, a person who takes your order, a road menu built for one hand, PFAS-free packaging and food from the same kitchen as the dining room.", body, "/drive-through/"))


# ---------------------------------------------------------------- delivery
def delivery():
    body = f"""<section class="hero"><div><span class="eyebrow">Delivery</span><h1 class="sm">Our food, our drivers, your door</h1>
<p class="lede">Every Platewell delivery is cooked in our kitchen, packed by our crew and brought to you by a driver who works for Platewell, in our own electric vehicle. We do not use delivery apps, and we never hand your food to anyone else.</p>{PRE}</div>
{img("delivery", "A Platewell delivery driver handing a sealed, insulated bag to a neighbor at a front door", True)}</section>
<section class="sec">{OWN}<h2>Why we deliver ourselves</h2><div class="cards">
<div class="card"><h3>Drivers are employees</h3><p>Every Platewell driver is on our team, part-time, with a guaranteed wage, daily bonuses, training and health care through the clinics we work with. Not a contractor, not a gig.</p></div>
<div class="card"><h3>Trained in food safety</h3><p>Our drivers learn the same food safety rules as our cooks: hot stays hot, cold stays cold, and the seal stays closed.</p></div>
<div class="card"><h3>Our own vehicles</h3><p>Electric cargo bikes for short trips and small electric cars for longer ones, all owned, charged and kept up by Platewell.</p></div>
<div class="card"><h3>Close enough to stay hot</h3><p>Each restaurant only delivers as far as it can reach while food is still at the right temperature. If you are outside that zone, we say so, and you can drive through instead.</p></div>
<div class="card"><h3>Sealed for you</h3><p>Every bag is sealed in the kitchen with a numbered tab. If the tab is broken, we remake your order.</p></div>
<div class="card"><h3>No tips at the door</h3><p>Our drivers never ask for a tip. If they did a great job, rate them; it raises their bonus.</p></div></div>
<p class="src" style="margin-top:20px">Large delivery apps in many places treat drivers as independent contractors, not employees; California voters and courts upheld that model in 2020 and 2024. We chose the other path. Sources: <a href="https://calmatters.org/economy/2024/07/prop-22-california-gig-work-law-upheld/" rel="noopener">CalMatters: Prop 22 upheld, 2024</a></p></section>
<section class="sec"><h2>How a delivery works</h2><div class="steps">
<div class="step"><h3>Order</h3><p>On our own site or by phone. We show the time we expect to arrive before you order.</p></div>
<div class="step"><h3>Cook</h3><p>Your order is cooked to leave the kitchen the minute your driver is ready, not before.</p></div>
<div class="step"><h3>Pack and seal</h3><p>Hot and cold go in separate insulated compartments, sealed with a numbered tab.</p></div>
<div class="step"><h3>Ride</h3><p>Your driver takes our bike or car straight to you. One order at a time when the trip is long, never a pile of stops.</p></div>
<div class="step"><h3>Hand over</h3><p>Handed to you, or left where you ask with a photo, and the temperature checked at the door during our trials.</p></div></div></section>
<section class="sec split"><div>{img("ebike", "A Platewell delivery driver riding an electric cargo bike with an insulated food box down a quiet street")}</div><div><h2>Electric cargo bikes and small cars</h2>
<p>In dense neighborhoods, electric cargo bikes are quick, park at the curb and make no exhaust. City pilots of zero-emission delivery have found cargo bikes can replace many van trips on short routes. For longer trips and bad weather, our drivers use small electric cars with the same insulated box.</p>
{src(SRC_CARGO)}</div></section>
<section class="sec split flip"><div>{img("deliverybox", "An insulated Platewell delivery box with separate hot and cold compartments and a sealed paper bag inside")}</div><div><h2>Hot stays hot</h2>
<p>Food safety rules say hot food should stay at 135°F or above and cold food at 41°F or below, or be eaten within a set time. Our delivery box has a heated compartment and a cold compartment, and our zones are drawn so food arrives well inside those limits.</p>
{src(SRC_DELIVTEMP, SRC_CODE)}</div></section>"""
    write(os.path.join(OUT, "delivery", "index.html"), pg("Delivery | Platewell", "Platewell delivers its own food with its own employee drivers in its own electric vehicles. No delivery apps, nothing outsourced, sealed bags, and zones drawn so food arrives hot.", body, "/delivery/"))


# ---------------------------------------------------------------- farms
def farms():
    body = f"""<section class="hero"><div><span class="eyebrow">Farms</span><h1 class="sm">Grown by our partners, sourced locally</h1>
<p class="lede">All our food is made by Platewell or our partners, and grown and raised by our partner farms near each restaurant. Vegetables, fruit, grains, eggs, dairy, meat and fish: sourced locally, every one. Nothing is imported.</p>{PRE}</div>
{img("farm", "A farmer and a Platewell chef walking a row of greens on a small local farm in the morning", True)}</section>
<section class="sec"><h2>How we work with farms</h2><div class="steps">
<div class="step"><h3>Match</h3><p>Each restaurant is matched with partner farms close by, sized so they can supply it year-round.</p></div>
<div class="step"><h3>Plan ahead</h3><p>Chefs and farmers plan the menu together before the season, so farms know what to plant and how much we will buy.</p></div>
<div class="step"><h3>Commit</h3><p>We agree to buy ahead, in writing, so farmers are not left guessing at harvest.</p></div>
<div class="step"><h3>Deliver</h3><p>Farms deliver to our kitchens, or to a shared local food hub that gathers produce from several farms.</p></div>
<div class="step"><h3>Use it all</h3><p>Whole animals, whole vegetables. Trim becomes stock, ugly fruit becomes crisp, and scraps go back to the farm as compost.</p></div></div>
{src(SRC_HUB, SRC_LOCAL)}</section>
<section class="sec split"><div>{img("market", "Crates of fresh carrots, greens, tomatoes and apples arriving at a restaurant's back door from a local farm truck")}</div><div><h2>What our partners grow</h2>
<ul class="ticks" style="grid-template-columns:1fr"><li>Vegetables and herbs, planned with our chefs</li><li>Fruit in season, plus preserved fruit for winter</li><li>Wheat, oats and beans for our breads, bowls and soups</li><li>Eggs from hens with room to roam</li><li>Milk, yogurt and cheese from nearby dairies</li><li>Chicken, beef and pork raised on pasture by partner ranches</li><li>Fish from nearby waters or nearby fish farms</li></ul>
<p>When something is out of season, we change the menu instead of shipping it in.</p></div></section>
<section class="sec split flip"><div>{img("bread", "Loaves of sourdough and whole-wheat buns cooling on racks in a restaurant bakery corner")}</div><div><h2>Made by Platewell</h2>
<p>We bake our own bread, make our own stocks, sauces, dressings, pickles and desserts, and butcher and portion our own meat in each kitchen. Where a partner makes it better, like cheese from a nearby dairy, we buy from that partner.</p>
<p>Nothing on our menu comes from a factory meal kit.</p></div></section>
<section class="sec split"><div>{img("compost", "A farmer turning a compost pile with food scraps on a small farm, with vegetable rows behind")}</div><div><h2>Less waste</h2><p>The EPA ranks preventing wasted food first, then feeding people, then feeding animals, then composting. We plan menus to prevent waste, give good surplus food to local food banks where the law allows, and send scraps back to our farms as compost.</p>
{src(SRC_WASTE)}</div></section>
<section class="sec"><h2>Want to farm with us?</h2><p class="sub">If you grow or raise food and want to partner with a Platewell restaurant near you, send us a note on our careers page and tell us what you grow.</p><a class="btn" href="/careers/">Send a request</a></section>"""
    write(os.path.join(OUT, "farms", "index.html"), pg("Farms | Platewell", "Platewell food is grown and raised by our partner farms and sourced locally. How we plan menus with farmers, buy ahead, bake and cook in house and cut waste.", body, "/farms/"))


# ---------------------------------------------------------------- open designs
DESIGNS = [
    ("restaurant", "night", "The restaurant building", "Building", [
        "Corner lot of about 1 to 1.5 acres; building of about 4,000 to 5,000 square feet with 80 to 120 seats inside and a covered patio.",
        "One kitchen in the center feeds three sides: dining room counter, drive-through windows and the delivery bay.",
        "All-electric: induction cooking, electric combi ovens, heat-pump heating, cooling and hot water, no gas service.",
        "Step-free from parking to every table and restroom; aisles and counters sized for wheelchairs.",
        "Solar on the roof and drive-through canopy where the site allows; battery for the walk-in coolers.",
        "Sound-absorbing ceilings, big windows, warm LED lighting, wood, plants."],
     "Plan: publish the full floor plan, equipment list and building systems for the first restaurant, then measure energy, noise and wait times after opening and post the numbers.",
     [SRC_ADA, SRC_GAS, SRC_CODE]),
    ("kitchen", "kitchen", "The kitchen line", "Kitchen", [
        "Stations in order: prep and bakery at the back, then grill and roast, induction sauté, bowls and cold, pass.",
        "Three pickup points from one pass: servers for the dining room, a drive-through station, and a delivery packing shelf.",
        "No deep fryers. Combi ovens oven-crisp chicken and potatoes; induction for sauces, eggs and sauté.",
        "Hand sinks at every station; color-coded boards and tools for raw meat, fish, produce and allergen-safe prep.",
        "Peanut-free and shellfish-free kitchen; a separate allergen-safe prep zone.",
        "Screens show each order with its allergens, where it is going and when it must leave."],
     "Plan: time each station in a test kitchen with the full menu, then adjust the line before the first restaurant is built.",
     [SRC_CODE, SRC_ALLERGY, SRC_GAS]),
    ("drive-through", "drive", "The two-lane drive-through", "Drive-through", [
        "Two lanes side by side under a covered order lane, merging at the pay and pickup windows.",
        "Crew walk the lanes and take every order face to face on an Order Pad that sends it straight to the kitchen screens.",
        "The roof covers the crew from the menu board to the windows, with lights, heaters, fans and safe walkways.",
        "Lane 2 is for orders placed ahead on our site: scan a code and go to the window.",
        "A short wait bay so one slow order never stops the line.",
        "Road menu of dishes that travel well and eat with one hand.",
        "Every bag checked with the guest at the window."],
     "Plan: time each order from arrival to exit, track accuracy and ask guests to rate the visit; publish monthly results.",
     [SRC_QSR, SRC_INTOUCH, SRC_FACE]),
    ("order-pad", "orderpad", "The Order Pad", "Device", [
        "Our own open handheld for taking orders face to face at the car, at the table or at the counter.",
        "Tough enough for a whole shift outdoors: rain, sun, heat, cold, drops and gloves.",
        "Sends each order to the kitchen screens in about a second over the restaurant Wi-Fi, and keeps it safe if the Wi-Fi drops.",
        "Takes no payments and stores no card numbers. Guests pay at the window.",
        "Staff sign in with passkeys. No passwords.",
        "Full requirements, kitchen message format, software, parts and build steps on its own page."],
     "Plan: start with off-the-shelf rugged handhelds running our open app, then build our own device from the open board and case files.",
     [SRC_MQTT, SRC_IP, SRC_CM5]),
    ("delivery", "deliverybox", "Delivery system", "Delivery", [
        "Delivery only by Platewell employees in Platewell vehicles. No third-party delivery apps, ever.",
        "Zone per restaurant set by travel time, so hot food arrives at or above 135°F and cold food at or below 41°F.",
        "Insulated box with a heated compartment and a cold compartment; fits our cargo bikes and small electric cars.",
        "Bags sealed in the kitchen with a numbered tab; a broken seal means a remake.",
        "Orders fire so food leaves the kitchen as the driver is ready; long trips carry one order at a time.",
        "Ordering on our own website and by phone; passkey sign-in only, no passwords."],
     "Plan: probe food temperature at the door on test deliveries across each zone, in every season, and redraw zones from the results.",
     [SRC_DELIVTEMP, SRC_CODE, SRC_CARGO]),
    ("food-safety", "prep", "Food safety plan", "Safety", [
        "Built on the FDA Food Code and the seven HACCP principles: find the hazards, set the control points, set limits, monitor, fix, verify, keep records.",
        "Control points: receiving temperature, cold holding, cooking temperature, cooling, reheating, hot holding, delivery.",
        "Every cook, server, crew member and driver is trained and certified in food handling; managers hold a food protection manager certificate.",
        "Digital probes log temperatures automatically; any reading out of range alerts a manager.",
        "Sick workers stay home with pay. Hand washing at every station, gloves for ready-to-eat food.",
        "Allergen labeling on every order screen and every bag."],
     "Plan: an outside food safety audit before opening and every year after; publish the results here.",
     [SRC_HACCP, SRC_RETAILHACCP, SRC_CODE, SRC_CDC]),
    ("packaging", "bag", "Packaging", "Packaging", [
        "Molded fiber bowls and paper bags with no PFAS grease-proofing.",
        "Snap lids that hold for delivery; vented lids for crisp food.",
        "Numbered paper seal on every bag.",
        "Real plates, glasses and cutlery in the dining room.",
        "A reusable container trial for regular delivery guests."],
     "Plan: leak and heat tests on every container with every dish, and a check that each one is compostable where we open.",
     [SRC_PFAS, SRC_WASTE]),
    ("farm-partners", "market", "Farm partnership model", "Sourcing", [
        "Each restaurant is matched with partner farms nearby; all food sourced locally; nothing imported.",
        "Seasonal menu planned with farmers before planting; written buy-ahead commitments.",
        "Shared local food hubs gather produce from several small farms into one delivery.",
        "Whole-animal and whole-vegetable cooking; scraps returned as compost.",
        "Farm visits for every new team member."],
     "Plan: publish each restaurant's partner list, what each grows and how much of each dish comes from partners.",
     [SRC_HUB, SRC_LOCAL, SRC_WASTE]),
    ("recipes", "sauces", "Open recipes", "Recipes", [
        "Every recipe on our menu will be published here in full: ingredients by weight, steps, cooking temperatures and allergens.",
        "Base recipes first: chicken stock, vegetable stock, green herb sauce, lemon tahini, chimichurri, house sauce, sourdough, whole-wheat buns, oat granola.",
        "Written for a home cook and for a restaurant kitchen, with batch sizes for both.",
        "Nutrition for every dish, calculated from the recipe."],
     "Plan: test each recipe in our test kitchen until it comes out the same every time, then publish.",
     [SRC_MENU, SRC_PLATE]),
]


def designs():
    jump = "".join(f'<a href="#{k}">{esc(t)}</a>' for k, _, t, _, _, _, _ in DESIGNS)
    parts = []
    for n, (k, im, title, who, specs, test, links) in enumerate(DESIGNS):
        lis = "".join(f"<li>{esc(x)}</li>" for x in specs)
        flip = " flip" if n % 2 else ""
        extra = floor_svg() if k == "restaurant" else drive_svg() if k == "drive-through" else (pad_svg() + '<p style="margin-top:18px"><a class="btn" href="/order-pad/">Read the full Order Pad spec</a></p>') if k == "order-pad" else ""
        parts.append(f"""<section class="dz" id="{k}"><div class="split{flip}"><div>{img(im, title)}</div><div><span class="tag">{esc(who)}</span><h2>{esc(title)}</h2>
<ul class="ticks">{lis}</ul><p>{esc(test)}</p>{src(*links)}</div></div>{('<div style="margin-top:28px">' + extra + '</div>') if extra else ''}</section>""")
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Open designs</span><h1 class="sm">Every plan, in the open</h1>
<p class="lede">These are the plans we are working on: the building, the kitchen, the drive-through, our own order device, delivery, food safety, packaging, how we work with farms and our recipes. They are written so a cook, builder or neighbor anywhere can use them. They are public domain: no license, no permission, no fee.</p>
<p class="notice"><b>Plans, not a finished restaurant.</b> Nothing here has been built yet. Anyone opening a restaurant must follow the health, building and food rules where they are and get every local permit.</p>
<div class="jump">{jump}</div></div></section>
{''.join(parts)}
<section class="sec"><h2>Build on it</h2><p class="sub">Drawings, equipment lists, recipes and test results will be posted here as each plan matures. Use them, change them and share what you learn. Our designs and summaries are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>).</p><a class="btn" href="/research/">See the research</a></section>"""
    write(os.path.join(OUT, "designs", "index.html"), pg("Open designs | Platewell", "Platewell's open plans for the restaurant building, kitchen line, two-lane drive-through, delivery system, food safety plan, packaging, farm partnerships and recipes. Public domain.", body, "/designs/"))


# ---------------------------------------------------------------- order pad
def pad_svg():
    return """<figure class="diagram" aria-label="How the Order Pad talks to the kitchen"><svg viewBox="0 0 1000 440" role="img">
<rect class="z" x="20" y="20" width="960" height="400" rx="22"/>
<rect class="k" x="50" y="70" width="190" height="120" rx="16"/><text x="145" y="118" text-anchor="middle">Order Pads</text><text class="m" x="145" y="142" text-anchor="middle">at the cars and tables</text><text class="m" x="145" y="164" text-anchor="middle">orders saved on the pad</text>
<rect class="k" x="50" y="250" width="190" height="120" rx="16"/><text x="145" y="298" text-anchor="middle">Headsets</text><text class="m" x="145" y="322" text-anchor="middle">push to talk</text><text class="m" x="145" y="344" text-anchor="middle">with the kitchen</text>
<rect class="k" x="400" y="140" width="220" height="160" rx="16"/><text x="510" y="200" text-anchor="middle">Store hub</text><text class="m" x="510" y="224" text-anchor="middle">small computer in the back</text><text class="m" x="510" y="246" text-anchor="middle">order queue and log</text><text class="m" x="510" y="268" text-anchor="middle">works with no internet</text>
<rect class="k" x="770" y="50" width="190" height="90" rx="16"/><text x="865" y="92" text-anchor="middle">Kitchen screens</text><text class="m" x="865" y="116" text-anchor="middle">one per station</text>
<rect class="k" x="770" y="175" width="190" height="90" rx="16"/><text x="865" y="217" text-anchor="middle">Window screen</text><text class="m" x="865" y="241" text-anchor="middle">pay and pick up</text>
<rect class="k" x="770" y="300" width="190" height="90" rx="16"/><text x="865" y="342" text-anchor="middle">Our website</text><text class="m" x="865" y="366" text-anchor="middle">ordered-ahead orders</text>
<path class="ln" d="M240 130 Q330 130 400 190"/><path class="ln" d="M240 310 Q320 300 400 260"/>
<path class="ln" d="M620 190 Q700 100 770 95"/><path class="ln" d="M620 220 H770"/><path class="ln" d="M620 250 Q700 340 770 345"/>
<text x="315" y="116" text-anchor="middle" class="m">Wi-Fi</text><text x="712" y="160" text-anchor="middle" class="m">order sent</text><text x="700" y="210" text-anchor="middle" class="m">ticket number back</text>
</svg><figcaption>The Order Pad sends each order over the restaurant Wi-Fi to a small hub in the back. The hub hands each dish to the right kitchen screen, tells the window what is coming and sends a ticket number back to the pad, all in about a second. If the Wi-Fi drops, the pad keeps every order and sends it the moment the connection returns.</figcaption></figure>"""


PAD_REQ = [
    ("In the hand", ["About a 6.5 inch screen, readable in full sun (1,000 nits or brighter)", "Works with wet fingers and with gloves on", "Light enough to hold all shift, about 350 grams or less", "Hand strap and a belt holster", "Big buttons and one-handed use, left or right hand"]),
    ("Tough", ["Sealed against rain and dust (IP67)", "Survives drops onto concrete from about 1.5 meters", "Works from about 14°F to 122°F (−10°C to 50°C)", "Screen glass that resists scratches", "Easy to wipe clean with food-safe sanitizer"]),
    ("Power", ["A full shift of 10 hours or more on one battery", "Swappable battery, changed in seconds without turning off", "Charging cradle at the pass, so a fresh pad is always ready", "Battery anyone can replace with no tools", "Safety-tested lithium cells (IEC 62133-2)"]),
    ("Talks to the kitchen", ["Restaurant Wi-Fi (Wi-Fi 6) with strong encryption (WPA3)", "Order on the kitchen screen in about one second", "Kitchen sends back a ticket number so the crew know it arrived", "Bluetooth headset with push-to-talk to the kitchen", "Camera reads the code on ordered-ahead orders"]),
    ("Never loses an order", ["Every order is saved on the pad first, then sent", "If the Wi-Fi drops, orders wait on the pad and send when it returns", "Each order carries the pad's number and a count, so none are lost or sent twice", "Menu and allergens are stored on the pad, so it works with no connection", "The hub keeps a log of every order for the shift"]),
    ("Safe and private", ["Takes no payments and stores no card numbers", "Staff sign in with a passkey at the start of a shift. No passwords", "Each pad has its own certificate, so only our pads can send orders", "Software updates are signed, so nobody can slip in fake ones", "A lost pad can be locked from the hub in seconds", "Orders keep no names or phone numbers after the shift"]),
    ("Easy for everyone", ["Large text and high contrast modes", "Pictures of every dish, with allergens shown in bold", "Light buzz to confirm each tap", "Works in English and Spanish to start, with more languages to follow", "Training mode for new crew, with practice orders that never reach the kitchen"]),
]

PAD_PARTS = [
    ("Brain", "A small computer module (we plan to use the Raspberry Pi Compute Module 5) on our own carrier board."),
    ("Screen", "A 6.5 inch sunlight-readable touch screen tuned for gloves and wet fingers, behind toughened glass."),
    ("Battery", "A swappable lithium pack with a safety circuit, plus a small backup cell so the pad stays on during a swap."),
    ("Radios", "Wi-Fi 6 and Bluetooth with antennas placed away from the hand."),
    ("Camera", "A small fixed-focus camera for reading codes."),
    ("Sound and touch", "A speaker loud enough for a busy lane, a microphone and a small vibration motor."),
    ("Case", "A two-part case with rubber edges and gaskets, screwed together so any part can be replaced."),
    ("Cradle", "A charging cradle that holds several pads and spare batteries at the pass."),
]


def order_pad():
    req = "".join(f'<div class="card"><h3>{esc(t)}</h3><ul class="ticks" style="grid-template-columns:1fr;margin-top:10px">' + "".join(f"<li>{esc(x)}</li>" for x in xs) + "</ul></div>" for t, xs in PAD_REQ)
    parts = "".join(f'<div class="card"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in PAD_PARTS)
    msg = esc("""{
  "order": "pad-07-0412",
  "lane": 1, "spot": 3,
  "car": "blue hatchback",
  "items": [
    {"dish": "chicken-sandwich", "qty": 1,
     "changes": ["no onion"], "allergens": ["wheat", "egg"]},
    {"dish": "harvest-bowl", "qty": 1, "station": "bowls"}
  ],
  "note": "sesame allergy",
  "sent": "2027-03-01T12:04:31Z"
}""")
    body = f"""<section class="hero"><div><span class="eyebrow">Open design</span><h1 class="sm">The Order Pad</h1>
<p class="lede">Our own open handheld for taking orders face to face. Crew carry it down the covered drive-through lane, through the dining room and behind the counter, and every order lands on the kitchen screens in about a second.</p>
<p class="notice"><b>An open plan, not a product for sale.</b> We are writing the full plan for this device in the open, so anyone can build one. Everything here is public domain.</p></div>
{img("orderpad", "A rugged handheld order device with a rubber edge and hand strap, showing a simple menu with dish pictures", True)}</section>
<section class="sec"><h2>What it does</h2><div class="steps">
<div class="step"><h3>Sign in</h3><p>At the start of a shift, a crew member picks up a charged pad from the cradle and signs in with a passkey.</p></div>
<div class="step"><h3>Take the order</h3><p>Tap the dishes, changes and allergens while you talk with the guest. Note the car and its spot in the lane.</p></div>
<div class="step"><h3>Send</h3><p>One tap sends the order to the kitchen. A ticket number comes back in about a second.</p></div>
<div class="step"><h3>Hand off</h3><p>The window sees the order and the car coming, takes payment and hands out the food.</p></div></div></section>
<section class="sec">{pad_svg()}</section>
<section class="sec"><h2>Requirements</h2><p class="sub">What the Order Pad must do, written so anyone can check a device against it.</p><div class="cards">{req}</div>
{src(SRC_IP, SRC_RUGGED, SRC_CELL, SRC_EUBATT, SRC_WPA3, SRC_WEBAUTHN)}</section>
<section class="sec split flip"><div>{img("kds", "A bright kitchen screen above a cooking station showing orders with allergens highlighted, cooks working below")}</div><div><h2>No payments at the car</h2>
<p>The Order Pad never takes cards and never stores card numbers. Guests pay at the window, where payments are handled by equipment built for it.</p>
<p>That keeps the pad simple, cheap to replace and outside the strict card-security rules that cover anything touching card data. A lost pad holds nothing a thief can use.</p>
{src(SRC_PCI)}</div></section>
<section class="sec"><h2>How it talks to the kitchen</h2><p class="sub">The pads, the hub and the kitchen screens speak an open, standard message system called MQTT. Anyone can build a pad or a screen that joins in.</p>
<div class="cards">
<div class="card"><h3>The hub</h3><p>A small computer in the back runs an MQTT broker. It does not need the internet, so the kitchen keeps working if the internet goes down.</p></div>
<div class="card"><h3>Topics</h3><p>Pads send to <b>orders/new</b>. The hub splits each order by station and sends to <b>kitchen/grill</b>, <b>kitchen/bowls</b> and so on, then answers on <b>orders/ack</b> with a ticket number.</p></div>
<div class="card"><h3>Delivered once</h3><p>Orders are sent with the strongest delivery setting (QoS 2), and each has a unique number from the pad, so the kitchen never cooks the same order twice.</p></div>
<div class="card"><h3>Locked down</h3><p>Every pad and screen proves who it is with its own certificate (mutual TLS). Unknown devices are turned away.</p></div>
</div>
<p style="margin-top:22px">An order is a short, readable message:</p>
<pre style="background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:18px;overflow:auto;font-size:14px;line-height:1.5">{msg}</pre>
{src(SRC_MQTT)}</section>
<section class="sec"><h2>The software</h2><div class="cards">
<div class="card"><h3>An open web app</h3><p>The order screen is a web app that installs on the pad and runs full screen. It is written once and runs on any rugged handheld, tablet or our own device.</p></div>
<div class="card"><h3>Works offline</h3><p>A service worker keeps the app, the menu and pictures on the pad, and a local queue holds orders until the hub confirms them.</p></div>
<div class="card"><h3>Open operating system</h3><p>On our own device, the app runs on open Linux (such as postmarketOS or a small Debian build) that starts straight into the order screen.</p></div>
<div class="card"><h3>Public domain code</h3><p>The app, the hub, the kitchen screens and the message format will be published in full, free for anyone to use and change.</p></div>
</div>{src(SRC_SW, SRC_OFFLINE, SRC_PMOS, SRC_WEBAUTHN)}</section>
<section class="sec split"><div>{img("orderpad-parts", "The parts of an open handheld laid out neatly on a workbench: circuit board, small computer module, screen, battery pack and rubber case halves")}</div><div><h2>Three steps to our own device</h2>
<ol class="steps" style="display:block;padding-left:20px">
<li><b>Now: off-the-shelf.</b> Run our open app on rugged handhelds that already meet the requirements, so the first restaurant can open with face-to-face ordering from day one.</li>
<li><b>Next: our own prototype.</b> Design our own circuit board around a small computer module in KiCad and a case in FreeCAD, build a handful, and test them in a real drive-through lane.</li>
<li><b>Then: our own device.</b> Fix what the tests find, build pads for every restaurant, and publish every file so anyone else can build them too.</li>
</ol>{src(SRC_CM5, SRC_KICAD, SRC_OSHWA)}</div></section>
<section class="sec"><h2>What is inside</h2><p class="sub">The parts list for our own device, by part. Exact parts will be listed in the open files.</p><div class="cards">{parts}</div></section>
<section class="sec"><h2>How to build one</h2><div class="steps">
<div class="step"><h3>1. Get the files</h3><p>Download the board, case and software files from this page once they are posted.</p></div>
<div class="step"><h3>2. Make the board</h3><p>Send the board files to any circuit board maker and add the parts listed in the file.</p></div>
<div class="step"><h3>3. Make the case</h3><p>Print the case on a 3D printer for testing, or mold it for daily use, and fit the gaskets.</p></div>
<div class="step"><h3>4. Put it together</h3><p>Fit the computer module, screen, battery, camera and speaker, then screw the case shut.</p></div>
<div class="step"><h3>5. Load the software</h3><p>Flash the open operating system, which starts the order app and asks to join your hub.</p></div>
<div class="step"><h3>6. Test it</h3><p>Run the test plan below before the pad ever takes a real order.</p></div></div></section>
<section class="sec"><h2>Test plan</h2><p class="sub">Every design and every batch is checked against the requirements.</p>
<ul class="ticks"><li>Spray and dunk test for water, and a dust test</li><li>Repeated drops onto concrete on every edge and face</li><li>A full 10-hour shift outdoors in summer and in winter</li><li>Glove and wet-finger touch tests</li><li>Order speed: time from tap to kitchen screen, every order logged</li><li>Wi-Fi pulled mid-shift: no order lost, none sent twice</li><li>A security review of the app, the hub and updates by an outside tester</li><li>Crew feedback after every test shift</li></ul></section>
<section class="sec"><h2>Free to copy</h2><p class="sub">The requirements, message format, software, board and case files for the Order Pad are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>). We plan to apply for open hardware certification when the first device is finished. Anyone can build, sell or improve it, with no license and no permission.</p>
<div class="btns"><a class="btn" href="/drive-through/">See the drive-through</a><a class="btn ghost" href="/research/">See the research</a></div></section>"""
    write(os.path.join(OUT, "order-pad", "index.html"), pg("The Order Pad | Platewell", "The Platewell Order Pad: our own open handheld for taking orders face to face. Full requirements, how it talks to the kitchen, software, parts, build steps and test plan. Public domain.", body, "/order-pad/"))


# ---------------------------------------------------------------- shared pages
def shared():
    write(os.path.join(OUT, "fair-pay", "index.html"), pg("Fair pay and Bitcoin bonuses | Platewell", "How Platewell pays its team: part-time roles, a guaranteed wage, daily Bitcoin bonuses, no tipping, and plain-language Bitcoin education.", fair_pay(S), "/fair-pay/"))
    write(os.path.join(OUT, "careers", "index.html"), pg("Careers | Platewell", "Careers at Platewell. Every cook, server, crew member and driver works for Platewell. Send us a short request to work with us.", careers(S), "/careers/"))
    write(os.path.join(OUT, "careers", "careers.js"), CAREERS_JS)
    open(os.path.join(OUT, "careers", "index.html"), "a").write('<script src="careers.js" defer></script>\n')
    priv = """<section class="priv"><h1 class="sm">Privacy</h1><p>Platewell keeps this site simple. We use no cookies, no ads and no tracking scripts, and we never sell information.</p>
<h2>Visitor count</h2><p>The home page shows a simple visitor count. It stores a running total and a number in your own browser, nothing about who you are.</p>
<h2>What you send us</h2><p>If you send a careers request, we keep only what you write, and use it only to reply.</p>
<h2>Orders and sign-in</h2><p>Online ordering is not open yet. When it opens, we will keep only what we need to cook and deliver your order, and any sign-in will use passkeys only, with no passwords.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></section>"""
    write(os.path.join(OUT, "privacy", "index.html"), pg("Privacy | Platewell", "How Platewell handles privacy.", priv, "/privacy/"))
    nf = '<section class="hero" style="grid-template-columns:1fr"><div><h1 class="sm">Page not found</h1><p class="lede">That page doesn’t exist.</p><a class="btn" href="/">Go home</a></div></section>'
    write(os.path.join(OUT, "404.html"), pg("Not found | Platewell", S["desc"], nf, "/404"))
    allp = ["/", "/menu/", "/restaurant/", "/drive-through/", "/delivery/", "/farms/", "/designs/", "/order-pad/", "/fair-pay/", "/careers/", "/privacy/"]
    write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\nSitemap: https://platewell.ai/sitemap.xml\n")
    write(os.path.join(OUT, "sitemap.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://platewell.ai{p}</loc></url>" for p in allp + ["/research/"]) + "</urlset>\n")
    write(os.path.join(OUT, "llms.txt"), f"# Platewell\n\n> {S['llms']}\n\n" + "".join(f"- https://platewell.ai{p}\n" for p in allp + ["/research/"]))


if __name__ == "__main__":
    home(); menu(); restaurant(); drive(); delivery(); farms(); designs(); order_pad(); shared()
    print("built platewell.ai")
    import subprocess as _sp, sys as _sys, pathlib as _pl
    _sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
