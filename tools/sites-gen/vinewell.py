"""Builds vinewell.ai. Run `python3 tools/sites-gen/vinewell.py`, then `python3 tools/research-gen/build.py vinewell.ai`,
`python3 tools/careers-template/apply.py vinewell.ai`, `python3 tools/no-brands/sweep.py vinewell.ai`, push main.

Vinewell (Brad 2026-12-03): wine and wine coolers only, never beer. Made in Bradenton, Florida (manufacturing = Bradenton,
Florida LLC, never named on the site). Our reading: Florida grapes (muscadine and other warm-climate grapes) and Florida
fruit, made and bottled in our own winery; ships only where the law allows, adult signature on delivery.
Honest status: getting ready, nothing for sale yet. 21+ and honest health notes."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wellkit import *  # noqa

ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#5b1f33"/>'
        '<path d="M16 9h16v6a8 8 0 0 1-16 0z" fill="#f7e9ee"/><path d="M17 15a7 7 0 0 0 14 0z" fill="#c2496b"/>'
        '<path d="M24 23v12M17 38h14" stroke="#f7e9ee" stroke-width="2.6" stroke-linecap="round"/></svg>')
S = dict(domain="vinewell.ai", name="Vinewell", icon=ICON,
    c=dict(bg="#faf5f2", fg="#2b1219", mut="#6c5459", card="#ffffff", line="#ecdcdf", a="#7d2440", aT="#ffffff", soft="#f3e6ea",
           dbg="#150b0e", dfg="#f6ebee", dmut="#bfa5ac", dcard="#1f1115", dline="#3a2228", da="#e58aa3", daT="#150b0e", dsoft="#28161b"),
    nav=[("/wines/", "Our wines"), ("/coolers/", "Wine coolers"), ("/made-here/", "Made here"), ("/methods/", "Open methods"), ("/drink-well/", "Drink well"), ("/model/", "Organization model")],
    desc="Vinewell makes wine and wine coolers in Bradenton, Florida, from warm-climate grapes and Florida fruit. Wine only, never beer. Our methods are open.",
    careers=("We're looking for builders, or those aspiring to become one. At Vinewell a builder is a maker: growers who tend the vines, "
             "winemakers who taste every tank, cellar hands who keep everything clean, and the people who bottle, pack and ship. "
             "Our winery is coming to Bradenton, Florida."))
PRE = ('<p class="notice"><b>Getting ready.</b> Our winery is coming to Bradenton, Florida. Nothing is for sale yet. '
       'This site shows how we will work, in the open. You must be 21 or older to buy wine.</p>')
site = Site(S, "vinewell", PRE)


def art(kind, label):
    A, C, L, B = "var(--a)", "var(--card)", "var(--line)", "var(--bg)"
    if kind == "glass":
        inner = (f'<ellipse cx="420" cy="438" rx="170" ry="22" fill="{L}"/>'
                 f'<path d="M340 140h160v90a80 80 0 0 1-160 0z" fill="{C}" stroke="{A}" stroke-width="10"/>'
                 f'<path d="M344 200h152v30a76 76 0 0 1-152 0z" fill="{A}" opacity=".85"/>'
                 f'<path d="M420 310v110M360 425h120" stroke="{A}" stroke-width="12" stroke-linecap="round"/>'
                 f'<path d="M560 420V230c0-20 14-30 14-60v-40h32v40c0 30 14 40 14 60v190z" fill="{A}" opacity=".35" stroke="{A}" stroke-width="8"/>'
                 f'<rect x="572" y="280" width="36" height="60" rx="6" fill="{C}"/>')
    elif kind == "vine":
        inner = (f'<path d="M80 200h680" stroke="{A}" stroke-width="6" opacity=".5"/>'
                 f'<g stroke="{A}" stroke-width="10">' + "".join(f'<path d="M{x} 200v230"/>' for x in (140, 420, 700)) + '</g>'
                 '<g fill="#5f8a4a">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="38" ry="24"/>' for x, y in ((200, 190), (260, 215), (330, 185), (480, 195), (560, 215), (640, 188))) + '</g>'
                 '<g fill="#6b2a55">' + "".join(f'<circle cx="{x+dx}" cy="{y}" r="11"/>' for x in (250, 520) for dx, y in ((0, 250), (20, 250), (-20, 250), (10, 270), (-10, 270), (0, 290))) + '</g>')
    elif kind == "barrel":
        inner = (f'<ellipse cx="420" cy="430" rx="230" ry="24" fill="{L}"/>'
                 f'<path d="M260 180c-30 80-30 160 0 240h320c30-80 30-160 0-240z" fill="#b97a4a" stroke="#7a4a2a" stroke-width="8"/>'
                 f'<g stroke="#4a3a30" stroke-width="12"><path d="M248 230h344"/><path d="M248 370h344"/></g>'
                 f'<ellipse cx="420" cy="300" rx="34" ry="34" fill="{A}" opacity=".8"/>')
    elif kind == "cooler":
        inner = (f'<ellipse cx="420" cy="438" rx="230" ry="24" fill="{L}"/>'
                 + "".join(f'<rect x="{x}" y="170" width="90" height="250" rx="22" fill="{c}" stroke="{A}" stroke-width="8"/><rect x="{x+10}" y="240" width="70" height="90" rx="10" fill="{C}"/>'
                           for x, c in ((250, "#e58aa3"), (375, "#f2c14e"), (500, "#9cc78a")))
                 + f'<g fill="{C}" opacity=".7"><circle cx="300" cy="200" r="6"/><circle cx="420" cy="210" r="5"/><circle cx="545" cy="198" r="6"/></g>')
    elif kind == "fruit":
        inner = (f'<ellipse cx="420" cy="430" rx="240" ry="26" fill="{L}"/>'
                 '<circle cx="320" cy="350" r="70" fill="#f29b38"/><path d="M320 282c6-16 20-24 34-24" stroke="#5f8a4a" stroke-width="8" fill="none"/>'
                 '<g fill="#3d4f9a">' + "".join(f'<circle cx="{x}" cy="{y}" r="18"/>' for x, y in ((450, 380), (485, 372), (470, 345), (505, 400))) + '</g>'
                 '<g fill="#6b2a55">' + "".join(f'<circle cx="{x}" cy="{y}" r="16"/>' for x, y in ((560, 330), (590, 330), (575, 355), (545, 355), (605, 355), (560, 380), (590, 380))) + '</g>')
    elif kind == "press":
        inner = (f'<rect x="300" y="200" width="240" height="210" rx="16" fill="{C}" stroke="{A}" stroke-width="10"/>'
                 f'<g stroke="{A}" stroke-width="6" opacity=".6">' + "".join(f'<path d="M{x} 210v190"/>' for x in range(330, 540, 30)) + '</g>'
                 f'<path d="M420 120v80M360 120h120" stroke="{A}" stroke-width="12" stroke-linecap="round"/>'
                 f'<path d="M540 380h70v40" stroke="{A}" stroke-width="10" fill="none"/><ellipse cx="610" cy="428" rx="40" ry="10" fill="{A}" opacity=".7"/>')
    else:
        return team_art(label)
    return frame(label, inner)


home = f"""<section class="hero"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="vinewell"></div><span class="eyebrow">Bradenton, Florida</span><h1>Wine, grown in&nbsp;the&nbsp;sun.</h1>
<p class="lede">Vinewell makes wine and wine coolers from grapes that love the heat and fruit grown nearby. Made, aged and bottled in our own winery. Wine only, never beer.</p>
{PRE}<div class="btns"><a class="btn" href="/wines/">Our wines</a><a class="btn ghost" href="/coolers/">Wine coolers</a></div></div>
{art("glass", "A drawing of a glass of red wine beside a bottle")}</section>
<section class="sec"><h2>What we make</h2><p class="sub">A short list, made well, in small batches.</p><div class="tiles">
<a class="d" href="/wines/#red">{art("barrel", "A drawing of an oak barrel")}<div class="t"><h3>Wines</h3><p>Red, white, rosé and sparkling, from heat-loving grapes.</p></div></a>
<a class="d" href="/wines/#fruit">{art("fruit", "A drawing of oranges, blueberries and grapes")}<div class="t"><h3>Fruit wines</h3><p>Orange blossom, blueberry and other fruit grown close to home.</p></div></a>
<a class="d" href="/coolers/">{art("cooler", "A drawing of three wine cooler cans")}<div class="t"><h3>Wine coolers</h3><p>Light, bubbly wine with real fruit. Lower in alcohol, never sugary.</p></div></a>
</div></section>
<section class="sec"><h2>Why Vinewell</h2>{cards([
    ("Wine only", "We make wine and wine coolers. No beer, no spirits, no sweet malt drinks."),
    ("Grapes that belong here", "We grow and buy grapes that thrive in hot, humid weather, so vines need less spraying and less water."),
    ("Real fruit, nothing fake", "Our coolers are wine, sparkling water and real fruit. No artificial flavors or colors."),
    ("Every label says what's inside", "Alcohol, calories, sugar and allergens on every bottle and can, in plain words."),
    ("Ships only where it's legal", "We'll ship only to places that allow it, and an adult 21 or older signs for every box."),
    ("Open, all of it", "Our winemaking methods, cellar checklists and research are public. Anyone can use them."),
])}</section>
<section class="sec split"><div>{art("vine", "A drawing of grape vines on a trellis with ripe bunches")}</div><div><h2>From vine to bottle, here</h2>
<p>We grow vines, crush the grapes, ferment, age and bottle under one roof in Bradenton. The people who pick the grapes also taste the wine. Nothing is trucked in as bulk wine and relabeled.</p>
<a class="btn ghost" href="/made-here/">A year at our winery</a></div></section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Everyone at Vinewell works part-time and is paid by the hour, with a Bitcoin bonus every day, funded by us.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{art("team", "A drawing of three winemakers")}</div></section>"""
site.W("/", "Vinewell | Wine and wine coolers made in Bradenton, Florida", S["desc"], home)

WINES = [
    ("red", "Red wines", "barrel", [
        ("Muscadine red", "Deep, fruity and soft, from a grape that grows wild in the South."),
        ("Warm-climate red blend", "Heat-tolerant grapes blended for a dry, food-friendly red."),
        ("Light chilled red", "A red you serve cool on a hot evening."),
    ]),
    ("white", "White and rosé", "glass", [
        ("Muscadine white", "Floral and bright, dry or just off-dry."),
        ("Dry white", "Crisp, clean and made for seafood and the Gulf heat."),
        ("Rosé", "Pressed lightly from red grapes, pale and dry."),
    ]),
    ("sparkling", "Sparkling", "cooler", [
        ("Sparkling white", "Bubbles made naturally in the bottle."),
        ("Sparkling rosé", "Dry, pink and fizzy."),
    ]),
    ("fruit", "Fruit wines", "fruit", [
        ("Orange wine", "From Florida oranges, light and citrusy."),
        ("Blueberry wine", "From local blueberries, dark and dry."),
        ("Seasonal fruit", "Whatever fruit is best this year, made in small batches."),
    ]),
]
wines = hero("Our wines", "A short list, made well",
             "Every wine is made in our own winery from grapes and fruit grown in Florida and the warm South. We don't list prices here.",
             PRE + jump(WINES)) + menu_sections(WINES, art)
wines += sec("labels", "Labels", "What every label tells you", ul([
    "Alcohol by volume, and how many standard drinks are in the bottle.",
    "Calories, carbohydrates and sugar per glass.",
    "Sulfites, and any fining agents made from egg, milk or fish.",
    "Where the grapes or fruit were grown, and the year.",
]))
site.W("/wines/", "Our wines | Vinewell", "Vinewell's wines: muscadine and warm-climate reds and whites, rosé, sparkling and Florida fruit wines.", wines)

COOL = [
    ("Citrus", "Dry white wine, sparkling water and fresh Florida orange and grapefruit."),
    ("Berry", "Rosé, sparkling water and blueberry and strawberry juice."),
    ("Tropical", "White wine, sparkling water, mango and lime."),
    ("Hibiscus", "Rosé, sparkling water and hibiscus steeped in the winery."),
]
coolers = hero("Wine coolers", "Light, bubbly and made from real wine",
               "Our wine coolers are our own wine, mixed with sparkling water and real fruit, then canned at the winery. Lower in alcohol than a glass of wine and never loaded with sugar. Made from wine, never from malt or beer.", PRE)
coolers += split(art("cooler", "A drawing of three wine cooler cans"), "The coolers", "Four flavors to start", kv(COOL))
coolers += sec("inside", "What's inside", "What goes in, and what doesn't", ul([
    "Our own wine. Never malt, never beer, never neutral spirits.",
    "Sparkling water and real fruit juice or fruit steeped in the winery.",
    "Lower alcohol than wine, printed clearly on every can.",
    "Little or no added sugar, with the grams on the can.",
    "No artificial flavors, colors or sweeteners.",
]))
coolers += sec("cans", "Cans", "Why cans", "<p>Cans are light to ship, chill fast, block light that spoils wine and are recycled more than almost any other drink package. Our cans are lined and tested so the wine tastes like wine.</p>")
site.W("/coolers/", "Wine coolers | Vinewell", "Vinewell wine coolers: our own wine with sparkling water and real fruit, lower in alcohol, never malt or beer.", coolers)

made = hero("Made here", "Grown, made and bottled in Bradenton",
            "Our winery will have its own vines, a crush pad, a cellar and a bottling and canning line. Grapes we can't grow ourselves come from nearby growers who farm the way we do, and we say where on every label.", PRE)
made += sec("year", "A year at our winery", "From pruning to bottling", day([
    ("Winter", "Prune the vines. Bottle wines that have finished aging."),
    ("Spring", "Vines wake up. Train new growth, watch for disease, mow between rows instead of spraying."),
    ("Early summer", "Pick early grapes before the worst heat. Crush and press the same morning."),
    ("Late summer", "Pick muscadines. Ferment in small tanks kept cool."),
    ("Fall", "Press reds, start aging. Make fruit wines from the season's fruit."),
    ("All year", "Taste every tank every week. Can wine coolers in small runs so they're always fresh."),
]))
made += split(art("press", "A drawing of a wine press filling a tray"), "Why here", "Why we make it all ourselves", ul([
    "We know every step, so we can answer any question about what's in the bottle.",
    "Grapes are crushed within hours of picking, which keeps the fruit fresh.",
    "No bulk wine shipped across the world and relabeled.",
    "The people who grow the grapes taste the wine and hear what you think.",
]))
made += sec("grapes", "Grapes", "Grapes that belong in the heat", "<p>Classic European grapes struggle in hot, humid places and catch a disease called Pierce's disease. Muscadine grapes, native to the South, and newer heat-tolerant grapes bred in Florida resist it. That means fewer sprays, healthier vines and wine that tastes of where it grew.</p>")
site.W("/made-here/", "Made here | Vinewell", "Vinewell grows, makes and bottles its wine in Bradenton, Florida. A year at our winery.", made)

METHODS = [
    ("vineyard", "Vineyard", "Growing grapes", [
        "Plant grapes that resist local diseases, so the vines need fewer sprays.",
        "Grass and flowers between rows, mowed, not sprayed bare.",
        "Water by drip, only when the soil needs it.",
        "Pick by taste and by measured sugar and acid, never just by the calendar.",
    ]),
    ("cellar", "Cellar", "Making wine", [
        "Crush and press the day grapes are picked.",
        "Ferment in small tanks with the temperature controlled.",
        "Keep everything that touches wine cleaned and sanitized, and log it.",
        "Use as little sulfite as keeps the wine sound, and list it on the label.",
        "Taste and test every tank every week: sugar, acid, alcohol and smell.",
    ]),
    ("coolers", "Coolers", "Making wine coolers", [
        "Start from our own finished wine.",
        "Add sparkling water and fruit by weight, to a written recipe.",
        "Check alcohol and sugar on every batch, so the can is always accurate.",
        "Can it fresh and keep it cold.",
    ]),
    ("safety", "Team safety", "Keeping our team safe", [
        "Fermenting wine gives off carbon dioxide. Never enter a tank, and keep fresh air moving in the cellar.",
        "Lift with a teammate or a cart; cases and barrels are heavy.",
        "Wear eye protection with cleaning chemicals.",
        "Shade, water and breaks in the vineyard when it's hot. Pick in the cool of the morning.",
    ]),
    ("responsible", "Responsible selling", "Selling responsibly", [
        "Check that every buyer is 21 or older.",
        "An adult 21 or older signs for every delivery, and drivers check identification.",
        "Ship only where the law allows, and follow each place's limits.",
        "No ads aimed at young people, and no claims that wine is healthy.",
    ]),
    ("waste", "Less waste", "Less waste", [
        "Grape skins and seeds go back to the vineyard as compost.",
        "Light glass and recyclable cans; no plastic shrink wrap.",
        "Rinse water reused for cleaning where it's safe.",
    ]),
]
methods = hero("Open methods", "How we make wine, in the open",
               "These are the methods and checklists our team follows. Use them, change them and share what you learn. No permission needed.",
               '<p class="notice"><b>Methods, not advice.</b> Making and selling wine needs federal and state permits, and those rules always come first.</p>' + jump(METHODS))
methods += "".join(sec(k, t, h, ul(i)) for k, t, h, i in METHODS)
methods += '<section class="sec"><h2>Build on it</h2><p class="sub">The research behind these methods, in our own words, is on our research page. Our methods and summaries are public domain.</p><a class="btn" href="/research/">See the research</a></section>'
site.W("/methods/", "Open methods | Vinewell", "Vinewell's open methods: growing grapes, making wine and wine coolers, team safety and responsible selling.", methods)

dw = hero("Drink well", "The honest truth about alcohol",
          "We make wine, and we want you to enjoy it. We also want you to know the facts, plainly.")
dw += sec("facts", "The facts", "What the research says", ul([
    "Drinking less is better for your health than drinking more. Not drinking at all is the safest choice.",
    "If you drink, the U.S. guidance for adults is up to two drinks a day for men and up to one for women, on days you drink.",
    "A standard drink of wine is about 5 ounces at 12 percent alcohol. Many pours and bottles are bigger.",
    "Alcohol raises the risk of several cancers, even at low amounts.",
    "Don't drink if you are pregnant or might be, are under 21, will drive, or take medicines that interact with alcohol.",
]))
dw += sec("label", "On our labels", "How we help", ul([
    "Every bottle and can shows how many standard drinks it holds.",
    "Calories and sugar per glass are printed in plain numbers.",
    "Our wine coolers are lower in alcohol, for people who want something lighter.",
    "We never say wine is good for you.",
]))
dw += sec("help", "Help", "If drinking is a problem", "<p>Free, confidential help is available all day, every day, from the national helpline run by the U.S. Substance Abuse and Mental Health Services Administration at 1-800-662-4357.</p>")
site.W("/drink-well/", "Drink well | Vinewell", "Honest facts about alcohol and health from Vinewell: standard drinks, guidance and when not to drink.", dw)

model = hero("Organization model", "How Vinewell is organized",
             "Vinewell is one small winery in Bradenton, Florida, run by the people who grow and make the wine. Here is how it works, so anyone can copy it.", PRE)
model += sec("winery", "The winery", "A small winery with its own vines", "<p>Vines, a crush pad, a cellar with small tanks and barrels, and a bottling and canning line. The same team grows, makes, packs and ships. Ordering, pay and scheduling run on shared tools.</p>")
model += sec("team", "The team", "Run by the people who make the wine", ul(TEAM_POINTS + ["The team chooses which wines to make each year and how the cellar runs."]))
model += sec("sell", "Selling", "How people buy", ul([
    "Online, for delivery only where the law allows, with an adult signature.",
    "Through licensed shops and restaurants.",
    "No prices online. They're shown at checkout when we open.",
]))
model += sec("services", "Shared services", "The services we use", services("Vinewell"))
model += sec("grow", "Growing", "How Vinewell grows", "<p>One winery first. Anyone can start their own winery on this model, with our name or their own, using our <a href=\"/start/\">start-your-own guide</a>.</p>")
site.W("/model/", "Organization model | Vinewell", "How Vinewell is organized: a small winery in Bradenton, Florida, run by its makers, with part-time hourly pay and daily bonuses.", model)

site.finish("Join Vinewell in Bradenton, Florida: growers, winemakers, cellar hands and packers. We look for builders, or those aspiring to become one.",
            ("Buying wine", "When we open, checkout will ask only what the law requires: your name, delivery address and proof you are 21 or older. We use them only to deliver your order."))
