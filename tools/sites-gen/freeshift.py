"""Builds freeshift.ai (multi-page). Run `python3 tools/sites-gen/freeshift.py`, then
`python3 tools/research-gen/build.py freeshift.ai`, `python3 tools/site-shell/apply.py`,
`python3 tools/careers-template/apply.py freeshift.ai`, push main.
Images: domain-sites/freeshift.ai/img/*.webp from tools/sites-gen/gen.py freeshift.ai (prompts.json).
Shell, CSS, fair pay and careers come from grove.py (the shared multi-page template).
Freeshift = our shared staffing company (HQ Gig Harbor, WA near Seattle; Brad moved it from Austin 2026-12-02): hires once, places people at every partner company.
Brad 2026-12-02: it uses Paywell (paywell.company) and our holistic clinics (Clearmeadow: health, eye care, gym),
so this site names and links both (an exception to the independent-brands rule)."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Homegrove ----------")])  # esc, CSS, img, page, rel, write, fair_pay, careers, CAREERS_JS

ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#0d6b5e"/>'
        '<path d="M13 19h17l-5-5M35 29H18l5 5" fill="none" stroke="#f2fbf8" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="36" cy="19" r="3.4" fill="#ffb648"/></svg>')

_img = img
def img(name, alt, prio=False):
    """Real photo when it exists; until then a clean drawn panel (never a broken image)."""
    if os.path.exists(os.path.join(ROOT, "freeshift.ai", "img", name + ".webp")):
        return _img(name, alt, prio)
    return ('<div class="ph" role="img" aria-label="' + esc(alt) + '"><svg viewBox="0 0 840 560" style="display:block;width:100%;height:auto">'
            '<rect width="840" height="560" fill="var(--soft)"/>'
            '<g fill="none" stroke="var(--a)" stroke-width="18" stroke-linecap="round" stroke-linejoin="round" opacity=".85">'
            '<path d="M250 230h300l-80-80M590 330H290l80 80"/></g><circle cx="610" cy="230" r="30" fill="var(--a)"/></svg></div>')

S = dict(domain="freeshift.ai", name="Freeshift", icon=ICON,
    c=dict(bg="#f6faf8", fg="#0f1f1b", mut="#4f625d", card="#ffffff", line="#dce8e4", a="#0d6b5e", aT="#ffffff", soft="#e6f2ee",
           dbg="#0b1513", dfg="#e8f3ef", dmut="#9fb6b0", dcard="#12201d", dline="#22352f", da="#5fd3bd", daT="#0b1513", dsoft="#182a26"),
    nav=[("/how-it-works/", "How it works"), ("/anywhere/", "Work anywhere"), ("/companies/", "For companies"), ("/health/", "Health")],
    desc="Freeshift is a staffing company that hires you once, then lets you work at any of our partner companies, in any city we serve, whenever you want. Part-time, paid by the hour, with a Bitcoin bonus every day.",
    careers="We're hiring people for every kind of work our partner companies do: clinics, grocery stores, restaurants, home services, workshops, pet care, shipping and offices, plus recruiters, payroll and onboarding specialists and consultants for our own team.",
    llms="Freeshift is a staffing and consulting company headquartered in Gig Harbor, Washington. It hires each person once as an hourly employee and places them at many partner companies, in any city and country it serves. Team members start and stop work whenever they want, pick their own shifts, move between companies and cities freely, and work part-time up to 39 hours a week across all companies combined. They are paid by the hour at or above minimum wage, plus a Bitcoin bonus every day, paid automatically, with no tipping. Pay, shifts and ratings run on Paywell (paywell.company). Health care, eye care and a gym come through Clearmeadow holistic clinics (clearmeadow.ai). Sign-in uses passkeys only. Freeshift is opening now; shifts open as partner companies open.")

PAYWELL = '<a href="https://paywell.company/" rel="noopener">Paywell</a>'
CLEARMEADOW = '<a href="https://clearmeadow.ai/" rel="noopener">Clearmeadow</a>'
PRE = '<p class="notice"><b>Opening now.</b> Freeshift is starting in Gig Harbor, Washington, near Seattle. Shifts open as our partner companies open in each city.</p>'

EXTRA_CSS = """<style>
.dz{border-top:1px solid var(--line);padding:56px 0}.dz:first-of-type{border-top:0}
.dz .split{align-items:start}.dz .tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.dz ul.ticks{grid-template-columns:1fr}
.src{font-size:15px;color:var(--mut)}.src a{color:var(--a)}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin:0 0 8px}
.stats div{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px 20px}.stats b{display:block;font-size:26px;letter-spacing:-.02em;color:var(--a)}.stats span{color:var(--mut);font-size:15px}
</style>"""


def pg(title, desc, body, path, ld=None):
    out = page(S, title, desc, body, path, ld)
    out = out.replace("</head>", EXTRA_CSS + "</head>", 1)
    foot = ('<footer><span>Freeshift</span><a href="/how-it-works/">How it works</a><a href="/fair-pay/">Fair pay</a>'
            '<a href="/careers/">Careers</a><a href="/privacy/">Privacy</a></footer>')
    out = re.sub(r"<footer>.*?</footer>", lambda _: rel(foot, path), out, count=1, flags=re.S)
    return out


def src(*links):
    return '<p class="src">Sources: ' + " · ".join(f'<a href="{u}" rel="noopener">{esc(t)}</a>' for t, u in links) + "</p>"


OUT = os.path.join(ROOT, S["domain"])

FEATS = [
    ("Hired once", "Join one time. After that, every partner company we serve is open to you, with no new interview and no new paperwork."),
    ("Start and stop anytime", "No set schedule. Pick up a shift for this afternoon, drop one you can't make, take a week off. You decide."),
    ("Go anywhere", "Move to a new city or a new kind of work whenever you want. Your ratings, tier and pay history come with you."),
    ("Paid by the hour, every week", "A guaranteed hourly wage that meets or beats the law where you work, paid in dollars."),
    ("A Bitcoin bonus every day", "On top of your wage, a bonus paid out automatically every day, growing with your ratings and your tier."),
    ("Health, eyes and a gym", "Health care, eye care and a place to work out, all in one place, through our holistic clinics."),
]


def home():
    fc = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in FEATS)
    body = f"""<section class="hero"><div><span class="eyebrow">Freeshift Staffing</span><h1>Work when you want. Where you want.</h1>
<p class="lede">We hire you once. Then you can work at any of our partner companies, in any city we serve, starting and stopping whenever you like.</p>
{PRE}<div class="btns"><a class="btn" href="/careers/">Join our team</a><a class="btn ghost" href="/how-it-works/">How it works</a></div></div>
{img("hero", "A group of team members in different work clothes walking together along a Gig Harbor waterfront street", True)}</section>
<section class="sec"><h2>One team, many kinds of work</h2><p class="sub">Our team works across clinics, grocery stores, restaurants, home services, workshops and more. Try one, then another. Stay where you love it.</p>
<div class="tiles">
<a class="d" href="/how-it-works/#shifts">{img("grocery", "A team member stocking fresh produce in a neighborhood grocery store")}<div class="t"><h3>Stores and markets</h3><p>Stocking, checkout, local trading and consignment.</p></div></a>
<a class="d" href="/how-it-works/#shifts">{img("clinic", "A front-desk team member greeting a visitor at a bright holistic clinic")}<div class="t"><h3>Clinics and care</h3><p>Front desk, wellness and support roles.</p></div></a>
<a class="d" href="/how-it-works/#shifts">{img("home", "Two team members installing storm shutters on a Florida home")}<div class="t"><h3>Homes and trades</h3><p>Home services, installs and workshops.</p></div></a>
</div></section>
<section class="sec"><h2>Why Freeshift</h2><p class="sub">Most jobs ask you to fit your life around a schedule. We built the opposite: the work fits around you.</p>
<div class="cards">{fc}</div></section>
<section class="sec split"><div>{img("shift", "A young man on a porch picking up a work shift on his phone")}</div><div><h2>Pick up a shift in seconds</h2>
<p>Every open shift at every partner company near you shows up on your phone. Tap one to take it. Can't make it after all? Drop it, no penalty, and it goes right back for someone else.</p>
<p>Shifts, pay, bonuses and ratings all live in one place: {PAYWELL}, signed in with a passkey. No passwords.</p>
<a class="btn" href="/how-it-works/">See how it works</a></div></section>
<section class="sec split flip"><div>{img("move", "A woman with a backpack walking through a bright train station to a new city")}</div><div><h2>Take your work with you</h2>
<p>Moving? Change your home city in the app. If we already work there, you can pick up shifts the same day. Your tier and ratings travel with you.</p>
<p>We started in Gig Harbor, Washington, and we register in each new state and country as our partner companies open there.</p>
<a class="btn ghost" href="/anywhere/">Where we work</a></div></section>
<section class="sec split"><div>{img("gym", "People working out in a bright, simple workout space with wooden floors")}</div><div><h2>Health care, eye care and a gym</h2>
<p>Our team gets health care, eye care and a place to work out through {CLEARMEADOW}, our holistic clinics. One stop, close to where you work.</p>
<a class="btn ghost" href="/health/">About team health</a></div></section>
<section class="sec split flip"><div>{img("team", "A team of part-time workers having a morning huddle outside a grocery store")}</div><div><h2>For companies</h2>
<p>Partner companies post the shifts they need and our team fills them. We employ, pay, insure and support every person, and we consult on scheduling and hiring so the work runs smoothly.</p>
<a class="btn ghost" href="/companies/">Work with us</a></div></section>"""
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Freeshift", "url": "https://freeshift.ai/", "description": S["desc"],
          "address": {"@type": "PostalAddress", "addressLocality": "Gig Harbor", "addressRegion": "WA", "addressCountry": "US"}}
    write(os.path.join(OUT, "index.html"), pg("Freeshift | Work when you want, where you want", S["desc"], body, "/", ld))


STEPS = [
    ("Send a request", "Fill in your name, email and a short message on our Careers page."),
    ("Make your account", "Create your Paywell account with a passkey. No password to remember."),
    ("Tax forms online", "Fill in your federal W-4, and your state's form where there is one, right on your phone."),
    ("A quick video ID check", "Show your ID documents on a short live video call. We confirm you can work in the U.S. with E-Verify, usually in seconds."),
    ("Add how you get paid", "A bank account for your hourly pay, and a Bitcoin wallet for your daily bonus."),
    ("Start picking shifts", "You're approved. Every open shift you qualify for shows up right away."),
]


def how():
    st = "".join(f'<div class="step"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in STEPS)
    body = f"""<section class="hero"><div><span class="eyebrow">How it works</span><h1 class="sm">Join once. Work anywhere.</h1>
<p class="lede">From your first request to your first shift can take one sitting, all online. After that, you set your own schedule.</p>
<div class="btns"><a class="btn" href="/careers/">Join our team</a></div></div>
{img("signup", "A woman signing up for work on a laptop at her kitchen table")}</section>
<section class="sec"><h2>Joining takes minutes</h2><p class="sub">Everything happens online. You'll need a photo ID and a few minutes.</p><div class="steps">{st}</div></section>
<section class="sec split" id="shifts"><div>{img("kitchen", "Cooks working side by side in a bright restaurant kitchen")}</div><div><h2>Shifts, your way</h2>
<ul class="ticks"><li>See every open shift you qualify for, at every partner company near you.</li><li>Tap to take one. First come, first served.</li><li>Drop a shift anytime, with no penalty.</li><li>Work as much or as little as you want, up to 39 hours a week across all companies.</li><li>Take days off whenever you want. No one to ask.</li></ul>
<p>Some work needs a license or permit, like food handling or driving. Those shifts open once you add your license.</p></div></section>
<section class="sec split flip"><div>{img("rating", "A customer handing a phone back to a home-services worker after rating the visit")}</div><div><h2>Ratings that travel with you</h2>
<p>Customers and teammates rate your work for free. Good ratings raise your daily bonus and help you move up our three tiers: Explorer, Builder and Guide.</p>
<p>Your ratings, tier and pay history belong to you, not to one company. Switch companies or cities and they come along.</p>
<a class="btn ghost" href="/fair-pay/">How our pay works</a></div></section>
<section class="sec"><h2>Questions</h2>
<details><summary>Do I have to work a minimum number of hours?</summary><p>No. Work as much or as little as you want, up to 39 hours a week.</p></details>
<details><summary>Can I work for more than one company?</summary><p>Yes. That's the point. You're employed by Freeshift, so every partner company we serve is open to you.</p></details>
<details><summary>Am I an employee or a contractor?</summary><p>An employee. Everyone on our team is an hourly employee, with every protection that comes with that.</p></details>
<details><summary>Do I get tips?</summary><p>No. We don't allow tipping. Instead, you get a Bitcoin bonus every day, paid out automatically, that grows with your ratings.</p></details>
<details><summary>How do I sign in?</summary><p>With a passkey on your phone or computer, through {PAYWELL}. There are no passwords.</p></details>
</section>"""
    write(os.path.join(OUT, "how-it-works", "index.html"), pg("How it works | Freeshift", "How Freeshift works: join once online in minutes, pick your own shifts at any partner company, move anywhere, and get paid by the hour plus a daily Bitcoin bonus.", body, "/how-it-works/"))


def anywhere():
    body = f"""<section class="hero"><div><span class="eyebrow">Work anywhere</span><h1 class="sm">Starting in Gig Harbor. Going everywhere.</h1>
<p class="lede">Our home base is Gig Harbor, Washington, across the water from Seattle. From there we follow our partner companies to new cities, states and countries, and our team can follow too.</p></div>
{img("gigharbor", "Gig Harbor, Washington at sunrise with boats in the bay and Mount Rainier behind")}</section>
<section class="sec"><h2>How we open a new place</h2><div class="steps">
<div class="step"><h3>A partner company opens</h3><p>A company we serve opens in a new city and posts the shifts it needs.</p></div>
<div class="step"><h3>We register there</h3><p>We sign up as the employer in that state: unemployment insurance, workers' compensation and any state programs.</p></div>
<div class="step"><h3>Shifts open</h3><p>Team members who live there, or who want to move there, can start picking up shifts.</p></div>
</div></section>
<section class="sec split"><div>{img("move", "A woman with a backpack walking through a bright train station")}</div><div><h2>Moving is easy</h2>
<ul class="ticks"><li>Change your home city in the app, anytime.</li><li>Where we already work, you can pick up shifts the same day.</li><li>Your tier, ratings and pay history move with you.</li><li>Your hourly wage always meets or beats the local minimum wage.</li></ul></div></section>
<section class="sec split flip"><div>{img("world", "Two team members greeting at a small sunny harbor in a coastal Central American town")}</div><div><h2>Outside the United States</h2>
<p>When a partner company opens in another country, we start with a trusted local employer who hires our team there under that country's laws, while you keep working with us day to day. As a country grows, we open our own team there.</p></div></section>
<section class="sec"><h2>Where we're starting</h2><div class="stats">
<div><b>Gig Harbor, WA</b><span>Our home base, near Seattle</span></div><div><b>Texas</b><span>Opening with our Austin partners</span></div><div><b>Florida</b><span>Opening with our Florida partners</span></div><div><b>Worldwide</b><span>Through local partners as companies open</span></div>
</div></section>"""
    write(os.path.join(OUT, "anywhere", "index.html"), pg("Work anywhere | Freeshift", "Freeshift starts in Gig Harbor, Washington and opens in new states and countries as its partner companies do. Move cities anytime and keep your tier and ratings.", body, "/anywhere/"))


def companies():
    body = f"""<section class="hero"><div><span class="eyebrow">For companies</span><h1 class="sm">Your shifts, filled by our team.</h1>
<p class="lede">Post the shifts you need. Our team picks them up. We employ, pay, insure and support every person, so you can focus on the work.</p></div>
{img("team", "A team of workers having a morning huddle outside a neighborhood grocery store")}</section>
<section class="sec"><h2>What we take care of</h2><div class="cards">
<div class="card"><h3>Hiring and checks</h3><p>Online onboarding, tax forms, ID checks and E-Verify for every team member.</p></div>
<div class="card"><h3>Pay and bonuses</h3><p>Hourly pay, daily Bitcoin bonuses, payroll taxes and year-end forms, all through {PAYWELL}.</p></div>
<div class="card"><h3>Insurance</h3><p>Workers' compensation coverage for every shift, in every state we work in.</p></div>
<div class="card"><h3>Health</h3><p>Holistic health care, eye care and a gym for our team through {CLEARMEADOW}.</p></div>
<div class="card"><h3>Registrations</h3><p>We register as the employer in each state, and work through local partners in other countries.</p></div>
<div class="card"><h3>Ratings</h3><p>Customers and teammates rate each visit for free. No tip screens, ever.</p></div>
</div></section>
<section class="sec"><h2>How it works with us</h2><div class="steps">
<div class="step"><h3>One agreement</h3><p>We sign one simple service agreement. We are the employer; you direct the day's work and keep your workplace safe.</p></div>
<div class="step"><h3>Post shifts</h3><p>Post shifts with the place, the time and any license needed.</p></div>
<div class="step"><h3>Our team fills them</h3><p>Qualified team members nearby pick them up, often within minutes.</p></div>
<div class="step"><h3>One weekly bill</h3><p>You pay one hourly rate for the hours worked. Every clock-in is logged, so the bill builds itself.</p></div>
</div></section>
<section class="sec split"><div>{img("kitchen", "Cooks working side by side in a bright restaurant kitchen")}</div><div><h2>Consulting</h2>
<p>We help companies plan the work so flexible teams can run it well: how many people each shift needs, what to train, how to hand work from one person to the next, and how to use ratings instead of tips.</p>
<p>Everything we learn is public: our full operating model is on our research page, free for anyone to copy.</p>
<a class="btn ghost" href="/research/">See the research</a></div></section>"""
    write(os.path.join(OUT, "companies", "index.html"), pg("For companies | Freeshift", "Freeshift fills your shifts with its own hourly team and takes care of hiring, pay, bonuses, insurance and registrations, plus consulting on flexible teams.", body, "/companies/"))


def health():
    body = f"""<section class="hero"><div><span class="eyebrow">Team health</span><h1 class="sm">Health care, eye care and a gym, in one place.</h1>
<p class="lede">Our team gets their health care through {CLEARMEADOW}, our holistic clinics. One stop for checkups, eye health and staying strong.</p></div>
{img("clinic", "A front-desk team member greeting a visitor at a bright holistic clinic")}</section>
<section class="sec"><div class="cards">
<div class="card"><h3>Holistic health care</h3><p>Prevention-first care: checkups, sleep, food, movement and stress, looked at together.</p></div>
<div class="card"><h3>Eye care</h3><p>Eye-health checks and habits that help your eyes, right in the same clinic.</p></div>
<div class="card"><h3>A gym</h3><p>A simple, open workout space at the clinic, for before or after your shift.</p></div>
</div></section>
<section class="sec split"><div>{img("eyes", "A practitioner gently checking a smiling older man's eyes in a bright clinic room")}</div><div><h2>Close to where you work</h2>
<p>Clinics open as we grow, starting in the Seattle area. Care for our team comes through these clinics. Care outside them is not covered.</p></div></section>
<section class="sec split flip"><div>{img("gym", "People working out in a bright, simple workout space")}</div><div><h2>Move, every day</h2>
<p>Every clinic has a public workout space with simple equipment. Come in before a shift, after one, or on a day off.</p></div></section>"""
    write(os.path.join(OUT, "health", "index.html"), pg("Team health | Freeshift", "Freeshift's team gets holistic health care, eye care and a gym through Clearmeadow clinics.", body, "/health/"))


def shared():
    write(os.path.join(OUT, "fair-pay", "index.html"), pg("Fair pay and Bitcoin bonuses | Freeshift", "How Freeshift pays its team: part-time roles paid by the hour, a guaranteed wage, a Bitcoin bonus every day, no tipping, and plain-language Bitcoin education.", fair_pay(S), "/fair-pay/"))
    write(os.path.join(OUT, "careers", "index.html"), pg("Careers | Freeshift", "Join our team at Freeshift.", careers(S), "/careers/"))
    write(os.path.join(OUT, "careers", "careers.js"), CAREERS_JS)
    open(os.path.join(OUT, "careers", "index.html"), "a").write('<script src="careers.js" defer></script>\n')
    priv = """<section class="priv"><h1 class="sm">Privacy</h1><p>Freeshift keeps this site simple. We use no cookies, no ads and no tracking scripts, and we never sell information.</p>
<h2>Visitor count</h2><p>The home page shows a simple visitor count. It stores a running total and a number in your own browser, nothing about who you are.</p>
<h2>What you send us</h2><p>If you send a careers request, we keep only what you write, and use it only to reply.</p>
<h2>Sign-in</h2><p>Team accounts use passkeys only, with no passwords.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></section>"""
    write(os.path.join(OUT, "privacy", "index.html"), pg("Privacy | Freeshift", "How Freeshift handles privacy.", priv, "/privacy/"))
    nf = '<section class="hero" style="grid-template-columns:1fr"><div><h1 class="sm">Page not found</h1><p class="lede">That page doesn’t exist.</p><a class="btn" href="/">Go home</a></div></section>'
    write(os.path.join(OUT, "404.html"), pg("Not found | Freeshift", S["desc"], nf, "/404"))
    allp = ["/", "/how-it-works/", "/anywhere/", "/companies/", "/health/", "/fair-pay/", "/careers/", "/privacy/"]
    write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\nSitemap: https://freeshift.ai/sitemap.xml\n")
    write(os.path.join(OUT, "sitemap.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://freeshift.ai{p}</loc></url>" for p in allp + ["/research/"]) + "</urlset>\n")
    write(os.path.join(OUT, "llms.txt"), f"# Freeshift\n\n> {S['llms']}\n\n" + "".join(f"- https://freeshift.ai{p}\n" for p in allp + ["/research/"]))


if __name__ == "__main__":
    home(); how(); anywhere(); companies(); health(); shared()
    print("built freeshift.ai")
    import subprocess as _sp, sys as _sys, pathlib as _pl
    _sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
