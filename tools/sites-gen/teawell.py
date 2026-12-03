"""Builds teawell.ai. Run `python3 tools/sites-gen/teawell.py`, then `python3 tools/research-gen/build.py teawell.ai`,
`python3 tools/careers-template/apply.py teawell.ai`, `python3 tools/no-brands/sweep.py teawell.ai`, push main.

Teawell (Brad 2026-12-03): tea. Our reading: loose tea and tea bags, blended and packed in Bradenton, Florida
(manufacturing = Bradenton). Herbal teas from herbs we grow ourselves (hibiscus, lemongrass, mint, moringa grow there);
true teas bought direct from small farms that farm well; open brewing guide. Honest status: getting ready."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wellkit import *  # noqa

ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#2f5d3a"/>'
        '<path d="M10 20h22v4a11 11 0 0 1-22 0z" fill="#eef5e8"/><path d="M32 22h3a4 4 0 0 1 0 8h-4" fill="none" stroke="#eef5e8" stroke-width="2.6"/>'
        '<path d="M21 17c-6-2-6-9 2-11 2 6 0 9-2 11z" fill="#9fcf7a"/></svg>')
S = dict(domain="teawell.ai", name="Teawell", icon=ICON,
    c=dict(bg="#f6f8f2", fg="#1c261e", mut="#57645a", card="#ffffff", line="#dfe7d9", a="#2f6b3f", aT="#ffffff", soft="#e9f0e2",
           dbg="#0d130f", dfg="#ecf3ea", dmut="#a9b9ab", dcard="#151d17", dline="#2a362c", da="#9fcf7a", daT="#0d130f", dsoft="#1b251d"),
    nav=[("/teas/", "Our teas"), ("/brew/", "How to brew"), ("/made-here/", "Made here"), ("/methods/", "Open methods"), ("/model/", "Organization model")],
    desc="Teawell blends and packs tea in Bradenton, Florida: green, black, white and oolong teas, plus herbal teas from herbs we grow ourselves. Our brewing guide is open to all.",
    careers=("We're looking for builders, or those aspiring to become one. At Teawell a builder is a maker: growers who tend our herb fields, "
             "blenders who taste every batch, and the people who pack and ship every tin. Our tea house is coming to Bradenton, Florida."))
PRE = ('<p class="notice"><b>Getting ready.</b> Our tea house and herb fields are coming to Bradenton, Florida. '
       'Nothing is for sale yet. This site shows how we will work, in the open.</p>')
site = Site(S, "teawell", PRE)


def art(kind, label):
    A, C, L = "var(--a)", "var(--card)", "var(--line)"
    if kind == "pot":
        inner = (f'<ellipse cx="420" cy="438" rx="220" ry="24" fill="{L}"/>'
                 f'<path d="M300 260h220a110 110 0 0 1-110 170 110 110 0 0 1-110-170z" fill="{C}" stroke="{A}" stroke-width="10"/>'
                 f'<path d="M520 300c50-10 70 30 100 10" fill="none" stroke="{A}" stroke-width="12" stroke-linecap="round"/>'
                 f'<path d="M300 320c-40 0-50 50-20 70" fill="none" stroke="{A}" stroke-width="12"/>'
                 f'<ellipse cx="410" cy="258" rx="80" ry="14" fill="{A}"/><circle cx="410" cy="236" r="14" fill="{A}"/>'
                 f'<g fill="none" stroke="{A}" stroke-width="7" stroke-linecap="round" opacity=".5"><path d="M630 290c-14-20 14-30 0-52"/><path d="M660 300c-14-20 14-30 0-52"/></g>')
    elif kind == "leaf":
        inner = (f'<ellipse cx="420" cy="430" rx="240" ry="24" fill="{L}"/>'
                 + "".join(f'<path d="M{x} 400c-60-40-60-150 0-210 60 60 60 170 0 210z" fill="{c}"/><path d="M{x} 400V200" stroke="var(--bg)" stroke-width="4"/>'
                           for x, c in ((300, "#5f8a4a"), (420, "#2f6b3f"), (540, "#9fcf7a"))))
    elif kind == "cup":
        inner = (f'<ellipse cx="420" cy="430" rx="200" ry="24" fill="{L}"/><ellipse cx="420" cy="400" rx="170" ry="28" fill="{C}" stroke="{A}" stroke-width="6"/>'
                 f'<path d="M320 260h200l-20 130h-160z" fill="{C}" stroke="{A}" stroke-width="10"/><ellipse cx="420" cy="262" rx="100" ry="14" fill="#c98a3a"/>'
                 f'<path d="M520 290h20a30 30 0 0 1 0 60h-28" fill="none" stroke="{A}" stroke-width="10"/>')
    elif kind == "hibiscus":
        inner = (f'<ellipse cx="420" cy="430" rx="220" ry="24" fill="{L}"/>'
                 + "".join(f'<ellipse cx="420" cy="230" rx="44" ry="90" fill="#c4304f" transform="rotate({r} 420 300)"/>' for r in (0, 72, 144, 216, 288))
                 + '<circle cx="420" cy="300" r="22" fill="#f2c14e"/><path d="M420 300l60-80" stroke="#f2c14e" stroke-width="6"/>')
    elif kind == "field":
        inner = (f'<path d="M0 330h840v100H0z" fill="#9fcf7a" opacity=".5"/>'
                 + "".join(f'<ellipse cx="{x}" cy="{y}" rx="60" ry="34" fill="#5f8a4a"/>' for y in (300, 360, 410) for x in range(80, 840, 140))
                 + f'<circle cx="680" cy="120" r="50" fill="#f2c14e" opacity=".8"/>')
    elif kind == "tin":
        inner = (f'<ellipse cx="420" cy="438" rx="240" ry="24" fill="{L}"/>'
                 + "".join(f'<rect x="{x}" y="200" width="110" height="220" rx="14" fill="{c}" stroke="{A}" stroke-width="6"/><rect x="{x}" y="200" width="110" height="34" rx="10" fill="{A}" opacity=".8"/><rect x="{x+15}" y="280" width="80" height="60" rx="8" fill="{C}"/>'
                           for x, c in ((240, "#9fcf7a"), (365, "#c98a3a"), (490, "#c4304f"))))
    else:
        return team_art(label)
    return frame(label, inner)


home = f"""<section class="hero"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="teawell"></div><span class="eyebrow">Bradenton, Florida</span><h1>Good tea, brewed&nbsp;well.</h1>
<p class="lede">Teawell blends and packs tea in Bradenton. Green, black, white and oolong teas from small farms that farm well, and herbal teas from herbs we grow in our own fields.</p>
{PRE}<div class="btns"><a class="btn" href="/teas/">Our teas</a><a class="btn ghost" href="/brew/">How to brew</a></div></div>
{art("pot", "A drawing of a steaming teapot")}</section>
<section class="sec"><h2>What we make</h2><p class="sub">Loose tea and tea bags, blended and packed fresh.</p><div class="tiles">
<a class="d" href="/teas/#green">{art("leaf", "A drawing of three tea leaves")}<div class="t"><h3>True teas</h3><p>Green, black, white and oolong, all from the tea plant.</p></div></a>
<a class="d" href="/teas/#herbal">{art("hibiscus", "A drawing of a hibiscus flower")}<div class="t"><h3>Herbal teas</h3><p>Hibiscus, lemongrass, mint and more, grown in our fields.</p></div></a>
<a class="d" href="/teas/#iced">{art("cup", "A drawing of a cup of tea")}<div class="t"><h3>Iced and cold brew</h3><p>Blends made for long, hot days.</p></div></a>
</div></section>
<section class="sec"><h2>Why Teawell</h2>{cards([
    ("Grown here, where we can", "Herbs that love the Florida sun come from our own fields, picked and dried by our team."),
    ("Bought straight from farms", "True tea comes from small farms we know by name, paid fairly and tested for pesticides."),
    ("Nothing fake", "No artificial flavors, colors or sweeteners. Just leaves, flowers, fruit and spices."),
    ("Packed fresh", "Blended and packed in small batches, dated, and sealed away from light and air."),
    ("Bags that compost", "Plant-based tea bags with no plastic, and tins and pouches you can reuse or recycle."),
    ("Open, all of it", "Our brewing guide, blends, methods and research are public. Anyone can use them."),
])}</section>
<section class="sec split"><div>{art("field", "A drawing of rows of herbs in a sunny field")}</div><div><h2>From our fields</h2>
<p>Hibiscus, lemongrass, mint, ginger and moringa grow well in Florida. We plant them, pick them by hand, dry them gently and blend them the same week.</p>
<a class="btn ghost" href="/made-here/">How our tea is made</a></div></section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Everyone at Teawell works part-time and is paid by the hour, with a Bitcoin bonus every day, funded by us.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{art("team", "A drawing of three tea makers")}</div></section>"""
site.W("/", "Teawell | Tea blended and packed in Bradenton, Florida", S["desc"], home)

TEAS = [
    ("green", "Green tea", "leaf", [("Everyday green", "Light, grassy and gentle."), ("Toasted green", "Pan-fired for a warm, nutty taste."), ("Jasmine green", "Green tea scented with real jasmine flowers.")]),
    ("black", "Black tea", "pot", [("Morning black", "Strong and malty, good with milk."), ("Smooth black", "Soft and a little sweet, good on its own."), ("Spiced black", "Black tea with cinnamon, ginger, cardamom and clove.")]),
    ("white", "White and oolong", "tin", [("White tea", "Young buds, dried gently. Pale and delicate."), ("Light oolong", "Floral and creamy."), ("Roasted oolong", "Deep, toasty and rich.")]),
    ("herbal", "Herbal teas", "hibiscus", [("Hibiscus", "Tart and ruby red, hot or iced."), ("Lemongrass and ginger", "Bright and warming."), ("Garden mint", "Cool and clean."), ("Chamomile", "Gentle, for the evening."), ("Moringa green", "Earthy, from a fast-growing Florida tree.")]),
    ("iced", "Iced and cold brew", "cup", [("Cold-brew black", "Steep overnight in cold water."), ("Hibiscus citrus", "Hibiscus with orange peel, made for ice."), ("Green mint", "Green tea and mint for a hot afternoon.")]),
]
teas = hero("Our teas", "A short list, made well", "Every tea is blended and packed by our team in Bradenton. Each label says where the leaves grew and when we packed them. We don't list prices here.", PRE + jump(TEAS)) + menu_sections(TEAS, art)
teas += sec("caffeine", "Caffeine", "How much caffeine", kv([
    ("Black tea", "About 40 to 70 mg in an 8-ounce cup"), ("Oolong", "About 30 to 50 mg"), ("Green tea", "About 25 to 45 mg"),
    ("White tea", "About 15 to 40 mg"), ("Herbal teas", "None, unless the blend says it has tea leaves")]) + "<p>Caffeine changes with how long and how hot you brew. A cup of brewed coffee usually has more.</p>")
site.W("/teas/", "Our teas | Teawell", "Teawell's teas: green, black, white, oolong, herbal teas from our own fields, and iced and cold-brew blends.", teas)

BREW = [("Green tea", "Water around 75 to 80°C (165 to 175°F), 1 to 3 minutes."), ("White tea", "Around 75 to 85°C (165 to 185°F), 2 to 4 minutes."),
        ("Oolong", "Around 85 to 95°C (185 to 205°F), 2 to 4 minutes. Can be steeped again several times."),
        ("Black tea", "Just off the boil, about 95 to 100°C (205 to 212°F), 3 to 5 minutes."),
        ("Herbal teas", "Boiling water, 5 to 7 minutes. Longer is fine."), ("Cold brew", "Cold water in the fridge, 6 to 12 hours. Smooth and never bitter.")]
brew = hero("How to brew", "Brew a great cup every time", "Good tea needs only three things right: how much tea, how hot the water and how long it steeps. Here's our guide, free for anyone.")
brew += split(art("pot", "A drawing of a steaming teapot"), "The basics", "Three things to get right", ul([
    "About 2 to 3 grams of tea, about a teaspoon, for every 8 ounces (240 ml) of water.",
    "Use fresh, cold, filtered water. Don't keep boiling it.",
    "Steep, then take the leaves out so the tea doesn't turn bitter.",
]))
brew += sec("chart", "Temperatures and times", "Our brewing chart", kv(BREW) + "<p>No thermometer? Boil the water and let it sit for about 3 minutes for green tea, or 1 minute for oolong.</p>")
brew += sec("fix", "Fix your cup", "If it tastes off", ul([
    "Bitter or harsh: water too hot or steeped too long. Cooler water, shorter time.",
    "Weak or flat: not enough tea or too short a steep. Add more leaves before steeping longer.",
    "Cloudy iced tea: it cooled too slowly. Cold brew it instead.",
]))
brew += sec("safety", "Safety", "A word on hot water", "<p>Most tea burns happen when a pot or cup tips over. Keep hot tea away from the edge of tables and away from children, and let it cool a little before you drink it.</p>")
site.W("/brew/", "How to brew | Teawell", "Teawell's open brewing guide: how much tea, water temperature and steeping time for green, white, oolong, black, herbal and cold-brew tea.", brew)

made = hero("Made here", "Grown, blended and packed in Bradenton",
            "Our herbs grow in our own fields. True tea comes from small farms in places where the tea plant thrives, bought straight from them. Everything is blended, tasted and packed by our team in Bradenton.", PRE)
made += sec("journey", "From field to tin", "How our tea is made", day([
    ("Grow", "Herbs are planted and grown without synthetic pesticides."),
    ("Pick", "Leaves and flowers are picked by hand in the cool of the morning."),
    ("Dry", "Gently dried at low heat, so color and flavor stay bright."),
    ("Buy direct", "True tea comes from farms we know, tested for pesticides and heavy metals before we accept it."),
    ("Blend", "Our blenders weigh every ingredient and taste each batch."),
    ("Pack", "Packed in small batches, dated and sealed from light and air."),
]))
made += split(art("field", "A drawing of rows of herbs in a sunny field"), "Why", "Why we grow our own", ul([
    "Fresher herbs taste brighter.",
    "We know exactly how they were grown.",
    "Fewer miles from field to cup.",
    "The same people who grow the herbs taste the tea.",
]))
made += sec("tea-plant", "The tea plant", "Can tea grow in Florida?", "<p>All true tea comes from one plant, Camellia sinensis. It can grow in parts of the South, and we plan to test a small plot of our own. For now our true teas come from farms in places with the right climate, and every label says where.</p>")
site.W("/made-here/", "Made here | Teawell", "How Teawell grows herbs, buys true tea direct from farms, and blends and packs it all in Bradenton, Florida.", made)

METHODS = [
    ("growing", "Growing", "Growing herbs", ["Plant herbs suited to the local heat and rain.", "Build the soil with compost, not synthetic fertilizer.", "Pull weeds by hand and with mulch, not sprays.", "Pick in the morning, and dry the same day."]),
    ("sourcing", "Buying tea", "Buying tea well", ["Buy straight from the farm or a small cooperative.", "Pay a fair price agreed before harvest.", "Test every lot for pesticides and heavy metals before it's accepted.", "Write where it grew and when it was picked on the label."]),
    ("blending", "Blending", "Blending and packing", ["Weigh every ingredient. Every blend is a written recipe in grams.", "Taste each batch before it's packed.", "Keep allergens like nuts and spices apart, and list them on the label.", "Pack away from light, heat and moisture, and date every pack."]),
    ("safety", "Food safety", "Keeping tea safe", ["Dried herbs and tea are a food. We follow federal food safety rules for a food plant.", "Dry herbs fully so no mold can grow.", "Clean and sanitize every surface and scoop, and log it.", "Hold back any lot that fails a test."]),
    ("team", "Team safety", "Keeping our team safe", ["Shade, water and breaks in the fields. Pick in the cool of the morning.", "Wear a dust mask when grinding or blending dry herbs.", "Lift heavy sacks with a teammate or a cart."]),
    ("waste", "Less waste", "Less waste", ["Plant-based tea bags with no plastic.", "Reusable tins and recyclable pouches.", "Spent leaves and stems go back to the fields as compost."]),
]
methods = hero("Open methods", "How we make tea, in the open", "These are the methods and checklists our team follows. Use them, change them and share what you learn. No permission needed.", jump(METHODS))
methods += "".join(sec(k, t, h, ul(i)) for k, t, h, i in METHODS)
methods += '<section class="sec"><h2>Build on it</h2><p class="sub">The research behind these methods, in our own words, is on our research page. Our methods and summaries are public domain.</p><a class="btn" href="/research/">See the research</a></section>'
site.W("/methods/", "Open methods | Teawell", "Teawell's open methods: growing herbs, buying tea direct, blending, food safety and less waste.", methods)

model = hero("Organization model", "How Teawell is organized", "Teawell is one small tea house with its own herb fields in Bradenton, Florida, run by the people who grow, blend and pack the tea. Here is how it works, so anyone can copy it.", PRE)
model += sec("house", "The tea house", "Fields and a small packing room", "<p>Herb fields, a drying room, a blending and packing room and a tasting table. The same team grows, blends, packs and ships. Ordering, pay and scheduling run on shared tools.</p>")
model += sec("team", "The team", "Run by the people who make the tea", ul(TEAM_POINTS + ["The team chooses the blends and how the fields are planted."]))
model += sec("sell", "Selling", "How people buy", ul(["Online, shipped in small, light packages.", "In grocery stores, shops and cafes.", "No prices online. They're shown at checkout when we open."]))
model += sec("services", "Shared services", "The services we use", services("Teawell"))
model += sec("grow", "Growing", "How Teawell grows", "<p>One tea house first. Anyone can start their own on this model, using our <a href=\"/start/\">start-your-own guide</a>.</p>")
site.W("/model/", "Organization model | Teawell", "How Teawell is organized: herb fields and a small tea house in Bradenton, Florida, run by its makers.", model)

site.finish("Join Teawell in Bradenton, Florida: herb growers, tea blenders and packers. We look for builders, or those aspiring to become one.",
            ("Buying tea", "When we open, checkout will ask only for what it takes to send your order: your name and address. We use them only to deliver it."))
