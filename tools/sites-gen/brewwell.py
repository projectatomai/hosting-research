"""Builds brewwell.ai (multi-page). Run `python3 tools/sites-gen/brewwell.py`, then
`python3 tools/research-gen/build.py brewwell.ai` (runs start-gen, branch-gen and site-shell),
`python3 tools/careers-template/apply.py brewwell.ai`, `python3 tools/no-brands/sweep.py brewwell.ai`, push main.

Brewwell (Brad 2026-12-03): a chain of coffee shops in the Seattle area, run by baristas. Coffee, breakfast,
donuts and fresh pastries. Everything is made on site and nothing is shipped in. A central kitchen may come
later; if it does, the site will say so plainly. Washington LLC (never named on the site).
Honest status: getting ready, not open yet.
Rules: no outside brand names, no credits or outbound links (source URLs live only in tools/research-gen),
no prices, no SEO, "organization model" wording, plain English, footer = Research · Source (middleware).
Images are drawn illustrations (inline SVG), so nothing can break."""
import os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Homegrove ----------")])  # esc, CSS, img, page, rel, write, fair_pay, careers, CAREERS_JS

D = "brewwell.ai"
SITE_ID = "brewwell"
ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#5a3320"/>'
        '<path d="M12 21h20v6a10 10 0 0 1-20 0z" fill="#f6ecdf"/>'
        '<path d="M32 23h2.5a4 4 0 0 1 0 8H31" fill="none" stroke="#f6ecdf" stroke-width="2.6"/>'
        '<path d="M18 9c-2 3 2 4 0 7M24 9c-2 3 2 4 0 7" fill="none" stroke="#e8b26a" stroke-width="2.4" stroke-linecap="round"/>'
        '<path d="M10 39h24" stroke="#f6ecdf" stroke-width="2.6" stroke-linecap="round"/></svg>')

S = dict(domain=D, name="Brewwell", icon=ICON,
    c=dict(bg="#f8f3ec", fg="#2a1c13", mut="#68584a", card="#ffffff", line="#e8ddcf", a="#7a4528", aT="#ffffff", soft="#f0e5d7",
           dbg="#140f0b", dfg="#f4ece2", dmut="#bba996", dcard="#1e1712", dline="#33281f", da="#e8b26a", daT="#140f0b", dsoft="#261d16"),
    nav=[("/menu/", "What we make"), ("/made-here/", "Made here"), ("/coffee/", "Our coffee"), ("/methods/", "Open methods"), ("/model/", "Organization model")],
    desc="Brewwell is a chain of coffee shops in the Seattle area, run by baristas. Coffee, breakfast, donuts and pastries, all made in the shop. Nothing is shipped in.",
    careers=("We're looking for builders, or those aspiring to become one. At Brewwell a builder is a maker: baristas who dial in every shot, "
             "bakers who start the dough before sunrise, donut fryers, breakfast cooks, roasters, and the people who keep each shop clean, "
             "stocked and running. Our first shop is coming to the Seattle area."))

PRE = ('<p class="notice"><b>Getting ready.</b> Our first Brewwell is coming to the Seattle area. '
       'We are not open yet. This site shows how we will work, in the open.</p>')

EXTRA_CSS = """<style>
.dz{border-top:1px solid var(--line);padding:56px 0}.dz:first-of-type{border-top:0}
.dz h2{margin-bottom:10px}.tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}.jump a{padding:8px 16px;border-radius:999px;background:var(--soft);text-decoration:none;font-weight:600;font-size:15px}
.prose ul,.prose ol{padding-left:22px}.prose li{margin:0 0 8px}.prose b{color:var(--fg)}
.kv{display:grid;grid-template-columns:minmax(150px,260px) 1fr;border:1px solid var(--line);border-radius:16px;overflow:hidden;background:var(--card);margin:12px 0 24px;max-width:880px}
.kv div{padding:12px 16px;border-bottom:1px solid var(--line)}.kv div:nth-child(odd){font-weight:700}.kv div:nth-child(even){color:var(--mut)}
.kv div:nth-last-child(-n+2){border-bottom:0}
@media (max-width:620px){.kv{grid-template-columns:1fr}.kv div:nth-child(odd){border-bottom:0;padding-bottom:2px}}
.art{border-radius:28px;overflow:hidden;background:var(--soft)}.art svg{display:block;width:100%;height:auto}
.d .art{border-radius:0}
.day{list-style:none;padding:0;margin:0;display:grid;gap:10px;max-width:820px}
.day li{display:grid;grid-template-columns:96px 1fr;gap:16px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px 18px}
.day b{color:var(--a);font-size:17px}.day span{color:var(--mut)}
</style>"""


def pg(title, desc, body, path):
    out = page(S, title, desc, body, path)
    head = EXTRA_CSS
    if path == "/":
        head += '<link rel="stylesheet" href="/assets/visitor-odometer.v1.css"><script defer src="/assets/visitor-odometer.v1.js"></script>'
    return out.replace("</head>", head + "</head>", 1)


OUT = os.path.join(ROOT, D)


def W(path, title, desc, body):
    write(os.path.join(OUT, path.strip("/"), "index.html") if path != "/" else os.path.join(OUT, "index.html"), pg(title, desc, body, path))


def hero(eyebrow, h1, lede, extra=""):
    return (f'<section class="hero" style="grid-template-columns:1fr"><div class="prose"><span class="eyebrow">{esc(eyebrow)}</span>'
            f'<h1 class="sm">{esc(h1)}</h1><p class="lede">{lede}</p>{extra}</div></section>')


def sec(id_, tag, h2, inner):
    return f'<section class="dz" id="{id_}"><div class="prose"><span class="tag">{esc(tag)}</span><h2>{esc(h2)}</h2>{inner}</div></section>'


def ul(items):
    return '<ul class="ticks" style="grid-template-columns:1fr">' + "".join(f"<li>{esc(x)}</li>" for x in items) + "</ul>"


def cards(items):
    return '<div class="cards">' + "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in items) + "</div>"


# ---------------------------------------------------------------- drawn art (inline SVG, theme colors)
def _frame(label, inner):
    return (f'<div class="art" role="img" aria-label="{esc(label)}"><svg viewBox="0 0 840 560" xmlns="http://www.w3.org/2000/svg">'
            '<rect width="840" height="560" fill="var(--soft)"/>'
            '<rect y="430" width="840" height="130" fill="var(--line)" opacity=".7"/>' + inner + '</svg></div>')

def art(kind, label):
    A, C, L, B = "var(--a)", "var(--card)", "var(--line)", "var(--bg)"
    if kind == "cup":
        inner = (f'<ellipse cx="420" cy="438" rx="190" ry="26" fill="{L}"/>'
                 f'<path d="M290 250h250v80a125 125 0 0 1-250 0z" fill="{C}" stroke="{A}" stroke-width="10"/>'
                 f'<path d="M540 280h30a48 48 0 0 1 0 96h-40" fill="none" stroke="{A}" stroke-width="12"/>'
                 f'<ellipse cx="415" cy="252" rx="125" ry="20" fill="{A}" opacity=".85"/>'
                 f'<path d="M385 262c18-14 42-14 60 0-18 10-42 10-60 0z" fill="{B}" opacity=".9"/>'
                 f'<g fill="none" stroke="{A}" stroke-width="9" stroke-linecap="round" opacity=".55">'
                 '<path d="M370 205c-20-30 20-42 0-74"/><path d="M420 200c-20-30 20-42 0-74"/><path d="M470 205c-20-30 20-42 0-74"/></g>')
    elif kind == "donut":
        inner = (f'<ellipse cx="420" cy="430" rx="230" ry="28" fill="{L}"/>'
                 f'<circle cx="330" cy="330" r="105" fill="#d9a066"/><circle cx="330" cy="330" r="98" fill="{A}" opacity=".9"/>'
                 f'<circle cx="330" cy="330" r="34" fill="var(--soft)"/>'
                 f'<circle cx="530" cy="340" r="95" fill="#d9a066"/><circle cx="530" cy="340" r="86" fill="#f3e1c4"/>'
                 f'<circle cx="530" cy="340" r="30" fill="var(--soft)"/>'
                 '<g stroke-width="8" stroke-linecap="round">'
                 '<path d="M300 270l14 6" stroke="#f3e1c4"/><path d="M370 300l10-10" stroke="#e8b26a"/><path d="M285 360l12 4" stroke="#e8b26a"/><path d="M360 380l10 8" stroke="#f3e1c4"/>'
                 '<path d="M500 290l12 4" stroke="#c46a4a"/><path d="M570 310l8 10" stroke="#7a9f6a"/><path d="M505 395l12-4" stroke="#7a9f6a"/><path d="M575 380l10 6" stroke="#c46a4a"/></g>')
    elif kind == "pastry":
        inner = (f'<ellipse cx="420" cy="430" rx="240" ry="28" fill="{L}"/>'
                 '<path d="M240 400c20-120 140-170 180-170s160 50 180 170c-60 20-300 20-360 0z" fill="#d9a066" stroke="#9a5f34" stroke-width="8"/>'
                 '<g fill="none" stroke="#9a5f34" stroke-width="8" stroke-linecap="round"><path d="M300 395c10-60 40-110 70-140"/><path d="M420 390v-150"/><path d="M540 395c-10-60-40-110-70-140"/></g>'
                 f'<path d="M560 300h120v110H560z" fill="{C}" stroke="{A}" stroke-width="8"/><path d="M572 312h96v40h-96z" fill="#e8b26a" opacity=".7"/>')
    elif kind == "oven":
        inner = (f'<rect x="250" y="120" width="340" height="300" rx="18" fill="{C}" stroke="{A}" stroke-width="10"/>'
                 f'<rect x="285" y="180" width="270" height="170" rx="10" fill="{A}" opacity=".18" stroke="{A}" stroke-width="6"/>'
                 '<g fill="#d9a066" stroke="#9a5f34" stroke-width="5"><ellipse cx="335" cy="300" rx="34" ry="20"/><ellipse cx="420" cy="300" rx="34" ry="20"/><ellipse cx="505" cy="300" rx="34" ry="20"/>'
                 '<ellipse cx="335" cy="235" rx="34" ry="20"/><ellipse cx="420" cy="235" rx="34" ry="20"/><ellipse cx="505" cy="235" rx="34" ry="20"/></g>'
                 f'<circle cx="300" cy="150" r="10" fill="{A}"/><circle cx="335" cy="150" r="10" fill="{A}"/><rect x="460" y="142" width="100" height="16" rx="8" fill="{A}" opacity=".5"/>')
    elif kind == "roaster":
        inner = (f'<rect x="300" y="250" width="240" height="170" rx="20" fill="{C}" stroke="{A}" stroke-width="10"/>'
                 f'<circle cx="420" cy="335" r="60" fill="{A}" opacity=".2" stroke="{A}" stroke-width="8"/>'
                 f'<path d="M370 250l20-80h60l20 80z" fill="{C}" stroke="{A}" stroke-width="10" stroke-linejoin="round"/>'
                 f'<path d="M540 300h90v40h-90" fill="none" stroke="{A}" stroke-width="10"/><ellipse cx="660" cy="410" rx="70" ry="18" fill="{A}" opacity=".35"/>'
                 '<g fill="#6b3e24"><ellipse cx="400" cy="330" rx="10" ry="7"/><ellipse cx="430" cy="345" rx="10" ry="7"/><ellipse cx="425" cy="315" rx="10" ry="7"/><ellipse cx="645" cy="400" rx="10" ry="7"/><ellipse cx="672" cy="404" rx="10" ry="7"/></g>'
                 f'<path d="M420 160v-50" stroke="{A}" stroke-width="10" stroke-linecap="round" opacity=".5"/>')
    elif kind == "espresso":
        inner = (f'<rect x="250" y="130" width="340" height="110" rx="16" fill="{C}" stroke="{A}" stroke-width="10"/>'
                 f'<rect x="380" y="240" width="80" height="40" fill="{A}"/><path d="M400 280v40M440 280v40" stroke="{A}" stroke-width="8" opacity=".6"/>'
                 f'<path d="M370 330h100v40a50 50 0 0 1-100 0z" fill="{C}" stroke="{A}" stroke-width="8"/>'
                 f'<rect x="250" y="410" width="340" height="20" rx="8" fill="{A}" opacity=".6"/>'
                 f'<circle cx="300" cy="185" r="16" fill="{A}" opacity=".4"/><circle cx="540" cy="185" r="16" fill="{A}" opacity=".4"/>')
    elif kind == "breakfast":
        inner = (f'<ellipse cx="420" cy="350" rx="230" ry="80" fill="{C}" stroke="{A}" stroke-width="8"/>'
                 '<ellipse cx="350" cy="340" rx="70" ry="42" fill="#fffaf0"/><circle cx="350" cy="336" r="24" fill="#f2b441"/>'
                 '<path d="M450 315h140l-14 60H464z" fill="#d9a066" stroke="#9a5f34" stroke-width="6"/>'
                 '<g fill="#7a9f6a"><circle cx="480" cy="390" r="12"/><circle cx="505" cy="396" r="10"/><circle cx="455" cy="398" r="9"/></g>')
    else:  # team
        inner = (f'<rect x="160" y="300" width="520" height="40" rx="10" fill="{A}" opacity=".5"/>'
                 + "".join(f'<circle cx="{x}" cy="200" r="34" fill="{C}" stroke="{A}" stroke-width="8"/><path d="M{x-48} 300a48 56 0 0 1 96 0" fill="{C}" stroke="{A}" stroke-width="8"/>' for x in (260, 420, 580)))
    return _frame(label, inner)


# ---------------------------------------------------------------- home
HOME_FEATS = [
    ("Run by baristas", "The people behind the counter run the shop. They choose the coffee, set the menu and fix what isn't working, without waiting to be told."),
    ("Made here, all of it", "Donuts, pastries, bread and breakfast are made in each shop's own kitchen, from scratch. Nothing arrives frozen or ready-made."),
    ("Roasted here too", "We roast our coffee in small batches right in the shop, so every cup is fresh."),
    ("No tip screens", "Our team is paid by the hour plus a daily bonus. You'll never be asked for a tip. If someone did great work, rate it at the counter."),
    ("Pay at the counter", "Order and pay at our counter kiosk. No app, no account, no paper receipt."),
    ("Open, all of it", "Our recipes, methods, checklists and research are public. Anyone can use them to open a coffee shop of their own."),
]

home = f"""<section class="hero"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="{SITE_ID}"></div><span class="eyebrow">Seattle area</span><h1>Coffee, made&nbsp;right&nbsp;here.</h1>
<p class="lede">Brewwell is a coffee shop run by baristas. Good coffee, a real breakfast, donuts and fresh pastries, all made in the shop every morning. Nothing is shipped in.</p>
{PRE}<div class="btns"><a class="btn" href="/menu/">What we make</a><a class="btn ghost" href="/made-here/">How it's made</a></div></div>
{art("cup", "A drawing of a steaming cup of coffee with latte art")}</section>
<section class="sec"><h2>What we make</h2><p class="sub">A short menu, made well. Everything below is made from scratch in each shop's own kitchen.</p>
<div class="tiles">
<a class="d" href="/coffee/">{art("espresso", "A drawing of an espresso machine pulling a shot")}<div class="t"><h3>Coffee</h3><p>Espresso drinks, brewed coffee and pour-overs from beans we roast in the shop.</p></div></a>
<a class="d" href="/menu/#donuts">{art("donut", "A drawing of two fresh donuts, one glazed and one with sprinkles")}<div class="t"><h3>Donuts</h3><p>Raised and cake donuts, fried in small batches through the morning.</p></div></a>
<a class="d" href="/menu/#pastries">{art("pastry", "A drawing of a croissant and a slice of pastry")}<div class="t"><h3>Pastries</h3><p>Croissants, scones, muffins and morning buns, out of the oven every day.</p></div></a>
</div></section>
<section class="sec"><h2>Why Brewwell</h2>{cards(HOME_FEATS)}</section>
<section class="sec split"><div>{art("oven", "A drawing of an oven full of rolls baking")}</div><div><h2>Up before you are</h2>
<p>Our bakers start before sunrise. Dough that rested overnight is shaped, proofed and baked, donuts are fried in small batches, and breakfast is cooked to order. When something sells out, it's gone until tomorrow. That's how you know it's fresh.</p>
<a class="btn ghost" href="/made-here/">A day in our kitchen</a></div></section>
<section class="sec split flip"><div>{art("breakfast", "A drawing of a breakfast plate with an egg, toast and greens")}</div><div><h2>A real breakfast</h2>
<p>Eggs cooked to order, breakfast sandwiches on bread we bake, oats, yogurt and fruit. Simple food, done properly, ready fast for people on the way to work.</p>
<a class="btn ghost" href="/menu/#breakfast">See the breakfast menu</a></div></section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Everyone at Brewwell works part-time and is paid by the hour, with a Bitcoin bonus every day, funded by us. Never by tips.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{art("team", "A drawing of three baristas behind a counter")}</div></section>"""
W("/", "Brewwell | Coffee, breakfast, donuts and pastries, made in the shop", S["desc"], home)

# ---------------------------------------------------------------- menu
MENU = [
    ("coffee", "Coffee", "espresso", [
        ("Espresso", "Short, rich and pulled to a recipe we publish."),
        ("Milk drinks", "Lattes, cappuccinos, flat whites and cortados, with milk steamed for each cup."),
        ("Brewed coffee", "Fresh batches through the day, never left sitting on a burner."),
        ("Pour-over", "One cup at a time, for when you want to taste a single coffee."),
        ("Cold brew and iced drinks", "Cold brew steeped in the shop, and iced espresso drinks."),
        ("Decaf", "Every drink can be made with decaf."),
    ]),
    ("more", "Tea and more", "cup", [
        ("Tea", "Black, green and herbal teas, brewed at the right heat for each."),
        ("Hot chocolate", "Made with real chocolate melted into steamed milk."),
        ("Chai", "Spiced tea we brew ourselves from whole spices."),
        ("Plant milks", "Ask for oat, soy or almond in any drink."),
    ]),
    ("breakfast", "Breakfast", "breakfast", [
        ("Breakfast sandwiches", "Eggs cooked to order on bread or biscuits we bake."),
        ("Eggs and toast", "Eggs the way you like them, with our own toast."),
        ("Oats", "Warm oats with fruit, nuts and a little honey."),
        ("Yogurt and fruit", "Yogurt with fresh fruit and our own granola."),
        ("Avocado toast", "On our own sourdough."),
    ]),
    ("donuts", "Donuts", "donut", [
        ("Glazed", "Raised yeast donuts with a simple sugar glaze."),
        ("Old-fashioned", "Cake donuts with a crisp, cracked edge."),
        ("Filled", "Raised donuts filled with jam or custard we make in the shop."),
        ("Seasonal", "Whatever fruit is best right now, in a glaze or a filling."),
    ]),
    ("pastries", "Pastries and bread", "pastry", [
        ("Croissants", "Butter croissants laminated by hand over two days."),
        ("Morning buns", "Croissant dough rolled with cinnamon and orange."),
        ("Scones and muffins", "Baked fresh every morning, with seasonal fruit."),
        ("Sourdough", "Our own loaves, for toast, sandwiches and to take home."),
        ("Cookies", "Baked through the day so there are always warm ones."),
    ]),
]
parts = []
for i, (k, title, a, items) in enumerate(MENU):
    rows = "".join(f"<div>{esc(n)}</div><div>{esc(d)}</div>" for n, d in items)
    flip = " flip" if i % 2 else ""
    parts.append(f'<section class="dz" id="{k}"><div class="split{flip}" style="align-items:start"><div>{art(a, title)}</div><div><span class="tag">{esc(title)}</span><h2>{esc(title)}</h2><div class="kv">{rows}</div></div></div></section>')
jump = "".join(f'<a href="#{k}">{esc(t)}</a>' for k, t, _, _ in MENU)
menu = hero("What we make", "A short menu, made well",
            "Everything here is made in the shop, from scratch, every day. Each shop's team adds its own specials. We don't list prices here: you'll see them on the counter kiosk when we open.",
            PRE + f'<div class="jump">{jump}</div>') + "".join(parts) + sec("allergens", "Allergens", "Allergens, plainly", "<p>Our kitchens use wheat, milk, eggs, soy, tree nuts, peanuts and sesame. Every item on the kiosk lists the major allergens it contains, and our team can tell you exactly what's in anything we make. Because everything shares one small kitchen, we can't promise any item is free of traces of an allergen.</p>")
W("/menu/", "What we make | Brewwell", "Brewwell's menu: espresso drinks, brewed coffee, tea, breakfast, donuts, pastries and bread, all made in the shop.", menu)

# ---------------------------------------------------------------- made here
DAY = [
    ("Night before", "Bread and croissant dough is mixed and left to rest in the cold overnight, which builds flavor."),
    ("4:00 a.m.", "Bakers arrive. Ovens and fryers heat up. Croissants are shaped and set to proof."),
    ("4:30 a.m.", "Donut dough is rolled and cut. The first batches go into the fryer. Glazes and fillings are made."),
    ("5:30 a.m.", "First bread, scones and muffins come out of the oven. Baristas dial in the espresso for the day."),
    ("6:00 a.m.", "Doors open. Breakfast is cooked to order from here on."),
    ("Mid-morning", "Fresh donuts and cookies in small batches, so there's always something warm. Coffee is roasted for the coming days."),
    ("Afternoon", "Prep for tomorrow: fillings, granola, chai and cold brew. The kitchen is deep cleaned."),
    ("Close", "What's left is given away to people who can use it. Nothing is held over to sell as fresh tomorrow."),
]
day = "".join(f"<li><b>{esc(t)}</b><span>{esc(x)}</span></li>" for t, x in DAY)
made = hero("Made here", "Everything is made in the shop",
            "Every Brewwell has its own small kitchen. Our donuts, pastries, bread, breakfast, fillings, glazes, granola, chai and cold brew are made there, by the people you see behind the counter. Nothing comes in frozen or ready-made.", PRE)
made += sec("day", "A day in our kitchen", "From dough to doors open", f'<ol class="day">{day}</ol>')
made += f'<section class="dz"><div class="split"><div>{art("oven", "A drawing of an oven full of rolls baking")}</div><div><span class="tag">Why</span><h2>Why we make it all here</h2>' + ul([
    "It tastes better. Bread and pastries are at their best within hours of baking.",
    "We know every ingredient that goes in, so we can answer any allergy question.",
    "Fewer trucks, less packaging and nothing thrown away in transit.",
    "The people who make the food are right there to hear what you think of it.",
]) + "</div></div></section>"
made += sec("ingredients", "Ingredients", "What goes in", "<p>Flour, butter, milk, eggs, sugar, fruit and coffee, as close to their source as we can get them. No mixes, no premade doughs and no artificial flavors. Over time we plan to grow and raise more of our own ingredients.</p>")
made += sec("central", "Later on", "If we ever add a central kitchen", "<p>Right now, everything is made in each shop. If we grow to many shops, we may open one central kitchen to make some things, such as bread dough, for shops nearby. If we do, we'll say so here plainly, on this page and at the counter, item by item. Donuts, breakfast and coffee will always be made in the shop.</p>")
W("/made-here/", "Made here | Brewwell", "Everything at Brewwell is made in the shop's own kitchen: donuts, pastries, bread, breakfast and more. A day in our kitchen, hour by hour.", made)

# ---------------------------------------------------------------- coffee
coffee = hero("Our coffee", "Roasted in the shop, brewed to a recipe",
              "We roast green coffee in small batches in our own shops and use it within a few weeks. Every brew method has a written recipe, shared below, so any barista can make the same great cup, and so can you at home.", PRE)
coffee += f'<section class="dz"><div class="split"><div>{art("roaster", "A drawing of a small coffee roaster with a cooling tray")}</div><div><span class="tag">Roasting</span><h2>Roasted here</h2>' + ul([
    "Small batches, roasted a few times a week.",
    "Rested a few days after roasting, then used within about four weeks.",
    "Every batch logged: time, temperature and how it tastes.",
    "The roaster vents outdoors, and roasters work with fresh air flowing, never over open bins of freshly ground coffee.",
]) + "</div></div></section>"
RECIPES = [
    ("Brewed coffee", "About 60 grams of coffee for every liter of water, water just off the boil (about 93 to 96°C), medium grind. Aim for a cup that's sweet, clear and not bitter."),
    ("Pour-over", "About 15 grams of coffee to 250 grams of water, medium-fine grind, poured in slow circles over about three minutes."),
    ("Espresso", "About 18 grams of coffee in, about 36 grams of espresso out, in about 25 to 30 seconds. We taste and adjust the grind every morning and whenever the weather changes."),
    ("Cold brew", "Coarse coffee steeped in cold water for 12 to 18 hours, then filtered and kept cold. Served within a few days."),
    ("Steamed milk", "Cold milk, stretched briefly for foam, then spun until glossy, and never heated past about 65°C, where it starts to taste cooked."),
]
coffee += sec("recipes", "Recipes", "Our brew recipes", '<div class="kv">' + "".join(f"<div>{esc(a)}</div><div>{esc(b)}</div>" for a, b in RECIPES) + '</div><p>These are starting points. Coffee changes as it ages, so we taste every day and adjust. The goal is always the same: sweet, balanced and never bitter.</p>')
coffee += sec("dial", "Dialing in", "How a barista dials in", ul([
    "Taste first. Sour and thin means the coffee is under-extracted: grind finer or brew longer.",
    "Bitter and dry means over-extracted: grind coarser or brew shorter.",
    "Weak means too little coffee for the water; harsh and heavy means too much.",
    "Change one thing at a time, and write down what worked.",
]))
coffee += sec("caffeine", "Caffeine", "About caffeine", "<p>For most healthy adults, up to about 400 milligrams of caffeine a day, roughly four or five cups of brewed coffee, is not linked to harm. A single shot of espresso has much less than a large brewed coffee. People who are pregnant, sensitive to caffeine or on some medicines may need less. Every drink can be made with decaf.</p>")
W("/coffee/", "Our coffee | Brewwell", "How Brewwell roasts coffee in the shop, and our open brew recipes for brewed coffee, pour-over, espresso, cold brew and steamed milk.", coffee)

# ---------------------------------------------------------------- open methods
METHODS = [
    ("food-safety", "Food safety", "Keeping food safe", [
        "Everyone who handles food holds a current Washington food worker card before their first shift.",
        "Wash hands before work, after breaks, after touching raw eggs and between tasks. No bare hands on ready-to-eat food.",
        "Cold food at 41°F (5°C) or colder; hot food held at 135°F (57°C) or hotter. Thermometers checked every day.",
        "Eggs cooked through unless a guest asks otherwise, and the menu says so.",
        "Custards, fillings and dairy kept cold and dated. Anything past its date is thrown out, not served.",
        "Anyone who is sick, especially with vomiting or diarrhea, stays home, paid.",
    ]),
    ("allergens", "Allergens", "Allergens", [
        "Every recipe lists its major allergens: milk, eggs, fish, shellfish, tree nuts, peanuts, wheat, soy and sesame.",
        "The kiosk shows them for every item.",
        "Nut and sesame toppings go on last, with their own scoops and gloves.",
        "When a guest has an allergy, the person making their food washes up and uses clean tools.",
    ]),
    ("frying", "Frying", "Donut frying and oil care", [
        "Fry at the temperature each recipe sets, checked with a thermometer, not by eye.",
        "Filter the oil every day and test it. Change it when it darkens, smokes early or tests high for breakdown, not on a fixed calendar.",
        "Fry to golden, not dark brown. Darker frying and baking makes more acrylamide.",
        "Fryers have lids, a fire suppression system over them, and only trained people work them.",
    ]),
    ("baking", "Baking", "Baking from scratch", [
        "Weigh everything. Every recipe is in grams.",
        "Long, cold rests for bread and croissant dough: better flavor and easier to digest.",
        "Bake to a golden color, not a dark one.",
        "Each shop bakes only what it expects to sell, and adds small batches through the day.",
    ]),
    ("safety", "Team safety", "Keeping our team safe", [
        "Steam wands, espresso, ovens and fryer oil cause most burns. Use towels and mitts, and move slowly around hot liquids.",
        "Clean spills right away, and wear non-slip shoes.",
        "Lift heavy flour and milk with a teammate or a cart.",
        "Swap tasks through the shift so no one tamps, pours or kneads for hours straight.",
        "Fresh air for roasting and grinding, and roasters never stand over hot, freshly roasted coffee.",
    ]),
    ("waste", "Less waste", "Less waste", [
        "Drinks for here come in real cups. Bring your own cup and we'll fill it.",
        "Nothing made of foam. To-go cups, lids and bags are compostable or recyclable, and straws and utensils are given only when asked.",
        "Coffee grounds, food scraps and compostable packaging go to compost.",
        "Unsold food is given away at the end of the day to people and groups who can use it. Federal law protects food given in good faith.",
    ]),
    ("opening", "Daily routine", "Opening and closing", [
        "Open: check fridge and freezer temperatures, heat ovens and fryers, dial in espresso, set out the day's allergen list.",
        "During the day: wipe and sanitize counters on a schedule, rinse steam wands after every drink, clean the grinder.",
        "Close: backflush and clean the espresso machine, filter fryer oil, clean every surface, log temperatures, give away what's left.",
    ]),
]
mj = "".join(f'<a href="#{k}">{esc(t)}</a>' for k, t, _, _ in METHODS)
methods = hero("Open methods", "How we run a shop, in the open",
               "These are the methods and checklists our teams follow, written so anyone can use them to run a better coffee shop. Use them, change them and share what you learn. No permission needed.",
               '<p class="notice"><b>Methods, not advice.</b> Food safety rules come from Washington State and your local health department, and they always come first.</p>' + f'<div class="jump">{mj}</div>')
methods += "".join(sec(k, tag, h2, ul(items)) for k, tag, h2, items in METHODS)
methods += '<section class="sec"><h2>Build on it</h2><p class="sub">The research behind these methods, in our own words, is on our research page. Our methods and summaries are public domain.</p><a class="btn" href="/research/">See the research</a></section>'
W("/methods/", "Open methods | Brewwell", "Brewwell's open methods: food safety, allergens, donut frying and oil care, baking, team safety, less waste and daily routines.", methods)

# ---------------------------------------------------------------- organization model
model = hero("Organization model", "How Brewwell is organized",
             "Brewwell is a chain of small coffee shops, each run by its own team of baristas and bakers. Here is how it works, so anyone can copy it.", PRE)
model += sec("shop", "Each shop", "A small shop with its own kitchen", "<p>Each Brewwell is a counter, a few tables, a small kitchen, a roaster and an espresso bar. The same people bake, cook, roast and serve. There is no back office in each shop: ordering, pay and scheduling run on shared tools.</p>")
model += sec("team", "The team", "Run by the people who make the coffee", ul([
    "Each shop's team chooses its coffees, its specials and how its day runs.",
    "Everyone is part-time, paid by the hour, and works as much or as little as they want, up to 39 hours a week.",
    "Everyone gets a daily Bitcoin bonus based on guest ratings and teammates' feedback.",
    "No managers watching over shoulders. Builders who take action and fix what's broken.",
]))
model += sec("guests", "Guests", "How guests order and pay", ul([
    "Order and pay at the counter kiosk. No app, no account and no paper receipt.",
    "No tips, ever. Rate your visit on the kiosk instead, and a good rating raises that person's bonus.",
    "Prices are shown on the kiosk, not online.",
]))
model += sec("services", "Shared services", "The services we use", '<p>Brewwell uses a few shared services, so each shop can focus on coffee and food:</p><div class="cards">'
             '<div class="card"><h3><a href="https://paywell.site/">Paywell</a></h3><p>Pays our team by the hour plus daily bonuses, and runs the kiosk ratings in place of tips.</p></div>'
             '<div class="card"><h3><a href="https://freeshift.ai/">Freeshift</a></h3><p>Finds and places people in part-time shifts, so we never run our own hiring office.</p></div>'
             '<div class="card"><h3><a href="https://clearmeadow.ai/">Clearmeadow</a></h3><p>Gives everyone on our team preventive health care at its clinics.</p></div></div>')
model += sec("grow", "Growing", "How Brewwell grows", "<p>One shop at a time, starting in the Seattle area. A new shop opens when a team is ready to run it. Anyone can open their own shop on this model, with our name or their own, using our <a href=\"/start/\">start-your-own guide</a>.</p>")
W("/model/", "Organization model | Brewwell", "How Brewwell is organized: small shops with their own kitchens, run by baristas, with part-time hourly pay, daily bonuses and no tipping.", model)

# ---------------------------------------------------------------- shared: fair pay, careers, privacy
W("/fair-pay/", "Fair pay and Bitcoin bonuses | Brewwell", "How Brewwell pays its team: part-time roles paid by the hour, daily Bitcoin bonuses, no tipping.", fair_pay(S))
W("/careers/", "Careers | Brewwell", "Join the Brewwell team in the Seattle area: baristas, bakers, donut fryers, breakfast cooks and roasters. We look for builders, or those aspiring to become one.", careers(S))
write(os.path.join(OUT, "careers", "careers.js"), CAREERS_JS)
open(os.path.join(OUT, "careers", "index.html"), "a").write('<script src="careers.js" defer></script>\n')

priv = hero("Privacy", "Privacy", "This site has no accounts, no ads and no tracking cookies.") + """<section class="priv"><div class="prose">
<h2>Visitor count</h2><p>The home page shows a simple visitor count. It stores a running total and a number in your own browser, nothing about who you are.</p>
<h2>What you send us</h2><p>If you send us a careers request, we keep only your name, email and what you write, and use them only to reply.</p>
<h2>In our shops</h2><p>Our counter kiosk takes your order and payment. It prints no receipt and asks for no account, phone number or email. Ratings are anonymous.</p>
<h2>Sign-in</h2><p>This site has no accounts. Any sign-in we add will use BioLock only: your fingerprint or face, with no passwords.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></div></section>"""
W("/privacy/", "Privacy | Brewwell", "How Brewwell handles privacy on this site and in our shops.", priv)

nf = hero("Not found", "This page doesn't exist", 'Try the <a href="/">home page</a>.')
write(os.path.join(OUT, "404.html"), pg("Not found | Brewwell", "Page not found.", nf, "/404"))
write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\n")

for n in ("visitor-odometer.v1.css", "visitor-odometer.v1.js"):
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "reformwell.ai", "assets", n), os.path.join(OUT, "assets", n))
js = os.path.join(OUT, "assets", "visitor-odometer.v1.js")
s = open(js).read()
if f"'{SITE_ID}'" not in s:
    open(js, "w").write(re.sub(r"'(\w+)'\]\)", rf"'\1', '{SITE_ID}'])", s, count=1))
print("brewwell.ai built")
