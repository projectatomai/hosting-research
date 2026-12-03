"""Builds crumbwell.ai. Run `python3 tools/sites-gen/crumbwell.py`, then `python3 tools/research-gen/build.py crumbwell.ai`,
`python3 tools/careers-template/apply.py crumbwell.ai`, `python3 tools/no-brands/sweep.py crumbwell.ai`, push main.

Crumbwell (Brad 2026-12-03): an online bakery that ships baked goods. Bakery in Bradenton, Florida (manufacturing =
Bradenton). Our reading: baked to order, shipped the same day, only bakes that travel well, no preservatives,
open recipes. Honest status: getting ready, no orders yet."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wellkit import *  # noqa

ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#8a4b22"/>'
        '<circle cx="24" cy="24" r="13" fill="#e9b872"/><g fill="#5a2e14"><circle cx="19" cy="20" r="2.2"/><circle cx="27" cy="18" r="2"/><circle cx="29" cy="27" r="2.2"/><circle cx="20" cy="29" r="2"/></g>'
        '<circle cx="38" cy="36" r="2" fill="#e9b872"/><circle cx="34" cy="40" r="1.4" fill="#e9b872"/></svg>')
S = dict(domain="crumbwell.ai", name="Crumbwell", icon=ICON,
    c=dict(bg="#fbf6ef", fg="#2a1d13", mut="#6b5948", card="#ffffff", line="#ecdfcd", a="#9a5424", aT="#ffffff", soft="#f4e8d8",
           dbg="#140e09", dfg="#f6ede2", dmut="#bba78f", dcard="#1e1610", dline="#362a1f", da="#e9b872", daT="#140e09", dsoft="#271d15"),
    nav=[("/bakes/", "What we bake"), ("/shipping/", "How we ship"), ("/recipes/", "Open recipes"), ("/made-here/", "Made here"), ("/methods/", "Open methods"), ("/model/", "Organization model")],
    desc="Crumbwell is an online bakery in Bradenton, Florida. Cookies, brownies, breads, cakes and granola, baked to order and shipped the same day. Our recipes are open.",
    careers=("We're looking for builders, or those aspiring to become one. At Crumbwell a builder is a maker: bakers who start before sunrise, "
             "packers who get every box out the door the day it's baked, and anyone who sees what the bakery needs and makes it right. "
             "Our bakery is coming to Bradenton, Florida."))
PRE = ('<p class="notice"><b>Getting ready.</b> Our bakery is coming to Bradenton, Florida. We are not taking orders yet. '
       'This site shows how we will work, in the open.</p>')
site = Site(S, "crumbwell", PRE)


def art(kind, label):
    A, C, L = "var(--a)", "var(--card)", "var(--line)"
    if kind == "cookie":
        inner = (f'<ellipse cx="420" cy="430" rx="240" ry="26" fill="{L}"/>'
                 + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e9b872" stroke="#9a5424" stroke-width="6"/>' for x, y, r in ((320, 340, 90), (520, 330, 100), (430, 250, 80)))
                 + '<g fill="#5a2e14">' + "".join(f'<circle cx="{x}" cy="{y}" r="10"/>' for x, y in ((300, 320), (340, 360), (320, 300), (500, 310), (550, 350), (520, 290), (480, 360), (420, 240), (450, 270), (400, 270))) + '</g>')
    elif kind == "box":
        inner = (f'<ellipse cx="420" cy="440" rx="250" ry="22" fill="{L}"/>'
                 f'<path d="M230 260l190-60 190 60v160l-190 40-190-40z" fill="#d9a066" stroke="#7a4a2a" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M230 260l190 50 190-50M420 310v150" fill="none" stroke="#7a4a2a" stroke-width="8"/>'
                 f'<path d="M300 300l-20 60M540 300l20 60" stroke="{C}" stroke-width="10" stroke-linecap="round" opacity=".7"/>'
                 f'<rect x="460" y="350" width="100" height="50" rx="6" fill="{C}"/>')
    elif kind == "loaf":
        inner = (f'<ellipse cx="420" cy="430" rx="230" ry="24" fill="{L}"/>'
                 '<path d="M240 400c0-120 80-180 180-180s180 60 180 180z" fill="#c98a4a" stroke="#7a4a2a" stroke-width="8"/>'
                 '<g fill="none" stroke="#f3e1c4" stroke-width="10" stroke-linecap="round"><path d="M320 300l40-30"/><path d="M400 290l40-30"/><path d="M480 300l40-30"/></g>')
    elif kind == "brownie":
        inner = (f'<ellipse cx="420" cy="430" rx="240" ry="24" fill="{L}"/>'
                 + "".join(f'<rect x="{x}" y="{y}" width="130" height="90" rx="10" fill="#5a2e14" stroke="#3a1c0a" stroke-width="6"/><path d="M{x+15} {y+20}h100" stroke="#8a5a3a" stroke-width="6" opacity=".6"/>'
                           for x, y in ((280, 320), (430, 320), (355, 230))))
    elif kind == "cake":
        inner = (f'<ellipse cx="420" cy="430" rx="230" ry="24" fill="{L}"/>'
                 '<path d="M250 410V320c0-30 340-30 340 0v90z" fill="#e9b872" stroke="#9a5424" stroke-width="8"/>'
                 '<path d="M250 330c40 20 70-10 110 10s70-10 110 10 80-10 120 0" fill="none" stroke="#fffaf0" stroke-width="16" stroke-linecap="round"/>')
    elif kind == "oven":
        inner = (f'<rect x="250" y="120" width="340" height="300" rx="18" fill="{C}" stroke="{A}" stroke-width="10"/>'
                 f'<rect x="285" y="180" width="270" height="170" rx="10" fill="{A}" opacity=".18" stroke="{A}" stroke-width="6"/>'
                 '<g fill="#e9b872" stroke="#9a5424" stroke-width="5">' + "".join(f'<circle cx="{x}" cy="{y}" r="26"/>' for x in (335, 420, 505) for y in (235, 300)) + '</g>'
                 f'<circle cx="300" cy="150" r="10" fill="{A}"/><circle cx="335" cy="150" r="10" fill="{A}"/>')
    elif kind == "granola":
        inner = (f'<ellipse cx="420" cy="430" rx="220" ry="24" fill="{L}"/>'
                 f'<path d="M300 220h240l-20 200H320z" fill="{C}" stroke="{A}" stroke-width="10"/><path d="M300 220c40-30 200-30 240 0" fill="none" stroke="{A}" stroke-width="10"/>'
                 '<g fill="#c98a4a">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((360, 280, 14), (400, 300, 12), (440, 275, 15), (480, 300, 12), (380, 330, 13), (460, 335, 14), (420, 360, 12))) + '</g>'
                 '<g fill="#7a2e3a"><circle cx="420" cy="310" r="9"/><circle cx="470" cy="360" r="8"/></g>')
    else:
        return team_art(label)
    return frame(label, inner)


home = f"""<section class="hero"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="crumbwell"></div><span class="eyebrow">Online bakery</span><h1>Fresh from our oven to your&nbsp;door.</h1>
<p class="lede">Crumbwell is a bakery that ships. Cookies, brownies, breads, cakes and granola, baked to order in Bradenton and sent out the same day. No preservatives, nothing made weeks ahead.</p>
{PRE}<div class="btns"><a class="btn" href="/bakes/">What we bake</a><a class="btn ghost" href="/shipping/">How we ship</a></div></div>
{art("cookie", "A drawing of three chocolate chip cookies")}</section>
<section class="sec"><h2>What we bake</h2><p class="sub">Only bakes that travel well, so they arrive tasting like they just came out of the oven.</p><div class="tiles">
<a class="d" href="/bakes/#cookies">{art("cookie", "A drawing of cookies")}<div class="t"><h3>Cookies</h3><p>Chewy, crisp and everything between.</p></div></a>
<a class="d" href="/bakes/#bars">{art("brownie", "A drawing of brownies")}<div class="t"><h3>Brownies and bars</h3><p>Dense, fudgy and made to travel.</p></div></a>
<a class="d" href="/bakes/#breads">{art("loaf", "A drawing of a loaf of bread")}<div class="t"><h3>Breads and cakes</h3><p>Sourdough, banana bread and pound cakes.</p></div></a>
</div></section>
<section class="sec"><h2>Why Crumbwell</h2>{cards([
    ("Baked to order", "We bake what's ordered that day. Nothing sits in a warehouse."),
    ("Shipped the same day", "Baked in the morning, packed by afternoon, on its way the same day."),
    ("No preservatives", "Butter, flour, sugar, eggs and real chocolate. Nothing you can't pronounce."),
    ("Packed to arrive whole", "Sealed fresh, cushioned in paper and boxed so nothing crumbles on the way."),
    ("Allergens, plainly", "Every bake lists exactly what's in it, and what else our kitchen uses."),
    ("Open recipes", "We share our recipes. Bake them at home, or start a bakery of your own."),
])}</section>
<section class="sec split"><div>{art("box", "A drawing of a bakery box ready to ship")}</div><div><h2>Made to travel</h2>
<p>A bakery that ships has to think about the trip. We bake only things that stay good for days, seal them while they're fresh and pack them in paper, never foam.</p>
<a class="btn ghost" href="/shipping/">How we ship</a></div></section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Everyone at Crumbwell works part-time and is paid by the hour, with a Bitcoin bonus every day, funded by us.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{art("team", "A drawing of three bakers")}</div></section>"""
site.W("/", "Crumbwell | An online bakery that bakes to order and ships the same day", S["desc"], home)

BAKES = [
    ("cookies", "Cookies", "cookie", [("Chocolate chip", "Brown butter, real chocolate, a little sea salt."), ("Oatmeal", "Oats, cinnamon and raisins or dark chocolate."), ("Shortbread", "Butter, flour and sugar. Nothing else."), ("Ginger molasses", "Soft, spicy and dark.")]),
    ("bars", "Brownies and bars", "brownie", [("Fudge brownies", "Dense, dark and made with real cocoa."), ("Blondies", "Brown sugar and vanilla."), ("Lemon bars", "Bright, with a shortbread base.")]),
    ("breads", "Breads", "loaf", [("Sourdough", "Long, slow rise. Crusty outside, soft inside."), ("Banana bread", "Very ripe bananas, a little cinnamon."), ("Biscotti", "Twice-baked with almonds. Lasts for weeks.")]),
    ("cakes", "Cakes", "cake", [("Pound cake", "Butter, eggs and a vanilla glaze."), ("Citrus cake", "Florida orange in the cake and the glaze."), ("Bundt cakes", "Chocolate, lemon or seasonal.")]),
    ("granola", "Granola", "granola", [("Classic granola", "Oats, nuts, honey and a little salt."), ("Nut-free granola", "Made on a day we bake nothing with nuts.")]),
]
bakes = hero("What we bake", "A short list that travels well", "Everything here is baked in our own kitchen, to order, the day it ships. We don't list prices here.", PRE + jump(BAKES)) + menu_sections(BAKES, art)
bakes += sec("allergens", "Allergens", "Allergens, plainly", "<p>Our kitchen uses wheat, milk, eggs, soy, tree nuts, peanuts and sesame. Every bake lists the major allergens it contains. Because everything is made in one kitchen, we can't promise any bake is free of traces. Our nut-free granola is made on days we bake nothing with nuts, and we say so on the bag.</p>")
site.W("/bakes/", "What we bake | Crumbwell", "Crumbwell's bakes: cookies, brownies and bars, breads, cakes and granola, all baked to order and shipped the same day.", bakes)

ship = hero("How we ship", "Baked today, on its way today", "Here is how we get a box from our oven to your door in good shape.", PRE)
ship += sec("day", "A shipping day", "From oven to door", day([
    ("Morning", "We bake the day's orders: cookies, brownies, breads and cakes."),
    ("Midday", "Everything cools completely, so no steam is trapped in the bag."),
    ("Afternoon", "Each bake is sealed fresh, cushioned in paper and boxed."),
    ("Same day", "Boxes go out with the day's mail and parcel pickups."),
    ("At your door", "Most bakes stay fresh for several days at room temperature; the label says how long."),
]))
ship += split(art("box", "A drawing of a bakery box ready to ship"), "Packing", "How we pack", ul([
    "Food-safe, sealed bags or wraps to lock in freshness.",
    "Paper cushioning and a sturdy recycled box. No foam, no plastic peanuts.",
    "Heavier bakes on the bottom, delicate ones on top.",
    "Nothing that needs a fridge, so nothing melts or spoils on the way.",
]))
ship += sec("weather", "Heat", "Hot weather", "<p>Florida summers are hot. In the hottest months we ship early in the week so boxes don't sit over a weekend, and we hold back bakes that soften in heat, like anything with a chocolate coating.</p>")
ship += sec("keep", "Keeping it fresh", "When it arrives", ul([
    "Keep it sealed at room temperature until you eat it.",
    "Breads and cakes freeze well. Wrap them tight and freeze within a day or two.",
    "Warm a cookie for a few seconds to bring it back to just-baked.",
]))
site.W("/shipping/", "How we ship | Crumbwell", "How Crumbwell bakes to order and ships the same day: packing, hot weather and keeping your bakes fresh.", ship)

REC = [
    ("cc", "Chocolate chip cookies", ["225 g butter, browned and cooled", "200 g brown sugar", "100 g white sugar", "2 eggs", "10 g vanilla", "300 g flour", "5 g baking soda", "5 g salt", "300 g chopped dark chocolate"],
     ["Brown the butter in a pan until it smells nutty. Cool it.", "Mix the butter and sugars, then beat in the eggs and vanilla.", "Stir in the flour, baking soda and salt, then the chocolate.", "Rest the dough in the fridge for at least an hour, or overnight.", "Scoop balls of about 50 g onto a lined tray.", "Bake at 180°C (350°F) for 10 to 12 minutes, until the edges are golden and the middles look a little soft."]),
    ("brownie", "Fudge brownies", ["170 g butter", "200 g dark chocolate", "300 g sugar", "3 eggs", "10 g vanilla", "100 g flour", "30 g cocoa powder", "3 g salt"],
     ["Melt the butter and chocolate together over low heat.", "Whisk in the sugar, then the eggs one at a time, then the vanilla.", "Fold in the flour, cocoa and salt until just mixed.", "Spread in a lined 20 by 20 cm (8 by 8 inch) pan.", "Bake at 175°C (350°F) for 25 to 30 minutes. A toothpick should come out with moist crumbs.", "Cool completely before cutting."]),
    ("banana", "Banana bread", ["3 very ripe bananas, mashed", "80 g melted butter", "150 g brown sugar", "1 egg", "5 g vanilla", "190 g flour", "5 g baking soda", "3 g salt", "3 g cinnamon"],
     ["Mix the bananas, butter, sugar, egg and vanilla.", "Stir in the flour, baking soda, salt and cinnamon until just combined.", "Pour into a greased loaf pan.", "Bake at 175°C (350°F) for 55 to 65 minutes, until a skewer comes out clean.", "Cool in the pan for 10 minutes, then on a rack."]),
]
recipes = hero("Open recipes", "Bake ours at home", "These are the recipes we bake. Every one is in grams, because weighing is the surest way to get the same result every time. They're public domain: use them, change them, sell what you bake.")
for k, t, ing, steps in REC:
    recipes += sec(k, "Recipe", t, "<h3>You need</h3>" + ul(ing) + "<h3>Steps</h3><ol>" + "".join(f"<li>{esc(s)}</li>" for s in steps) + "</ol>")
recipes += sec("tips", "Tips", "Baking tips", ul([
    "Weigh, don't scoop. A cup of flour can vary a lot depending on how you fill it.",
    "Bake to golden, not dark brown. It tastes better, and darker baking makes more acrylamide.",
    "Don't eat raw dough or batter. Raw flour and raw eggs can carry germs.",
    "Let bakes cool fully before you wrap them, or they'll go soggy.",
]))
site.W("/recipes/", "Open recipes | Crumbwell", "Crumbwell's open recipes in grams: chocolate chip cookies, fudge brownies and banana bread. Public domain.", recipes)

made = hero("Made here", "Everything is baked in our kitchen", "Our bakery in Bradenton has one kitchen where every cookie, brownie, loaf and cake is made from scratch. Nothing comes in frozen or ready-made.", PRE)
made += sec("day", "A day in our kitchen", "From dough to box", day([
    ("Night before", "Sourdough and cookie dough rest in the cold overnight, which builds flavor."),
    ("4:00 a.m.", "Bakers arrive. Ovens heat up. Brownie batter and cake batter are mixed."),
    ("5:00 a.m.", "First trays in. Loaves are shaped and baked."),
    ("9:00 a.m.", "Everything cools. The next day's dough is mixed."),
    ("Noon", "Packing: sealed, cushioned, boxed and labeled."),
    ("Afternoon", "Boxes go out. The kitchen is deep cleaned."),
]))
made += split(art("oven", "A drawing of an oven full of cookies baking"), "Ingredients", "What goes in", ul([
    "Butter, flour, sugar, eggs, real chocolate and fruit.",
    "No mixes, no premade doughs, no preservatives, no artificial flavors.",
    "Florida oranges, lemons and other fruit in season.",
]))
site.W("/made-here/", "Made here | Crumbwell", "How Crumbwell bakes everything from scratch in one kitchen in Bradenton, Florida.", made)

METHODS = [
    ("food-safety", "Food safety", "Keeping food safe", ["Everyone who handles food is trained in safe food handling before their first shift.", "Wash hands often; no bare hands on finished bakes.", "Only ship bakes that are safe at room temperature for days. Nothing with fresh cream or custard.", "Label every box with what's in it and a best-by date.", "Anyone who is sick stays home, paid."]),
    ("allergens", "Allergens", "Allergens", ["Every recipe lists its major allergens: milk, eggs, fish, shellfish, tree nuts, peanuts, wheat, soy and sesame.", "Nut-free bakes are made on days with no nuts in the kitchen, after a full clean.", "Every label lists the allergens inside and the ones our kitchen uses."]),
    ("baking", "Baking", "Baking from scratch", ["Weigh everything. Every recipe is in grams.", "Bake to golden, not dark.", "Cool completely before packing.", "Bake only what's ordered that day, plus a few for tasting."]),
    ("packing", "Packing", "Packing to ship", ["Seal each bake in a food-safe bag or wrap.", "Cushion with paper. No foam.", "Ship early in the week in hot weather.", "Track every box until it's delivered."]),
    ("safety", "Team safety", "Keeping our team safe", ["Ovens and hot trays cause most burns: use mitts, and say 'hot behind' when you move.", "Clean spills right away and wear non-slip shoes.", "Lift heavy flour sacks with a teammate or a cart.", "Wear a dust mask when tipping flour into big mixers."]),
    ("waste", "Less waste", "Less waste", ["Bake to order, so almost nothing is left over.", "Extras are given away to people and groups who can use them.", "Recycled boxes and paper cushioning.", "Food scraps go to compost."]),
]
methods = hero("Open methods", "How we run a bakery that ships", "These are the methods and checklists our team follows. Use them, change them and share what you learn. No permission needed.",
               '<p class="notice"><b>Methods, not advice.</b> Food safety rules from your state and local health department always come first.</p>' + jump(METHODS))
methods += "".join(sec(k, t, h, ul(i)) for k, t, h, i in METHODS)
methods += '<section class="sec"><h2>Build on it</h2><p class="sub">The research behind these methods, in our own words, is on our research page. Our methods and summaries are public domain.</p><a class="btn" href="/research/">See the research</a></section>'
site.W("/methods/", "Open methods | Crumbwell", "Crumbwell's open methods: food safety, allergens, baking, packing to ship, team safety and less waste.", methods)

model = hero("Organization model", "How Crumbwell is organized", "Crumbwell is one bakery in Bradenton, Florida, run by the bakers and packers who make and ship every box. Here is how it works, so anyone can copy it.", PRE)
model += sec("bakery", "The bakery", "One kitchen, no storefront", "<p>Ovens, mixers, cooling racks and a packing table. The same team bakes, packs and ships. Ordering, pay and scheduling run on shared tools.</p>")
model += sec("team", "The team", "Run by the people who bake", ul(TEAM_POINTS + ["The team chooses the bakes and the seasonal specials."]))
model += sec("sell", "Selling", "How people buy", ul(["Online, baked to order and shipped the same day.", "No tips, ever.", "No prices online. They're shown at checkout when we open."]))
model += sec("services", "Shared services", "The services we use", services("Crumbwell"))
model += sec("grow", "Growing", "How Crumbwell grows", "<p>One bakery first. Anyone can start their own on this model, using our <a href=\"/start/\">start-your-own guide</a>.</p>")
site.W("/model/", "Organization model | Crumbwell", "How Crumbwell is organized: one online bakery in Bradenton, Florida, run by its bakers.", model)

site.finish("Join Crumbwell in Bradenton, Florida: bakers, packers and shippers. We look for builders, or those aspiring to become one.",
            ("Ordering", "When we open, checkout will ask only for what it takes to send your order: your name and address. We use them only to deliver it."))
