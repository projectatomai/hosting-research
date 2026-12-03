"""Builds rootwardgardens.ai (multi-page). Run `python3 tools/sites-gen/rootward.py`, then
`python3 tools/research-gen/build.py rootwardgardens.ai`, `python3 tools/site-shell/apply.py`,
`python3 tools/careers-template/apply.py rootwardgardens.ai`, push main.
Images: domain-sites/rootwardgardens.ai/img/*.webp from tools/sites-gen/gen.py rootwardgardens.ai (prompts.json).
Until an image exists, img() draws a clean leaf panel so the page never shows a broken image.
Shell, CSS, fair pay and careers come from grove.py (the shared multi-page template)."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Homegrove ----------")])  # esc, CSS, img, page, rel, write, fair_pay, careers, CAREERS_JS

import importlib.util as _iu
_spec = _iu.spec_from_file_location("pm_pages", os.path.join(HERE, "..", "product-models", "pages.py"))
PM = _iu.module_from_spec(_spec); _spec.loader.exec_module(PM)
import json as _json

D = "rootwardgardens.ai"
ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#2f6a3a"/>'
        '<path d="M24 26V12" stroke="#f8f5ec" stroke-width="3.2" stroke-linecap="round"/>'
        '<path d="M24 19c0-6 4-9 10-9 0 6-4 9-10 9z" fill="#bfe3a4"/><path d="M24 23c0-5-3.4-7.6-8.6-7.6 0 5 3.4 7.6 8.6 7.6z" fill="#f8f5ec"/>'
        '<path d="M9 27h30" stroke="#e9b872" stroke-width="2.6" stroke-linecap="round"/>'
        '<path d="M24 27v11M24 31l-7 6M24 31l7 6M24 29l-11 3M24 29l11 3" fill="none" stroke="#f8f5ec" stroke-width="2.4" stroke-linecap="round"/></svg>')

_img = img
def img(name, alt, prio=False):
    """Real photo when it exists; until then a clean drawn leaf panel (never a broken image)."""
    if os.path.exists(os.path.join(ROOT, D, "img", name + ".webp")):
        return _img(name, alt, prio)
    return ('<div class="ph" role="img" aria-label="' + esc(alt) + '"><svg viewBox="0 0 840 560" style="display:block;width:100%;height:auto">'
            '<defs><linearGradient id="g' + name + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--soft)"/><stop offset="1" stop-color="var(--line)"/></linearGradient></defs>'
            '<rect width="840" height="560" fill="url(#g' + name + ')"/>'
            '<path d="M420 400V190" stroke="var(--a)" stroke-width="10" stroke-linecap="round"/>'
            '<path d="M420 300c0-90 60-135 150-135 0 90-60 135-150 135z" fill="var(--a)" opacity=".75"/>'
            '<path d="M420 350c0-75-51-114-129-114 0 75 51 114 129 114z" fill="var(--a)" opacity=".45"/>'
            '<path d="M250 400h340" stroke="var(--a)" stroke-width="6" stroke-linecap="round" opacity=".5"/></svg></div>')

S = dict(domain=D, name="Rootward Gardens", icon=ICON,
    c=dict(bg="#f8f5ec", fg="#1b2418", mut="#58614f", card="#fffdf6", line="#e3dfce", a="#2f6a3a", aT="#ffffff", soft="#e6eed8",
           dbg="#0f140e", dfg="#eef1e6", dmut="#a8b19c", dcard="#171d15", dline="#283023", da="#9bd28a", daT="#0f140e", dsoft="#1d2619"),
    nav=[("/garden-center/", "Garden center"), ("/plants/", "Plants"), ("/design/", "Design"), ("/landscaping/", "Landscaping"), ("/pest-control/", "Pest control"), ("/designer/", "Designer"), ("/models/", "Our products"), ("/designs/", "Open designs")],
    desc="Rootward Gardens is a one-stop garden company: a garden center with plants and trees, full garden design, landscaping and installation, steady care, and natural-first pest and rodent control for the yard and the home. Starting in Bradenton, Florida, and growing nationwide.",
    careers="We're building a team of growers, garden center crew, garden designers, planting and build crews, irrigation and tree care specialists, pest and rodent care specialists, delivery drivers and more. Tell us what you do and how we can reach you.",
    llms="Rootward Gardens is a one-stop garden company getting ready to open. First location: a garden center planned for Bradenton, Florida, with plans to grow nationwide. What it does: sells plants, trees, palms, soil, mulch and pots; designs full gardens; installs landscapes (planting, trees, irrigation, paths, patios, lighting); cares for gardens through the seasons; and offers natural-first pest and rodent control in the yard and around the home, inside and out, built on integrated pest management, sealing and trapping, with no rodent poisons. Not open or booking work yet. Pest control in Florida requires a state license, which we are working toward. Self-organized team with no managers, part-time hourly pay, daily bonuses, no tipping. Designs, plant lists, specs and research are public domain (CC0).")

PRE = '<p class="notice"><b>Getting ready to open.</b> Our first garden center is planned for Bradenton, Florida. We are not open or booking work yet. We are building our team, our plant lists and our licenses, and publishing everything as we go.</p>'
PEST_PRE = '<p class="notice"><b>Not offered yet.</b> Pest control for hire in Florida needs a state pest control license, natural products included. We are working toward ours and will not treat a single home or yard until we hold it.</p>'

EXTRA_CSS = """<style>
.dz{border-top:1px solid var(--line);padding:56px 0}.dz:first-of-type{border-top:0}
.dz .split{align-items:start}.dz h2{margin-bottom:8px}.tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.dz ul.ticks{grid-template-columns:1fr}.src{font-size:15px;color:var(--mut)}.src a{color:var(--a)}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}.jump a{padding:8px 16px;border-radius:999px;background:var(--soft);text-decoration:none;font-weight:600;font-size:15px}
.plist{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px;margin-top:20px}
.plist .card h3{margin-bottom:2px}.plist .card i{display:block;color:var(--a);font-size:14px;margin-bottom:8px}.plist .card p{font-size:15.5px}
.psec{padding:56px 0;border-top:1px solid var(--line)}.psec .split{align-items:center;margin-bottom:8px}
.tiles.four{grid-template-columns:repeat(4,1fr)}@media (max-width:1000px){.tiles.four{grid-template-columns:repeat(2,1fr)}}@media (max-width:520px){.tiles.four{grid-template-columns:1fr}}
.diagram{margin:0}.diagram svg text{font:600 15px system-ui,sans-serif;fill:var(--fg)}.diagram svg .m{fill:var(--mut);font-weight:500;font-size:13px}
.diagram svg .z{fill:var(--soft);stroke:var(--line);stroke-width:2}.diagram svg .k{fill:var(--a);opacity:.16;stroke:var(--a);stroke-width:2}
.diagram svg .ln{fill:none;stroke:var(--a);stroke-width:4;stroke-linecap:round;stroke-dasharray:2 10}.diagram svg .st{fill:none;stroke:var(--fg);stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.diagram figcaption{color:var(--mut);font-size:15px;padding:10px 4px 0}
.ladder{display:grid;gap:10px;counter-reset:l}.ladder div{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px 20px 16px 64px;position:relative}
.ladder div:before{counter-increment:l;content:counter(l);position:absolute;left:16px;top:16px;width:34px;height:34px;border-radius:50%;background:var(--a);color:var(--aT);font-weight:700;display:grid;place-items:center}
.ladder b{display:block;font-size:19px}.ladder span{color:var(--mut)}
.ladder div:nth-child(2){margin-left:3%}.ladder div:nth-child(3){margin-left:6%}.ladder div:nth-child(4){margin-left:9%}.ladder div:nth-child(5){margin-left:12%}
@media (max-width:700px){.ladder div{margin-left:0!important}}
.season{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}@media (max-width:900px){.season{grid-template-columns:1fr 1fr}}@media (max-width:520px){.season{grid-template-columns:1fr}}
</style>"""


def pg(title, desc, body, path, ld=None):
    out = page(S, title, desc, body, path, ld)
    out = out.replace("</head>", EXTRA_CSS + "</head>", 1)
    foot = ('<footer><span>Rootward Gardens</span><a href="/how-we-work/">How we work</a><a href="/designs/">Open designs</a><a href="/fair-pay/">Fair pay</a>'
            '<a href="/careers/">Careers</a><a href="/privacy/">Privacy</a></footer>')
    out = re.sub(r"<footer>.*?</footer>", lambda _: rel(foot, path), out, count=1, flags=re.S)
    return out


def src(*links):
    return '<p class="src">Sources: ' + " · ".join(f'<a href="{u}" rel="noopener">{esc(t)}</a>' for t, u in links) + "</p>"

def ticks(xs, one=True):
    return '<ul class="ticks"' + (' style="grid-template-columns:1fr"' if one else "") + ">" + "".join(f"<li>{esc(x)}</li>" for x in xs) + "</ul>"

def cards(xs):
    return '<div class="cards">' + "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in xs) + "</div>"

def steps(xs):
    return '<div class="steps">' + "".join(f'<div class="step"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in xs) + "</div>"

OUT = os.path.join(ROOT, D)

# ---------------------------------------------------------------- sources used inline (every URL checked by search, Dec 2026)
SRC_FFL9 = ("UF/IFAS: the nine Florida-Friendly principles", "https://gardeningsolutions.ifas.ufl.edu/care/florida-friendly/the-nine-principles/")
SRC_FFL = ("UF/IFAS Florida-Friendly Landscaping program", "https://ffl.ifas.ufl.edu/about-ffl/program-overview")
SRC_FFLHB = ("Florida-Friendly Landscaping handbook", "https://ffl.ifas.ufl.edu/media/fflifasufledu/docs/FFL-Handbook_03172022_web.pdf")
SRC_FFLGUIDE = ("Florida-Friendly guide to plant selection and landscape design", "https://sfwmd.gov/community-residents/florida-friendly-landscaping-guide")
SRC_STAT185 = ("Florida Statutes 373.185: Florida-friendly landscaping", "https://www.flsenate.gov/Laws/Statutes/2024/373.185")
SRC_CH482 = ("Florida Statutes chapter 482: pest control", "https://www.flsenate.gov/Laws/Statutes/2025/Chapter482/All")
SRC_FDACSPEST = ("Florida Department of Agriculture: pest control licensing", "https://www.fdacs.gov/Business-Services/Pest-Control/Licensing-and-Certification")
SRC_FDACSCHECK = ("Florida Department of Agriculture: is a pest control company licensed?", "https://www.fdacs.gov/Consumer-Resources/Consumer-Rights-and-Responsibilities/Pest-Control/Pest-Control-FAQ/How-do-I-know-if-a-pest-control-company-is-licensed")
SRC_NURSERY = ("Florida Department of Agriculture: nursery and stock dealer registration", "https://www.fdacs.gov/Agriculture-Industry/Plants-and-Nurseries/Nursery-and-Stock-Dealer-Registration")
SRC_IPM = ("EPA: integrated pest management principles", "https://www.epa.gov/safepestcontrol/integrated-pest-management-ipm-principles")
SRC_MINRISK = ("EPA: minimum risk pesticides", "https://www.epa.gov/minimum-risk-pesticides")
SRC_NATPEST = ("UF/IFAS: natural products for managing landscape and garden pests in Florida", "https://ask.ifas.ufl.edu/publication/IN197")
SRC_NATMGMT = ("UF/IFAS: natural pest and disease management", "https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/pests/management/natural-pest-and-disease-management/")
SRC_SEAL = ("CDC: how to seal up to prevent rodents", "https://www.cdc.gov/healthy-pets/rodent-control/seal-up.html")
SRC_CLEAN = ("CDC: how to clean up after rodents", "https://www.cdc.gov/healthy-pets/rodent-control/clean-up.html")
SRC_USGSROD = ("USGS: anticoagulant rodenticides and predatory wildlife", "https://www.usgs.gov/centers/eesc/science/hazard-and-risk-anticoagulant-rodenticides-predatory-and-scavenging-wildlife")
SRC_RAPTOR = ("Cornell Lab of Ornithology: raptors and rat poison", "https://www.allaboutbirds.org/news/raptors-and-rat-poison/")
SRC_UCRATS = ("University of California IPM: rats", "https://ipm.ucanr.edu/home-and-landscape/rats/")
SRC_FERT = ("UF/IFAS Manatee County: summer fertilizer restrictions", "https://blogs.ifas.ufl.edu/manateeco/2020/05/19/summer-fertilizer-restrictions-are-here-june-1st-sept-30/")
SRC_FERTCO = ("Southwest Florida Water Management District: fertilizer restrictions by county", "https://www.swfwmd.state.fl.us/residents/water-101/fertilizer-restrictions-county")
SRC_WATER = ("Southwest Florida Water Management District: water restrictions", "https://www.swfwmd.state.fl.us/district-water-restrictions")
SRC_WIND = ("UF/IFAS: wind and trees, lessons learned from hurricanes", "https://ask.ifas.ufl.edu/publication/FR173")
SRC_PLANTTREE = ("UF/IFAS: planting and establishing trees", "https://gardeningsolutions.ifas.ufl.edu/care/planting/planting-and-establishing-trees")
SRC_TREESPEC = ("UF/IFAS: planting specifications", "https://hort.ifas.ufl.edu/woody/abbreviated-planting-specs.shtml")
SRC_IRRTREE = ("UF/IFAS: irrigation research on establishing trees", "https://hos.ifas.ufl.edu/woody/irrigation-research.shtml")
SRC_INVASIVE = ("UF/IFAS: Florida's nonnative and invasive plant lists", "https://blogs.ifas.ufl.edu/caip/2024/10/22/out-of-the-weeds-floridas-nonnative-and-invasive-plant-lists/")
SRC_ASSESS = ("UF/IFAS Assessment of non-native plants", "https://assessment.ifas.ufl.edu/")
SRC_RAINLAW = ("Florida Statutes 373.62: rain sensors on irrigation systems", "https://www.flsenate.gov/Laws/Statutes/2011/0373.62")
SRC_RAINSENSOR = ("UF/IFAS Sarasota County: rain sensors", "https://blogs.ifas.ufl.edu/sarasotaco/2020/10/26/rain-sensors/")
SRC_MULCH = ("UF/IFAS: choosing and installing mulches", "https://gardeningsolutions.ifas.ufl.edu/care/planting/mulch/")
SRC_MULCH4 = ("Florida-Friendly principle 4: mulch", "https://ffl.ifas.ufl.edu/about-ffl/9-principles/principle-4-mulch")
SRC_DIG = ("Sunshine 811: when can I dig?", "https://sunshine811.com/when-can-i-dig")
SRC_MILK = ("UF/IFAS: milkweed", "https://gardeningsolutions.ifas.ufl.edu/plants/ornamentals/milkweed/")
SRC_BIRDS = ("Smithsonian: native plants and backyard birds", "https://nationalzoo.si.edu/news/new-smithsonian-study-links-declines-suburban-backyard-birds-presence-nonnative-plants")
SRC_BURG = ("Burghardt, Tallamy and Shriver, Conservation Biology 2009", "https://pubmed.ncbi.nlm.nih.gov/18950471/")
SRC_SENSE = ("EPA WaterSense: statistics and facts", "https://www.epa.gov/watersense/statistics-and-facts")
SRC_MOW = ("Lerman et al., Biological Conservation 2018 (USDA Forest Service)", "https://research.fs.usda.gov/treesearch/55816")
SRC_COOL = ("World Resources Institute: the cooling potential of urban trees", "https://wri.org/insights/urban-trees-cooling-potential")

# ---------------------------------------------------------------- home
WHY = [
    ("One team, start to finish", "The people who grow and choose your plants, draw your plan, dig the holes and look after the garden all work together at Rootward. Nothing gets lost between companies."),
    ("Right plant, right place", "We match every plant to its spot: sun, shade, soil, salt, wind and water. A plant in the right place needs less of everything."),
    ("Native plants first", "We lean on plants that belong where you live. They feed birds and butterflies and ask for less water once they settle in."),
    ("Trees planted to live", "Wide, shallow holes, the root flare at the surface, mulch kept off the trunk and steady water while roots spread. We follow the university field trials."),
    ("Water used wisely", "Drip lines in the beds, a working rain sensor, and plants grouped by thirst. We water roots, not sidewalks."),
    ("Natural-first pest care", "We find out why a pest is there and fix that first: seal, clean, trap, and bring in helpful insects. No rodent poisons."),
    ("No tipping", "Our team is paid $100 an hour with taxes included plus daily bonuses. You will never see a tip line."),
    ("Open, all of it", "Our plant lists, planting specs, garden plans and research are public domain. Anyone can use them."),
]


def home():
    body = f"""<section class="hero"><div><span class="eyebrow">Rootward Gardens</span><h1>Everything your garden needs, from one team.</h1>
<p class="lede">A garden center full of plants and trees. Full garden designs. Planting and landscaping by our own crews. Care through the seasons. And natural-first pest and rodent control, in the yard and around the home. Starting in Bradenton, Florida, and growing nationwide.</p>
{PRE}<div class="btns"><a class="btn" href="/garden-center/">See the garden center</a><a class="btn ghost" href="/design/">How design works</a></div></div>
{img("hero", "An open-air garden center in Florida at golden hour with rows of plants, palms and young oaks, and shoppers pulling a cart", True)}</section>
<section class="sec"><h2>One stop for the whole yard</h2><p class="sub">Come in for one plant or hand us the whole yard. Every part below is done by our own team.</p>
<div class="tiles four">
<a class="d" href="/garden-center/">{img("center", "A team member helping a customer choose a plant inside a bright shade house")}<div class="t"><h3>Garden center</h3><p>Plants, trees, palms, soil, mulch, pots and good advice.</p></div></a>
<a class="d" href="/plants/">{img("natives", "A nursery bench of Florida native plants with a butterfly on a flower")}<div class="t"><h3>Plants and trees</h3><p>Natives first, plus fruit trees, palms and color that fits where you live.</p></div></a>
<a class="d" href="/design/">{img("design", "A garden designer sketching a landscape plan with two homeowners at a table")}<div class="t"><h3>Full garden design</h3><p>A measured plan for your whole yard, drawn with you.</p></div></a>
<a class="d" href="/landscaping/">{img("install", "A landscape crew planting a large live oak in a front yard")}<div class="t"><h3>Landscaping and installation</h3><p>Planting, trees, irrigation, paths, patios and lighting.</p></div></a>
<a class="d" href="/landscaping/#care">{img("care", "A gardener hand-pruning a flowering shrub in a well-kept garden")}<div class="t"><h3>Garden care</h3><p>Seasonal visits that keep everything healthy after we plant it.</p></div></a>
<a class="d" href="/pest-control/">{img("pest", "A pest care specialist inspecting the outside wall of a home with a flashlight")}<div class="t"><h3>Pest control</h3><p>Natural-first care for the yard and the home, inside and out.</p></div></a>
<a class="d" href="/pest-control/#rodents">{img("rodent", "Gloved hands sealing a gap around a pipe on an outside wall with copper mesh")}<div class="t"><h3>Rodent control</h3><p>Seal, trap and clean up. No poisons.</p></div></a>
<a class="d" href="/garden-center/#delivery">{img("delivery", "A team member unloading potted palms from a small flatbed truck at a home")}<div class="t"><h3>Delivery</h3><p>From one tree to a whole yard of plants, brought and placed.</p></div></a>
</div></section>
<section class="sec split"><div>{img("frontyard", "A finished Florida-friendly front yard with a young live oak, native shrubs, muhly grass and a curving shell path")}</div><div><span class="eyebrow">How it works</span><h2>From a walk in the yard to a garden that lasts</h2>
<div class="steps" style="grid-template-columns:1fr">
<div class="step"><h3>Walk the yard</h3><p>We look at sun, shade, soil, water and what you want from the space.</p></div>
<div class="step"><h3>Draw the plan</h3><p>A measured garden design with every plant named and placed.</p></div>
<div class="step"><h3>Grow and gather</h3><p>Plants come from our own garden center, checked before they leave.</p></div>
<div class="step"><h3>Plant and build</h3><p>Our own crews plant, set irrigation and build paths and patios.</p></div>
<div class="step"><h3>Care that keeps going</h3><p>Watering through the first seasons, then steady care and pest watch.</p></div></div>
<p style="margin-top:18px"><a class="btn" href="/how-we-work/">How we work</a></p></div></section>
<section class="sec"><h2>Gardens we design</h2><p class="sub">Starting points, not rules. Every plan is drawn for one yard and the people who live there.</p>
<div class="tiles">
<a class="d" href="/design/#styles">{img("pollinator", "A sunny butterfly garden with firebush, milkweed and monarchs")}<div class="t"><h3>Butterfly and bird gardens</h3><p>Native flowers, host plants and layers of shrubs and trees.</p></div></a>
<a class="d" href="/design/#styles">{img("coastal", "A coastal garden with sea grape, saw palmetto, sabal palms and dune sunflower")}<div class="t"><h3>Coastal gardens</h3><p>Plants that shrug off salt, sand and wind.</p></div></a>
<a class="d" href="/design/#styles">{img("backyard", "A lush backyard garden at dusk with palms, a pergola and warm path lights")}<div class="t"><h3>Outdoor rooms</h3><p>Patios, pergolas, shade and soft light for evenings outside.</p></div></a>
<a class="d" href="/design/#styles">{img("edible", "An edible backyard with raised beds, herbs, a banana clump and a young mango")}<div class="t"><h3>Edible yards</h3><p>Fruit trees, herbs and raised beds close to the kitchen door.</p></div></a>
<a class="d" href="/design/#styles">{img("shade", "A shade garden under live oaks with ferns, coontie and a bench")}<div class="t"><h3>Shade gardens</h3><p>Ferns, coontie and a quiet bench under the oaks.</p></div></a>
<a class="d" href="/design/#styles">{img("raingarden", "A rain garden swale with iris and native grasses after a shower")}<div class="t"><h3>Rain gardens</h3><p>Low spots planted to soak up summer storms.</p></div></a>
</div></section>
<section class="sec split"><div><div class="ph"><img src="/designer/plan.webp" width="1440" height="900" alt="The Home and Garden Designer showing a front yard plan" loading="lazy"></div></div><div><span class="eyebrow">Home and Garden Designer</span><h2>Plan it before you plant it</h2>
<p>Lay out your yard, garden or home with only the plants and products we carry. See each plant at its real size, now and fully grown, get plain-English checks, and turn it all in 3D. Free, open source, in your browser or on your computer.</p>
<div class="btns"><a class="btn" href="/designer/app/">Open the designer</a><a class="btn ghost" href="/designer/">Learn more</a></div></div></section>
<section class="sec"><h2>Why Rootward</h2><p class="sub">Rootward means growing toward the roots. We care most about the part of a garden you cannot see: soil, roots and water.</p>
{cards(WHY)}</section>
<section class="sec split flip"><div>{img("pollinator", "Monarch and zebra longwing butterflies on native flowers")}</div><div><h2>A yard can be habitat</h2>
<p>In a Smithsonian study of suburban yards, chickadees only held their numbers where most of the plants were native, because native plants feed the caterpillars that baby birds eat. Another study found yards planted mostly with natives held more caterpillars and more kinds of birds.</p>
<p>So we plant natives first, and we never sell plants listed as invasive where we work.</p>
{src(SRC_BIRDS, SRC_BURG)}<a class="btn ghost" href="/plants/">See our plants</a></div></section>
<section class="sec split"><div>{img("pestyard", "A ladybug and a lacewing on the leaves of a healthy shrub")}</div><div><h2>Pest control that starts with why</h2>
<p>Most pest problems have a cause: a gap under a door, a leaky pipe, a wood pile against the wall, a stressed plant. We find the cause and fix it first. When a product is needed, we choose the gentlest one that works, and we never use rodent poisons, which can harm owls, hawks and pets that eat poisoned rodents.</p>
{src(SRC_IPM, SRC_USGSROD)}<a class="btn" href="/pest-control/">How our pest care works</a></div></section>
<section class="sec split flip"><div>{img("plan", "A hand-drawn colored landscape plan with a scale ruler and pencils")}</div><div><h2>Open plans, anywhere</h2><p>Our plant lists, planting specs, garden center layout, garden plans and pest care steps are published in full and free to use. A gardener with a dream in any town can build on them, with no permission needed.</p><a class="btn" href="/designs/">See the open designs</a></div></section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Everyone at Rootward works part-time for $100 an hour with taxes included plus a daily bonus for great work, funded by us. We organize ourselves, with no managers.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{img("team", "A friendly garden center team standing together among rows of plants")}</div></section>"""
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Rootward Gardens", "url": f"https://{D}/",
          "slogan": "Everything your garden needs, from one team.", "logo": f"https://{D}/img/og.jpg", "description": S["desc"]}
    write(os.path.join(OUT, "index.html"), pg("Rootward Gardens | Garden center, garden design, landscaping and natural pest control", S["desc"], body, "/", ld))


# ---------------------------------------------------------------- garden center
def center_svg():
    return """<figure class="diagram" aria-label="Plan of the Rootward garden center"><svg viewBox="0 0 1000 560" role="img">
<rect class="z" x="20" y="20" width="960" height="520" rx="22"/>
<rect class="k" x="40" y="40" width="250" height="150" rx="16"/><text x="165" y="105" text-anchor="middle">Tree and palm yard</text><text class="m" x="165" y="129" text-anchor="middle">big containers, drip lines</text>
<rect class="k" x="310" y="40" width="330" height="150" rx="16"/><text x="475" y="105" text-anchor="middle">Shade house</text><text class="m" x="475" y="129" text-anchor="middle">ferns, tropicals, shade plants</text>
<rect class="k" x="660" y="40" width="300" height="150" rx="16"/><text x="810" y="105" text-anchor="middle">Growing and propagation</text><text class="m" x="810" y="129" text-anchor="middle">seedlings, cuttings, potting</text>
<rect class="z" x="40" y="210" width="250" height="150" rx="16"/><text x="165" y="275" text-anchor="middle">Bulk yard</text><text class="m" x="165" y="299" text-anchor="middle">mulch, soil, compost, shell</text>
<rect class="k" x="310" y="210" width="330" height="150" rx="16"/><text x="475" y="268" text-anchor="middle">Sun benches</text><text class="m" x="475" y="292" text-anchor="middle">natives, shrubs, color, grasses</text><text class="m" x="475" y="312" text-anchor="middle">grouped by sun and water needs</text>
<rect class="k" x="660" y="210" width="300" height="150" rx="16"/><text x="810" y="275" text-anchor="middle">Fruit, herbs and edibles</text><text class="m" x="810" y="299" text-anchor="middle">fruit trees, vegetables, herbs</text>
<rect class="z" x="40" y="380" width="250" height="140" rx="16"/><text x="165" y="440" text-anchor="middle">Loading and delivery</text><text class="m" x="165" y="464" text-anchor="middle">trucks, crews load out here</text>
<rect class="z" x="310" y="380" width="200" height="140" rx="16"/><text x="410" y="440" text-anchor="middle">Design studio</text><text class="m" x="410" y="464" text-anchor="middle">plans, plant samples</text>
<rect class="z" x="530" y="380" width="200" height="140" rx="16"/><text x="630" y="440" text-anchor="middle">Pots, tools, water</text><text class="m" x="630" y="464" text-anchor="middle">drip parts, hand tools</text>
<rect class="z" x="750" y="380" width="210" height="140" rx="16"/><text x="855" y="432" text-anchor="middle">Entry and demo gardens</text><text class="m" x="855" y="456" text-anchor="middle">pergola, classes,</text><text class="m" x="855" y="476" text-anchor="middle">gardens you can copy</text>
<path class="ln" d="M855 380 V360"/><path class="ln" d="M475 210 V190"/><path class="ln" d="M290 285 H310"/><path class="ln" d="M290 450 H310"/>
</svg><figcaption>Plants are grouped by where they grow, sun or shade, and by how much water they need, so a cart filled in one aisle belongs in one bed. The demo gardens at the entry show finished plantings anyone can copy. Not to scale.</figcaption></figure>"""


def center():
    body = f"""<section class="hero"><div><span class="eyebrow">Garden center</span><h1 class="sm">A garden center that sends you home ready</h1>
<p class="lede">Plants, trees and palms, soil and mulch, pots and tools, and people who will ask about your yard before they suggest a thing. Our first garden center is planned for Bradenton, Florida.</p>{PRE}</div>
{img("hero", "An open-air garden center in Florida at golden hour with rows of plants, palms and young oaks", True)}</section>
<section class="sec"><h2>What you will find</h2><div class="tiles">
<a class="d" href="/plants/#trees">{img("trees", "Rows of young live oaks, magnolias and cypress in large containers")}<div class="t"><h3>Trees</h3><p>Shade trees, flowering trees and wind-firm trees, from small pots to large boxed sizes.</p></div></a>
<a class="d" href="/plants/#palms">{img("palms", "Sabal palms and other palms in large boxes at a nursery")}<div class="t"><h3>Palms</h3><p>Cabbage palms, saw palmetto and other palms that suit the coast.</p></div></a>
<a class="d" href="/plants/#natives">{img("natives", "A bench of Florida native plants in pots")}<div class="t"><h3>Native plants</h3><p>Shrubs, grasses and wildflowers that belong here.</p></div></a>
<a class="d" href="/plants/#color">{img("color", "Benches of colorful flowering shrubs and tropical foliage")}<div class="t"><h3>Color and tropicals</h3><p>Flowers and foliage for pots, porches and beds.</p></div></a>
<a class="d" href="/plants/#edibles">{img("fruit", "Young fruit trees and potted herbs at a garden center")}<div class="t"><h3>Fruit and herbs</h3><p>Fruit trees, vegetables and herbs for an edible yard.</p></div></a>
<a class="d" href="/plants/#soil">{img("soil", "Bulk bins of mulch, compost, soil and crushed shell")}<div class="t"><h3>Soil, mulch and stone</h3><p>By the bag or by the truckload, delivered.</p></div></a>
</div></section>
<section class="sec">{center_svg()}</section>
<section class="sec split"><div>{img("center", "A team member in a green apron helping a customer choose a plant")}</div><div><h2>Advice that starts with your yard</h2>
<p>Tell us where the plant is going. Sun or shade? Wet or dry? Near salt spray? We will point you to plants that fit, and tell you plainly when one will not.</p>
{ticks(["Bring a photo or a sketch and we will help you plan a bed", "Bring a leaf or a bug in a sealed bag and we will help you name it", "Plant tags that say sun, water, size and whether it is native", "Plants set out by sun and water needs, so a full cart fits one bed", "Soil testing drop-off, sent to the university extension lab"])}
</div></section>
<section class="sec split flip"><div>{img("propagation", "Trays of seedlings and rooted cuttings on a propagation bench")}</div><div><h2>Grown with care</h2>
<p>We will grow part of what we sell ourselves, starting with native plants that are hard to find, and buy the rest from growers we know. In Florida, anyone who sells plants must register with the state and have their stock inspected, and so will we.</p>
{ticks(["Roots checked before a plant goes on the bench: no circling, no pot-bound trees", "No plants listed as invasive where we sell", "Pest scouting every week, with helpful insects before sprays", "Pots taken back for reuse"])}
{src(SRC_NURSERY, SRC_ASSESS)}</div></section>
<section class="sec split" id="delivery"><div>{img("delivery", "A team member unloading potted palms and shrubs from a small flatbed truck at a home")}</div><div><h2>Delivery and planting</h2>
<p>We will deliver anything we sell, from one tree to a yard of mulch, and set it where you want it. Want it planted too? Our crews plant what we deliver, the right way, and come back to check on it.</p>
<a class="btn ghost" href="/landscaping/">Landscaping and installation</a></div></section>
<section class="sec split flip"><div>{img("workshop", "Neighbors potting herbs together at a long table during a class at a garden center")}</div><div><h2>Classes and demo gardens</h2>
<p>The gardens by the entry are finished examples you can copy plant for plant: a butterfly garden, a coastal bed, a shade corner and an edible patch. On weekends we will hold short classes on planting trees, watering, pruning and gardening without poisons.</p></div></section>
<section class="sec split"><div>{img("pots", "A display of ceramic pots, tools and watering cans under a pergola")}</div><div><h2>Pots, tools and water</h2>
<p>Pots that drain, hand tools that last, drip irrigation parts, rain barrels and hose timers. We stock what we use ourselves.</p></div></section>
<section class="sec"><h2>Where we are starting</h2><p class="sub">Our first garden center is planned for Bradenton, on Florida's Gulf coast. We will share the address and opening day here when they are set. After Bradenton, we plan to open garden centers across the country, each one stocked with plants that belong in its own region.</p></section>"""
    write(os.path.join(OUT, "garden-center", "index.html"), pg("Garden center | Rootward Gardens", "The Rootward garden center, planned for Bradenton, Florida: trees, palms, native plants, fruit and herbs, soil and mulch, pots, delivery, classes and demo gardens.", body, "/garden-center/"))


# ---------------------------------------------------------------- plants
PLANTS = [
    ("trees", "trees", "Trees", "Shade, flowers and shelter. We favor trees that stood up best in university studies of hurricane damage, and we steer you away from the ones that fell most.", [
        ("Live oak", "Quercus virginiana", "The great shade tree of the South. Among the most wind-firm trees in Florida studies. Needs room."),
        ("Southern magnolia", "Magnolia grandiflora", "Glossy evergreen leaves and big white flowers. Rated highly wind resistant."),
        ("Bald cypress", "Taxodium distichum", "Feathery, tough and happy in wet or dry ground. Drops its needles in winter."),
        ("Dahoon holly", "Ilex cassine", "A small native evergreen with red berries for birds. Good for tight spaces."),
        ("Gumbo limbo", "Bursera simaruba", "Coppery peeling bark and a strong frame. For warm coastal yards."),
        ("Sea grape", "Coccoloba uvifera", "Big round leaves and salt tolerance for yards near the water."),
        ("Simpson's stopper", "Myrcianthes fragrans", "A small native tree or tall hedge with white flowers and orange berries."),
        ("Crape myrtle", "Lagerstroemia indica", "Not native, but well behaved, with summer flowers and good wind ratings."),
    ]),
    ("palms", "palms", "Palms", "Palms are grasses more than trees, and they need different care. We sell palms suited to each region and show you how to feed and prune them without harm.", [
        ("Cabbage palm", "Sabal palmetto", "Florida's state tree. Among the most wind-firm palms and at home almost anywhere."),
        ("Saw palmetto", "Serenoa repens", "A low native fan palm, silver or green, loved by wildlife. Tough as they come."),
        ("Needle palm", "Rhapidophyllum hystrix", "A shrubby native palm for shade."),
        ("Pindo palm", "Butia odorata", "Blue-gray arching fronds on a stout trunk."),
        ("Pygmy date palm", "Phoenix roebelenii", "A small, soft-looking palm for entries and pots."),
        ("Florida thatch palm", "Thrinax radiata", "A slender native palm for warm coastal yards."),
    ]),
    ("natives", "natives", "Native shrubs, grasses and wildflowers", "The backbone of our gardens. Once they settle in, most of these get by on rain alone.", [
        ("Firebush", "Hamelia patens", "Red-orange flowers nearly all year. A favorite of hummingbirds and butterflies."),
        ("Coontie", "Zamia integrifolia", "A low, ferny native cycad for sun or shade. Host plant of the atala butterfly."),
        ("Beautyberry", "Callicarpa americana", "Arching stems with bright purple berries that birds strip in fall."),
        ("Wild coffee", "Psychotria nervosa", "Glossy, deeply veined leaves for shade, with red berries."),
        ("Walter's viburnum", "Viburnum obovatum", "A dense native hedge with white spring flowers."),
        ("Muhly grass", "Muhlenbergia capillaris", "Clouds of pink in fall. Loves sun and sand."),
        ("Fakahatchee grass", "Tripsacum dactyloides", "A big, fountain-shaped native grass for wet or dry spots."),
        ("Dune sunflower", "Helianthus debilis", "A fast, flowering groundcover for hot, sandy places."),
        ("Tropical sage", "Salvia coccinea", "Red flower spikes that reseed gently and feed hummingbirds."),
        ("Tickseed", "Coreopsis", "Florida's state wildflower. Yellow, cheerful and easy."),
        ("Native milkweeds", "Asclepias", "The plants monarch caterpillars need. We grow native kinds, which die back in winter as they should."),
        ("Frogfruit and sunshine mimosa", "Phyla nodiflora, Mimosa strigillosa", "Low native groundcovers that can stand in for some lawn."),
    ]),
    ("color", "color", "Color and tropicals", "Flowers and bold leaves for pots, porches and beds. None of these are on Florida's invasive lists.", [
        ("Pentas", "Pentas lanceolata", "Clusters of starry flowers that butterflies visit all day."),
        ("Plumbago", "Plumbago auriculata", "Sky-blue flowers on a loose, easy shrub."),
        ("Bromeliads", "many kinds", "Living sculpture for shade and for the crooks of oaks."),
        ("Crotons", "Codiaeum variegatum", "Leaves in red, gold and green for bright shade."),
        ("Gingers and heliconias", "many kinds", "Lush leaves and tropical flowers for moist, sheltered spots."),
        ("Hibiscus", "Hibiscus rosa-sinensis", "Big flowers for sunny, frost-free corners and pots."),
    ]),
    ("edibles", "fruit", "Fruit trees, vegetables and herbs", "Food from your own yard. We will tell you what truly fruits where you live and what struggles.", [
        ("Mango", "Mangifera indica", "For warm, frost-sheltered yards. We stock compact kinds for small spaces."),
        ("Avocado", "Persea americana", "Needs good drainage above all. Cold-hardy kinds for cooler spots."),
        ("Banana", "Musa", "Fast, lush and happy near a downspout."),
        ("Fig, starfruit and Barbados cherry", "several kinds", "Small fruit trees that fit a town yard."),
        ("Citrus", "Citrus", "Only from certified, inspected stock, and with an honest talk about citrus greening disease first."),
        ("Herbs and vegetables", "by the season", "Starts timed to the local planting calendar, which in Florida runs fall through spring."),
    ]),
]
WONT = ["Brazilian pepper", "Mexican petunia", "Common lantana", "Heavenly bamboo", "Asparagus fern", "Chinese tallow", "Australian pine", "Queen palm"]


def plants():
    jump = "".join(f'<a href="#{k}">{esc(t)}</a>' for k, _, t, _, _ in PLANTS) + '<a href="#soil">Soil and mulch</a><a href="#wont">What we won\'t sell</a>'
    parts = []
    for n, (k, im, title, intro, items) in enumerate(PLANTS):
        cs = "".join(f'<div class="card"><h3>{esc(a)}</h3><i>{esc(b)}</i><p>{esc(c)}</p></div>' for a, b, c in items)
        flip = " flip" if n % 2 else ""
        extra = src(SRC_WIND) if k == "trees" else src(SRC_MILK, SRC_FFLGUIDE) if k == "natives" else src(SRC_ASSESS) if k == "color" else ""
        parts.append(f"""<section class="psec" id="{k}"><div class="split{flip}"><div>{img(im, title + " at the Rootward garden center")}</div><div><span class="tag">Plants</span><h2>{esc(title)}</h2><p>{esc(intro)}</p>{extra}</div></div>
<div class="plist">{cs}</div></section>""")
    body = f"""<section class="hero"><div><span class="eyebrow">Plants and trees</span><h1 class="sm">Plants that belong where you live</h1>
<p class="lede">This is the list we are building for our first garden center on Florida's Gulf coast. Each new garden center will get its own list, made for its own region. Natives come first, and nothing on any invasive list is ever sold.</p>{PRE}
<div class="jump">{jump}</div></div>
{img("natives", "A nursery bench of Florida native plants with a butterfly on a flower", True)}</section>
{''.join(parts)}
<section class="psec" id="soil"><div class="split"><div>{img("soil", "Bulk bins of pine bark, pine straw, compost and crushed shell")}</div><div><span class="tag">Materials</span><h2>Soil, mulch and stone</h2>
<p>Mulch keeps roots cool, holds water and slows weeds. University guidance is a layer two to three inches deep, pulled back from trunks and stems.</p>
{ticks(["Pine bark, pine straw, melaleuca and eucalyptus mulch", "No cypress mulch: it can come from wild wetland trees", "Compost and garden soil blends", "Crushed shell, river rock and path gravel", "By the bag or in bulk, delivered and spread if you like"])}
{src(SRC_MULCH, SRC_MULCH4)}</div></div></section>
<section class="psec" id="wont"><div class="split flip"><div>{img("shade", "A shade garden of native ferns and coontie under live oaks")}</div><div><span class="tag">Our promise</span><h2>What we won't sell</h2>
<p>Some popular garden plants escape into wild land and crowd out what lives there. The University of Florida checks plants for that risk and publishes the results. If a plant is listed as invasive where we work, it is not on our benches, however well it sells. A few examples in Florida:</p>
<div class="pills">{''.join(f'<span class="pill">{esc(x)}</span>' for x in WONT)}</div>
<p style="margin-top:16px">For each one, we keep a native or well-behaved plant that does the same job.</p>
{src(SRC_INVASIVE, SRC_ASSESS)}</div></div></section>
<section class="sec"><h2>Right plant, right place</h2><p class="sub">The first rule of Florida-Friendly Landscaping, and of every region we will work in: match the plant to the spot, and it will need less water, less feeding and less fuss.</p>
{cards([("Sun and shade", "Six hours of sun is a different world from two. We ask before we suggest."), ("Wet and dry", "Plants are grouped by thirst, so nothing drowns and nothing parches."), ("Salt and wind", "Near the coast, we choose plants that take salt spray and stand up in storms."), ("Room to grow", "We plant for the size a tree will be in twenty years, clear of roofs and power lines.")])}
{src(SRC_FFL9, SRC_FFLHB)}</section>"""
    write(os.path.join(OUT, "plants", "index.html"), pg("Plants and trees | Rootward Gardens", "The Rootward plant list for Florida's Gulf coast: wind-firm trees, palms, native shrubs, grasses and wildflowers, color, fruit trees and herbs, soil and mulch, and the invasive plants we won't sell.", body, "/plants/"))


# ---------------------------------------------------------------- design
STYLES = [
    ("pollinator", "Butterfly and bird garden", "Host plants for caterpillars, nectar for adults, berries for birds, and layers from groundcover to canopy."),
    ("coastal", "Coastal garden", "Sea grape, saw palmetto, cabbage palms, muhly grass and dune sunflower, set in sand and shell."),
    ("frontyard", "Less-lawn front yard", "A smaller lawn, wider beds, a shade tree and a path to the door. Tidy edges keep it neighborly."),
    ("backyard", "Outdoor room", "A patio, a pergola, privacy planting and warm low lights for evenings."),
    ("edible", "Edible yard", "Fruit trees as the frame, herbs by the door, raised beds in the sun."),
    ("shade", "Shade garden", "Ferns, coontie, wild coffee and bromeliads under existing trees, with roots left undisturbed."),
    ("raingarden", "Rain garden", "A shallow planted basin that catches roof and driveway water and lets it soak in."),
]


def design():
    st = "".join(f'<div class="d">{img(i, t)}<div class="t"><h3>{esc(t)}</h3><p>{esc(p)}</p></div></div>' for i, t, p in STYLES)
    body = f"""<section class="hero"><div><span class="eyebrow">Full garden design</span><h1 class="sm">A plan for the whole yard, drawn with you</h1>
<p class="lede">We walk your yard, listen, measure and draw a full garden design: every bed, every plant, paths, water and light. You can have us build it, build it in stages, or take the plan and plant it yourself.</p>{PRE}</div>
{img("design", "A garden designer sketching a landscape plan with two homeowners at a table", True)}</section>
<section class="sec"><h2>How a design comes together</h2>
{steps([("Walk and listen", "We visit, look at sun, shade, soil, slopes and drainage, and ask how you want to use the yard."), ("Measure", "We map the house, trees, utilities, wet and dry spots and views worth keeping or hiding."), ("Concept", "A simple sketch of spaces and ideas to react to, before any detail."), ("Planting plan", "A scaled drawing with every plant named, counted and placed for its grown size."), ("Walk it through", "We go over the plan together, plant by plant, and change what does not feel right."), ("Build or take it home", "Our crews install it all at once or in stages. Or keep the plan and do it yourself.")])}</section>
<section class="sec split"><div>{img("plan", "A hand-drawn colored landscape plan with a scale ruler and pencils")}</div><div><h2>What you get</h2>
{ticks(["A scaled plan of your whole yard", "A plant list with names, sizes and counts", "Where each plant goes and how big it will grow", "An irrigation layout that waters beds by need", "Paths, patios, edging and lighting, where wanted", "A first-year care calendar written for your garden", "A written quote for the work before anything starts"])}
<p>For most home gardens our own designers draw the plan. Where a project calls for a licensed landscape architect, a licensed one will prepare and sign those drawings.</p></div></section>
<section class="sec"><div class="band"><div><h2>Try it yourself first</h2><p>Our free Home and Garden Designer lets you lay out your own yard with the plants and products we carry, see how big everything will grow and turn it in 3D. Bring your plan to us, or plant it yourself.</p><a class="btn" href="/designer/">Open the Home and Garden Designer</a></div><div class="ph"><img src="/designer/3d.webp" width="1440" height="900" alt="A front yard plan shown in 3D" loading="lazy"></div></div></section>
<section class="sec" id="styles"><h2>Gardens we love to design</h2><p class="sub">Most yards mix two or three of these.</p><div class="tiles">{st}</div></section>
<section class="sec split flip"><div>{img("frontyard", "A finished Florida-friendly front yard with native beds and a small lawn")}</div><div><h2>The nine principles we design by</h2>
<p>In Florida, we follow the University of Florida's nine Florida-Friendly Landscaping principles. In other regions we follow the same ideas with local plants and local rules.</p>
{ticks(["Right plant, right place", "Water efficiently", "Fertilize appropriately", "Mulch", "Attract wildlife", "Manage yard pests responsibly", "Recycle yard waste", "Reduce stormwater runoff", "Protect the waterfront"])}
<p>Florida law says a homeowners association may not prohibit Florida-friendly landscaping. Associations can still have a review process, so we draw plans that are neat and easy to approve, and help you present them.</p>
{src(SRC_FFL9, SRC_FFL, SRC_STAT185)}</div></section>
<section class="sec split"><div>{img("trees", "Young live oaks and magnolias in containers at a nursery")}</div><div><h2>Designed for storms and heat</h2>
<p>After ten hurricanes, University of Florida researchers ranked which trees stood and which fell. Live oak, southern magnolia, bald cypress and cabbage palm were among the most wind resistant. Trees planted in groups, with room for roots, did better than trees alone.</p>
<p>Shade matters too. Research summaries find that tree shade can cool the ground and walls beneath it by several degrees on hot days. We place trees where people sit and where the afternoon sun hits the house.</p>
{src(SRC_WIND, SRC_COOL)}</div></section>"""
    write(os.path.join(OUT, "design", "index.html"), pg("Full garden design | Rootward Gardens", "Full garden designs from Rootward Gardens: a measured plan for your whole yard with every plant named and placed, irrigation, paths and lighting, built by our crews or by you.", body, "/design/"))


# ---------------------------------------------------------------- landscaping
def tree_svg():
    return """<figure class="diagram" aria-label="How we plant a tree"><svg viewBox="0 0 1000 520" role="img">
<rect class="z" x="20" y="20" width="960" height="480" rx="22"/>
<path d="M40 300 H330 L380 420 H620 L670 300 H960" class="st"/>
<rect x="400" y="286" width="200" height="134" rx="18" class="k"/>
<path d="M500 286 V90" class="st" style="stroke-width:14"/>
<path d="M500 110c-90-10-150-50-150-50s20 90 150 90zM500 110c90-10 150-50 150-50s-20 90-150 90z" fill="var(--a)" opacity=".5"/>
<circle cx="500" cy="70" r="46" fill="var(--a)" opacity=".5"/>
<path d="M470 286 q30 -16 60 0" class="st"/>
<path d="M300 296 q60 -18 120 -6 M580 290 q60 -12 120 6" stroke="#b9853f" stroke-width="12" fill="none" stroke-linecap="round"/>
<path d="M440 286 V230 M560 286 V230" class="ln"/>
<text x="500" y="360" text-anchor="middle">Root ball</text><text class="m" x="500" y="382" text-anchor="middle">circling roots cut</text>
<text x="60" y="80">1. Top root at or just above ground</text><text class="m" x="60" y="102">never bury the root flare</text><path class="ln" d="M330 96 Q420 180 478 280"/>
<text x="700" y="80">2. Hole wide and shallow</text><text class="m" x="700" y="102">at least 1.5 times the root ball,</text><text class="m" x="700" y="122">no deeper than the ball</text><path class="ln" d="M760 132 Q720 240 660 310"/>
<text x="60" y="450">3. Mulch 2 to 3 inches, in a wide ring</text><text class="m" x="60" y="472">kept off the trunk and thin over the ball</text><path class="ln" d="M250 432 Q300 360 340 300"/>
<text x="640" y="450">4. Water the root ball often</text><text class="m" x="640" y="472">until roots grow out into the soil</text>
</svg><figcaption>Most young trees that fail were planted too deep, watered too little or hurt by mowers. We plant wide and shallow, keep the top root at the surface, backfill with the soil that came out of the hole, mulch in a ring and water on a schedule. Not to scale.</figcaption></figure>"""


CARE_SEASONS = [
    ("Spring", "Feed what needs it before the rains. Prune after bloom. Check irrigation and the rain sensor. Refresh mulch."),
    ("Summer", "Rainy season. In Manatee County, no nitrogen or phosphorus fertilizer from June 1 to September 30. Watch for fungus, thin for storms, turn irrigation down."),
    ("Fall", "Best planting season for trees and natives in Florida. Feed after October 1 if a soil test says so. Storm clean-up."),
    ("Winter", "Dry season. Water by need, protect tender plants on cold nights, prune deciduous trees, plan next year."),
]


def landscaping():
    body = f"""<section class="hero"><div><span class="eyebrow">Landscaping and installation</span><h1 class="sm">Planted right, by our own crews</h1>
<p class="lede">We install what we design and what we sell: beds, trees, palms, irrigation, paths, patios and lights. One team, one plan, one written quote before any work starts.</p>{PRE}</div>
{img("install", "A landscape crew planting a large live oak in the front yard of a Florida home", True)}</section>
<section class="sec"><h2>What we do</h2><div class="tiles">
<div class="d">{img("planting", "Two landscapers planting native shrubs and spreading pine straw")}<div class="t"><h3>Planting</h3><p>Beds prepared, plants set at the right depth and spacing, mulched and watered in.</p></div></div>
<div class="d">{img("install", "A crew lowering a large tree into a wide planting hole")}<div class="t"><h3>Trees and palms</h3><p>From small pots to large boxed trees set with our own equipment.</p></div></div>
<div class="d">{img("irrigation", "A technician installing drip irrigation around new shrubs")}<div class="t"><h3>Irrigation</h3><p>Drip lines for beds, repairs, smart controllers and working rain sensors.</p></div></div>
<div class="d">{img("hardscape", "A crew laying a curved paver and shell garden path")}<div class="t"><h3>Paths and patios</h3><p>Pavers, shell and gravel that let rain soak in where they can.</p></div></div>
<div class="d">{img("backyard", "A backyard garden at dusk with warm low-voltage path lights")}<div class="t"><h3>Garden lighting</h3><p>Low, warm, shielded light for paths and trees.</p></div></div>
<div class="d">{img("raingarden", "A rain garden swale with native iris and grasses")}<div class="t"><h3>Drainage and rain gardens</h3><p>Downspouts led to planted basins that soak up storms.</p></div></div>
</div></section>
<section class="sec"><h2>How we plant a tree</h2><p class="sub">We follow the University of Florida's planting specifications, on every tree, every time.</p>{tree_svg()}
<div style="margin-top:18px">{src(SRC_PLANTTREE, SRC_TREESPEC, SRC_IRRTREE)}</div></section>
<section class="sec split"><div>{img("irrigation", "Hands connecting a drip emitter line in a mulched bed")}</div><div><h2>Water used wisely</h2>
<p>The EPA's WaterSense program estimates that as much as half of the water used outdoors is wasted through evaporation, wind and runoff from poor watering. We design to stop that.</p>
{ticks(["Drip and micro-spray in beds, so water goes to roots", "Plants grouped by thirst, each group on its own zone", "A working rain shutoff on every automatic system, as Florida law requires", "Schedules set to local watering days and hours", "New plants watered by hand or by a temporary line until they root in"])}
{src(SRC_SENSE, SRC_RAINLAW, SRC_RAINSENSOR, SRC_WATER)}</div></section>
<section class="sec split flip"><div>{img("treecare", "A tree care specialist checking the root flare and mulch ring of a young tree")}</div><div><h2>Before we dig</h2>
<p>Every job starts with a free call to 811 so buried power, gas, water and cable lines are marked. In Florida, the law gives utilities two full business days to mark them before digging starts.</p>
{ticks(["Utility lines located before any digging", "Trees placed clear of roofs, pipes and power lines", "Existing tree roots protected during the work", "The site left clean every day"])}
{src(SRC_DIG)}</div></section>
<section class="sec" id="care"><h2>Garden care through the seasons</h2><p class="sub">A new garden needs the most help in its first year. After that, a few well-timed visits keep it healthy. This is our calendar for Florida's Gulf coast; each region gets its own.</p>
<div class="season">{''.join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in CARE_SEASONS)}</div>
<div style="margin-top:18px">{src(SRC_FERT, SRC_FERTCO)}</div></section>
<section class="sec split"><div>{img("care", "A gardener hand-pruning a shrub with a battery-powered trimmer beside them")}</div><div><h2>What a care visit covers</h2>
{ticks(["Hand weeding and mulch top-ups", "Pruning by plant, never shearing everything into balls", "Palm care without over-pruning", "Fertilizer only when a soil test or the plant says so", "Irrigation checks and seasonal schedule changes", "Scouting for pests and disease, with natural-first fixes", "Quiet, battery-powered tools wherever we can"])}
<p>Mowing a little less often can help too. A US Forest Service study found yards mowed every two weeks had more bees than yards mowed weekly.</p>
{src(SRC_MOW)}</div></section>
<section class="sec"><h2>Licenses and rules</h2><p class="sub">We will hold every license each trade needs where we work before we take a job: nursery registration to sell plants, the contractor licenses that irrigation and building work need, the state training and certificate to apply fertilizer, and a pest control license. We will list each one here as we earn it.</p></section>"""
    write(os.path.join(OUT, "landscaping", "index.html"), pg("Landscaping and installation | Rootward Gardens", "Rootward Gardens landscaping: planting, trees and palms, drip irrigation, paths and patios, lighting, rain gardens and seasonal garden care, by our own crews.", body, "/landscaping/"))


# ---------------------------------------------------------------- pest control
LADDER = [
    ("Look and name it", "We inspect, find the pest and find out why it is there. Many insects in a yard are harmless or helpful."),
    ("Remove the cause", "Fix the leak, seal the gap, move the wood pile, thin the plant, clear the standing water."),
    ("Block, trap and remove by hand", "Screens, door sweeps, copper mesh, sticky monitors, snap traps, a strong spray of water, pruning out the worst."),
    ("Bring in nature's helpers", "Ladybugs, lacewings, helpful nematodes and bacteria that affect only the pest."),
    ("Gentlest product that works", "Only if needed: soaps, plant oils, minerals and other natural or low-risk products, placed exactly where the pest is."),
]
PESTS = [
    ("Ants", "Find the trail and the nest, clean up what feeds them, seal entry points, then targeted bait where needed instead of spraying baseboards."),
    ("Roaches", "Dry out and seal up kitchens and baths, vacuum, monitor with sticky traps, then gel bait or boric acid in cracks, out of reach."),
    ("Mosquitoes", "Tip out standing water every week. For water that must stay, a natural soil bacteria (Bti) that kills the larvae. Fans on the porch. No yard fogging."),
    ("Fire ants", "Mound-by-mound treatment with baits made from natural soil microbes, not blanket poison over the lawn."),
    ("Whiteflies, aphids, scale and mealybugs", "A hard spray of water, pruning, helpful insects, then insecticidal soap or horticultural oil on the plant."),
    ("Caterpillars", "First we check whether it will become a butterfly you want. If not, hand-picking or Bt, a natural bacteria that affects only caterpillars."),
    ("Lawn pests", "Healthier turf first: right grass, right height, less water. Helpful nematodes for grubs and mole crickets."),
    ("Spiders and occasional invaders", "Seal, screen, reduce outdoor lights that draw insects, and vacuum. Most spiders are on your side."),
    ("Termites", "We inspect and prevent: keep wood off soil, fix moisture, keep mulch back from the wall. An active colony needs a licensed termite treatment, and we will say so plainly."),
    ("Bed bugs", "Heat, steam, laundering and mattress covers do most of the work. We will be honest about how much effort it takes."),
]


def pest():
    lad = "".join(f"<div><b>{esc(a)}</b><span>{esc(b)}</span></div>" for a, b in LADDER)
    body = f"""<section class="hero"><div><span class="eyebrow">Pest and rodent control</span><h1 class="sm">Natural-first pest care, yard and home</h1>
<p class="lede">Garden pests, household pests and rodents, in the yard and around the house, inside and out. We start by finding why the pest is there and fixing that. When something more is needed, we reach for natural and low-risk methods first, and we never use rodent poisons.</p>{PEST_PRE}</div>
{img("pest", "A pest care specialist inspecting the outside wall of a Florida home with a flashlight", True)}</section>
<section class="sec"><h2>Where we work</h2><div class="tiles">
<div class="d">{img("pestyard", "A ladybug and a lacewing on a garden shrub")}<div class="t"><h3>In the yard</h3><p>Plant pests, lawn pests, fire ants and mosquitoes, handled so bees, butterflies and birds stay safe.</p></div></div>
<div class="d">{img("pest", "A specialist checking the foundation of a home near a planting bed")}<div class="t"><h3>Around the house</h3><p>The outside shell: gaps, vents, door sweeps, screens, eaves and the strip of ground by the wall.</p></div></div>
<div class="d">{img("pestinside", "A specialist with a flashlight checking under a kitchen sink")}<div class="t"><h3>Inside</h3><p>Kitchens, baths, attics and garages: find it, dry it, seal it, monitor it.</p></div></div>
</div></section>
<section class="sec split"><div><h2>Our ladder: gentlest step first</h2><p style="color:var(--mut);font-size:18px">This is integrated pest management, the approach the EPA and university extension services recommend. We climb only as far as we need to.</p>
<div class="ladder">{lad}</div>
<div style="margin-top:18px">{src(SRC_IPM, SRC_NATMGMT)}</div></div>
<div>{img("pestyard", "Helpful insects on a healthy plant")}<div class="notice" style="margin-top:20px;max-width:none"><b>Natural does not mean harmless.</b> Soaps, oils and plant extracts are still pesticides. Some can burn leaves or hurt bees if used carelessly. We read and follow every label, use the smallest amount that works, and tell you exactly what we used and where.</div></div></section>
<section class="sec"><h2>What "natural" means here</h2>
{cards([("No rodent poisons", "We never set out rodenticide baits. Not in the yard, not in the attic."), ("No routine spraying", "We do not spray on a calendar. No pest found means nothing applied."), ("Natural and low-risk products", "When a product is needed: insecticidal soaps, horticultural and plant oils, natural soil bacteria such as Bt, helpful nematodes, boric acid and diatomaceous earth in cracks, and products on the EPA's minimum-risk list."), ("Bees and butterflies first", "Nothing applied to open flowers. Host plants for caterpillars are left alone."), ("Safe around kids and pets", "Baits and traps go where small hands and paws cannot reach."), ("Honest limits", "Some problems, such as an active termite colony, need treatments beyond natural methods. We will tell you, not pretend.")])}
<div style="margin-top:18px">{src(SRC_NATPEST, SRC_MINRISK)}</div></section>
<section class="sec"><h2>Common pests and how we handle them</h2><p class="sub">Starting on Florida's Gulf coast. Each region has its own list.</p>
<div class="plist">{''.join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in PESTS)}</div></section>
<section class="sec split flip" id="rodents"><div>{img("rodent", "Gloved hands sealing a gap around a pipe with copper mesh and sealant")}</div><div><span class="eyebrow">Rodent control</span><h2>Seal up, trap up, clean up</h2>
<p>Those are the three steps public health guidance gives for rats and mice, and they are ours. Poison is not on the list.</p>
{steps([("Inspect", "Roof to foundation: droppings, rub marks, gnawing, nests and every gap."), ("Seal up", "A mouse can squeeze through a hole the size of a nickel, a rat through one the size of a half dollar. We close them with metal mesh, sealant, flashing and door sweeps."), ("Trap up", "Snap traps set in the right places and checked on a schedule."), ("Clean up", "Droppings and nests removed safely, wet-cleaned and disinfected, never swept or vacuumed dry."), ("Keep them out", "Trim branches off the roof, pick up fallen fruit, store pet food and bird seed in sealed bins.")])}
{src(SRC_SEAL, SRC_CLEAN, SRC_UCRATS)}</div></section>
<section class="sec split"><div>{img("rodentyard", "A tidy side yard at dusk with a barn owl nest box on a pole")}</div><div><h2>Why no poison</h2>
<p>A poisoned rat does not die at once. It wanders, slow and easy to catch, and the poison passes to whatever eats it. Wildlife scientists have found these poisons widely in owls, hawks, eagles, foxes and bobcats. Pets can be exposed the same way.</p>
<p>Sealing and trapping also work better over time: poison kills the rats you have, but an open gap invites the next ones in. Where it makes sense, we add an owl box, as a helper, not a cure.</p>
{src(SRC_USGSROD, SRC_RAPTOR)}</div></section>
<section class="sec split flip"><div>{img("pestinside", "A specialist showing a homeowner a monitor trap under a kitchen sink")}</div><div><h2>What a visit looks like</h2>
{ticks(["A full inspection, inside and out, with photos", "A written report: what we found, why it is there, what we suggest", "A written quote before any work", "Work done by our own trained, licensed team", "A list of exactly what was used and where, every time", "A follow-up check, and a plan that keeps pests from coming back"])}</div></section>
<section class="sec"><h2>Licensed, as the law requires</h2><p class="sub">In Florida, anyone who does pest control for hire must hold a pest control license from the state Department of Agriculture and Consumer Services, with a certified operator in charge at each location and a state identification card for every specialist. That is true for natural products too. We are working toward ours and will post our license number here. In every other state we open in, we will hold that state's license first. You can check any company's license with the state.</p>
{src(SRC_FDACSPEST, SRC_CH482, SRC_FDACSCHECK)}</section>"""
    write(os.path.join(OUT, "pest-control", "index.html"), pg("Natural-first pest and rodent control | Rootward Gardens", "Rootward Gardens pest and rodent control for the yard and the home, inside and out: integrated pest management, sealing, trapping, helpful insects and natural low-risk products. No rodent poisons. Not offered until we are licensed.", body, "/pest-control/"))


# ---------------------------------------------------------------- how we work (the model)
def flow_svg():
    return """<figure class="diagram" aria-label="How Rootward Gardens works as one loop"><svg viewBox="0 0 1000 420" role="img">
<rect class="z" x="20" y="20" width="960" height="380" rx="22"/>
<rect class="k" x="400" y="150" width="200" height="120" rx="18"/><text x="500" y="204" text-anchor="middle">Garden center</text><text class="m" x="500" y="228" text-anchor="middle">plants, people, plans</text>
<rect class="k" x="60" y="60" width="210" height="90" rx="16"/><text x="165" y="102" text-anchor="middle">Grow and gather</text><text class="m" x="165" y="124" text-anchor="middle">our plants, trusted growers</text>
<rect class="k" x="730" y="60" width="210" height="90" rx="16"/><text x="835" y="102" text-anchor="middle">Design</text><text class="m" x="835" y="124" text-anchor="middle">a plan for each yard</text>
<rect class="k" x="730" y="270" width="210" height="90" rx="16"/><text x="835" y="312" text-anchor="middle">Plant and build</text><text class="m" x="835" y="334" text-anchor="middle">our own crews</text>
<rect class="k" x="60" y="270" width="210" height="90" rx="16"/><text x="165" y="312" text-anchor="middle">Care and pest watch</text><text class="m" x="165" y="334" text-anchor="middle">season after season</text>
<path class="ln" d="M270 105 Q340 120 400 170"/><path class="ln" d="M600 170 Q670 120 730 105"/><path class="ln" d="M835 150 V270"/><path class="ln" d="M730 315 Q670 300 600 250"/><path class="ln" d="M400 250 Q330 300 270 315"/><path class="ln" d="M165 270 V150"/>
</svg><figcaption>Everything runs through the garden center. Plants come in, plans are drawn there, crews load out from there, and what care visits teach us about which plants thrive comes back to the growers. Not to scale.</figcaption></figure>"""


BUYING = [
    "Quality first: well made, built to last and worth what it costs.",
    "Honest labels: what it is, where it came from and how to use it safely.",
    "Fair work: made by people who are paid and treated fairly, with no forced or child labor.",
    "Care for the land: grown and made with care for soil, water, wildlife and animals.",
    "Clean plants: grown by registered nurseries, inspected, and free of pests and disease.",
    "Never invasive: no plant listed as invasive where we sell it.",
    "Safe: meets every safety rule that applies, with the gentlest product that does the job.",
    "Repairable where it can be: parts we can replace instead of throwing the whole thing away.",
]


def how():
    body = f"""<section class="hero"><div><span class="eyebrow">How we work</span><h1 class="sm">One team for the whole garden</h1>
<p class="lede">Most yards are served by five companies that never talk: a nursery, a designer, an installer, a lawn crew and a pest company. Rootward is all five, working from one plan. Here is how it runs, how it keeps going and how we organize ourselves.</p>{PRE}</div>
{img("team", "A garden center team standing together among rows of plants", True)}</section>
<section class="sec"><h2>The loop</h2>{flow_svg()}</section>
<section class="sec"><h2>How it works for you</h2>
{steps([("Come in or call us out", "Visit the garden center, or ask for a walk of your yard."), ("One plan", "A design, a plant list and a written quote, from one team."), ("One crew", "The people who plant your garden know the plan and the plants."), ("One care calendar", "Watering, pruning, feeding and pest watch, all on one schedule."), ("One place to ask", "The same team answers, whatever the question.")])}</section>
<section class="sec split"><div><h2>How it keeps going</h2>
<p>Rootward pays its way with ordinary, honest work:</p>
{ticks(["Plants, trees, soil, mulch and pots sold at the garden center", "Garden designs", "Planting, irrigation and building work", "Delivery", "Seasonal garden care plans", "Pest and rodent care"])}
<p>Because one team does all of it, a plant that struggles is our problem, not someone else's. That gives us every reason to choose well, plant well and keep things alive. We publish no prices here yet; every job gets a written quote before work starts.</p></div>
{img("center", "A team member helping a customer at the garden center")}</section>
<section class="sec"><h2>How we organize ourselves</h2><p class="sub">Rootward is self-organized. There are no managers and no bosses. Work is shared out in open circles, and the people doing the work decide how it gets done.</p>
{cards([("Garden center circle", "Runs the benches, the bulk yard, the till and the classes."), ("Growing circle", "Propagates, pots up, scouts for pests and checks roots."), ("Design circle", "Walks yards, draws plans and writes plant lists."), ("Planting and build circle", "Plants, digs, lays paths and sets trees."), ("Water circle", "Designs, installs and tunes irrigation."), ("Tree care circle", "Plants, prunes and checks on trees and palms."), ("Garden care circle", "Looks after gardens through the seasons."), ("Pest and rodent care circle", "Inspects, seals, traps and treats, natural first."), ("Delivery circle", "Loads, drives and places every order.")])}
<p class="sub" style="margin-top:24px">Anyone can join a circle, pick up an open role or start something new. Teammates and customers rate the work, and nobody's pay hangs on one person's opinion. Our three tiers, Explorer, Builder and Guide, show experience, not rank: Guides teach, nobody gives orders. A few roles exist because the law requires them, such as the certified operator a pest control license needs. Those roles carry legal duties. They do not manage the team.</p>
<div class="btns"><a class="btn" href="/careers/">Join our team</a><a class="btn ghost" href="/fair-pay/">How our pay works</a></div></section>
<section class="sec" id="buying-standard"><h2>Our buying standard</h2><p class="sub">Besides the products we design and make ourselves, we buy from any reasonable, ethical maker or grower, big or small, whose goods are truly good. Every plant and product we carry has to meet the same standard.</p>
{ticks(BUYING, one=False)}
<p class="sub" style="margin-top:8px">If something we carry stops meeting this standard, we stop carrying it.</p></section>
<section class="sec split flip"><div>{img("workshop", "Neighbors learning to pot plants at a garden center class")}</div><div><h2>Starting in Bradenton, growing nationwide</h2>
<p>We start with one garden center in Bradenton, Florida, and the crews that work out of it. Then we open more, town by town, across the country. Every garden center gets its own plant list for its own climate, its own local licenses and its own team, with the same open plans behind it.</p>
<p>You do not have to wait for us. Everything we know is published, and anyone can open their own branch.</p><a class="btn ghost" href="/designs/">See the open designs</a></div></section>"""
    write(os.path.join(OUT, "how-we-work", "index.html"), pg("How we work | Rootward Gardens", "How Rootward Gardens works: one team for garden center, design, installation, care and pest control; how it keeps going; and how we organize ourselves with no managers.", body, "/how-we-work/"))


# ---------------------------------------------------------------- open designs
DESIGNS = [
    ("garden-center", "hero", "The garden center", "Site", [
        "A site of about two to five acres on a main road, with room for trucks to turn and load.",
        "Zones: entry and demo gardens, sun benches, shade house, tree and palm yard, growing and propagation, bulk yard, design studio, loading.",
        "Plants laid out by sun and water needs, not by alphabet, so one aisle fills one bed.",
        "Every plant tag shows sun, water, grown size, salt tolerance and whether it is native.",
        "Drip and micro-spray irrigation on benches, with captured rain where the site allows.",
        "Step-free paths wide enough for carts and wheelchairs, with shade and seating.",
        "Demo gardens at the entry that anyone can copy plant for plant."],
     "Plan: publish the full site plan, bench layout and irrigation drawings for the first garden center, then post water use and plant losses each season.",
     [SRC_NURSERY, SRC_FFLHB]),
    ("planting-spec", "install", "Tree and shrub planting spec", "Planting", [
        "Call 811 and wait for utility marks before digging.",
        "Find the topmost main root. It sits at or slightly above the finished ground level.",
        "Dig the hole at least one and a half times the width of the root ball, and no deeper than the ball.",
        "Remove the container, all straps and string. Cut or straighten circling roots.",
        "Backfill with the soil that came out of the hole. No amendments in the hole.",
        "Mulch two to three inches deep in a wide ring, thin over the root ball, none against the trunk.",
        "Stake only if the tree cannot stand on its own, and remove stakes within a year.",
        "Water the root ball on a set schedule until roots grow into the surrounding soil. In Florida trials this takes months for each inch of trunk thickness."],
     "Plan: tag every tree we plant, check it at one, three and twelve months, and publish survival numbers by species and size.",
     [SRC_PLANTTREE, SRC_TREESPEC, SRC_IRRTREE, SRC_DIG]),
    ("plant-lists", "natives", "Regional plant lists", "Plants", [
        "One list per region, starting with Florida's Gulf coast.",
        "Each plant: common and botanical name, native or not, sun, water, salt and wind tolerance, grown size, wildlife value.",
        "Natives first. Non-native plants only if assessed as not invasive in that region.",
        "A 'do not sell' list for each region, with a stand-in plant for each one.",
        "Trees ranked by how they held up in hurricane studies."],
     "Plan: publish each list as a simple table anyone can download, and update it every year from what our care crews see in real gardens.",
     [SRC_FFLGUIDE, SRC_ASSESS, SRC_WIND]),
    ("garden-plans", "plan", "Copy-ready garden plans", "Design", [
        "Seven starter plans: butterfly and bird garden, coastal garden, less-lawn front yard, outdoor room, edible yard, shade garden, rain garden.",
        "Each plan: a scaled drawing, a plant list with counts, spacing, and a first-year care calendar.",
        "Sized for common lots, and written so the plants can be swapped for another region's.",
        "Built on the nine Florida-Friendly Landscaping principles.",
        "Each one planted as a demo garden at the garden center."],
     "Plan: draw and plant the first seven, photograph them every season, and publish the drawings and plant lists here.",
     [SRC_FFL9, SRC_FFLGUIDE, SRC_BIRDS]),
    ("irrigation", "irrigation", "Water-wise irrigation spec", "Water", [
        "Beds on drip or micro-spray. Lawn, where kept, on its own zones.",
        "Plants grouped by water need; one group per zone.",
        "A working rain shutoff device on every automatic system.",
        "Controller schedules set to local watering days and seasonal need.",
        "New plantings on a temporary establishment schedule, then stepped down.",
        "A yearly check: leaks, clogged emitters, sensor test, schedule review."],
     "Plan: meter water on our first installs for a year and publish use against a typical sprinkler-only yard.",
     [SRC_SENSE, SRC_RAINLAW, SRC_WATER]),
    ("pest-care", "pest", "Natural-first pest care protocol", "Pest care", [
        "Inspect and identify before anything else. No pest found means nothing applied.",
        "Fix causes first: moisture, food, shelter and entry points.",
        "Physical controls next: sealing, screens, traps, hand removal, water sprays.",
        "Then living controls: helpful insects, nematodes and bacteria that target the pest.",
        "Products last, and only natural or low-risk ones, spot-applied, never to open flowers.",
        "Every visit ends with a written record of what was found, done and used.",
        "Work only under the pest control license each state requires."],
     "Plan: publish the full protocol by pest, with photos, and track call-backs so we know what truly works.",
     [SRC_IPM, SRC_NATPEST, SRC_MINRISK, SRC_FDACSPEST]),
    ("rodent-care", "rodent", "Poison-free rodent protocol", "Rodents", [
        "Full inspection, roof to foundation, with a photo of every gap.",
        "Seal every opening larger than a pencil's width with metal mesh, sealant, flashing or door sweeps.",
        "Snap traps only, placed along walls and runways, checked on a schedule.",
        "No rodenticide baits, indoors or out. No glue boards.",
        "Clean-up by wet method with disinfectant, never dry sweeping.",
        "Yard changes: branches off the roof, fruit picked up, feed in sealed bins.",
        "A follow-up visit to confirm no new signs."],
     "Plan: record catches, sealed points and re-visits for every home, and publish how often sealing alone ends the problem.",
     [SRC_SEAL, SRC_CLEAN, SRC_UCRATS, SRC_USGSROD]),
    ("care-calendar", "care", "Garden care calendar", "Care", [
        "A month-by-month list for each region: planting, pruning, feeding, watering and pest watch.",
        "Fertilizer only on a soil test or clear plant need, and never in local blackout months.",
        "Pruning rules by plant type, including what not to cut on palms.",
        "Storm season checks for trees before the season starts.",
        "Mulch depth checks and top-ups."],
     "Plan: publish the Gulf coast calendar first, then one for each new region.",
     [SRC_FFL9, SRC_FERT, SRC_MULCH]),
]


def designs():
    jump = "".join(f'<a href="#{k}">{esc(t)}</a>' for k, _, t, _, _, _, _ in DESIGNS)
    parts = []
    for n, (k, im, title, who, specs, test, links) in enumerate(DESIGNS):
        flip = " flip" if n % 2 else ""
        extra = center_svg() if k == "garden-center" else tree_svg() if k == "planting-spec" else ""
        parts.append(f"""<section class="dz" id="{k}"><div class="split{flip}"><div>{img(im, title)}</div><div><span class="tag">{esc(who)}</span><h2>{esc(title)}</h2>
{ticks(specs)}<p>{esc(test)}</p>{src(*links)}</div></div>{('<div style="margin-top:28px">' + extra + '</div>') if extra else ''}</section>""")
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Open designs</span><h1 class="sm">Every plan, in the open</h1>
<p class="lede">These are the plans we are working on: the garden center, how we plant, our plant lists, copy-ready garden plans, irrigation, pest and rodent care, and the care calendar. They are written so a gardener, a crew or a neighbor anywhere can use them. They are public domain: no license, no permission, no fee.</p>
<p class="notice"><b>Plans, not a finished garden center.</b> Nothing here has been built yet. Anyone doing this work must follow the rules and hold the licenses that apply where they are.</p>
<div class="jump">{jump}</div></div></section>
{''.join(parts)}
<section class="sec"><h2>Build on it</h2><p class="sub">Drawings, plant tables and results will be posted here as each plan matures. Use them, change them and share what you learn. Our designs and summaries are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>).</p><a class="btn" href="/research/">See the research</a></section>"""
    write(os.path.join(OUT, "designs", "index.html"), pg("Open designs | Rootward Gardens", "Rootward Gardens' open plans: the garden center, tree planting spec, regional plant lists, copy-ready garden plans, water-wise irrigation, natural-first pest care, poison-free rodent control and the care calendar. Public domain.", body, "/designs/"))


# ---------------------------------------------------------------- our products (garden line) and the designer
def products():
    man = _json.load(open(os.path.join(OUT, "models", "models.json")))
    body = PM.models_body(man, "garden", "Every pot, planter, raised bed and garden piece we make, as a turnable 3D model and a CAD drawing with a cut list. Download them, change them, build your own. They also load straight into the Home and Garden Designer.",
                          '<p><a class="btn" href="/designer/">Try them in the Home and Garden Designer</a></p>')
    body = '<section class="sec" style="border-top:0;padding-top:24px">' + body + "</section>"
    write(os.path.join(OUT, "models", "index.html"), pg("Our products: 3D models and CAD drawings | Rootward Gardens",
          "Rootward Gardens' own pots, planters, raised beds and garden goods as open 3D models and CAD drawings. Public domain.", body, "/models/"))


DL = [("linux", "home-and-garden-designer-linux-x86_64.tar.gz", ".tar.gz, 64-bit"),
      ("win", "home-and-garden-designer-windows-x64.zip", ".zip, 64-bit"),
      ("mac", "home-and-garden-designer-mac.zip", ".zip, universal")]

DL_JS = """<script>(()=>{const ua=navigator.userAgent,box=document.getElementById('dl-main');if(!box)return;
const k=/Windows/.test(ua)?'win':/Macintosh|Mac OS/.test(ua)?'mac':/Android|iPhone|iPad/.test(ua)?'phone':/Linux|X11|CrOS/.test(ua)?'linux':'';
const a=box.querySelector('a[data-k="'+k+'"]');
if(a){a.classList.remove('ghost');a.textContent='Download for this computer';box.prepend(a);}
else{const p=document.createElement('p');p.className='notice';p.textContent=k==='phone'?'On a phone or tablet, use the designer right in your browser.':'A download for this computer is coming soon. The designer works in your browser today.';box.prepend(p);}})();</script>"""


def designer():
    have = [(k, f, t) for k, f, t in DL if os.path.exists(os.path.join(OUT, "designer", "downloads", f))]
    links = "".join(f'<a class="btn ghost" data-k="{k}" href="/designer/downloads/{f}" download>Download ({t})</a>' for k, f, t in have)
    feats = [
        ("Only what we carry", "Every plant, ground cover, pot, bed and piece of furniture in it is something we grow, make or carry. Nothing to fall in love with that you cannot get."),
        ("Real sizes, now and later", "See each plant on planting day, in three years and fully grown, so nothing ends up crowded against the house."),
        ("Checks in plain English", "It tells you when plants will crowd, when a sun lover sits in shade, when a big tree is too close to the house, and what is not safe for pets."),
        ("Walk around it in 3D", "Turn the whole plan in 3D. Our own products show up from their real 3D models."),
        ("Yard, garden or home", "Plan a front yard, a backyard, a balcony or a living room full of houseplants."),
        ("Your list, ready", "A plant and product list with counts and mulch and sod amounts. No prices; every job gets a written quote."),
    ]
    body = f"""<section class="hero"><div><span class="eyebrow">Home and Garden Designer</span><h1 class="sm">Plan it before you plant it.</h1>
<p class="lede">Lay out your yard, garden or home with only the plants and products we grow, make and carry. See every plant at its real size, now and fully grown, then turn the whole plan in 3D.</p>
<div class="btns"><a class="btn" href="/designer/app/">Open the designer</a><a class="btn ghost" href="#download">Download it</a></div>
<p class="notice" style="margin-top:22px"><b>Free and open source.</b> Your plan stays on your device. Nothing is sent anywhere.</p></div>
<div class="ph"><img src="/designer/plan.webp" width="1440" height="900" alt="The designer showing a Florida-friendly front yard plan with palms, a magnolia, flower beds, a shell path and a driveway" fetchpriority="high"></div></section>
<section class="sec"><h2>What it does</h2>{cards(feats)}</section>
<section class="sec split flip"><div><div class="ph"><img src="/designer/3d.webp" width="1440" height="900" alt="The same front yard shown in 3D with the house, palms, flower beds and lawn" loading="lazy"></div></div><div><h2>See it in 3D</h2>
<p>Switch to 3D to turn the plan and look at it from any side. Plants grow when you move from planting day to fully grown, and our own pots, planters, beds and furniture appear from the same 3D models we publish.</p>
<a class="btn ghost" href="/models/">See our products</a></div></section>
<section class="sec" id="download"><h2>Download</h2><p class="sub">The same designer runs on your computer, even offline. It checks our site for new plants and products when it can.</p>
<div class="btns" id="dl-main">{links}<a class="btn ghost" href="/designer/app/">Open it in your browser</a></div>{DL_JS}</section>
<section class="sec"><h2>Open source</h2><p class="sub">The designer is written in Rust and released into the public domain. The plant list it uses is a plain file anyone can read, and every product model is free to download.</p>
<div class="btns"><a class="btn ghost" href="/designer/catalog.json">The catalog file</a><a class="btn ghost" href="/models/models.json">The product list</a></div></section>"""
    write(os.path.join(OUT, "designer", "index.html"), pg("Home and Garden Designer | Rootward Gardens",
          "Plan your yard, garden or home with only the plants and products we carry. Real plant sizes now and fully grown, plain-English checks, a 3D view and a shopping list. Free and open source.", body, "/designer/"))


# ---------------------------------------------------------------- shared pages
ALLP = ["/", "/garden-center/", "/plants/", "/design/", "/landscaping/", "/pest-control/", "/how-we-work/", "/designer/", "/models/", "/designs/", "/fair-pay/", "/careers/", "/privacy/"]


def shared():
    write(os.path.join(OUT, "fair-pay", "index.html"), pg("Fair pay and Bitcoin bonuses | Rootward Gardens", "How Rootward Gardens pays its team: part-time roles, $100 an hour with taxes included, daily Bitcoin bonuses, no tipping, and plain-language Bitcoin education.", fair_pay(S), "/fair-pay/"))
    write(os.path.join(OUT, "careers", "index.html"), pg("Careers | Rootward Gardens", "Careers at Rootward Gardens. We're looking for people to join our team.", careers(S), "/careers/"))
    write(os.path.join(OUT, "careers", "careers.js"), CAREERS_JS)
    open(os.path.join(OUT, "careers", "index.html"), "a").write('<script src="careers.js" defer></script>\n')
    priv = """<section class="priv"><h1 class="sm">Privacy</h1><p>Rootward Gardens keeps this site simple. We use no cookies, no ads and no tracking scripts, and we never sell information.</p>
<h2>Visitor count</h2><p>The home page shows a simple visitor count. It stores a running total and a number in your own browser, nothing about who you are.</p>
<h2>What you send us</h2><p>If you write to us about joining our team, we keep only what you write, and use it only to reply.</p>
<h2>Sign-in</h2><p>There is no sign-in on this site. If we ever add one, it will use BioLock only, with no passwords.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></section>"""
    write(os.path.join(OUT, "privacy", "index.html"), pg("Privacy | Rootward Gardens", "How Rootward Gardens handles privacy.", priv, "/privacy/"))
    nf = '<section class="hero" style="grid-template-columns:1fr"><div><h1 class="sm">Page not found</h1><p class="lede">That page doesn’t exist.</p><a class="btn" href="/">Go home</a></div></section>'
    write(os.path.join(OUT, "404.html"), pg("Not found | Rootward Gardens", S["desc"], nf, "/404"))
    write(os.path.join(OUT, "robots.txt"), f"User-agent: *\nAllow: /\n")


if __name__ == "__main__":
    home(); center(); plants(); design(); landscaping(); pest(); how(); designs(); products(); designer(); shared()
    print("built", D)
    import subprocess as _sp, sys as _sys, pathlib as _pl
    _sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
