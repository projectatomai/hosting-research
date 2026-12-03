"""Builds full sites for clearmeadow.ai, evenharbor.ai and carryspan.ai.
Edit SITES below, run `python3 tools/sites-gen/build.py`, push main (Pages atom-domain-sites deploys).
Images live in domain-sites/<domain>/img/*.webp (made by tools/sites-gen/gen.py, gpt-image-2.6)."""
import os, json, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clearmeadow_prevention  # noqa: E402
import clearmeadow_mind  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "domain-sites")

CSS = """*{box-sizing:border-box}:root{--bg:%(bg)s;--fg:%(fg)s;--mut:%(mut)s;--card:%(card)s;--line:%(line)s;--a:%(a)s;--aT:%(aT)s;--soft:%(soft)s}
@media (prefers-color-scheme:dark){:root{--bg:%(dbg)s;--fg:%(dfg)s;--mut:%(dmut)s;--card:%(dcard)s;--line:%(dline)s;--a:%(da)s;--aT:%(daT)s;--soft:%(dsoft)s}}
html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
img{max-width:100%%;height:auto;display:block}.wrap{max-width:1120px;margin:0 auto;padding:0 20px}a{color:inherit}
header{display:flex;align-items:center;justify-content:space-between;padding:22px 0;gap:16px;flex-wrap:wrap}
.brand{font-weight:800;font-size:21px;letter-spacing:-.02em;color:var(--fg);text-decoration:none;display:flex;align-items:center;gap:10px}.brand svg{width:34px;height:34px}
nav{display:flex;gap:20px;flex-wrap:wrap}nav a{color:var(--mut);text-decoration:none;font-size:15px}nav a:hover{color:var(--fg)}
.hero{display:grid;grid-template-columns:1fr 1.15fr;gap:36px;align-items:center;padding:40px 0 60px}
.eyebrow{display:inline-block;font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.12em;color:var(--a);margin:0 0 14px}
h1{font-size:clamp(40px,6.2vw,72px);line-height:1.02;margin:0 0 20px;letter-spacing:-.04em}
.lede{font-size:20px;color:var(--mut);max-width:560px;margin:0 0 28px}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn{display:inline-block;padding:13px 24px;border-radius:999px;background:var(--a);color:var(--aT);text-decoration:none;font-weight:600}.btn.ghost{background:transparent;color:var(--fg);border:1.5px solid var(--line)}
.ph{border-radius:28px;overflow:hidden;background:var(--soft)}.ph img{width:100%%;aspect-ratio:3/2;object-fit:cover}
h2{font-size:clamp(30px,4.2vw,44px);letter-spacing:-.03em;line-height:1.08;margin:0 0 12px}
.sec{padding:64px 0;border-top:1px solid var(--line)}p.sub{color:var(--mut);max-width:660px;margin:0 0 32px;font-size:18px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:center}.split.flip>div:first-child{order:2}.split p{color:var(--mut);font-size:18px;margin:0 0 16px}
.pills{display:flex;flex-wrap:wrap;gap:10px;margin-top:8px}.pill{padding:8px 16px;border-radius:999px;background:var(--soft);font-size:15px;font-weight:600}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.d{background:var(--card);border:1px solid var(--line);border-radius:22px;overflow:hidden}.d .ph{border-radius:0}.d div.t{padding:18px 20px 22px}.d h3{margin:0 0 6px;font-size:20px}.d p{margin:0;color:var(--mut);font-size:16px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px}.card h3{font-size:19px;margin:0 0 6px}.card p{margin:0;color:var(--mut)}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}
.step{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px;position:relative}.step:before{counter-increment:s;content:counter(s);display:inline-grid;place-items:center;width:34px;height:34px;border-radius:50%%;background:var(--a);color:var(--aT);font-weight:700;margin-bottom:10px}
.step h3{margin:0 0 6px;font-size:19px}.step p{margin:0;color:var(--mut)}
.band{background:var(--a);color:var(--aT);border-radius:28px;padding:44px;display:grid;grid-template-columns:1.2fr 1fr;gap:32px;align-items:center}
.band h2{color:var(--aT)}.band p{opacity:.92;margin:0 0 14px;font-size:18px}.band .ph{background:transparent}
.quote{font-size:clamp(22px,3vw,30px);line-height:1.35;letter-spacing:-.01em;max-width:820px;margin:0}
.note{color:var(--mut);font-size:15px;padding:28px 0 44px}
footer{border-top:1px solid var(--line);padding:24px 0 40px;color:var(--mut);font-size:14px}
section.priv{padding:40px 0 56px;max-width:720px}section.priv h2{font-size:24px;margin-top:28px}
@media (max-width:900px){.tiles{grid-template-columns:repeat(2,1fr)}}
@media (max-width:820px){.hero,.split,.band{grid-template-columns:1fr}.split.flip>div:first-child{order:0}.hero{padding:16px 0 44px}.band{padding:30px 24px}nav{gap:14px}}
@media (max-width:520px){.tiles{grid-template-columns:1fr}}"""

def esc(s): return html.escape(s, quote=True)

def img(site, name, alt, w=840, h=560, prio=False):
    return f'<div class="ph"><img src="/img/{name}.webp" width="{w}" height="{h}" alt="{esc(alt)}"{" fetchpriority=\"high\"" if prio else " loading=\"lazy\""}></div>'

def page(s, title, desc, body, path="/"):
    d = s["domain"]
    care_style = '<link rel="stylesheet" href="/img/care-gallery.css">' if d == "clearmeadow.ai" and path == "/" else ""
    icon_uri = "data:image/svg+xml," + s["icon"].replace("<", "%3C").replace(">", "%3E").replace("#", "%23").replace('"', "'")
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta property="og:type" content="website"><meta property="og:site_name" content="{esc(s['name'])}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="https://{d}{path}"><meta property="og:image" content="https://{d}/img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{s['c']['bg']}"><link rel="icon" href="{icon_uri}">
<style>{CSS % s['c']}</style>{care_style}</head><body><div class="wrap">
<header><a class="brand" href="/">{s['icon'].replace('<svg ', '<svg aria-hidden="true" ', 1)}{esc(s['name'])}</a><nav>{''.join(f'<a href="/#{a}">{esc(t)}</a>' for a, t in s['nav'])}</nav></header>
{body}
<footer>{esc(s['name'])} <span aria-hidden="true">·</span> {s.get('foot', '')}<a href="/careers/">Careers</a></footer>
</div></body></html>"""

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(text)

def build(s):
    out = os.path.join(ROOT, s["domain"])
    write(os.path.join(out, "index.html"), page(s, s["title"], s["desc"], s["body"](s)))
    priv = f"""<section class="priv"><h1>Privacy</h1><p class="lede">This website has no accounts, no forms, no cookies and no tracking. We don't collect personal information when you visit.</p>
<h2>Where we host</h2><p>This site is hosted on Cloudflare, which processes basic request data (such as IP addresses) to deliver pages and keep the site secure.</p><p><a href="/">Back home</a></p></section>"""
    write(os.path.join(out, "privacy", "index.html"), page(s, f"Privacy | {s['name']}", f"How {s['name']} handles privacy.", priv, "/privacy/"))
    nf = '<section class="priv"><h1>Page not found</h1><p class="lede">That page isn\'t here. <a href="/">Go home</a>.</p></section>'
    write(os.path.join(out, "404.html"), page(s, f"Not found | {s['name']}", s["desc"], nf, "/404"))
    extra = []
    if s.get("pages"):
        s["_out"] = out
        extra = s["pages"](s, page, write, os.path.join)
    write(os.path.join(out, "robots.txt"), f"User-agent: *\nAllow: /\n")
    urls = ["/"] + extra + ["/privacy/"]
    for slug, t, dsc, fn in s.get("extra", []):
        write(os.path.join(out, slug, "index.html"), page(s, t, dsc, fn(s), f"/{slug}/"))
    print("built", s["domain"])

# ---------------------------------------------------------------- Clearmeadow
def clearmeadow_body(s):
    return f"""<section class="hero"><div><p class="eyebrow">Non-emergency clinic · Opening first in Seattle</p><h1>A clinic open to everyone.</h1>
<p class="lede">Clearmeadow is a non-emergency clinic open to all, opening first in Seattle, Washington. Everyone is welcome. Each visit has a small fee, which pays our team. A small, steady team looks after your whole self, body, mind, sleep, food and movement, and puts prevention first, so small problems never get the chance to grow.</p>
<div class="btns"><a class="btn" href="/prevention/">Free preventive care guides</a><a class="btn ghost" href="#care">The care we'll offer</a></div></div>
{img(s,'hero','A doctor sitting at eye level with an older patient in a calm, sunlit clinic room, both smiling', prio=True)}</section>

<section class="sec" id="why"><div class="split"><div><h2>Why we're building it</h2>
<p>Too many people put off seeing a doctor. Maybe the wait is long, the visit is rushed, or the bill is a worry. Small problems grow into big ones that way.</p>
<p>We want a clinic you'd actually go to: close to home, easy to walk into, with a small, simple fee per visit and enough time that you leave understanding your own health.</p>
<div class="pills"><span class="pill">Whole-person care</span><span class="pill">Prevention first</span><span class="pill">Longer visits</span><span class="pill">The same team each time</span><span class="pill">Open to everyone</span><span class="pill">A small fee per visit</span><span class="pill">Non-emergency care</span><span class="pill">Plain answers</span></div></div>
{img(s,'waiting','A bright, quiet clinic waiting room with wood benches, plants and soft daylight')}</div></section>

<section class="sec" id="prevention"><h2>Prevention comes first</h2><p class="sub">Most heart disease, type 2 diabetes and many cancers can be prevented or caught early. We've gathered the best public guidance into free, plain-language guides that anyone can read, print and share.</p>
<div class="cards">{''.join(f'<a class="card" href="/prevention/{t[0]}/" style="text-decoration:none"><h3>{t[1]}</h3><p>{t[2]}</p></a>' for t in clearmeadow_prevention.TOPICS)}</div>
<div class="btns" style="margin-top:22px"><a class="btn" href="/prevention/">See every guide</a><a class="btn ghost" href="/research/">The research</a></div></section>
<section class="sec" id="mental-health"><h2>Mental health awareness</h2><p class="sub">Mental health is health. We explain depression, anxiety, bipolar disorder, schizophrenia, PTSD and more in plain words: what each really is, signs to watch for, myths and stigma, and the latest research, all sourced.</p><p class="sub">Clearmeadow does not recommend medications. Our partner <a href="https://cypressinbloom.com/">Cypress in Bloom</a> operates separately from Clearmeadow’s care.</p>
<div class="cards">{''.join(f'<a class="card" href="/mental-health/{t["slug"]}/" style="text-decoration:none"><h3>{t["title"]}</h3><p>{t["card"]}</p></a>' for t in clearmeadow_mind.TOPICS)}</div>
<div class="btns" style="margin-top:22px"><a class="btn" href="/mental-health/">Mental health awareness</a><a class="btn ghost" href="/mental-health/suicide-prevention/">Suicide prevention resources</a></div></section>

<section class="sec" id="one-roof"><h2>Everything under one roof</h2><p class="sub">One visit, one place, one team. Checkups, your mind, your eyes and your workouts all happen in the same building, so nothing falls through the cracks.</p>
<div class="cards">
<a class="card" href="#care" style="text-decoration:none"><h3>Checkups and everyday care &rarr;</h3><p>Prevention, screenings, family care and ongoing conditions.</p></a>
<a class="card" href="/mental-health/" style="text-decoration:none"><h3>Mental health awareness &rarr;</h3><p>Talk openly, learn the signs, and get help finding licensed care.</p></a>
<a class="card" href="/eye-care/" style="text-decoration:none"><h3>Eye care &rarr;</h3><p>Vision checks and the daily habits research links to healthier eyes.</p></a>
<a class="card" href="#workout" style="text-decoration:none"><h3>The gym &rarr;</h3><p>A workout space right down the hall, open to patients and the public.</p></a>
</div></section>

<section class="sec" id="eyes"><div class="split"><div><h2>Holistic eye care</h2>
<p>Your eyes are part of your whole health. At Clearmeadow, vision checks are part of a regular visit, and we talk through the everyday habits research links to healthier, more comfortable eyes: time outdoors, screen breaks, food, sleep, sun protection and not smoking.</p>
<p>Many eye diseases, like glaucoma, cause no symptoms early. We make sure you keep up with regular eye exams and connect you with an eye doctor whenever you need glasses, a prescription or treatment.</p>
<div class="btns" style="margin-top:18px"><a class="btn" href="/eye-care/">Eye care guide</a></div></div>
{img(s,'eyes-outdoors','A sunny park path lined with trees, with a child’s bike resting on the grass')}</div></section>

<section class="sec" id="visit"><h2>How a visit works</h2><p class="sub">We're designing every visit around a simple idea: you should feel heard, and you should leave with a plan you understand.</p>
<div class="steps"><div class="step"><h3>Walk in or book ahead</h3><p>A friendly front desk, short waits and a clinic close to where you live and work.</p></div>
<div class="step"><h3>Talk it through</h3><p>A real conversation with your nurse and doctor about how you're doing, at home, at work and in between.</p></div>
<div class="step"><h3>Get checked</h3><p>Exams, basic lab tests and screenings done right there when we can, so you aren't sent all over town.</p></div>
<div class="step"><h3>Leave with a plan</h3><p>Clear next steps in plain words, written down for you, and a team that checks in on how it's going.</p></div></div></section>

<section class="sec" id="care"><h2>The care we'll offer</h2><p class="sub">Everyday care for the whole family, in one familiar place.</p>
<section class="workout-gallery" id="workout" aria-labelledby="workout-title"><p class="eyebrow">Facility concept / Not open yet</p><h3 id="workout-title">A workout space, open to the public</h3><p class="sub">Movement is one of the best kinds of prevention, so every Clearmeadow clinic will have its own workout space on site. It's open to everyone, not just patients, for a small fee per visit, paid in cash, Bitcoin or gold. We'll share fees once they're set.</p>
<figure class="gym-wide"><div class="ph"><img src="/img/gym-wide.webp" width="1440" height="960" alt="Planned gym with treadmills, a recumbent bike, strength equipment and a wide central aisle" loading="lazy" decoding="async"></div><figcaption>Concept render · Cardio and main workout floor</figcaption></figure>
<div class="gym-details"><figure><div class="ph"><img src="/img/gym-strength.webp" width="900" height="600" alt="Dumbbell rack, adjustable bench and cable station by large windows" loading="lazy" decoding="async"></div><figcaption>Concept render · Strength area</figcaption></figure><figure><div class="ph"><img src="/img/gym-mobility.webp" width="900" height="600" alt="Open studio with exercise mats, a chair and a wall-mounted balance rail" loading="lazy" decoding="async"></div><figcaption>Concept render · Stretch and mobility studio</figcaption></figure></div>
<div class="cards"><div class="card"><h3>Open to everyone</h3><p>Walk in, whether or not you're a patient. No membership and no contract.</p></div>
<div class="card"><h3>Pay per visit</h3><p>A small fee each time you come, in cash, Bitcoin or gold. Nothing else.</p></div>
<div class="card"><h3>Part of your care</h3><p>Your care team can build movement into your plan, right down the hall.</p></div></div></section>
<h3 class="care-services-title">Inside planned clinic care</h3>
<div class="tiles">
<div class="d">{img(s,'checkup','A nurse checking a man’s blood pressure in a bright exam room')}<div class="t"><h3>Checkups and screenings</h3><p>Yearly checkups, blood pressure, vision, cholesterol and the routine screenings that catch problems early.</p></div></div>
<div class="d">{img(s,'family','A pediatric nurse listening to a young child’s heartbeat while the parent holds the child')}<div class="t"><h3>Kids and families</h3><p>Well-child visits, school and sports physicals, and a calm place for little ones.</p></div></div>
<div class="d">{img(s,'ongoing','A doctor and a middle-aged woman reviewing a simple food and activity plan on paper at a table')}<div class="t"><h3>Ongoing conditions</h3><p>Steady help with diabetes, high blood pressure, asthma and other long-term conditions.</p></div></div>
<div class="d">{img(s,'talk','Two people talking quietly in comfortable chairs in a softly lit counseling room')}<div class="t"><h3>Mind and mood</h3><p>Someone to talk to about stress, sleep, worry and low mood, and help finding licensed mental health care when you need it. We share awareness; we don't diagnose or treat mental illness. <a href="/mental-health/">Mental health awareness &rarr;</a></p></div></div>
<div class="d">{img(s,'eyes-desk','A tidy desk by a window with a monitor at eye level, a separate keyboard and a plant')}<div class="t"><h3>Eye care</h3><p>Vision checks, screen and outdoor habits, and a link to an eye doctor when you need glasses or treatment.</p></div></div>
<div class="d">{img(s,'women','A woman doctor talking warmly with a young woman patient in a clinic room')}<div class="t"><h3>Women's health</h3><p>Routine women's care, prenatal check-ins and honest answers to the questions people often save up.</p></div></div>
<div class="d">{img(s,'lab','A clean small clinic lab counter with a microscope, sample rack and daylight')}<div class="t"><h3>Labs on site</h3><p>Simple tests done during your visit, so results come back fast and you aren't sent somewhere else.</p></div></div>
</div>
<div class="care-consult"><figure><div class="ph"><img src="/img/care-consult.webp" width="900" height="600" alt="Private consultation room with a desk, two chairs and an exam bench" loading="lazy" decoding="async"></div><figcaption>Concept render · Consultation room</figcaption></figure><div><p class="eyebrow">A place to talk</p><h3>Room for a real conversation.</h3><p>A private space to talk through what brought you in and what to do next.</p></div></div>
</section>

<section class="sec" id="team"><div class="split flip"><div><h2>A team you know by name</h2>
<p>We'll keep our clinics small on purpose. You'll see the same licensed doctors and nurses, who will remember your story and your family.</p>
<p>Our team will also help with the things around care that matter just as much: getting your medicines, finding a specialist, and following up after a hospital stay.</p>
<p>We're looking for people with a lot of knowledge about health, especially preventive health. You don't need a PhD. <a href="/careers/">Join our team</a>.</p></div>
{img(s,'team','A small group of doctors and nurses in a clinic hallway, relaxed and talking together')}</div></section>

<section class="sec"><div class="band"><div><h2>Opening first in Seattle</h2><p>Our first clinic will open in Seattle, on an ordinary street: next to the library, the grocery store and the bus stop, with hours that fit around a working day.</p><p>Every clinic is meant to feel like part of the neighborhood, not a place you have to brace yourself for.</p></div>
{img(s,'street','A small, welcoming neighborhood clinic storefront with large windows and green plants on a tree-lined street')}</div></section>

<section class="sec" id="guides"><h2>Health guides</h2><p class="sub">Plain, sourced answers to questions people often feel awkward asking.</p><div class="cards">
<a class="card" href="/cannabis/" style="text-decoration:none"><h3>Using cannabis more safely &rarr;</h3><p>Why to skip smoking, what to choose instead, and how to keep kids safe.</p></a></div></section>

<section class="sec" id="promise"><h2>What we promise</h2><div class="cards">
<div class="card"><h3>Time to listen</h3><p>Visits long enough to understand the whole picture.</p></div>
<div class="card"><h3>Respect for everyone</h3><p>Everyone is welcome, whoever they are and wherever they come from.</p></div>
<div class="card"><h3>Your information stays yours</h3><p>Health records kept private and shared only with your say-so.</p></div>
<div class="card"><h3>Plain words</h3><p>No jargon. If something is unclear, we explain it again.</p></div></div></section>
<p class="note">Clearmeadow is a non-emergency clinic, open to all, with a small fee per visit. Fees are still being set. Our first clinic will open in Seattle, Washington, and isn't open yet. For a medical emergency, call 911 or go to the nearest emergency room. This site isn't medical advice.</p>"""


# ---------------------------------------------------------------- Clearmeadow guide: cannabis harm reduction
GUIDE_CSS = """<style>
.g{max-width:780px;padding:24px 0 40px}.g h1{font-size:clamp(36px,5.4vw,58px)}.g h2{font-size:clamp(26px,3.4vw,34px);margin:44px 0 10px}
.g p,.g li{font-size:18px}.g p{margin:0 0 14px}.g ul{padding-left:22px;margin:0 0 14px}.g li{margin:0 0 8px}
.g .back{display:block;width:max-content;color:var(--mut);text-decoration:none;font-size:15px;margin-bottom:18px}
.g .rec{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:24px 26px;margin:24px 0}
.g .rec h2{margin-top:0;font-size:24px}.g .rec ol{margin:0;padding-left:22px}.g .rec li{margin:0 0 10px}
.g .heads{background:var(--soft);border-radius:18px;padding:18px 22px;margin:18px 0}.g .heads p{margin:0}
.g sup a{color:var(--a);text-decoration:none;font-weight:700;font-size:13px}
.g ol.src{padding-left:22px}.g ol.src li{font-size:16px;color:var(--mut)}.g ol.src a{color:var(--fg)}
.g .fine{color:var(--mut);font-size:15px;margin-top:32px}
</style>"""

GUIDE_SOURCES = [
    ("Lower-Risk Cannabis Use Guidelines: a comprehensive update of evidence and recommendations", "Fischer et al., American Journal of Public Health, 2017", "https://pubmed.ncbi.nlm.nih.gov/28644037/"),
    ("Lower-Risk Cannabis Use Guidelines (LRCUG) for reducing health harms from non-medical cannabis use: a comprehensive evidence and recommendations update", "Fischer et al., International Journal of Drug Policy, 2022", "https://discovery.ucl.ac.uk/id/eprint/10135676"),
    ("A comparison of mainstream and sidestream marijuana and tobacco cigarette smoke produced under two machine smoking conditions", "Moir et al., Chemical Research in Toxicology, 2008", "https://pubmed.ncbi.nlm.nih.gov/18062674/"),
    ("The Health Effects of Cannabis and Cannabinoids: The Current State of Evidence and Recommendations for Research", "National Academies of Sciences, Engineering, and Medicine, 2017", "https://nap.nationalacademies.org/catalog/24625"),
    ("Vaporization as a smokeless cannabis delivery system: a pilot study", "Abrams et al., Clinical Pharmacology and Therapeutics, 2007", "https://pubmed.ncbi.nlm.nih.gov/17429350/"),
    ("Decreased respiratory symptoms in cannabis users who vaporize", "Earleywine and Barnwell, Harm Reduction Journal, 2007", "https://pubmed.ncbi.nlm.nih.gov/17437626/"),
    ("Acute illness associated with cannabis use, by route of exposure", "Monte et al., Annals of Internal Medicine, 2019", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6788289/"),
    ("Outbreak of lung injury associated with the use of e-cigarette, or vaping, products", "Centers for Disease Control and Prevention, 2020", "https://archive.cdc.gov/www_cdc_gov/tobacco/basic_information/e-cigarettes/severe-lung-disease.html"),
    ("Vitamin E acetate in bronchoalveolar-lavage fluid associated with EVALI", "Blount et al., New England Journal of Medicine, 2020", "https://doi.org/10.1056/NEJMoa1916433"),
    ("An analysis of lithium-ion battery fires in waste management and recycling", "U.S. Environmental Protection Agency, 2021", "https://www.epa.gov/system/files/documents/2021-08/lithium-ion-battery-report-update-7.01_508.pdf"),
    ("The importance of sending consumers' used lithium-ion batteries to electronic recyclers or hazardous waste collectors", "U.S. Environmental Protection Agency", "https://www.epa.gov/recycle/importance-sending-consumers-used-lithium-ion-batteries-electronic-recyclers-or-hazardous"),
    ("Pediatric edible cannabis exposures and acute toxicity: 2017 to 2021", "Tweet et al., Pediatrics, 2023", "https://doi.org/10.1542/peds.2022-057761"),
]

# ---------------------------------------------------------------- Clearmeadow guide: holistic eye care
EYE_SOURCES = [
    ("Effect of time spent outdoors at school on the development of myopia among children in China: a randomized clinical trial", "He et al., JAMA, 2015", "https://jamanetwork.com/journals/jama/article-abstract/2441261"),
    ("Myopia prevention and outdoor light intensity in a school-based cluster randomized trial", "Wu et al., Ophthalmology, 2018", "https://pubmed.ncbi.nlm.nih.gov/29371008/"),
    ("Computers, digital devices and eye strain", "American Academy of Ophthalmology", "https://www.aao.org/eye-health/diseases/computer-usage"),
    ("Lutein + zeaxanthin and omega-3 fatty acids for age-related macular degeneration: the AREDS2 randomized clinical trial", "AREDS2 Research Group, JAMA, 2013", "https://pubmed.ncbi.nlm.nih.gov/23644932/"),
    ("Why eye exams are important", "Centers for Disease Control and Prevention", "https://cdc.gov/vision-health/about-eye-disorders/why-eye-exams-are-important.html"),
    ("Will eye exercises cure myopia?", "American Academy of Ophthalmology", "https://www.aao.org/eye-health/ask-ophthalmologist-q/will-eye-exercises-cure-myopia"),
    ("Vision training not proven to make vision sharper", "American Academy of Ophthalmology", "https://www.aao.org/eye-health/tips-prevention/vision-training-not-proven-to-make-vision-sharper"),
    ("Randomized clinical trial of treatments for symptomatic convergence insufficiency in children", "Convergence Insufficiency Treatment Trial Study Group, Archives of Ophthalmology, 2008", "https://pubmed.ncbi.nlm.nih.gov/18852411/"),
    ("Reduced daily eye patching effectively treats childhood's most common eye disorder", "National Eye Institute", "https://www.nei.nih.gov/about/news-and-events/news/reduced-daily-eye-patching-effectively-treats-childhoods-most-common-eye-disorder"),
    ("World report on vision", "World Health Organization, 2019", "https://www.who.int/publications/i/item/9789241516570"),
    ("Low-dose atropine eyedrops no better than placebo for slowing myopia progression", "National Institutes of Health, 2023", "https://www.nih.gov/news-events/news-releases/low-dose-atropine-eyedrops-no-better-placebo-slowing-myopia-progression"),
]


def eye_guide(s):
    def r(*n): return "<sup>" + ",".join(f'<a href="#s{i}">{i}</a>' for i in n) + "</sup>"
    src = "".join(f'<li id="s{i}"><a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a>. {esc(w)}.</li>' for i, (t, w, u) in enumerate(EYE_SOURCES, 1))
    return GUIDE_CSS + f"""<article class="g"><a class="back" href="/">&larr; Clearmeadow</a>
<p class="eyebrow">Health guide</p><h1>Holistic eye care</h1>
<p class="lede">Your eyes are part of your whole health. Here is what the research says about keeping them healthy and comfortable, in plain words, with every source linked.</p>
<div class="ph" style="border-radius:22px;overflow:hidden;margin:0 0 22px"><img src="/img/eyes-desk.webp" width="1200" height="800" alt="A tidy desk by a window with a monitor at eye level, a separate keyboard and a plant" fetchpriority="high"></div>

<div class="rec"><h2>Eye care at Clearmeadow</h2><ol>
<li><strong>Vision checks</strong> are part of a regular visit, in the same building as your checkup and the gym.</li>
<li><strong>Daily habits</strong> that protect your eyes are part of your health plan.</li>
<li><strong>An eye doctor when you need one.</strong> We don't make glasses or do eye surgery. For a prescription, glasses, contacts or any eye disease, we connect you with a licensed eye doctor.</li></ol></div>

<h2>Habits the research supports</h2>
<ul><li><strong>Get outside in daylight.</strong> In a school trial in China, adding about 40 minutes of outdoor time a day lowered new cases of nearsightedness over three years.{r(1)} A Taiwan trial tied the benefit to bright outdoor light.{r(2)}</li>
<li><strong>Look far, blink often.</strong> We blink less when we stare at screens. Every 20 minutes, look about 20 feet away for 20 seconds. It eases strain and dryness.{r(3)}</li>
<li><strong>Set up your screen well.</strong> Keep the screen about an arm's length away, slightly below eye level, with less glare. A separate monitor beats a laptop for long desk work.{r(3)}</li>
<li><strong>Eat greens, color and fish.</strong> Leafy greens, eggs and fish carry nutrients found in the eye. A specific vitamin formula (AREDS2) helps only people already at risk of late macular degeneration, so ask before taking it.{r(4)}</li>
<li><strong>Sleep and rest.</strong> Tired eyes feel drier and focus less easily.</li>
<li><strong>Shade and protect.</strong> Wear a hat or sunglasses in strong sun, eye protection for power tools and sports, and never look at the sun.</li>
<li><strong>Don't smoke.</strong> Smoking is linked to higher risk of cataract and macular degeneration.{r(10)}</li></ul>

<h2>Regular eye exams</h2>
<p>Many eye diseases, like glaucoma and diabetic eye disease, cause no symptoms early. A regular exam is the only way to catch them in time. People with diabetes should have a dilated eye exam every year.{r(5)}</p>
<div class="heads"><p><strong>Get care right away</strong> for sudden vision loss, a curtain or shadow over your sight, a sudden shower of floaters or flashes, eye pain with redness, or a chemical in the eye. Go to an emergency room or call 911.</p></div>

<h2>The honest truth about going without glasses</h2>
<p>Many people hope their eyes will heal if they stop wearing glasses or train their eye muscles. The research says:</p>
<ul><li><strong>Not supported:</strong> eye exercises or going without glasses do not reverse nearsightedness, farsightedness, astigmatism or age-related reading blur. These come from the shape of the eye and the lens, not weak muscles.{r(6,7)}</li>
<li><strong>Supported:</strong> exercises do help some eye-teaming problems, like convergence insufficiency in children,{r(8)} and patching treats lazy eye when started young.{r(9)}</li>
<li><strong>Still being studied:</strong> eye drops to slow nearsightedness in children. A large US trial found low-dose atropine was no better than placebo.{r(11)}</li></ul>
<p>If you need glasses to drive safely, wear them.</p>

<h2 id="sources">Sources</h2><ol class="src">{src}</ol>
<p class="fine">This guide is public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>): copy and share it freely. Each original source belongs to its authors. This guide is general health information, not medical advice. See an eye doctor for any vision problem.</p>
</article>"""


def cannabis_guide(s):
    def r(*n): return "<sup>" + ",".join(f'<a href="#s{i}">{i}</a>' for i in n) + "</sup>"
    src = "".join(f'<li id="s{i}"><a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a>. {esc(w)}.</li>' for i, (t, w, u) in enumerate(GUIDE_SOURCES, 1))
    return GUIDE_CSS + f"""<article class="g"><a class="back" href="/">&larr; Clearmeadow</a>
<p class="eyebrow">Health guide</p><h1>Using cannabis more safely</h1>
<p class="lede">If you use cannabis, how you take it matters. Here is what the research says about lowering the risks, in plain words, with every source linked.</p>

<div class="rec"><h2>What we recommend</h2><ol>
<li><strong>Don't smoke it.</strong> Choose a live rosin vape or an edible instead of burning the flower.</li>
<li><strong>Use a reusable battery</strong> with refillable or recyclable cartridges. Skip disposable all-in-one vapes.</li>
<li><strong>Buy only tested products from licensed stores.</strong> Never buy cartridges from the street, friends or unlicensed online sellers.</li>
<li><strong>Start low and go slow,</strong> especially with edibles, and keep everything locked away from kids and pets.</li></ol></div>

<h2 id="smoke">Why skip the smoke</h2>
<p>Burning any plant makes smoke. Lab tests of cannabis smoke found tar, carbon monoxide and many of the same harmful chemicals found in tobacco smoke, some at higher levels.{r(3)}</p>
<p>A major national review found that regular cannabis smoking is linked to more coughing, more phlegm and more episodes of bronchitis, and that these often get better after people stop smoking.{r(4)}</p>
<p>That is why the most widely used lower-risk guidelines advise people who use cannabis to avoid smoking it, and to choose a vaporizer or an edible instead.{r(1,2)}</p>

<h2 id="rosin">Why live rosin vapes</h2>
<p>A vaporizer heats cannabis enough to release its active compounds, but not enough to burn it. In a small hospital study, a vaporizer delivered the same THC as smoking while producing very little carbon monoxide.{r(5)} In a large survey, people who used vaporizers reported fewer breathing problems than people who smoked.{r(6)}</p>
<p>Live rosin is made from fresh-frozen plants using only ice water, gentle heat and pressure. No butane, propane or other chemical solvents are used, so there is no leftover solvent, and good live rosin cartridges hold only rosin, with nothing added to thin it.</p>
<div class="heads"><p><strong>Honest note:</strong> vaping is lower risk than smoking, not risk-free. Long-term effects of vaping concentrates are still being studied, and rosin is much stronger than flower. Take one small puff and wait about 15 minutes before taking another.</p></div>

<h2 id="edibles">Why edibles</h2>
<p>Edibles avoid smoke and vapor entirely, so nothing reaches your lungs.{r(1,2)}</p>
<div class="heads"><p><strong>Honest note:</strong> edibles take 30 minutes to 2 hours to kick in, and the effects can last many hours. The most common problem is taking more because the first dose "isn't working." A large emergency room study found edibles led to far more ER visits per amount sold than smoked cannabis, with more psychiatric and heart symptoms.{r(7)}</p></div>
<ul><li>If you're new, start with a small dose, such as 2.5 mg of THC or less.</li>
<li>Wait at least 2 hours before taking any more.</li>
<li>Don't mix with alcohol.</li></ul>

<h2 id="hardware">Reusable batteries, not disposables</h2>
<p>A disposable all-in-one vape has a lithium battery sealed inside, and the whole thing is thrown away when it runs out. That means more waste and more batteries in the trash.</p>
<p>Lithium batteries thrown in the trash or the recycling bin start fires in garbage trucks, recycling centers and landfills. The EPA found hundreds of these fires at waste facilities.{r(10,11)}</p>
<ul><li>Choose a reusable battery and keep it for years.</li>
<li>Pick cartridges that can be refilled or recycled, such as glass and metal ones.</li>
<li>When a battery wears out, take it to a battery drop-off or household hazardous waste site. Never put it in the trash or the recycling bin.{r(11)}</li>
<li>Charge with the charger made for it, don't leave it charging unattended, and don't carry it loose with keys or coins.</li></ul>

<h2 id="tested">Buy tested, licensed products only</h2>
<p>In 2019 and 2020, more than 2,800 people in the U.S. were hospitalized with a serious lung injury called EVALI, and 68 died. Most had used THC vape cartridges bought from friends, family or the street. Investigators found vitamin E acetate, a thickener added to fake and diluted cartridges, in the lungs of nearly all the patients tested.{r(8,9)}</p>
<p>Licensed stores sell products that are lab-tested and labeled. Buy only from them, and never add anything to a cartridge yourself.</p>

<h2 id="kids">Keep it away from kids and pets</h2>
<p>Many edibles look just like candy. Edible cannabis poisonings in young children rose sharply from 2017 to 2021, and many of those children needed hospital care.{r(12)}</p>
<ul><li>Store all cannabis in its child-resistant package, in a locked box, out of sight and reach.</li>
<li>Never use or store edibles where children might find them, and never call them candy.</li>
<li>If a child eats cannabis, call Poison Help at 1-800-222-1222. If they are very sleepy, hard to wake or having trouble breathing, call 911.</li>
<li>Pets get sick from cannabis too. Call your vet right away if a pet eats some.</li></ul>

<h2 id="basics">A few more basics</h2>
<ul><li>Don't drive or run machinery after using cannabis. The guidelines say to wait at least 6 hours, and longer after edibles or a strong dose.{r(1,2)}</li>
<li>Avoid cannabis if you're pregnant or breastfeeding.{r(2)}</li>
<li>Lower-THC products and less frequent use carry lower risk.{r(1,2)}</li>
<li>Never use synthetic cannabinoids ("spice" or "K2"). They are far more dangerous.{r(1)}</li></ul>

<h2 id="sources">Sources</h2><ol class="src">{src}</ol>
<p class="fine">This guide is public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>): copy and share it freely. Each original source belongs to its authors. This guide is general health information, not medical advice. Follow your local laws. In an emergency, call 911. Updated December 2026.</p>
</article>"""

CLEAR = dict(domain="clearmeadow.ai", name="Clearmeadow",
    title="Clearmeadow | Non-emergency clinic, open to all",
    desc="Clearmeadow is a non-emergency clinic open to all, with a small fee per visit, opening first in Seattle. Whole-person care built around prevention, with free public guides to screenings, food, movement, sleep and more.",
    llms="Clearmeadow is a non-emergency clinic open to all, opening first in Seattle, Washington, built around whole-person preventive care. Each clinic visit has a small fee that pays the team (fees not set yet); emergencies go to 911. Each clinic also has an on-site workout space open to the public for a small per-visit fee, paid in cash, Bitcoin or gold. Free public-domain preventive care guides at /prevention/. Longer visits, the same small team of licensed doctors and nurses each time, checkups, family care, ongoing conditions, mental health awareness, women's health and on-site labs. One-stop: checkups, mental health awareness, holistic eye care (vision checks, eye habits, referral to an eye doctor for glasses or treatment; guide at /eye-care/) and an on-site gym, all in the same building. Mental health AWARENESS pages at /mental-health/ (depression, anxiety, bipolar disorder, schizophrenia, PTSD, OCD, eating disorders, substance use, suicide warning signs, myths and stigma); the clinic shares awareness and helps people find licensed care but does not diagnose or treat mental illness. Crisis: call or text 988; emergencies 911. The first Seattle clinic is not open yet.",
    nav=[("why", "Why"), ("prevention", "Prevention"), ("mental-health", "Mental health"), ("eyes", "Eye care"), ("visit", "A visit"), ("care", "Care"), ("workout", "Workout"), ("team", "Team"), ("guides", "Guides")],
    pages=lambda s, page, write, join: clearmeadow_prevention.build_prevention(s, page, write, join) + clearmeadow_mind.build_mind(s, page, write, join), foot='<a href="/prevention/">Prevention</a> <span aria-hidden="true">·</span> <a href="/mental-health/">Mental health</a> <span aria-hidden="true">·</span> <a href="/eye-care/">Eye care</a> <span aria-hidden="true">·</span> <a href="/research/">Research</a> <span aria-hidden="true">·</span> ', llms_full=lambda: clearmeadow_prevention.glimmer_text() + '\n\n# Mental health awareness (awareness only, not diagnosis or treatment; crisis: call or text 988)\n\n' + clearmeadow_mind.text(),
    icon="<svg viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='#2e6b5e'/><path d='M4 24c4-3 8-3 12 0s8 3 12 0' stroke='#cfe8d8' stroke-width='2' fill='none' stroke-linecap='round'/><rect x='14' y='7' width='4' height='12' rx='1' fill='#fff'/><rect x='10' y='11' width='12' height='4' rx='1' fill='#fff'/></svg>",
    c=dict(bg="#f5f8f4", fg="#17261f", mut="#566660", card="#ffffff", line="#dde6df", a="#2e6b5e", aT="#f5f8f4", soft="#e3eee7",
           dbg="#101614", dfg="#eaf2ed", dmut="#9fb1a8", dcard="#17201c", dline="#26322d", da="#8fd0b9", daT="#101614", dsoft="#1b2722"),
    body=clearmeadow_body,
    extra=[("eye-care", "Holistic eye care | Clearmeadow", "Everyday eye care backed by research: outdoor time, screen breaks, food, sleep, sun protection, regular eye exams, and the honest truth about going without glasses.", eye_guide), ("cannabis", "Using cannabis more safely | Clearmeadow", "A sourced guide to lower-risk cannabis use: skip smoking, choose live rosin vapes or edibles, use reusable batteries, buy tested products and keep it away from kids.", cannabis_guide)])

# ---------------------------------------------------------------- Evenharbor
def evenharbor_body(s):
    return f"""<section class="hero"><div><p class="eyebrow">A community bank being organized in Seattle</p><h1>A bank that belongs to its neighbors.</h1>
<p class="lede">Evenharbor is a new community bank we're organizing in Seattle: simple accounts with terms you can read in a minute, loans decided close to home, and plans we share in the open as we go.</p>
<div class="btns"><a class="btn" href="#plan">What we're building</a><a class="btn ghost" href="#path">Our path to opening</a></div></div>
{img(s,'hero','A warm, modern neighborhood bank branch on a Seattle street at dusk, lights glowing through big windows', prio=True)}</section>

<section class="sec" id="why"><div class="split"><div><h2>Why a new bank</h2>
<p>Many neighborhoods have watched their local banks close or be bought by giant ones. Decisions moved far away. Fine print grew longer.</p>
<p>We think a bank should be a good neighbor: easy to understand, fair to everyone, and invested in the streets it serves. So we're building one from the ground up in Seattle.</p>
<div class="pills"><span class="pill">Plain terms</span><span class="pill">Local decisions</span><span class="pill">Open plans</span><span class="pill">Online first</span></div></div>
{img(s,'harbor','Seattle waterfront at morning with calm water, ferries and the city skyline under soft clouds')}</div></section>

<section class="sec" id="plan"><h2>What we're building</h2><p class="sub">Everyday banking for people, families and the shops and makers that give a neighborhood its character.</p>
<div class="tiles">
<div class="d">{img(s,'everyday','A person checking a simple, clean banking app on a phone at a cafe table')}<div class="t"><h3>Everyday accounts</h3><p>Checking and savings that are simple to open, simple to use and simple to understand.</p></div></div>
<div class="d">{img(s,'makers','A baker and a ceramics maker standing proudly in front of their small neighborhood shops')}<div class="t"><h3>Loans for local shops</h3><p>Lending for the bakeries, studios, cafes and trades that keep a neighborhood alive.</p></div></div>
<div class="d">{img(s,'home','A young family carrying boxes into a modest craftsman home on a rainy-green Seattle street')}<div class="t"><h3>Home loans</h3><p>Help buying and fixing up homes, with people who know local neighborhoods.</p></div></div>
<div class="d">{img(s,'savings','A parent and child counting coins into a glass jar at a kitchen table')}<div class="t"><h3>Saving for the future</h3><p>Easy ways to build a cushion, save for school and teach kids good money habits.</p></div></div>
<div class="d">{img(s,'branch','A bright bank interior with wooden counters, plants, and a banker talking with a customer at a small round table')}<div class="t"><h3>A place to talk</h3><p>An online-first bank with a real neighborhood office where you can sit down with a person.</p></div></div>
<div class="d">{img(s,'community','Neighbors gathered in a community room for an evening workshop, a speaker at a whiteboard with no text')}<div class="t"><h3>Learning together</h3><p>Free evening workshops on budgeting, credit and buying a first home.</p></div></div>
</div></section>

<section class="sec" id="values"><h2>How we'll do it</h2><div class="cards">
<div class="card"><h3>Terms you can read in a minute</h3><p>Short, clear account terms written in plain English.</p></div>
<div class="card"><h3>Decisions close to home</h3><p>Loans reviewed by people in Seattle who know the community.</p></div>
<div class="card"><h3>Fair to everyone</h3><p>The same respect and the same rules for every customer.</p></div>
<div class="card"><h3>Built in the open</h3><p>We share our plans and progress as we go.</p></div></div></section>

<section class="sec" id="path"><h2>Our path to opening</h2><p class="sub">Opening a new bank takes careful work and approval from regulators. Here is the road ahead.</p>
<div class="steps"><div class="step"><h3>Gather the founders</h3><p>Bring together experienced bankers and community leaders to guide Evenharbor.</p></div>
<div class="step"><h3>Write the plan</h3><p>A detailed plan for how the bank will serve Seattle safely and well.</p></div>
<div class="step"><h3>Seek approval</h3><p>Apply for a Washington State bank charter and for federal deposit insurance.</p></div>
<div class="step"><h3>Open the doors</h3><p>Launch online and open our first neighborhood office in Seattle.</p></div></div></section>

<section class="sec"><div class="band"><div><h2>Rooted in Seattle</h2><p>From the neighborhoods along the water to the hills above them, Seattle is a city of makers, builders and good neighbors.</p><p>Evenharbor will keep its money working here, helping the people and places that make this city home.</p></div>
{img(s,'street','A rainy Seattle neighborhood street with small shops, a coffee shop, and people with umbrellas, warm light in windows')}</div></section>
<p class="note">Evenharbor is being organized and is not open. It is not yet a bank and does not take deposits. Nothing on this site is an offer of banking services.</p>"""

EVEN = dict(domain="evenharbor.ai", name="Evenharbor",
    title="Evenharbor | A community bank for Seattle",
    desc="Evenharbor is a new community bank being organized in Seattle: plain accounts, local lending decisions and plans shared in the open.",
    llms="Evenharbor is a community bank being organized in Seattle, Washington: simple everyday accounts, loans for local shops and homes decided close to home, and plans shared openly. It is not yet open, is not a bank yet and takes no deposits.",
    nav=[("why", "Why"), ("plan", "What we're building"), ("values", "How"), ("path", "Path")],
    icon="<svg viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='#1f4e6b'/><path d='M6 20h20M8 20v-6M13 20v-6M19 20v-6M24 20v-6M5 13l11-6 11 6z' stroke='#f4efe4' stroke-width='1.8' fill='none' stroke-linejoin='round' stroke-linecap='round'/><path d='M5 25c3.5-2 7.5-2 11 0s7.5 2 11 0' stroke='#8cc4e6' stroke-width='1.8' fill='none' stroke-linecap='round'/></svg>",
    c=dict(bg="#f6f4ef", fg="#14222c", mut="#56636c", card="#ffffff", line="#e0ddd4", a="#1f4e6b", aT="#f6f4ef", soft="#e4ebef",
           dbg="#0f151a", dfg="#ecf1f4", dmut="#9eadb7", dcard="#161f26", dline="#25313a", da="#8cc4e6", daT="#0f151a", dsoft="#1a2630"),
    body=evenharbor_body)

# ---------------------------------------------------------------- Carryspan
def carryspan_body(s):
    return f"""<section class="hero"><div><p class="eyebrow">Moving, shipping and logistics, starting in Bradenton, Florida</p><h1>From your door to theirs, by sea, air or road.</h1>
<p class="lede">Carryspan picks up, ships and delivers: full home moves, door-to-door service, ocean freight, air cargo and travel logistics, handled by one team that follows every shipment from start to finish.</p>
<div class="btns"><a class="btn" href="/moving/">Moving</a><a class="btn ghost" href="#services">What we carry</a><a class="btn ghost" href="#bradenton">Starting in Bradenton</a></div></div>
{img(s,'hero','A container ship loaded with colorful containers at a sunny Gulf Coast port at sunrise', prio=True)}</section>

<section class="sec" id="moving"><div class="split"><div><h2>Moving, start to finish</h2>
<p>Our own movers, on staff, move whole homes, a few pieces of furniture, or a single TV. Anything you want picked up and taken somewhere, we'll move it, anywhere you want it to go.</p>
<p>We do it end to end: we pack everything professionally, move it, unpack it at the new place, and can set up and furnish the new home so it's ready to live in.</p>
<div class="pills"><span class="pill">Movers on staff</span><span class="pill">Full packing</span><span class="pill">Unpacking</span><span class="pill">Furnishing</span><span class="pill">Single items too</span></div>
<div class="btns" style="margin-top:18px"><a class="btn" href="/moving/">See how moving works</a></div></div>
{img(s,'moving-hero','Two movers carrying a wrapped sofa up a ramp into a clean white moving truck outside a family home')}</div></section>

<section class="sec" id="services"><h2>What we carry</h2><p class="sub">One team for the whole trip, whether it's a single box, a full container or a family's move.</p>
<div class="tiles">
<div class="d">{img(s,'moving-house','Movers carrying furniture and boxes out of a house to a moving truck')}<div class="t"><h3>Home and furniture moving</h3><p>Whole homes, single rooms, furniture or one item, packed, moved and unpacked by our own movers.</p></div></div>
<div class="d">{img(s,'pickup','A delivery driver picking up neatly packed boxes from the front door of a house, a clean white van behind')}<div class="t"><h3>Door-to-door pickup and delivery</h3><p>We collect from your door, handle every step in between, and deliver to theirs.</p></div></div>
<div class="d">{img(s,'ocean','A large container ship sailing on calm blue ocean water, seen from above')}<div class="t"><h3>Ocean freight</h3><p>Full containers on ships of our own, for goods that need to travel far. Coming after our first road lanes.</p></div></div>
<div class="d">{img(s,'air','Cargo pallets being loaded into the nose of a freight airplane on an airport apron at dusk')}<div class="t"><h3>Air cargo</h3><p>Fast air shipping for urgent, fragile and high-value goods, once we fly aircraft of our own.</p></div></div>
<div class="d">{img(s,'travel','A family at an airport with their luggage being handled by a friendly porter, bright terminal')}<div class="t"><h3>Travel logistics</h3><p>Moving people and their things together: luggage, equipment and household goods, timed to the trip.</p></div></div>
<div class="d">{img(s,'warehouse','A clean, organized warehouse with labeled shelves of pallets and workers moving boxes')}<div class="t"><h3>Storage and handling</h3><p>Safe, short-term storage and careful packing while your goods wait for the next leg.</p></div></div>
<div class="d">{img(s,'tracking','A person checking a simple shipment tracking map on a phone, a cargo port blurred in the background')}<div class="t"><h3>Tracking you can follow</h3><p>Clear updates from pickup to delivery, so you always know where things stand.</p></div></div>
</div></section>

<section class="sec" id="how"><h2>How it works</h2><p class="sub">We keep it simple: you tell us what's moving and where, and we handle the rest.</p>
<div class="steps"><div class="step"><h3>Tell us what's moving</h3><p>What it is, how much, where it's going and when it needs to arrive.</p></div>
<div class="step"><h3>We plan the route</h3><p>Sea, air, road or a mix, chosen for speed and care.</p></div>
<div class="step"><h3>We pick it up</h3><p>Packed, labeled and collected from your door, with the paperwork taken care of.</p></div>
<div class="step"><h3>It arrives</h3><p>Delivered to the door on the other end, with updates the whole way.</p></div></div></section>

<section class="sec" id="bradenton"><div class="split"><div><h2>Starting in Bradenton, Florida</h2>
<p>We're starting where we can do the most good, fast: moving homes and delivering door to door around Bradenton, Port Manatee and Tampa Bay, with our own movers and our own trucks.</p>
<p>Ocean freight and air cargo come next, on ships and aircraft of our own. We never hand a shipment to another company.</p>
<div class="pills"><span class="pill">Our own movers</span><span class="pill">Our own trucks</span><span class="pill">Door to door</span></div></div>
{img(s,'bradenton','Shipping containers stacked at a flat, sunny Gulf Coast port with palm trees')}</div></section>

<section class="sec" id="customs"><div class="split flip"><div><h2>Paperwork handled</h2>
<p>Customs forms, import rules and shipping documents can stop a shipment cold. Our team prepares and checks them before anything leaves, so nothing gets stuck at the border.</p>
<p>If something changes along the way, we tell you right away and fix it.</p></div>
{img(s,'customs','A logistics coordinator reviewing shipping documents at a desk beside a window overlooking a port')}</div></section>

<section class="sec"><div class="band"><div><h2>Built to grow</h2><p>Bradenton is where we start. As we grow, we'll add more routes, then our own ships and aircraft.</p><p>Every new lane will work the same way: one team, one door-to-door promise.</p></div>
{img(s,'horizon','A container ship on the open ocean at golden hour heading toward the horizon')}</div></section>

<section class="sec" id="promise"><h2>Our promise</h2><div class="cards">
<div class="card"><h3>One team, start to finish</h3><p>No handing you off from company to company.</p></div>
<div class="card"><h3>Careful handling</h3><p>Every box packed and moved like it's our own.</p></div>
<div class="card"><h3>Straight answers</h3><p>Honest timing, clear updates and no surprises.</p></div>
<div class="card"><h3>On time</h3><p>We plan for the delays before they happen.</p></div></div></section>
<p class="note">Carryspan is getting ready to launch its first lanes from Bradenton, Florida.</p>"""

MOVING_CSS = """<style>.mv{max-width:1180px;margin:0 auto}.mv .lede{max-width:760px}.mv .steps .step h3{margin-top:0}.mv-src li{margin:.5em 0}.mv-src a{word-break:break-word}</style>"""

def moving_page(s):
    return MOVING_CSS + f"""<div class="mv"><section class="hero"><div><p class="eyebrow">Moving, starting in Bradenton, Florida</p><h1>We pack it, move it, unpack it and set it up.</h1>
<p class="lede">Carryspan movers are on our own staff. We move whole houses, apartments, furniture and single items, like a TV, a piano or a couch, from anywhere to anywhere you want. If you want it picked up and taken somewhere, we'll move it.</p>
<div class="btns"><a class="btn" href="#how">How a move works</a><a class="btn ghost" href="#what">What we move</a></div></div>
{img(s,'moving-hero','Two movers carrying a wrapped sofa up a ramp into a clean white moving truck outside a family home', prio=True)}</section>

<section class="sec" id="how"><h2>End to end, one team</h2><p class="sub">The same crew follows your move from the first box to the last picture on the wall.</p>
<div class="steps"><div class="step"><h3>1. Walk-through</h3><p>We look at what's moving, in person or by video, and plan the day, the truck and the crew.</p></div>
<div class="step"><h3>2. Professional packing</h3><p>We bring the boxes, paper and padding and pack everything: dishes, clothes, books, art and electronics, each box labeled by room.</p></div>
<div class="step"><h3>3. The move</h3><p>Furniture is wrapped and protected, loaded carefully, and driven by our own team, across town or across the country.</p></div>
<div class="step"><h3>4. Unpacking</h3><p>At the new place we unpack every box, put things away where you want them and take the packing away.</p></div>
<div class="step"><h3>5. Furnishing</h3><p>We assemble beds and tables, place furniture, hang art and curtains, mount TVs and set the home up so it's ready to live in.</p></div></div></section>

<section class="sec"><div class="split"><div><h2>Packed like it's ours</h2>
<p>Good packing is most of a safe move. Fragile things are wrapped one by one, heavy things go in small boxes, and every box is labeled with its room so unpacking is fast.</p>
<p>You can have us pack the whole home, or just the hard parts like the kitchen and the art.</p></div>
{img(s,'moving-pack','A mover wrapping dishes in packing paper and placing them into a labeled box')}</div></section>

<section class="sec" id="what"><h2>What we move</h2><div class="tiles">
<div class="d">{img(s,'moving-house','Movers carrying furniture and boxes out of a house to a moving truck')}<div class="t"><h3>Whole homes</h3><p>Houses and apartments, every room, packed and unpacked.</p></div></div>
<div class="d">{img(s,'moving-tv','Two movers carrying a large TV wrapped in a padded blanket')}<div class="t"><h3>Single items</h3><p>A TV, a couch, a dresser or a piano, picked up and taken where you want it.</p></div></div>
<div class="d">{img(s,'moving-truck','A clean white moving truck on a sunny coastal road with palm trees')}<div class="t"><h3>Anywhere</h3><p>Across the street, across the state or across the country, and overseas once our own ships sail.</p></div></div>
</div></section>

<section class="sec"><div class="split flip"><div><h2>Unpacked and furnished</h2>
<p>Most movers stop at the door. We keep going: we unpack, set up the furniture and help furnish the new home, so the first night feels like home, not a pile of boxes.</p>
<div class="pills"><span class="pill">Beds and tables assembled</span><span class="pill">Furniture placed</span><span class="pill">Art and TVs hung</span><span class="pill">Packing taken away</span></div></div>
{img(s,'moving-furnish','A freshly set up living room in a new home with furniture arranged and lamps on')}</div></section>

<section class="sec"><div class="split"><div><h2>Our promise on every move</h2>
<p>Our movers are our own team, not day labor we've never met. They're trained to lift safely, protect floors and walls, and treat your things carefully.</p>
<p>We follow the rules that protect people who move: Florida's household mover registration for moves inside the state, and federal registration and consumer protections for moves between states.</p></div>
{img(s,'moving-unpack','A mover placing books on shelves in a bright new living room')}</div></section>

<section class="sec"><h2>The research behind it</h2><p class="sub">The public rules and studies we build our moving service on. More on our <a href="/research/">Research</a> page.</p>
<ul class="mv-src">
<li><a href="https://www.fmcsa.dot.gov/protect-your-move/consumer-rights" rel="noopener" target="_blank">Protect Your Move: consumer rights</a>, Federal Motor Carrier Safety Administration. What people moving between states are entitled to.</li>
<li><a href="https://www.law.cornell.edu/cfr/text/49/part-375/appendix-A" rel="noopener" target="_blank">Your Rights and Responsibilities When You Move (49 CFR Part 375, Appendix A)</a>. The federal booklet every interstate mover must give customers.</li>
<li><a href="https://www.flsenate.gov/Laws/Statutes/2024/Chapter507/All" rel="noopener" target="_blank">Florida Statutes, Chapter 507: Household Moving Services</a>. Florida's law for movers working inside the state.</li>
<li><a href="https://flrules.org/gateway/ruleNo.asp?id=5J-15.001" rel="noopener" target="_blank">Rule 5J-15.001, Florida Administrative Code</a>. The state rule behind mover registration.</li>
<li><a href="https://stacks.cdc.gov/view/cdc/209417" rel="noopener" target="_blank">Work Practices Guide for Manual Lifting</a>, NIOSH. The research basis for lifting safely.</li>
</ul></section></div>"""

CARRY = dict(domain="carryspan.ai", name="Carryspan",
    title="Carryspan | Shipping and logistics, door to door",
    desc="Carryspan moves homes and furniture end to end, and handles door-to-door pickup and delivery, ocean freight, air cargo and travel logistics, starting in Bradenton, Florida.",
    llms="Carryspan is a moving, shipping and logistics company: full home and furniture moving with movers on staff (packing, moving, unpacking and furnishing), door-to-door pickup and delivery, ocean freight, air cargo, storage and travel logistics. It is starting in Bradenton, Florida, with its own movers and trucks, adding its own ships and aircraft later, and is getting ready to launch its first lanes.",
    nav=[("moving", "Moving"), ("services", "Services"), ("how", "How it works"), ("bradenton", "Bradenton"), ("promise", "Promise")],
    foot='<a href="/moving/">Moving</a> <span aria-hidden="true">·</span> ',
    extra=[("moving", "Moving | Carryspan", "Carryspan movers pack, move, unpack and furnish: whole homes, furniture or a single TV, anywhere you want it to go.", moving_page)],
    icon="<svg viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='#c2541c'/><path d='M5 18h22l-3 6H8z' fill='#fff3e8'/><rect x='9' y='12' width='5' height='5' rx='.6' fill='#fff3e8'/><rect x='15' y='12' width='5' height='5' rx='.6' fill='#ffd2ad'/><rect x='15' y='7' width='5' height='4.5' rx='.6' fill='#fff3e8'/></svg>",
    c=dict(bg="#faf6f1", fg="#211812", mut="#685b52", card="#ffffff", line="#ebe1d6", a="#c2541c", aT="#ffffff", soft="#f3e6da",
           dbg="#14100d", dfg="#f5eee8", dmut="#b3a69b", dcard="#1d1814", dline="#30271f", da="#f39a63", daT="#14100d", dsoft="#2a2019"),
    body=carryspan_body)

SITES = [CLEAR, EVEN, CARRY]

if __name__ == "__main__":
    import sys
    want = set(sys.argv[1:])
    for s in SITES:
        if not want or s["domain"] in want: build(s)

# Keep the shared visitor welcome on the homepage after every rebuild.
import subprocess as _sp, sys as _sys, pathlib as _pl
_sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
