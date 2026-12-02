"""Builds stridewell.ai (multi-page). Run `python3 tools/sites-gen/stridewell.py`, then
`python3 tools/research-gen/build.py stridewell.ai` and `python3 tools/site-shell/apply.py`, push main.
Images: domain-sites/stridewell.ai/img/*.webp from tools/sites-gen/gen.py stridewell.ai (prompts.json).
Shell, CSS, fair pay and careers come from grove.py (the shared multi-page template)."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Homegrove ----------")])  # esc, CSS, img, page, rel, write, fair_pay, careers, CAREERS_JS

ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#3b3aa8"/>'
        '<path d="M20 9v13l-3 15h8" fill="none" stroke="#f4f3ff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="20" cy="22" r="3.6" fill="#ffc861"/>'
        '<path d="M29 39c3-6 7-9 11-10" fill="none" stroke="#b8b6ff" stroke-width="3" stroke-linecap="round"/></svg>')

_img = img
def img(name, alt, prio=False):
    """Real photo when it exists; until then a clean drawn panel (never a broken image)."""
    if os.path.exists(os.path.join(ROOT, "stridewell.ai", "img", name + ".webp")):
        return _img(name, alt, prio)
    return ('<div class="ph" role="img" aria-label="' + esc(alt) + '"><svg viewBox="0 0 840 560" style="display:block;width:100%;height:auto">'
            '<defs><linearGradient id="g' + name + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--soft)"/><stop offset="1" stop-color="var(--line)"/></linearGradient></defs>'
            '<rect width="840" height="560" fill="url(#g' + name + ')"/>'
            '<g fill="none" stroke="var(--a)" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" opacity=".85">'
            '<path d="M400 110v150l-34 170h96"/><path d="M520 450c34-70 80-104 126-116" opacity=".5"/></g>'
            '<circle cx="400" cy="260" r="30" fill="var(--a)"/></svg></div>')

S = dict(domain="stridewell.ai", name="Stridewell", icon=ICON,
    c=dict(bg="#f7f7fb", fg="#14142b", mut="#5a5a75", card="#ffffff", line="#e2e2ee", a="#3b3aa8", aT="#ffffff", soft="#ebebf8",
           dbg="#0e0e1a", dfg="#ececf7", dmut="#a6a6c0", dcard="#16162a", dline="#262640", da="#aeacff", daT="#0e0e1a", dsoft="#1e1e36"),
    nav=[("/legs/", "Prosthetic legs"), ("/robotic-legs/", "Robotic legs"), ("/fitting/", "Fitting"), ("/designs/", "Open designs")],
    desc="Stridewell designs prosthetic legs for people with amputations and robotic legs that help people who can't walk stand up and walk. Open designs, honest research, built to be fitted, tuned and repaired.",
    careers="We're building a team of prosthetists, physical therapists, mechanical and electrical engineers, software and controls engineers, makers and people who walk on prosthetic or robotic legs themselves. Tell us what you do and how we can reach you.",
    llms="Stridewell designs legs: prosthetic legs for people with lower-limb amputations (below-knee and above-knee, including microprocessor knees and powered ankles) and robotic legs (powered exoskeletons) that help people who cannot walk because of spinal cord injury, stroke or other conditions stand and walk. It does not make wheelchairs. Everything is in design; nothing is for sale or cleared by regulators yet. Designs, specs and research are public domain (CC0).")

PRE = '<p class="notice"><b>In design.</b> Stridewell legs are not available yet, and none has been cleared by the FDA or any other regulator. We are designing, building test rigs and publishing everything as we go.</p>'

EXTRA_CSS = """<style>
.spec{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}
.spec .card ul{margin:8px 0 0;padding-left:20px;color:var(--mut)}.spec .card li{margin:4px 0}
.dz{border-top:1px solid var(--line);padding:56px 0}.dz:first-of-type{border-top:0}
.dz .split{align-items:start}.dz h2{margin-bottom:8px}.dz .tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.dz ul.ticks{grid-template-columns:1fr}.dz .src{font-size:15px;color:var(--mut)}.dz .src a{color:var(--a)}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}.jump a{padding:8px 16px;border-radius:999px;background:var(--soft);text-decoration:none;font-weight:600;font-size:15px}
</style>"""


def pg(title, desc, body, path, ld=None):
    out = page(S, title, desc, body, path, ld)
    out = out.replace("</head>", EXTRA_CSS + "</head>", 1)
    foot = ('<footer><span>&copy; Stridewell</span><a href="/designs/">Open designs</a><a href="/fair-pay/">Fair pay</a>'
            '<a href="/careers/">Careers</a><a href="/privacy/">Privacy</a></footer>')
    out = re.sub(r"<footer>.*?</footer>", lambda _: rel(foot, path), out, count=1, flags=re.S)
    return out


def src(*links):
    return '<p class="src">Sources: ' + " · ".join(f'<a href="{u}" rel="noopener">{esc(t)}</a>' for t, u in links) + "</p>"


OUT = os.path.join(ROOT, S["domain"])

# ---------------------------------------------------------------- home
FEATS = [
    ("Sockets that fit, and keep fitting", "A leg is only as good as its socket. Ours adjust with a dial as your limb changes through the day and the year, so you are not waiting weeks for a refit."),
    ("Knees that catch you", "Our microprocessor knee reads every step and stiffens in a fraction of a second if you stumble, then lets you walk down stairs and slopes step over step."),
    ("Ankles that push", "A powered ankle gives back the push-off your calf used to give, so walking takes less effort."),
    ("Robotic legs for people who can't walk", "Motors at the hips and knees help people with spinal cord injury, stroke and other conditions stand, walk, turn and sit, at home and out in the world."),
    ("Snap Shoe", "The shoe is the foot. One piece, clicks onto the leg by hand: a Walk Shoe for every day, a Run Shoe for running."),
    ("Works with what you have", "Standard connectors fit parts from any maker, so a new knee or foot never means starting over."),
    ("Open, all of it", "Every design, spec, test and source we use is public domain. Clinics, schools and makers anywhere can build on it."),
]


def home():
    fc = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in FEATS)
    body = f"""<section class="hero"><div><span class="eyebrow">Stridewell</span><h1>Legs for everyone who wants to walk.</h1>
<p class="lede">We design prosthetic legs for people who have lost a leg, and robotic legs that help people who can't walk stand up and walk again. Not wheelchairs. Legs.</p>
{PRE}<div class="btns"><a class="btn" href="/legs/">Prosthetic legs</a><a class="btn ghost" href="/robotic-legs/">Robotic legs</a></div></div>
{img("hero", "A woman with a modern below-knee prosthetic leg walking through a park in the morning", True)}</section>
<section class="sec"><h2>What we're building</h2><p class="sub">Two families of legs, designed together: prosthetic legs for people with an amputation, and robotic legs worn over the legs of people who can't walk on their own.</p>
<div class="tiles">
<a class="d" href="/legs/">{img("step", "A Stridewell below-knee prosthetic leg with an adjustable socket and carbon foot")}<div class="t"><h3>Below-knee legs</h3><p>An adjustable socket, a springy carbon foot and standard parts.</p></div></a>
<a class="d" href="/legs/#knee">{img("knee", "A Stridewell microprocessor prosthetic knee")}<div class="t"><h3>Above-knee legs</h3><p>A smart knee that reads every step and catches stumbles.</p></div></a>
<a class="d" href="/robotic-legs/">{img("stride", "A man walking outdoors in a Stridewell robotic leg brace with forearm crutches")}<div class="t"><h3>Robotic legs</h3><p>Powered hips and knees that help people stand and walk.</p></div></a>
</div></section>
<section class="sec"><h2>Why we exist</h2><p class="sub">About 1.6 million people in the United States were living with the loss of a limb in 2005, a number expected to more than double by 2050. Worldwide, the World Health Organization estimates that only a small share of the people who need a prosthesis or brace have one.</p>
<div class="cards">{fc}</div>
{src(("Ziegler-Graham et al., 2008", "https://pubmed.ncbi.nlm.nih.gov/18295618/"), ("WHO standards for prosthetics and orthotics", "https://www.who.int/publications/i/item/9789241512480"))}</section>
<section class="sec split"><div>{img("fitting", "A prosthetist fitting a socket on a patient's leg in a bright clinic")}</div><div><h2>Fitted by people, tuned for you</h2><p>Every leg starts with a certified prosthetist or physical therapist. We scan, fit a clear test socket, build, tune the settings while you walk, and keep adjusting as your body changes.</p><a class="btn ghost" href="/fitting/">How fitting works</a></div></section>
<section class="sec split flip"><div>{img("workshop", "A small prosthetics workshop where technicians shape plastic sockets")}</div><div><h2>Open designs, anywhere</h2><p>Our socket, knee, ankle and robotic-leg designs are published in full and free to use. A clinic or workshop anywhere can build them, change them and make them better, with no license and no permission needed.</p><a class="btn" href="/designs/">See the open designs</a></div></section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Everyone at Stridewell works part-time for a guaranteed wage plus Bitcoin bonuses for great work, funded by us.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{img("team", "Engineers and a prosthetist testing a prosthetic knee on a bench")}</div></section>"""
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Stridewell", "url": "https://stridewell.ai/",
          "slogan": "Legs for everyone who wants to walk.", "logo": "https://stridewell.ai/img/og.jpg", "description": S["desc"]}
    write(os.path.join(OUT, "index.html"), pg("Stridewell | Prosthetic legs and robotic legs", S["desc"], body, "/", ld))


# ---------------------------------------------------------------- prosthetic legs
def legs():
    body = f"""<section class="hero"><div><span class="eyebrow">Prosthetic legs</span><h1 class="sm">A leg that fits, moves and lasts</h1>
<p class="lede">For people with a below-knee or above-knee amputation. Each leg is built from modules: a socket, a knee if you need one, an ankle and a foot, joined by standard connectors.</p>{PRE}
<div class="jump"><a href="#socket">Socket</a><a href="#step">Below-knee</a><a href="#snap">Snap Shoe</a><a href="#knee">Knee</a><a href="#ankle">Powered ankle</a><a href="#field">Field leg</a></div></div>
{img("step", "A Stridewell below-knee prosthetic leg", True)}</section>
<section class="sec split" id="socket"><div>{img("scan", "A prosthetist scanning a residual limb with a handheld 3D scanner")}</div><div><h2>The socket comes first</h2>
<p>The socket is where the leg meets you, and it is the part people struggle with most. Limbs swell and shrink through the day, with heat, salt and weight changes. A socket that fit in the morning can rub by evening.</p>
<p>Our socket is shaped from a 3D scan and a clear test socket, then built with panels that a small dial pulls in or lets out. You adjust the fit in seconds, sitting down, instead of stacking extra socks.</p>
<ul class="ticks" style="grid-template-columns:1fr"><li>Scanned, test-fitted, then built</li><li>Dial-adjusted panels for daily volume changes</li><li>Liner with pin lock or suction, your prosthetist's choice</li><li>Vented, washable liner covers</li></ul></div></section>
<section class="sec split flip" id="step"><div>{img("step", "The Stridewell below-knee leg with carbon foot")}</div><div><h2>Stridewell Step, below the knee</h2>
<p>The adjustable socket, a lightweight pylon and an energy-storing composite foot that bends as you load it and springs back as you step off. Standard four-hole pyramid adapters mean any prosthetist can swap a foot or pylon from another maker.</p>
<ul class="ticks" style="grid-template-columns:1fr"><li>Energy-storing composite foot</li><li>Quick-release pylon, height set by your prosthetist</li><li>Standard pyramid adapters</li><li>A water-safe version for showers and the beach</li></ul></div></section>
<section class="sec" id="snap"><h2>Snap Shoe: the shoe is the foot</h2>
<p class="sub">One piece, all in one. The foot and the shoe are built together: a springy carbon keel sealed inside a soft knit sneaker. A smooth collar at the ankle hides the snap socket. Line it up under the leg, push down, click. No tools, no laces, no blade stuffed into a shoe.</p>
<div class="tiles" style="grid-template-columns:repeat(2,1fr)">
<div class="d">{img("snap-walk", "The Stridewell Snap Shoe, a one-piece knit sneaker foot with a smooth ankle collar, just below the leg's snap connector")}<div class="t"><h3>Walk Shoe</h3><p>An everyday sneaker with the foot built in. Soft knit upper, cushioned sole, an energy-storing keel inside. For work, home and errands.</p></div></div>
<div class="d">{img("snap-run", "The Stridewell Run Shoe, a lighter one-piece running sneaker foot clicked onto the leg")}<div class="t"><h3>Run Shoe</h3><p>Same click, lighter build: a springier carbon keel and a grippy running sole. For the track, the trail and the park.</p></div></div>
<div class="d">{img("run-double", "A runner with two below-knee amputations running on two Stridewell Run Shoes")}<div class="t"><h3>Two legs, two Run Shoes</h3><p>People missing both legs click a Run Shoe onto each side for the run.</p></div></div>
<div class="d">{img("walk-double", "The same man with two below-knee amputations walking down a city street on two Stridewell Walk Shoes")}<div class="t"><h3>Two legs, two Walk Shoes</h3><p>Then a Walk Shoe back on each side, ready for the rest of the day.</p></div></div>
</div>
<ul class="ticks" style="margin-top:24px"><li>One snap connector on every socket and pylon</li><li>The ankle collar covers the connector, so nothing sticks out</li><li>Clicks in with a sound and a green mark at the collar when locked</li><li>Two-step release so it can't come off by accident</li><li>Worn-out sole? Peel it off and bond on a new one; the keel lasts</li><li>Your prosthetist sets each shoe's height and angle once; it stays set</li></ul></section>
<section class="sec split" id="knee"><div>{img("knee", "The Stridewell microprocessor knee")}</div><div><h2>Stridewell Knee, above the knee</h2>
<p>A microprocessor knee with a hydraulic damper. Sensors read the knee angle and the load on the leg many times a second, and a small computer sets how much the knee resists. It holds firm while your weight is on it, swings freely when you step, and stiffens fast if you stumble.</p>
<p>Studies of microprocessor knees have linked them with fewer falls and more confidence on stairs and slopes than purely mechanical knees.</p>
<ul class="ticks" style="grid-template-columns:1fr"><li>Stumble recovery and stance support</li><li>Step-over-step stairs and slopes</li><li>Locks safely in stance if the battery runs out</li><li>Charges overnight from a standard USB-C charger</li></ul>
{src(("Microprocessor knee modeling study", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6157253/"), ("Medicare functional levels", "https://www.cms.gov/medicare-coverage-database/view/lcd.aspx?lcdId=33787"))}</div></section>
<section class="sec split flip" id="ankle"><div>{img("ankle", "The Stridewell powered prosthetic ankle")}</div><div><h2>Stridewell Ankle, powered</h2>
<p>When you walk, your calf muscles push you forward at the end of each step. A passive foot can't do that. Our powered ankle uses a small motor and spring to give that push-off back, timed to your stride.</p>
<p>Research on powered ankles has found they can lower the energy walking takes and bring walking speed closer to people without an amputation. Newer research connects the ankle to the muscles in the residual limb, so the person controls it directly.</p>
{src(("Herr and Grabowski, 2012", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3234569"), ("MIT, 2024", "https://news.mit.edu/2024/prosthesis-helps-people-with-amputation-walk-naturally-0701"))}</div></section>
<section class="sec split" id="field"><div>{img("field", "A simple, sturdy prosthetic leg with a plastic socket and rubber foot on a workshop table")}</div><div><h2>The field leg</h2>
<p>A tough, simple leg that a small workshop can make from sheet plastic and a few standard parts, built on the methods the International Committee of the Red Cross has published for decades. For places where a powered knee is out of reach, a well-made leg still changes everything.</p>
{src(("ICRC below-knee manufacturing guide", "https://www.icrc.org/eng/assets/files/other/eng-transtibial.pdf"), ("MIT low-cost foot", "https://meche.mit.edu/news-media/low-cost-prosthetic-foot-mimics-natural-walking"))}</div></section>
<section class="sec"><h2>Questions</h2>
<details><summary>Can I buy a Stridewell leg?</summary><p>Not yet. Everything here is in design and testing. When a leg is ready and cleared where it needs to be, it will be fitted through a prosthetist.</p></details>
<details><summary>Will it work with my current parts?</summary><p>Yes, that is the plan. We use standard pyramid connectors, so a prosthetist can mix our socket, knee or foot with parts you already have.</p></details>
<details><summary>Is a powered leg right for everyone?</summary><p>No. The right leg depends on your limb, your health, how you move and what you want to do. A prosthetist and physical therapist help you decide.</p></details></section>"""
    write(os.path.join(OUT, "legs", "index.html"), pg("Prosthetic legs | Stridewell", "Stridewell prosthetic legs: dial-adjusted sockets, a below-knee leg with an energy-storing foot, a microprocessor knee, a powered ankle and a low-cost field leg.", body, "/legs/"))


# ---------------------------------------------------------------- robotic legs
def robotic():
    body = f"""<section class="hero"><div><span class="eyebrow">Robotic legs</span><h1 class="sm">Stand up. Walk. Look people in the eye.</h1>
<p class="lede">Stridewell Stride is a powered leg brace, an exoskeleton, for people who can't walk on their own because of spinal cord injury, stroke, multiple sclerosis or other conditions. Motors at the hips and knees move your legs in a natural walking pattern.</p>{PRE}</div>
{img("stride", "A man walking outdoors in the Stridewell Stride robotic legs with forearm crutches", True)}</section>
<section class="sec"><h2>What it does</h2><div class="cards">
<div class="card"><h3>Stand and sit</h3><p>Rise from a chair and sit back down under control, with motors doing the heavy work.</p></div>
<div class="card"><h3>Walk and turn</h3><p>Lean forward to take a step. Sensors read your balance and the leg moves with you.</p></div>
<div class="card"><h3>At home and outside</h3><p>Slim enough for doorways and kitchens, tough enough for sidewalks and ramps.</p></div>
<div class="card"><h3>Fits your body</h3><p>Thigh and shin lengths adjust, so one frame fits a range of heights and grows with a teen.</p></div>
<div class="card"><h3>Simple controls</h3><p>A watch-sized remote on the wrist and a few clear modes: stand, walk, sit.</p></div>
<div class="card"><h3>Safe by design</h3><p>If anything goes wrong, the joints lock or lower you gently, never let go.</p></div></div></section>
<section class="sec split"><div>{img("stride-home", "A woman standing at her kitchen counter wearing Stridewell robotic legs")}</div><div><h2>Two stages</h2>
<p><b>First, Stride with crutches.</b> Like the exoskeletons already cleared by the FDA, the first Stride is used with forearm crutches and, at first, a trained companion. This is the proven path.</p>
<p><b>Next, Stride hands-free.</b> A self-balancing version that keeps you upright without crutches, so your hands are free to carry a cup or open a door. Self-balancing exoskeletons already exist in rehabilitation clinics; we want one people can live with at home.</p>
{src(("FDA clears first exoskeleton, 2014", "https://www.mddionline.com/regulatory-quality/an-exoskeleton-first-fda-clears-rewalk"), ("Self-balancing exoskeleton clearance", "https://www.therobotreport.com/wandercraft-earns-second-fda-clearance-for-atalante-x-exoskeleton/"))}</div></section>
<section class="sec split flip"><div>{img("therapy", "A physical therapist walking beside a person using robotic legs in a rehab gym")}</div><div><h2>What the research says, honestly</h2>
<p>A review of exoskeleton studies in people with spinal cord injury found most people could learn to walk in one, usually slowly, with few serious problems. Some studies also reported better bowel function, less pain and less spasticity, but those studies were small, and we don't promise them.</p>
<p>Robotic legs do not cure paralysis. They are a tool for standing, walking and moving through the world. Researchers are also restoring walking with spinal cord stimulation and brain-spine interfaces, and we design Stride so it can work alongside those therapies as they mature.</p>
{src(("Miller et al., 2016", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4809334"), ("Lorach et al., Nature 2023", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10709562"), ("Wagner et al., Nature 2018", "https://doi.org/10.1038/s41586-018-0649-2"))}</div></section>
<section class="sec"><h2>Who it's for</h2><p class="sub">Robotic legs need a body that can safely stand. A clinician checks bone strength, joint range of motion, blood pressure on standing, skin and fit. Stride is designed for people who:</p>
<ul class="ticks"><li>Can't walk, or can only walk a few steps, on their own</li><li>Have enough hand and arm strength for crutches (first version)</li><li>Fit the frame's height and weight range</li><li>Have a clinician's go-ahead to stand and walk</li></ul></section>
<section class="sec"><h2>Questions</h2>
<details><summary>Do you make wheelchairs?</summary><p>No. Wheelchairs are great tools and many people will keep using one. We focus on legs: helping people stand and walk when they want to.</p></details>
<details><summary>Is Stride available?</summary><p>Not yet. Stride is in design. Powered exoskeletons are regulated medical devices, and Stride will not be offered to anyone until it has passed testing and been cleared.</p></details>
<details><summary>Can I use it alone?</summary><p>Today's cleared exoskeletons require a trained companion at home. We plan to follow the same rule until testing shows it is safe to change.</p></details></section>"""
    write(os.path.join(OUT, "robotic-legs", "index.html"), pg("Robotic legs | Stridewell", "Stridewell Stride: powered robotic legs (an exoskeleton) that help people who can't walk because of spinal cord injury, stroke or other conditions stand, walk, turn and sit.", body, "/robotic-legs/"))


# ---------------------------------------------------------------- fitting
def fitting():
    body = f"""<section class="hero"><div><span class="eyebrow">Fitting</span><h1 class="sm">How you get a Stridewell leg</h1>
<p class="lede">Legs are fitted by people: certified prosthetists for prosthetic legs, and physical therapists for robotic legs. Here is the path we are designing.</p>{PRE}</div>
{img("fitting", "A prosthetist adjusting a socket on a patient's leg", True)}</section>
<section class="sec"><h2>Prosthetic legs, step by step</h2><div class="steps">
<div class="step"><h3>Meet</h3><p>A prosthetist learns about your limb, your health, your home and what you want to do: walk the dog, climb stairs at work, run.</p></div>
<div class="step"><h3>Scan</h3><p>A quick 3D scan of your limb, plus measurements by hand.</p></div>
<div class="step"><h3>Test socket</h3><p>A clear plastic test socket shows exactly where it presses, so the fit is fixed before the real one is made.</p></div>
<div class="step"><h3>Build and tune</h3><p>Your leg is assembled and aligned, and smart knees and ankles are tuned while you walk.</p></div>
<div class="step"><h3>Learn</h3><p>A physical therapist helps you build balance, strength and a smooth stride.</p></div>
<div class="step"><h3>Keep adjusting</h3><p>Limbs change for years. Your socket adjusts, and parts are swapped, not the whole leg.</p></div></div></section>
<section class="sec"><h2>Robotic legs, step by step</h2><div class="steps">
<div class="step"><h3>Check</h3><p>A clinician checks bone strength, joint range, blood pressure on standing and skin.</p></div>
<div class="step"><h3>Fit</h3><p>Thigh and shin lengths, straps and pads are set to your body.</p></div>
<div class="step"><h3>Train</h3><p>Sessions with a physical therapist: standing, balance, first steps, turns, sitting.</p></div>
<div class="step"><h3>Go home</h3><p>When you and your companion are ready, Stride goes home with you, with check-ins after.</p></div></div></section>
<section class="sec split"><div><h2>Before an amputation, and after</h2><p>If you are facing an amputation, talk with your surgeon about newer techniques that keep the muscles of the residual limb working in pairs. Research suggests this can give better control of a powered leg later.</p><p>Many people feel phantom limb pain after an amputation. Simple treatments like mirror therapy have helped some people in studies; your care team can help you find what works.</p>
{src(("Song et al., Nature Medicine 2024 (NIH summary)", "https://www.nichd.nih.gov/newsroom/news/072324-new-surgical-procedure-below-knee-amputees"), ("Mirror therapy study, 2007", "https://sciencedaily.com/releases/2007/11/071123195218.htm"))}</div>{img("trail", "A man with an above-knee prosthetic leg hiking a forest trail")}</section>
<section class="sec"><h2>Keeping legs on the road</h2><p class="sub">Every Stridewell leg is built to be serviced: batteries, dampers, motors, feet, liners and straps are separate parts that a clinic can replace in one visit. Nobody should lose a leg for weeks because one part failed.</p></section>"""
    write(os.path.join(OUT, "fitting", "index.html"), pg("Fitting | Stridewell", "How Stridewell legs are fitted: prosthetists scan, test-fit and tune prosthetic legs; physical therapists fit and train people on robotic legs.", body, "/fitting/"))


# ---------------------------------------------------------------- open designs (full width, site shell)
DESIGNS = [
    ("socket", "scan", "Adjustable socket", "Below-knee and above-knee", [
        "3D scan of the residual limb, rectified by a prosthetist, then a clear check socket before the final build.",
        "Rigid frame with two or three flexible panels drawn in by a dial and cable, for small daily volume changes.",
        "Liner interface: pin lock or suction, chosen by the prosthetist.",
        "Distal end: standard four-hole pyramid adapter.",
        "Materials: carbon or glass fiber frame, polypropylene panels; field version all polypropylene."],
     "Test plan: structural tests to ISO 10328 on the full assembly; skin checks and pressure mapping in fitting trials; a log of how often people adjust the dial and why.",
     [("ISO 10328 structural testing", "https://www.iso.org/standard/70205.html"), ("ICRC above-knee guide", "https://www.icrc.org/en/doc/assets/files/other/eng-transfemoral.pdf")]),
    ("snap", "snap-walk", "Snap Shoe: one-piece shoe foot", "Every leg", [
        "The foot and shoe are one part: a composite keel (carbon for Run, carbon or glass fiber for Walk) molded into a foam midsole, wrapped in a seamless knit upper. No laces.",
        "Ankle collar: a smooth, padded cuff at the top of the shoe with a recessed snap socket inside. It covers the connector so the leg flows into the shoe.",
        "Connector: a tapered cone with a spring latch on the bottom of every socket or pylon. Push down to click in.",
        "Lock indicator: a green band shows at the top edge of the collar only when the latch is fully seated; it clicks when it locks.",
        "Release: press the collar button and twist, two steps, so it never lets go by accident.",
        "Replaceable outsole: the rubber sole is bonded in one piece and can be swapped when it wears; the knit upper can be washed or replaced.",
        "Each shoe keeps its own height and angle set by the prosthetist, so a swap needs no realignment."],
     "Test plan: ISO 10328 structural tests on each shoe with the connector, ISO 22675 foot and ankle tests, thousands of swap cycles, pull-off and twist tests on the latch, wear tests on the outsole, and walking and running trials with prosthetists.",
     [("ISO 10328 structural testing", "https://www.iso.org/standard/70205.html"), ("ISO 22675 ankle-foot testing", "https://www.iso.org/standard/70206.html"), ("Open Source Leg", "https://opensourceleg.org/hardware")]),
    ("knee", "knee", "Microprocessor knee", "Above-knee", [
        "Single-axis knee with a rotary hydraulic damper; a small valve motor sets flexion and extension resistance.",
        "Sensors: knee angle encoder, load cell in the pylon, inertial sensor in the shank.",
        "Modes: walk, stairs and slopes, sit, stand still, lock. Stumble detection switches to high resistance within one control cycle.",
        "Fail-safe: with no power the valve rests closed toward stance, so the knee holds weight.",
        "Battery: swappable pack, USB-C charging, target of more than a day of walking per charge.",
        "Open firmware with every control parameter visible to the prosthetist."],
     "Test plan: bench cycling and drop tests, ISO 10328 structural tests, then supervised walking trials comparing falls, stairs and confidence with each person's current knee.",
     [("Microprocessor knee modeling study", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6157253/"), ("Open Source Leg", "https://opensourceleg.org/hardware")]),
    ("ankle", "ankle", "Powered ankle", "Below-knee and above-knee", [
        "Brushless motor, belt and ball-screw drive in series with a carbon spring, so the motor only adds the energy a passive foot cannot.",
        "Controls: stance stiffness and push-off timing from gait phase; an optional mode reads muscle signals from the residual limb.",
        "Fail-safe: with no power it behaves like a stiff passive foot.",
        "Standard pyramid adapter on top; foot shell takes ordinary shoes."],
     "Test plan: bench torque and endurance tests, walking-speed and effort comparisons against each person's current foot, slopes and stairs.",
     [("Herr and Grabowski, 2012", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3234569"), ("Utah Bionic Leg", "https://www.mech.utah.edu/utah-bionic-leg/")]),
    ("stride", "stride", "Stride robotic legs", "For people who can't walk", [
        "Powered hip and knee joints on each leg, passive spring ankles to start.",
        "Adjustable thigh and shin segments; padded cuffs at the trunk, thighs and shins; quick-release straps.",
        "Sensors: joint encoders, motor current, trunk tilt, foot pressure.",
        "Modes: sit, stand, walk, turn, stairs later. Steps triggered by forward lean.",
        "Fail-safe: on any fault the joints hold position, then lower the user to sitting under control.",
        "Hands-free version: powered ankles and a balance controller, like today's clinic-only self-balancing exoskeletons."],
     "Test plan: follows the FDA special controls for powered exoskeletons (clinical testing, software checks, electrical safety, battery safety, user training). First trials in a rehab gym with physical therapists.",
     [("21 CFR 890.3480", "https://www.law.cornell.edu/cfr/text/21/890.3480"), ("OpenExo", "https://theopenexo.nau.edu/"), ("Miller et al., 2016", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4809334")]),
    ("field", "field", "Field leg", "Low-cost, made locally", [
        "Polypropylene socket thermoformed over a plaster or 3D-printed mold.",
        "Simple aluminum pylon and pyramid adapters; or an all-plastic version.",
        "Foot: a durable rubber foot, or the low-cost compliant foot designed by MIT researchers with partners in India.",
        "Can be made in a small workshop with an oven, a vacuum pump and hand tools."],
     "Test plan: ISO 10328 structural tests on samples from each workshop, plus long-term follow-up of fit, comfort and breakage.",
     [("ICRC below-knee guide", "https://www.icrc.org/eng/assets/files/other/eng-transtibial.pdf"), ("MIT low-cost foot", "https://meche.mit.edu/news-media/low-cost-prosthetic-foot-mimics-natural-walking")]),
]


def designs():
    jump = "".join(f'<a href="#{k}">{esc(t)}</a>' for k, _, t, _, _, _, _ in DESIGNS)
    parts = []
    for n, (k, im, title, who, specs, test, links) in enumerate(DESIGNS):
        lis = "".join(f"<li>{esc(x)}</li>" for x in specs)
        flip = " flip" if n % 2 else ""
        parts.append(f"""<section class="dz" id="{k}"><div class="split{flip}"><div>{img(im, title)}</div><div><span class="tag">{esc(who)}</span><h2>{esc(title)}</h2>
<ul class="ticks">{lis}</ul><p>{esc(test)}</p>{src(*links)}</div></div></section>""")
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Open designs</span><h1 class="sm">Every design, in the open</h1>
<p class="lede">These are the designs we are working on, written so a prosthetist, engineer or workshop anywhere can understand them, build them and improve them. They are public domain: no license, no permission, no fee.</p>
<p class="notice"><b>Designs, not devices.</b> Nothing here has been tested on people or cleared by a regulator. Anyone building a leg must follow the medical device rules where they are and work with qualified clinicians.</p>
<div class="jump">{jump}</div></div></section>
{''.join(parts)}
<section class="sec"><h2>Build on it</h2><p class="sub">Our drawings, specs, test results and code will be posted here as each design matures. Use them, change them and share what you learn. Our designs and summaries are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>).</p><a class="btn" href="/research/">See the research</a></section>"""
    write(os.path.join(OUT, "designs", "index.html"), pg("Open designs | Stridewell", "Stridewell's open designs for an adjustable socket, a microprocessor knee, a powered ankle, robotic legs and a low-cost field leg. Public domain.", body, "/designs/"))


# ---------------------------------------------------------------- shared pages
def shared():
    write(os.path.join(OUT, "fair-pay", "index.html"), pg("Fair pay and Bitcoin bonuses | Stridewell", "How Stridewell pays its team: part-time roles, a guaranteed wage, Bitcoin bonuses, no tipping, and plain-language Bitcoin education.", fair_pay(S), "/fair-pay/"))
    write(os.path.join(OUT, "careers", "index.html"), pg("Careers | Stridewell", "Careers at Stridewell. Send us a short request to work with us.", careers(S), "/careers/"))
    write(os.path.join(OUT, "careers", "careers.js"), CAREERS_JS)
    open(os.path.join(OUT, "careers", "index.html"), "a").write('<script src="careers.js" defer></script>\n')
    priv = """<section class="priv"><h1 class="sm">Privacy</h1><p>Stridewell keeps this site simple. We use no cookies, no ads and no tracking scripts, and we never sell information.</p>
<h2>Visitor count</h2><p>The home page shows a simple visitor count. It stores a running total and a number in your own browser, nothing about who you are.</p>
<h2>What you send us</h2><p>If you send a careers request, we keep only what you write, and use it only to reply.</p>
<h2>Sign-in</h2><p>This site has no accounts. Any sign-in we add later will use passkeys only, with no passwords.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></section>"""
    write(os.path.join(OUT, "privacy", "index.html"), pg("Privacy | Stridewell", "How Stridewell handles privacy.", priv, "/privacy/"))
    nf = '<section class="hero" style="grid-template-columns:1fr"><div><h1 class="sm">Page not found</h1><p class="lede">That page doesn’t exist.</p><a class="btn" href="/">Go home</a></div></section>'
    write(os.path.join(OUT, "404.html"), pg("Not found | Stridewell", S["desc"], nf, "/404"))
    allp = ["/", "/legs/", "/robotic-legs/", "/fitting/", "/designs/", "/fair-pay/", "/careers/", "/privacy/"]
    write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\nSitemap: https://stridewell.ai/sitemap.xml\n")
    write(os.path.join(OUT, "sitemap.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://stridewell.ai{p}</loc></url>" for p in allp) + "</urlset>\n")
    write(os.path.join(OUT, "llms.txt"), f"# Stridewell\n\n> {S['llms']}\n\n" + "".join(f"- https://stridewell.ai{p}\n" for p in allp + ["/research/"]))


if __name__ == "__main__":
    home(); legs(); robotic(); fitting(); designs(); shared()
    print("built stridewell.ai")
    import subprocess as _sp, sys as _sys, pathlib as _pl
    _sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
