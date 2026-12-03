"""Builds reformwell.ai (multi-page). Run `python3 tools/sites-gen/reformwell.py`, then
`python3 tools/research-gen/build.py reformwell.ai` (runs start-gen, branch-gen and site-shell),
`python3 tools/careers-template/apply.py reformwell.ai`, `python3 tools/no-brands/sweep.py reformwell.ai`, push main.

Reformwell (Brad 2026-12-03): a new correctional organization model whose goal is release and a good
life afterward, never life-long confinement. Brad's design: staffed by social workers and mental health
and addiction clinicians with a minimal safety team; no weapons inside; open, community-style life; a
private room for every resident with a real door, no bars and no cameras inside; free mental health and
addiction care for anyone at any time; open faith practice; everything residents need is free (no
commissary); good food; run with AI for operations while people make every decision about people.
Brad asked for best practice on discipline: "firm, not overbearing". So separation follows international
and strict state limits (never more than 15 days in a row), not a fixed 30 days.
Honesty: an organization model and research site. No facilities, contracts or licenses. Running a prison
requires a public contract, so it would operate only under public oversight.
Rules: no outside brand names, no credits or outbound links (source URLs live only in tools/research-gen),
no prices, no SEO, "organization model" wording, never "government" (say public agency), footer =
Research · Source (site-shell). Images are drawn diagrams (inline SVG), so nothing can break."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Homegrove ----------")])  # esc, CSS, img, page, rel, write, fair_pay, careers, CAREERS_JS

D = "reformwell.ai"
SITE_ID = "reformwell"
ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#173328"/>'
        '<path d="M10 25 24 13l14 12" fill="none" stroke="#eef4ef" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M14.5 23v13h19V23" fill="none" stroke="#eef4ef" stroke-width="3.2" stroke-linejoin="round"/>'
        '<path d="M21 36v-7a3 3 0 0 1 6 0v7" fill="#f2c46b"/></svg>')

S = dict(domain=D, name="Reformwell", icon=ICON,
    c=dict(bg="#f4f6f2", fg="#14231d", mut="#4d5d55", card="#ffffff", line="#dde4dd", a="#2f6b55", aT="#ffffff", soft="#e5eee8",
           dbg="#0c1511", dfg="#e8f0eb", dmut="#9db0a6", dcard="#121e18", dline="#22332b", da="#8fd1b3", daT="#0c1511", dsoft="#16251e"),
    nav=[("/model/", "The model"), ("/daily-life/", "Daily life"), ("/care/", "Care"), ("/learning/", "Learning"),
         ("/restorative/", "Restorative justice"), ("/reentry/", "Coming home"), ("/safety/", "Safety and rules"), ("/oversight/", "Oversight")],
    desc="Reformwell is an organization model for prisons built around release: care, learning, restorative justice and a real path home, under public oversight.",
    careers=("We're looking for builders, or those aspiring to become one. At Reformwell a builder helps people rebuild their lives: "
             "social workers, counselors, mental health and addiction clinicians, peer mentors who have lived it, teachers, trades instructors, "
             "cooks, and a small safety team trained to calm things down, not to fight. We are not running any facility yet, so this is a list of the people we hope to work with."))

EXTRA_CSS = """<style>
.dz{border-top:1px solid var(--line);padding:56px 0}.dz:first-of-type{border-top:0}
.dz h2{margin-bottom:10px}.tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}.jump a{padding:8px 16px;border-radius:999px;background:var(--soft);text-decoration:none;font-weight:600;font-size:15px}
.prose ul,.prose ol{padding-left:22px}.prose li{margin:0 0 8px}.prose b{color:var(--fg)}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px;margin:8px 0 28px}
.facts div{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px}.facts b{display:block;font-size:28px;letter-spacing:-.02em;color:var(--a)}.facts span{color:var(--mut);font-size:15px}
.kv{display:grid;grid-template-columns:minmax(150px,260px) 1fr;border:1px solid var(--line);border-radius:16px;overflow:hidden;background:var(--card);margin:12px 0 24px;max-width:880px}
.kv div{padding:12px 16px;border-bottom:1px solid var(--line)}.kv div:nth-child(odd){font-weight:700}.kv div:nth-child(even){color:var(--mut)}
.kv div:nth-last-child(-n+2){border-bottom:0}
@media (max-width:620px){.kv{grid-template-columns:1fr}.kv div:nth-child(odd){border-bottom:0;padding-bottom:2px}}
.gl dt{font-weight:700;margin-top:18px;font-size:18px}.gl dd{margin:4px 0 0;color:var(--mut);font-size:17px}
.hero-art{border-radius:28px;overflow:hidden;background:var(--soft)}.hero-art svg{display:block;width:100%;height:auto}
.two{display:grid;grid-template-columns:1fr 1fr;gap:18px}@media (max-width:820px){.two{grid-template-columns:1fr}}
.diagram svg{display:block;width:100%;height:auto}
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


def jump(items):
    return '<nav class="jump" aria-label="On this page">' + "".join(f'<a href="#{i}">{esc(t)}</a>' for i, t in items) + "</nav>"


def kv(rows):
    return '<div class="kv">' + "".join(f"<div>{esc(k)}</div><div>{v}</div>" for k, v in rows) + "</div>"


def ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def facts(rows):
    return '<div class="facts">' + "".join(f"<div><b>{esc(a)}</b><span>{esc(b)}</span></div>" for a, b in rows) + "</div>"


def diagram(svg, label):
    return f'<figure class="diagram" role="img" aria-label="{esc(label)}" style="margin:8px 0 28px">{svg}</figure>'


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
    return "".join(parts)


# ---------------------------------------------------------------- diagrams
HERO_ART = ('<svg viewBox="0 0 840 560" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="840" height="560" fill="var(--soft)"/>'
    '<circle cx="690" cy="130" r="54" fill="#f2c46b" opacity=".85"/>'
    '<path d="M0 430 Q210 380 420 420 T840 400 V560 H0 Z" fill="var(--a)" opacity=".18"/>'
    # campus: low buildings with windows, no bars
    '<g fill="var(--card)" stroke="var(--a)" stroke-width="2.5">'
    '<rect x="60" y="270" width="220" height="150" rx="10"/><rect x="300" y="300" width="150" height="120" rx="10"/></g>'
    + "".join(f'<rect x="{80 + i * 48}" y="300" width="30" height="36" rx="5" fill="#f2c46b" opacity=".75"/>' for i in range(4))
    + "".join(f'<rect x="{80 + i * 48}" y="356" width="30" height="36" rx="5" fill="#f2c46b" opacity=".55"/>' for i in range(4))
    + '<rect x="345" y="350" width="60" height="70" rx="6" fill="var(--a)" opacity=".55"/>'
    # path home
    '<path d="M375 420 C420 470 520 470 600 440 S700 400 730 380" fill="none" stroke="var(--a)" stroke-width="7" stroke-linecap="round" stroke-dasharray="2 16"/>'
    # house
    '<path d="M660 330 715 285 770 330" fill="none" stroke="var(--a)" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>'
    '<rect x="672" y="328" width="86" height="62" rx="6" fill="var(--card)" stroke="var(--a)" stroke-width="3"/>'
    '<rect x="704" y="350" width="22" height="40" rx="4" fill="#f2c46b"/>'
    '<g fill="var(--a)" opacity=".5"><circle cx="560" cy="300" r="26"/><circle cx="590" cy="320" r="20"/><rect x="566" y="320" width="6" height="60"/></g>'
    '</svg>')

JOURNEY = flow(["Arrive", "Plan", "Heal", "Learn", "Repair", "Earn trust", "Home"],
               ["Welcome, health|check, a room", "A release plan|from day one", "Mental health and|addiction care", "School, trades,|real work", "Restorative|justice", "More freedom,|step by step", "Housing, a job,|care that continues"])

DAY = flow(["Morning", "Learning", "Midday", "Work", "Afternoon", "Evening"],
           ["Breakfast cooked|on site", "Classes and|trade training", "Lunch together", "Paid jobs that|build skills", "Counseling,|groups, exercise", "Family calls,|faith, free time"])

SEPARATION = flow(["Rule broken", "Safe now", "Within 24 hours", "Every day", "Back home"],
                  ["Staff step in,|calm it down", "Move to the|separate unit", "Written reason|and a hearing", "Clinician visit,|time out, review", "Return as soon|as it is safe"])

RISK = ('<svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">'
    '<text x="20" y="34" font-size="16" font-weight="700" fill="var(--fg)">Risk of death after release, compared with the general public</text>'
    + "".join(f'<rect x="{120 + i * 210}" y="{270 - h}" width="120" height="{h}" rx="10" fill="var(--a)" opacity="{o}"/>'
              f'<text x="{180 + i * 210}" y="{258 - h}" text-anchor="middle" font-size="22" font-weight="700" fill="var(--fg)">{v}</text>'
              f'<text x="{180 + i * 210}" y="292" text-anchor="middle" font-size="14" fill="var(--mut)">{t}</text>'
              for i, (h, v, t, o) in enumerate([(200, "12.7x", "first 2 weeks", "1"), (55, "3.5x", "first 2 years", ".7"), (16, "1x", "general public", ".4")]))
    + '<text x="820" y="120" font-size="14" fill="var(--mut)">Drug overdose was</text><text x="820" y="140" font-size="14" fill="var(--mut)">the leading cause.</text>'
    '<text x="820" y="170" font-size="14" fill="var(--mut)">This is why care must</text><text x="820" y="190" font-size="14" fill="var(--mut)">not stop at the door.</text></svg>')

STATUS = ('<p class="notice"><b>An organization model, not a running prison.</b> Reformwell runs no facility and holds no contracts or licenses. '
          'Running a prison takes a contract with a public agency, so Reformwell would only ever operate under public law and public oversight. '
          'This site is our model and the public research behind it, in our own words.</p>')

# ---------------------------------------------------------------- home
PROMISES = ["The goal is release: every person leaves with a plan, a place to live and a way to earn.",
            "Staff are mostly social workers, counselors and mental health and addiction clinicians.",
            "A small safety team, trained to calm things down. No weapons inside.",
            "Every resident has a private room with a real door. No bars anywhere. No cameras inside rooms.",
            "Mental health and addiction care are free, for anyone, at any time.",
            "Everything residents need is free: food, clothing, hygiene, calls and letters home. No commissary.",
            "Good food, cooked fresh, eaten together.",
            "Open faith practice for every faith, and for people of none.",
            "Firm, clear rules, applied the same way to everyone.",
            "Run with AI for the paperwork, so people can spend their time with people.",
            "Public oversight, open inspection and published results."]

home = f"""<section class="hero"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="{SITE_ID}"></div>
<span class="eyebrow">A new prison model</span><h1>Built for the day people go home.</h1>
<p class="lede">Almost everyone who goes to prison comes back to our neighborhoods. Reformwell is a model for running prisons around that fact: care for the mind, learning that leads to work, a chance to repair harm, and a real path home. The goal is release, not a lifetime inside.</p>
<div class="btns"><a class="btn" href="/model/">See the model</a><a class="btn ghost" href="/research/">The research</a></div></div>
<div class="hero-art">{HERO_ART}</div></section>
{STATUS}
<section class="sec"><h2>Why a new model</h2><p class="sub">The numbers say the usual way is not working.</p>
{facts([("7 in 10", "people released from state prisons were arrested again within five years"), ("43%", "lower odds of returning to prison for people who took part in education inside"), ("1 in 3", "people in prison report a past mental health problem"), ("12.7x", "higher risk of death in the first two weeks after release")])}
<p>When people leave prison sick, unskilled, unhoused and alone, many go back. When they leave healthy, trained, housed and connected, far fewer do. That difference is what Reformwell is built to make.</p></section>
<section class="sec"><h2>The path, start to finish</h2><p class="sub">Every stay is planned around the way out.</p>
{diagram(JOURNEY, "Arrive, plan, heal, learn, repair harm, earn trust, go home")}
<div class="cards">
<a class="card" href="/model/" style="text-decoration:none"><h3>The model</h3><p>Who works here, how rooms are built, how the place is run and why.</p></a>
<a class="card" href="/daily-life/" style="text-decoration:none"><h3>Daily life</h3><p>Good food, free essentials, family contact, faith and an open community.</p></a>
<a class="card" href="/care/" style="text-decoration:none"><h3>Mental health and addiction care</h3><p>Free care at any time, and treatment that continues after release.</p></a>
<a class="card" href="/learning/" style="text-decoration:none"><h3>Learning and work</h3><p>School, college, trades and paid work that leads to real jobs.</p></a>
<a class="card" href="/restorative/" style="text-decoration:none"><h3>Restorative justice</h3><p>Facing the harm done, and repairing it where people want that.</p></a>
<a class="card" href="/reentry/" style="text-decoration:none"><h3>Coming home</h3><p>Housing, work, health care and support on the day of release and after.</p></a>
<a class="card" href="/safety/" style="text-decoration:none"><h3>Safety and rules</h3><p>Firm, fair rules, very few guards, and separation that follows best practice.</p></a>
<a class="card" href="/oversight/" style="text-decoration:none"><h3>Oversight and AI</h3><p>Public contracts, open inspection, published results, and how AI helps without deciding.</p></a>
</div></section>
<section class="sec split"><div><h2>What we have decided</h2>
<ul class="ticks" style="grid-template-columns:1fr">{"".join(f"<li>{esc(x)}</li>" for x in PROMISES)}</ul></div>
<div class="card"><h3>Firm, not harsh</h3><p>Safety comes from clear rules, enough staff who know every resident by name, and fast, fair responses when rules are broken. Fear and hardware do not make places safer. Relationships do.</p>
<p style="margin-top:14px"><a class="btn ghost" href="/safety/">How rules work</a></p></div></section>"""
W("/", "Reformwell | A prison model built around coming home", S["desc"], home)

# ---------------------------------------------------------------- the model
model = hero("The model", "How a Reformwell prison works",
    "Six ideas run through everything we do. Each one comes from research on what actually lowers crime after release, and each one is described in plain words below.",
    jump([("goal", "Release first"), ("staff", "Who works here"), ("rooms", "Rooms"), ("community", "Community"), ("rnr", "Right help"), ("ai", "AI")]))
model += STATUS
model += sec("goal", "Release first", "The goal is going home", f"""<p>Reformwell holds people who have been sentenced by a court. We do not decide how long anyone stays: courts and the law do. What we decide is what that time is used for, and our answer is simple: getting ready to go home and stay home.</p>
{ul(["A release plan is written in the first weeks, with the person, and updated every month.", "Every service inside is chosen because it helps life outside: health, learning, work, family and housing.", "Freedom grows step by step as people show they are ready, ending in a move to a transition home near where they will live.", "We measure ourselves by what happens after release, not by how full our beds are."])}""")
model += sec("staff", "Who works here", "Social workers, not guards", f"""<p>Most people in prison have been through trauma, addiction, mental illness or poverty, often all four. So most of our staff are the people trained to help with that.</p>
{kv([("Social workers and case managers", "Each resident has one who knows their story, builds their release plan with them and stays with them to the end."), ("Mental health and addiction clinicians", "Counselors, therapists, nurses and doctors, on site every day."), ("Peer mentors", "People who have been to prison and rebuilt their lives, trained to guide others through it."), ("Teachers and trades instructors", "School, college classes and hands-on trade training."), ("Cooks and facility staff", "Good food and a clean, working building, with residents learning alongside them."), ("A small safety team", "Trained in calming things down, crisis response and first aid. Unarmed inside.")])}
<p>Every person on staff, whatever their job, is trained in de-escalation and crisis response, and spends their day among residents, not behind glass. International prison guidance calls this <b>dynamic security</b>: staff who know people well notice trouble early and settle it before it grows.</p>""")
model += sec("rooms", "Rooms", "A private room with a real door", f"""<p>Every resident has a private room of their own: a bed, a desk, a window, storage and a real door. There are <b>no bars anywhere</b> in the building. The outer edge is secure, built like a campus wall, not a cage.</p>
{ul(["No cameras or microphones inside rooms, ever. Rooms are private.", "Cameras only at entrances, the outer edge and some shared spaces, never in bathrooms or showers.", "Instead of cameras, staff check on people in person: a knock and a word, more often in the first days, which are the riskiest.", "Rooms are built with safe fixtures that reduce the risk of self-harm, following suicide prevention guidance for custody."])}
<p>Research and the people who live in prisons agree that privacy, quiet and a door you can close lower stress, fights and self-harm. Single rooms are also what international minimum rules prefer.</p>""")
model += sec("community", "Community", "An open community, not a cell block", f"""<p>Residents live in small houses of about a dozen rooms around a shared kitchen and living room. They move around the campus to classes, work, meals, care and faith services during the day. Each house has a council that meets every week with staff to raise problems and suggest changes.</p>
<p>The aim is a place that feels like a strict, well-run community, so that the habits people practice inside are the ones they need outside: getting up, showing up, working, cooking, solving problems with words.</p>""")
model += sec("rnr", "The right help", "The right help for each person", f"""<p>Decades of research point to three rules for help that works, often called risk, need and responsivity:</p>
{ul(["<b>Risk:</b> give the most intensive help to the people most likely to reoffend. Too much programming for people at low risk can actually make things worse.", "<b>Need:</b> work on the things that drive crime and can change: thinking patterns, addiction, unemployment, the people around someone.", "<b>Responsivity:</b> teach in the way each person learns best, with methods proven to work, such as cognitive behavioral therapy."])}
<p>Each resident's plan is built on a careful, human-led assessment of these, reviewed with them regularly.</p>""")
model += sec("ai", "AI", "Run with AI, decided by people", f"""<p>Reformwell is run with AI. It handles the work that buries staff in paperwork today, so social workers and clinicians can spend their time with people.</p>
{ul(["Scheduling classes, care, visits, work and meals.", "Keeping records accurate and up to date, and drafting notes for staff to check.", "Coordinating care across clinicians, so nothing falls through the cracks.", "Reentry planning: finding housing, jobs, training and clinics near where each person will live, and lining them up before release."])}
<p><b>AI never decides anything about a person.</b> Discipline, separation, privileges, health care and release recommendations are always decided by accountable people, who can explain their reasons. AI does not watch residents, does not listen to them and is never used inside rooms. Resident records are private, kept to what care needs, and never sold or used to train outside systems. <a href="/oversight/#ai">More on our AI rules</a>.</p>""")
W("/model/", "The model | Reformwell", "How a Reformwell prison works: release first, social-worker staff, private rooms with no bars, an open community, the right help for each person, and AI that helps but never decides.", model)

# ---------------------------------------------------------------- daily life
life = hero("Daily life", "A day that builds a life",
    "Days are full and structured, like a job and a school rolled into one, with time for family, faith and rest.")
life += sec("day", "A typical day", "From breakfast to lights out", diagram(DAY, "Morning breakfast, learning, lunch, work, counseling and exercise, evening family calls and faith") +
    "<p>Everyone has a full weekday schedule of learning, work and care. Evenings and weekends are for family, faith, exercise, hobbies and rest.</p>")
life += sec("free", "Free essentials", "Everything people need, free", f"""<p>Nobody should leave prison in debt, or go without soap because their family can't send money. At Reformwell, everything a resident needs is provided free:</p>
{ul(["Three good meals a day and healthy snacks.", "Clothing, shoes and bedding.", "Soap, toothpaste, hygiene and period products.", "Phone and video calls and letters with family and friends.", "Books, writing supplies and learning materials.", "Health, dental, eye, mental health and addiction care."])}
<p>There is no commissary and no charges for anything. Fees and debts from prison follow people home and make it harder to rebuild. We remove them.</p>""")
life += sec("food", "Food", "Good food, cooked fresh", f"""<p>Food is cooked fresh on site, much of it by residents learning to cook as a trade. Meals are eaten together in each house or in shared dining rooms. Menus follow sound nutrition guidance and meet medical, religious and cultural needs.</p>
<p>It matters for more than comfort. In controlled trials in prisons, adding the vitamins, minerals and healthy fats people were missing led to clearly fewer violent and rule-breaking incidents. Good food is part of safety.</p>""")
life += sec("family", "Family", "Staying close to family", f"""<p>Visits are encouraged, in warm rooms where children can play. Calls and video visits are free. We place people as close to home as the law and space allow, and help families with travel.</p>
<p>One large state study found that people who were visited in prison were less likely to commit a new crime after release, and less likely to be sent back for breaking the rules of supervision. Each family tie helps.</p>""")
life += sec("faith", "Faith", "Open faith for everyone", f"""<p>Residents can practice any faith, or none. Faith groups meet freely on campus, leaders of every tradition are welcome to visit, and people can keep religious diets, holy days and items. Taking part is always voluntary and never earns or costs anyone anything.</p>""")
W("/daily-life/", "Daily life | Reformwell", "Daily life in a Reformwell prison: a full day of learning, work and care, free essentials with no commissary, good food, family contact and open faith.", life)

# ---------------------------------------------------------------- care
care = hero("Care", "Mental health and addiction care, free, any time",
    "Mental illness and addiction drive a large share of crime and of returns to prison. So care is at the center of the model, open to anyone who asks, whenever they ask.")
care += sec("why", "Why it matters", "Most people inside need care", f"""{facts([("37%", "of people in state and federal prisons said a professional had told them they had a mental health problem"), ("About 6 in 10", "people in state prisons met the criteria for drug dependence or abuse"), ("12.7x", "higher risk of death in the first two weeks after release, mostly from overdose")])}""")
care += sec("mind", "Mental health", "Care for the mind", ul([
    "A full mental health check on arrival, and a clinician assigned to everyone who wants one.",
    "Talk therapy, including cognitive behavioral therapy, the method with the strongest record of cutting reoffending.",
    "Trauma care, because most people in prison have lived through serious trauma.",
    "Medication when it helps, prescribed and reviewed by doctors.",
    "Walk-in support at any hour, and a crisis team on site day and night."]))
care += sec("addiction", "Addiction", "Treating addiction as a health problem", ul([
    "Medicines for opioid and alcohol addiction, offered to everyone who needs them, and continued after release without a gap.",
    "Recovery houses on campus that work like therapeutic communities, where residents help each other stay sober.",
    "Peer recovery coaches who have been through it themselves.",
    "Overdose reversal medicine and training for every resident before they leave.",
    "Prevention classes open to everyone, not only those with a diagnosis."]) +
    "<p>When one state began offering all three approved medicines for opioid addiction to everyone in its prisons and jails, deaths from overdose among people recently released fell by about 60 percent in the first year.</p>")
care += sec("after", "After release", "Care that doesn't stop at the door", diagram(RISK, "Risk of death is 12.7 times higher than the general public in the first two weeks after release, and 3.5 times higher in the first two years") +
    "<p>Before anyone leaves, they have appointments booked with a clinic near home, health coverage set up, a supply of their medicines, and a peer coach who will meet them in the first days.</p>")
W("/care/", "Mental health and addiction care | Reformwell", "Free mental health and addiction care at any time: therapy, trauma care, medicines for addiction, recovery houses and care that continues after release.", care)

# ---------------------------------------------------------------- learning
learn = hero("Learning and work", "Learning that leads to work",
    "Education is one of the best-proven ways to cut crime after release. Everyone at Reformwell learns, and everyone who can, works.")
learn += sec("evidence", "The evidence", "What education does", facts([("43%", "lower odds of returning to prison for people who took part in education inside"), ("13%", "higher odds of finding a job after release"), ("2023", "the year federal college grants opened again to students in prison")]) +
    "<p>Those figures come from the largest review of prison education studies. It found the benefits held across basic education, high school equivalency, college and job training.</p>")
learn += sec("school", "School", "From reading to college", ul([
    "Reading, writing and math for anyone who needs them, at their own pace.",
    "High school equivalency for everyone who hasn't finished.",
    "College classes for credit, taught by accredited colleges, so credits carry over after release.",
    "Learning support for people with learning differences, which are common in prison."]))
learn += sec("trades", "Trades", "Trades that are hiring", ul([
    "Cooking and food service, in our own kitchens.",
    "Building trades: carpentry, electrical, plumbing and heating and cooling.",
    "Landscaping, farming and grounds care.",
    "Computers, office and bookkeeping skills.",
    "Commercial driving and warehouse skills, taught up to the license or certificate."]) +
    "<p>We pick trades by what employers near our residents' homes are actually hiring for, and teach them to the certificate employers ask for.</p>")
learn += sec("work", "Work", "Real work, fair pay", "<p>Residents who can work hold real jobs on campus, in kitchens, maintenance, grounds, the library and as peer tutors, and are paid fairly for it. Part of their pay is saved for them, so everyone leaves with money of their own. Work builds the habits and the references people need for their first job outside.</p>")
W("/learning/", "Learning and work | Reformwell", "Education and job training at Reformwell: reading to college, trades that are hiring, and real paid work, the best-proven ways to cut crime after release.", learn)

# ---------------------------------------------------------------- restorative
rj = hero("Restorative justice", "Repairing harm",
    "Crime hurts real people. Restorative justice brings the people affected together, when they want to, to talk about the harm and agree on how to repair it.")
rj += sec("what", "What it is", "Accountability that means something", f"""<p>Punishment alone asks only what rule was broken and what the punishment is. Restorative justice asks who was hurt, what they need, and who has to make it right. It is always voluntary for the person harmed.</p>
{ul(["<b>Victim awareness classes:</b> residents learn how crime affects victims, families and neighborhoods.", "<b>Facilitated meetings:</b> when a victim asks for one, a trained facilitator brings them together with the person who harmed them, carefully prepared on both sides.", "<b>Letters of accountability:</b> written, held and only sent if the victim wants to receive them.", "<b>Repair inside:</b> conflicts between residents are handled in circles where people face each other and agree on what to do."])}""")
rj += sec("evidence", "The evidence", "What the research shows", "<p>A major review of controlled trials found that face-to-face restorative meetings modestly reduced repeat offending, and victims who took part were much more satisfied, less afraid and less angry than victims whose cases went the usual way. In several trials, the reduction in crime was larger for violent crimes than for property crimes.</p>")
rj += sec("victims", "Victims first", "Victims are never pressured", "<p>Nobody harmed by a crime is ever asked to forgive, to meet anyone or to take part at all. Victim services are offered separately, and victims can choose to be kept informed about release dates and the plan for the person who harmed them.</p>")
W("/restorative/", "Restorative justice | Reformwell", "Restorative justice at Reformwell: voluntary, facilitated repair of harm, which research shows lowers repeat crime and helps victims.", rj)

# ---------------------------------------------------------------- reentry
re_ = hero("Coming home", "The day of release is a beginning",
    "The first days and weeks after prison are the most dangerous and the most important. We plan for them from the first day inside.")
re_ += sec("steps", "Step by step", "More freedom as people are ready", ul([
    "Freedom grows in steps as people meet their goals: more movement around campus, then work or study outside during the day where the law allows.",
    "In the last months, residents move to a transition home near where they will live, with staff support.",
    "Every step is decided by staff who know the person, with written reasons and a clear way to move forward."]))
re_ += sec("leave", "On the day", "Nobody leaves with nothing", "<p>Every person leaves Reformwell with:</p>" + ul([
    "A safe place to live, lined up and visited before release.",
    "A job, a place in a training program or school, or a job search with a coach already started.",
    "An ID card, birth certificate and Social Security card.",
    "Health coverage, a supply of their medicines and appointments booked.",
    "Overdose reversal medicine.",
    "Their savings from work inside.",
    "A phone, clothes for work and a ride home.",
    "A case manager and a peer mentor who stay in touch for at least a year."]))
re_ += sec("housing", "Housing", "A home first", "<p>People who leave prison with nowhere to live are far more likely to return. In one state program that gave people leaving prison housing and support for their first months, participants had fewer new crimes and fewer returns to prison for new crimes than similar people without it. Reformwell lines up housing before release, from family homes to recovery houses and supported apartments.</p>")
re_ += sec("jobs", "Work", "A job, fast", "<p>Trials of transitional jobs, paid work offered right after release with coaching toward a permanent job, found they cut returns to prison, especially for people who started within three months of getting out. We help every resident start work as soon as possible, ideally the week they leave.</p>")
re_ += sec("measure", "How we measure", "Success is measured outside", "<p>We judge ourselves by what happens after release: new convictions, returns to prison, housing, jobs, health and overdose deaths, at one, three and five years. The results will be published in full, good or bad. For comparison, the best-known lower-recidivism systems see about one in five people convicted again within two years.</p>")
W("/reentry/", "Coming home | Reformwell", "Reentry at Reformwell: a release plan from day one, step-by-step freedom, and housing, work, health care and support on the day of release.", re_)

# ---------------------------------------------------------------- safety and rules
safe = hero("Safety and rules", "Firm, fair and safe",
    "A place without bars or weapons still needs clear rules and real consequences. Ours are firm, applied the same way to everyone, and based on what works.")
safe += sec("rules", "The rules", "Clear rules from day one", ul([
    "Every resident gets the rules in writing on arrival, in plain words and in their own language, and they are explained in person.",
    "The same rules apply to everyone, every time.",
    "Small problems are handled quickly, with a conversation, a restorative circle or the loss of a privilege for a short time.",
    "Crimes are crimes: they are reported to the police and prosecutors, exactly as they would be outside."]))
safe += sec("staffing", "Safety staffing", "Very few guards, and a lot of staff", f"""<p>Reformwell has a small safety team rather than a large guard force. That only works with enough staff overall, and with every staff member trained to keep the peace. Best practice says:</p>
{ul(["Enough staff on every shift that everyone is known by name and nobody is left unsupervised for long. Contracts set the minimums, and we meet or exceed them.", "Staff spend their day among residents, talking and working with them, which is how trouble is spotted early.", "Every staff member is trained in de-escalation, crisis response, mental health first aid and first aid.", "No weapons inside the campus. The safety team is trained in safe, minimal ways to stop violence when talking fails.", "A written plan, agreed with local emergency services, for the rare emergency staff cannot handle alone."])}""")
safe += sec("separation", "Separation", "Separation, done right", diagram(SEPARATION, "A rule is broken, staff calm it down, the person moves to the separate unit, a written reason and hearing within 24 hours, daily clinician visits and reviews, return as soon as it is safe") +
    f"""<p>When someone commits violence, threatens others, brings in weapons or drugs, or tries to escape, they are separated from the open community. There is no option and no exception. But separation is not a dark cell, because long isolation does lasting harm and makes people more dangerous, not less.</p>
{kv([("Where", "A separate, calm unit with private rooms, away from the open community."), ("Time out of the room", "At least four hours a day with staff, programs, exercise and fresh air."), ("Care", "A mental health clinician sees the person every day. Visits, calls and meals continue."), ("Fairness", "A written reason, a hearing within 24 hours and a right to appeal."), ("How long", "Only as long as needed to be safe, reviewed every day. Never more than 15 days in a row, and never more than 20 days in any 60."), ("Who is never separated", "People with serious mental illness, pregnant women and people at risk of suicide get intensive care instead.")])}
<p>Those limits follow the international minimum rules for the treatment of prisoners, which ban isolation beyond 15 days, and the strictest state laws in the country. Research also shows that people held in solitary confinement are more likely to die after release, including from suicide and overdose.</p>""")
W("/safety/", "Safety and rules | Reformwell", "How Reformwell keeps people safe without bars or weapons: clear rules, enough well-trained staff, and separation that follows best practice.", safe)

# ---------------------------------------------------------------- oversight
ov = hero("Oversight", "Public oversight, open results",
    "Prisons hold people's liberty on the public's behalf. That power belongs to the public, so Reformwell would only ever work under public contracts, public law and public scrutiny.")
ov += STATUS
ov += sec("contracts", "Contracts", "Only under public contract", f"""<p>Only a public agency can send someone to prison. In the United States, about 8 in every 100 people in state and federal prisons are held in privately run prisons, always under contract with a public agency. Reformwell would work the same way, and nowhere it is not allowed.</p>
<p>Privately run prisons are often criticized for earning more when beds stay full. Our model turns that around:</p>
{ul(["We would ask to be paid for results after release, such as fewer returns to prison, stable housing and jobs, not for keeping beds full.", "We will never accept a guaranteed occupancy rule or a minimum number of prisoners.", "We will never lobby for longer sentences or more prisons.", "Everything we save goes back into care, learning and reentry."])}""")
ov += sec("inspection", "Inspection", "Open doors to inspectors", ul([
    "Independent inspectors, oversight boards and courts can visit at any time, unannounced, and speak privately with any resident.",
    "Residents can raise complaints to an outside body without going through staff.",
    "We follow the international minimum rules for the treatment of prisoners, and every law and standard in our contracts.",
    "Every death, serious injury and use of force is reviewed by an outside body and reported publicly."]))
ov += sec("data", "Open results", "Results anyone can read", "<p>We will publish our results regularly: reoffending, returns to prison, housing and jobs after release, health outcomes, use of separation, use of force, complaints and staffing. Numbers will be counted the same way public agencies count them, so anyone can compare.</p>")
ov += sec("ai", "AI rules", "How we use AI", ul([
    "AI handles operations: schedules, records, care coordination and reentry planning.",
    "People make every decision about people: discipline, separation, privileges, care and release recommendations. Each one has a named, accountable person behind it, with written reasons.",
    "No automated risk scores decide anything. Risk tools can carry bias against some groups, so any tool we use is tested for fairness, explained to the person and always checked by a trained human.",
    "AI never watches or listens to residents, and is never used inside rooms.",
    "Records stay private, hold only what care needs, are never sold, and are never used to train outside systems.",
    "We follow published frameworks for managing AI risk, and inspectors can review how our systems work."]))
W("/oversight/", "Oversight and AI | Reformwell", "Reformwell would only operate under public contract and oversight: paid for results not beds, open inspection, published results, and AI that never decides about people.", ov)

# ---------------------------------------------------------------- glossary
TERMS = [
    ("Recidivism", "When someone who has been convicted commits another crime, usually counted as a new arrest, conviction or return to prison within a set time."),
    ("Reentry", "Leaving prison and returning to life in the community."),
    ("Rehabilitation", "Helping someone change the things that led to crime, so they can live a law-abiding life."),
    ("Resident", "Our word for a person living in a Reformwell prison."),
    ("Release plan", "A written plan, made with each resident, for where they will live, work and get care after release."),
    ("Case manager", "The staff member, usually a social worker, who coordinates each resident's plan and support."),
    ("Peer mentor", "Someone who has been to prison and rebuilt their life, trained to guide others."),
    ("Risk, need and responsivity", "Three rules for effective help: match intensity to risk, work on the needs that drive crime, and teach in ways each person can use."),
    ("Cognitive behavioral therapy", "A practical talk therapy that helps people notice and change the thoughts and habits that lead to harmful choices."),
    ("Therapeutic community", "A shared living unit where residents in recovery help each other change, with staff support."),
    ("Medicines for addiction", "Approved medicines that reduce cravings and overdose risk for opioid and alcohol addiction."),
    ("Overdose reversal medicine", "A medicine, given as a nasal spray or shot, that can quickly reverse an opioid overdose."),
    ("Restorative justice", "A way of responding to crime that brings the people affected together, voluntarily, to repair harm."),
    ("Dynamic security", "Keeping a prison safe through good relationships, constant contact and knowing residents well, rather than relying only on walls and locks."),
    ("De-escalation", "Calming a tense situation with words, space and time before it turns violent."),
    ("Separation", "Moving someone out of the open community for a short time after serious rule-breaking, with daily care and time out of their room."),
    ("Solitary confinement", "Holding someone alone for 22 hours or more a day without meaningful human contact. International rules ban it beyond 15 days in a row."),
    ("Transitional job", "Paid work offered right after release, with coaching toward a permanent job."),
    ("Transition home", "A home near where a resident will live, where they spend their last months before full release."),
    ("Commissary", "A store inside many prisons where people buy food and essentials. Reformwell has none: essentials are free."),
    ("Public oversight", "Inspection, reporting and control by public agencies, courts and independent bodies acting for the public."),
    ("Organization model", "How an organization is set up and run, published so anyone can copy it."),
]
gl = hero("Glossary", "Glossary", "Every term on this site, in one or two plain sentences.")
gl += '<section class="dz" style="border-top:0"><div class="prose"><dl class="gl">' + "".join(f"<dt>{esc(t)}</dt><dd>{esc(d)}</dd>" for t, d in TERMS) + "</dl></div></section>"
W("/glossary/", "Glossary | Reformwell", "Plain definitions of the prison, care and reentry terms used on this site.", gl)

# ---------------------------------------------------------------- shared: fair pay, careers, privacy
W("/fair-pay/", "Fair pay and Bitcoin bonuses | Reformwell", "How Reformwell would pay its team: part-time roles paid by the hour, daily Bitcoin bonuses, no tipping.", fair_pay(S))
W("/careers/", "Careers | Reformwell", "The people we hope to work with: social workers, clinicians, peer mentors, teachers and a small safety team. We look for builders, or those aspiring to become one.", careers(S))
write(os.path.join(OUT, "careers", "careers.js"), CAREERS_JS)
open(os.path.join(OUT, "careers", "index.html"), "a").write('<script src="careers.js" defer></script>\n')

priv = hero("Privacy", "Privacy", "This site has no accounts, no ads and no tracking cookies.") + """<section class="priv"><div class="prose">
<h2>Visitor count</h2><p>The home page shows a simple visitor count. It stores a running total and a number in your own browser, nothing about who you are.</p>
<h2>What you send us</h2><p>If you send us a careers request, we keep only what you write, and use it only to reply.</p>
<h2>Residents' privacy</h2><p>If Reformwell ever runs a facility, residents' rooms will have no cameras or microphones, their records will hold only what their care needs, and their information will never be sold or used to train outside systems.</p>
<h2>Sign-in</h2><p>This site has no accounts. Any sign-in we add will use BioLock only: your fingerprint or face, with no passwords.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></div></section>"""
W("/privacy/", "Privacy | Reformwell", "How Reformwell handles privacy on this site, and how it would protect residents' privacy.", priv)

nf = hero("Not found", "This page doesn't exist", 'Try the <a href="/">home page</a>.')
write(os.path.join(OUT, "404.html"), pg("Not found | Reformwell", "Page not found.", nf, "/404"))
write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\n")

import shutil
for n in ("visitor-odometer.v1.css", "visitor-odometer.v1.js"):
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "lenswell.ai", "assets", n), os.path.join(OUT, "assets", n))
js = os.path.join(OUT, "assets", "visitor-odometer.v1.js")
s = open(js).read()
if "'reformwell'" not in s:
    s2 = re.sub(r"'(\w+)'\]\)", r"'\1', 'reformwell'])", s, count=1)
    open(js, "w").write(s2)
print("reformwell.ai built")
