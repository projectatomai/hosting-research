"""Builds sipwell.ai. Run `python3 tools/sites-gen/sipwell.py`, then `python3 tools/research-gen/build.py sipwell.ai`,
`python3 tools/careers-template/apply.py sipwell.ai`, `python3 tools/no-brands/sweep.py sipwell.ai`,
then `python3 tools/sites-gen/sipwell-catalog.py` before pushing main.

Sipwell (Brad 2026-12-03): healthy drinks, sold at our grocery store and anywhere. Made in Bradenton, Florida
(manufacturing = Bradenton). Site says "grocery stores, shops and cafes" (independent-brand rule: no other brand named).
Our reading: no or little added sugar, no artificial sweeteners, real fruit, plain labels. Honest status: getting ready."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wellkit import *  # noqa

ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#1f8a8a"/>'
        '<path d="M15 14h18l-2.5 24h-13z" fill="#e8fbf7"/><path d="M16 22h16l-1.6 14h-12.8z" fill="#7fd6c2"/>'
        '<path d="M27 14l4-7" stroke="#e8fbf7" stroke-width="2.6" stroke-linecap="round"/><circle cx="22" cy="28" r="1.6" fill="#e8fbf7"/><circle cx="26" cy="32" r="1.2" fill="#e8fbf7"/></svg>')
S = dict(domain="sipwell.ai", name="Sipwell", icon=ICON,
    c=dict(bg="#f3faf8", fg="#122523", mut="#506663", card="#ffffff", line="#d7e9e5", a="#17716f", aT="#ffffff", soft="#e2f2ee",
           dbg="#0a1312", dfg="#e6f5f2", dmut="#a2bdb8", dcard="#111d1c", dline="#24393a", da="#7fd6c2", daT="#0a1312", dsoft="#172726"),
    nav=[("/drinks/", "Our drinks"), ("/whats-inside/", "What's inside"), ("/made-here/", "Made here"), ("/methods/", "Open methods"), ("/model/", "Organization model")],
    desc="Sipwell makes healthy drinks in Bradenton, Florida: sparkling waters with real fruit, unsweetened teas and drinks with little or no added sugar. Plain labels, open methods.",
    careers=("We're looking for builders, or those aspiring to become one. At Sipwell a builder is a maker: people who create new drinks, "
             "run the bottling line, test every batch and get our drinks onto shelves. Our drink works is coming to Bradenton, Florida."))
PRE = ('<p class="notice"><b>Getting ready.</b> Our drink works is coming to Bradenton, Florida. Nothing is for sale yet. '
       'This site shows how we will work, in the open.</p>')
site = Site(S, "sipwell", PRE)


def art(kind, label):
    A, C, L = "var(--a)", "var(--card)", "var(--line)"
    if kind == "bottles":
        inner = (f'<ellipse cx="420" cy="438" rx="240" ry="24" fill="{L}"/>'
                 + "".join(f'<path d="M{x} 420V250c0-24 18-34 18-64v-36h34v36c0 30 18 40 18 64v170z" fill="{c}" stroke="{A}" stroke-width="7"/><rect x="{x+6}" y="290" width="58" height="70" rx="8" fill="{C}"/>'
                           for x, c in ((250, "#f29b38"), (385, "#7fd6c2"), (520, "#e2574c"))))
    elif kind == "glass":
        inner = (f'<ellipse cx="420" cy="438" rx="200" ry="24" fill="{L}"/>'
                 f'<path d="M320 160h200l-24 270H344z" fill="{C}" stroke="{A}" stroke-width="10"/><path d="M328 230h184l-18 194H346z" fill="#7fd6c2" opacity=".7"/>'
                 '<circle cx="390" cy="300" r="34" fill="#f2c14e" opacity=".9"/><circle cx="390" cy="300" r="22" fill="none" stroke="#fff6d8" stroke-width="4"/>'
                 '<g fill="#ffffff" opacity=".8"><circle cx="440" cy="360" r="6"/><circle cx="460" cy="320" r="5"/><circle cx="420" cy="390" r="5"/><circle cx="470" cy="270" r="4"/></g>'
                 f'<path d="M470 160l40-80" stroke="{A}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "fruit":
        inner = (f'<ellipse cx="420" cy="430" rx="240" ry="26" fill="{L}"/>'
                 '<circle cx="320" cy="350" r="70" fill="#f29b38"/><circle cx="460" cy="360" r="60" fill="#f2c14e"/>'
                 '<path d="M540 400c-10-60 30-100 80-100-10 60-40 100-80 100z" fill="#5f8a4a"/><circle cx="560" cy="350" r="36" fill="#e2574c"/>'
                 '<g fill="none" stroke="#fff6d8" stroke-width="4"><circle cx="320" cy="350" r="50"/><path d="M320 300v100M270 350h100"/></g>')
    elif kind == "label":
        inner = (f'<rect x="250" y="110" width="340" height="320" rx="16" fill="{C}" stroke="{A}" stroke-width="8"/>'
                 f'<rect x="275" y="135" width="290" height="40" rx="6" fill="{A}"/>'
                 + "".join(f'<path d="M280 {y}h{w}" stroke="{A}" stroke-width="10" stroke-linecap="round" opacity="{o}"/><path d="M520 {y}h40" stroke="{A}" stroke-width="10" stroke-linecap="round" opacity="{o}"/>'
                           for y, w, o in ((215, 180, .8), (250, 140, .5), (285, 200, .8), (320, 120, .5), (355, 170, .8), (390, 150, .5))))
    elif kind == "line":
        inner = (f'<rect x="80" y="330" width="680" height="30" rx="8" fill="{A}" opacity=".5"/>'
                 + "".join(f'<path d="M{x} 330V230c0-14 10-20 10-38v-20h20v20c0 18 10 24 10 38v100z" fill="#7fd6c2" stroke="{A}" stroke-width="5"/>' for x in range(120, 720, 90))
                 + f'<rect x="300" y="110" width="120" height="80" rx="10" fill="{C}" stroke="{A}" stroke-width="6"/><path d="M360 190v30" stroke="{A}" stroke-width="8"/>')
    elif kind == "tea":
        inner = (f'<ellipse cx="420" cy="438" rx="200" ry="24" fill="{L}"/>'
                 f'<path d="M330 200h180l-16 230H346z" fill="{C}" stroke="{A}" stroke-width="10"/><path d="M336 260h168l-12 166H348z" fill="#c98a3a" opacity=".8"/>'
                 '<rect x="370" y="290" width="40" height="40" rx="6" fill="#ffffff" opacity=".6" transform="rotate(12 390 310)"/><rect x="420" y="330" width="36" height="36" rx="6" fill="#ffffff" opacity=".6" transform="rotate(-10 438 348)"/>'
                 '<path d="M470 230c20-30 50-30 60-10-20 10-40 14-60 10z" fill="#5f8a4a"/>')
    else:
        return team_art(label)
    return frame(label, inner)


home = f"""<section class="hero"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="sipwell"></div><span class="eyebrow">Bradenton, Florida</span><h1>Drinks that are good for&nbsp;you.</h1>
<p class="lede">Sipwell makes drinks you can feel good about: sparkling waters with real fruit, unsweetened teas and drinks with little or no added sugar. Made in Bradenton, sold in grocery stores, shops and cafes.</p>
{PRE}<div class="btns"><a class="btn" href="/drinks/">Our drinks</a><a class="btn ghost" href="/whats-inside/">What's inside</a></div></div>
{art("glass", "A drawing of a glass of sparkling water with a slice of citrus")}</section>
<section class="sec"><h2>What we make</h2><p class="sub">Simple drinks, made from things you can name.</p><div class="tiles">
<a class="d" href="/drinks/#sparkling">{art("bottles", "A drawing of three drink bottles")}<div class="t"><h3>Sparkling</h3><p>Sparkling water with real fruit. No sugar added.</p></div></a>
<a class="d" href="/drinks/#tea">{art("tea", "A drawing of a glass of iced tea")}<div class="t"><h3>Iced teas</h3><p>Brewed tea, unsweetened or barely sweet.</p></div></a>
<a class="d" href="/drinks/#juice">{art("fruit", "A drawing of oranges, lemons and fruit")}<div class="t"><h3>Fruit and more</h3><p>Juice cut with water, electrolyte drinks and vegetable blends.</p></div></a>
</div></section>
<section class="sec"><h2>Why Sipwell</h2>{cards([
    ("Little or no added sugar", "Most of our drinks have none. The rest have a little, and the grams are on the front of the label."),
    ("No artificial sweeteners", "No fake sugars, artificial flavors or colors."),
    ("Real fruit", "Florida citrus and fruit, pressed or steeped, not flavored with chemistry."),
    ("Plain labels", "What's inside, how much sugar and caffeine, and no health claims we can't back up."),
    ("Sold where you shop", "In grocery stores, shops and cafes, close to home."),
    ("Open, all of it", "Our recipes, methods and research are public. Anyone can use them."),
])}</section>
<section class="sec split"><div>{art("label", "A drawing of a plain drink label")}</div><div><h2>Read the label. We want you to.</h2>
<p>Many drinks hide sugar behind health words. Ours put sugar grams up front, list every ingredient and never claim to cure or prevent anything.</p>
<a class="btn ghost" href="/whats-inside/">What's inside our drinks</a></div></section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Everyone at Sipwell works part-time and is paid by the hour, with a Bitcoin bonus every day, funded by us.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{art("team", "A drawing of three drink makers")}</div></section>"""
site.W("/", "Sipwell | Healthy drinks made in Bradenton, Florida", S["desc"], home)

DRINKS = [
    ("sparkling", "Sparkling waters", "bottles", [("Citrus", "Sparkling water with fresh orange, grapefruit and lime. No sugar."), ("Berry", "Sparkling water with blueberry and strawberry. No sugar."), ("Cucumber mint", "Cool and clean. No sugar."), ("Ginger", "Real ginger, a little lemon, a little bite. No sugar.")]),
    ("tea", "Iced teas", "tea", [("Black tea, unsweetened", "Brewed, chilled and bottled."), ("Green tea and lemon", "Light and bright, barely sweet."), ("Hibiscus", "Tart, ruby red and caffeine-free.")]),
    ("juice", "Fruit and vegetable", "fruit", [("Orange, cut with water", "Half Florida orange juice, half water. Half the sugar of juice."), ("Green blend", "Cucumber, celery, apple and lemon."), ("Beet and berry", "Earthy and sweet from the fruit alone.")]),
    ("hydrate", "Hydration", "glass", [("Electrolyte water", "Water with sodium, potassium and magnesium from sea salt and fruit, for hot days and hard work. No sugar.")]),
]
drinks = hero("Our drinks", "A short list, made well", "Every drink is made and bottled in our drink works in Bradenton. We don't list prices here.", PRE + jump(DRINKS)) + menu_sections(DRINKS, art)
site.W("/drinks/", "Our drinks | Sipwell", "Sipwell's drinks: sparkling waters with real fruit, unsweetened iced teas, juice cut with water, vegetable blends and electrolyte water.", drinks)

inside = hero("What's inside", "What goes in, and what never does", "Here's exactly what we use, what we don't, and why.")
inside += split(art("label", "A drawing of a plain drink label"), "Always", "What goes in", ul([
    "Water, filtered and tested.", "Real fruit, vegetables, tea, ginger and herbs.", "A little cane sugar or honey in a few drinks, with the grams on the front.",
    "Sea salt and minerals in our electrolyte water.",
]))
inside += sec("never", "Never", "What never goes in", ul([
    "Artificial sweeteners.", "Artificial flavors or colors.", "High-fructose corn syrup.", "Added caffeine. Only the caffeine that's naturally in tea.", "Health claims we can't prove.",
]))
inside += sec("sugar", "Sugar", "Why we care about added sugar", "<p>Sugary drinks are the biggest source of added sugar in many people's diets. U.S. dietary guidance says to keep added sugar under 10 percent of daily calories, about 50 grams on a 2,000-calorie day, and less is better. One regular soda can have nearly that much. Most of our drinks have none.</p>")
inside += sec("water", "Water first", "Water is still the best drink", "<p>We make drinks, but plain water is still the healthiest drink there is. Our drinks are for when you want something more than water, without the sugar.</p>")
site.W("/whats-inside/", "What's inside | Sipwell", "What goes into Sipwell drinks and what never does: no artificial sweeteners, little or no added sugar, real fruit.", inside)

made = hero("Made here", "Made and bottled in Bradenton", "Our drink works will press fruit, brew tea, mix, bottle and test every batch in Bradenton, Florida.", PRE)
made += sec("steps", "From fruit to bottle", "How a drink is made", day([
    ("Fruit in", "Florida citrus and fruit arrive fresh and are washed and checked."),
    ("Press and brew", "Fruit is pressed, ginger is grated, tea is brewed."),
    ("Mix", "Every batch is mixed to a written recipe, by weight."),
    ("Make it safe", "Juice drinks are gently pasteurized so they're safe and keep longer. Sparkling water is carbonated cold."),
    ("Bottle", "Filled into glass bottles or aluminum cans and sealed."),
    ("Test", "Every batch is tasted and tested for sugar, acidity and safety before it leaves."),
]))
made += split(art("line", "A drawing of bottles moving along a bottling line"), "Packaging", "Bottles and cans", ul([
    "Glass bottles and aluminum cans, both widely recycled.",
    "No plastic bottles.",
    "Cases made from recycled cardboard.",
]))
site.W("/made-here/", "Made here | Sipwell", "How Sipwell presses, brews, mixes, bottles and tests every drink in Bradenton, Florida.", made)

METHODS = [
    ("safety", "Food safety", "Making drinks safe", ["Juice drinks are made under a written food safety plan and pasteurized, as federal juice rules require.", "Water is filtered and tested.", "Every batch is tested for acidity, because acidity helps keep drinks safe.", "Clean and sanitize every tank, hose and filler, and log it.", "Hold back any batch that fails a test."]),
    ("recipes", "Recipes", "Recipes and labels", ["Every drink is a written recipe in grams.", "Measure the sugar in every batch so the label is right.", "List every ingredient and the major allergens.", "Never make a health claim we can't back up."]),
    ("team", "Team safety", "Keeping our team safe", ["Guards on every moving part of the bottling line; never reach in while it runs.", "Carbon dioxide tanks chained upright, with fresh air in the room.", "Eye protection with cleaning chemicals.", "Lift cases with a teammate or a cart."]),
    ("waste", "Less waste", "Less waste", ["Glass and aluminum only. No plastic bottles.", "Fruit pulp and peels go to compost or animal feed.", "Rinse water reused for cleaning where it's safe."]),
]
methods = hero("Open methods", "How we make drinks, in the open", "These are the methods and checklists our team follows. Use them, change them and share what you learn. No permission needed.",
               '<p class="notice"><b>Methods, not advice.</b> Federal and state food safety rules always come first.</p>' + jump(METHODS))
methods += "".join(sec(k, t, h, ul(i)) for k, t, h, i in METHODS)
methods += '<section class="sec"><h2>Build on it</h2><p class="sub">The research behind these methods, in our own words, is on our research page. Our methods and summaries are public domain.</p><a class="btn" href="/research/">See the research</a></section>'
site.W("/methods/", "Open methods | Sipwell", "Sipwell's open methods: drink safety, recipes and labels, team safety and less waste.", methods)

model = hero("Organization model", "How Sipwell is organized", "Sipwell is one small drink works in Bradenton, Florida, run by the people who make the drinks. Here is how it works, so anyone can copy it.", PRE)
model += sec("works", "The drink works", "A small drink works", "<p>A press, a tea kettle, mixing tanks, a small bottling and canning line and a test bench. The same team makes, bottles, tests and ships. Ordering, pay and scheduling run on shared tools.</p>")
model += sec("team", "The team", "Run by the people who make the drinks", ul(TEAM_POINTS + ["The team chooses new drinks and retires the ones people don't love."]))
model += sec("sell", "Selling", "Where people buy", ul(["Grocery stores, shops and cafes.", "Cases delivered by our own team close to home.", "No prices online."]))
model += sec("services", "Shared services", "The services we use", services("Sipwell"))
model += sec("grow", "Growing", "How Sipwell grows", "<p>One drink works first. Anyone can start their own on this model, using our <a href=\"/start/\">start-your-own guide</a>.</p>")
site.W("/model/", "Organization model | Sipwell", "How Sipwell is organized: a small drink works in Bradenton, Florida, run by its makers.", model)

site.finish("Join Sipwell in Bradenton, Florida: drink makers, bottling line crew, testers and delivery. We look for builders, or those aspiring to become one.",
            ("Buying our drinks", "You buy our drinks in stores. We never see who buys them."))
