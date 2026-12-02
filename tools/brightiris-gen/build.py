#!/usr/bin/env python3
"""Build brightiris.ai: a public-domain eye-health research group (no glasses, no LASIK, no services).

Writes index.html, without-glasses/, medicines/, and refreshes the header nav on privacy/404.
Then run tools/research-gen/build.py brightiris.ai for /research/ (sources live in research-gen/data.py).
Run: python3 tools/brightiris-gen/build.py
"""
import html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.normpath(os.path.join(HERE, '..', '..', 'domain-sites', 'brightiris.ai'))
CSS = open(os.path.join(HERE, 'base.css')).read() + """
.pd{background:var(--tint);border-radius:18px;padding:18px 22px;font-size:15px;color:var(--fg);margin:8px 0 28px}
.warn{border-left:4px solid var(--ac);background:var(--card);border-radius:12px;padding:16px 20px;margin:0 0 26px}
.prose{max-width:760px}.prose h2{margin-top:44px}.prose p,.prose li{color:var(--fg)}.prose ul{padding-left:22px}.prose li{margin:6px 0}
.verdict{display:inline-block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;border-radius:999px;padding:3px 10px;margin:0 0 8px;background:var(--tint);color:var(--ac)}
.prose ul.meds,.meds{display:grid;gap:14px;margin:0;padding:0;list-style:none}.meds li{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px 20px}
.meds h3{margin:0 0 2px;font-size:19px}.meds .ex{color:var(--mut);font-size:15px;margin:0 0 8px}.meds p{margin:0 0 6px}.meds .src{font-size:14px;color:var(--mut);margin:6px 0 0}
.page{padding:20px 0 40px}.page h1{font-size:clamp(36px,5.6vw,58px)}
.sources{font-size:14px;color:var(--mut)}
"""
ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%230e2a3a'/%3E%3Ccircle cx='16' cy='16' r='9' fill='%233aa7c9'/%3E%3Ccircle cx='16' cy='16' r='4' fill='%230e2a3a'/%3E%3Ccircle cx='19' cy='13' r='1.6' fill='%23fff'/%3E%3C/svg%3E"
NAV = ('<header><a class="brand" href="/"><svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="15" fill="var(--a)"/>'
       '<circle cx="16" cy="16" r="9" fill="var(--ac)"/><circle cx="16" cy="16" r="4" fill="var(--a)"/><circle cx="19" cy="13" r="1.6" fill="#fff"/></svg>Bright Iris</a>'
       '<nav><a href="/#habits">Daily habits</a><a href="/desk-setup/">Desk setup</a><a href="/without-glasses/">Without glasses</a><a href="/medicines/">Medicines</a><a href="/research/">Research</a></nav></header>')
FOOT = '<footer>&copy; Bright Iris <span aria-hidden="true">·</span> <a href="/research/">Research</a> <span aria-hidden="true">·</span> <a href="/privacy/">Privacy</a> <span aria-hidden="true">·</span> <a href="/careers/">Careers</a></footer>'
PD = ('<p class="pd"><b>Public domain.</b> Everything we write on this site is public domain (CC0). Copy it, share it, translate it or build on it, no permission needed. '
      'The studies we link to belong to their own authors.</p>')
NOTADVICE = ('<div class="warn"><b>Not medical advice.</b> We are a research group, not a clinic. We have no locations and offer no exams, treatments or appointments. '
             'Please keep up regular eye exams, and talk with your own eye doctor before changing anything about how you correct your vision.</div>')
e = lambda s: html.escape(s, quote=True)


def a(url, text):
    return f'<a href="{e(url)}" rel="noopener" target="_blank">{text}</a>'


def page(path, title, desc, body, extra_head=''):
    canon = f'https://brightiris.ai{path}'
    doc = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Bright Iris"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="https://brightiris.ai/img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e2a3a">
<link rel="icon" href="{ICON}">
<style>{CSS}</style>{extra_head}</head><body><div class="wrap">
{NAV}
{body}
{FOOT}
</div></body></html>
'''
    out = os.path.join(D, path.strip('/'), 'index.html') if path != '/' else os.path.join(D, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(doc)


# ---------- home ----------
HOME = f'''<section class="hero"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="brightiris"></div><h1>Caring for your eyes, every day.</h1>
<p class="lede">Bright Iris is an eye-health research group. We read the public research on everyday eye care, from outdoor light and screen habits to food, rest and the medicines that can affect your eyes, and we share it in plain words, free for anyone.</p>
<div class="btns"><a class="btn" href="#habits">Daily habits</a><a class="btn o" href="/research/">Read the research</a></div></div>
<div class="art"><img src="/img/hero.webp" width="1500" height="1000" alt="A sunny window seat looking out over green trees to distant hills, with a book and a glass of water on the sill" fetchpriority="high"></div></section>

<section class="sec" id="habits"><h2>Daily habits the research supports</h2>
<p class="sub">Small, steady habits that studies link to healthier, more comfortable eyes. None of them replace an eye exam.</p>
<div class="grid3">
<article class="frame"><div class="pic"><img src="/img/outdoors.webp" width="1200" height="800" alt="A tree-lined park path on a bright day with a child's bicycle on the grass" loading="lazy"></div><div class="t"><p class="k">Outdoor light</p><h3>Time outside</h3><p>In school trials, children who spent more time outdoors in daylight were less likely to become nearsighted. Bright outdoor light seems to matter most.</p></div></article>
<article class="frame"><div class="pic"><img src="/img/desk.webp" width="1200" height="800" alt="A desk with a monitor at eye level, a small computer and a separate keyboard and mouse, by a window onto distant trees" loading="lazy"></div><div class="t"><p class="k">Screens</p><h3>Look far, blink often</h3><p>We blink less when we stare at screens. Every 20 minutes, look about 20 feet away for 20 seconds, and blink fully. It eases strain and dryness.</p></div></article>
<article class="frame"><div class="pic"><img src="/img/food.webp" width="1200" height="800" alt="Kale, spinach, oranges, carrots, eggs, salmon and walnuts on a wooden table" loading="lazy"></div><div class="t"><p class="k">Food</p><h3>Greens, color and fish</h3><p>Leafy greens, eggs, citrus and fish carry nutrients found in the eye. A specific vitamin formula helps only people already at risk of late macular degeneration.</p></div></article>
</div>
<div class="cards" style="margin-top:18px;grid-template-columns:repeat(auto-fit,minmax(180px,1fr))">
<div class="card"><h3>Rest and sleep</h3><p>Tired eyes feel drier and focus less easily. A full night's sleep and screens off before bed give them a break.</p></div>
<div class="card"><h3>Skip the laptop for desk work</h3><p>A laptop's screen and keyboard are joined, so one is always in the wrong place. Use a separate monitor at eye level. <a href="/desk-setup/">Desk setup</a></p></div>
<div class="card"><h3>Sun and safety</h3><p>Shade your eyes from strong sun with a hat, and use eye protection for power tools and sports. Never look at the sun.</p></div>
<div class="card"><h3>Don't smoke</h3><p>Smoking is linked to higher risk of cataract and macular degeneration. Quitting at any age helps.</p></div>
<div class="card"><h3>Regular eye exams</h3><p>Many eye diseases, like glaucoma, cause no symptoms early on. A regular exam is the only way to catch them in time.</p></div>
</div></section>

<section class="sec"><div class="split"><div><h2>Going without glasses</h2>
<p class="sub">Can eyes heal if you stop wearing glasses? Can exercises strengthen the eye muscles? We read the studies, including the ones that say no.</p>
<div class="callout">The short version: exercises clearly help some eye-teaming problems, like convergence insufficiency. But research has not found that going without glasses or doing eye exercises reverses nearsightedness, farsightedness, astigmatism or age-related reading blur.</div>
<p style="margin-top:22px"><a class="btn" href="/without-glasses/">Read what the research says</a></p></div>
<div class="art"><img src="/img/rest.webp" width="1200" height="800" alt="A calm bedroom at dusk with a soft lamp and a phone face down on the nightstand" loading="lazy"></div></div></section>

<section class="sec"><div class="split"><div class="art"><img src="/img/research.webp" width="1200" height="800" alt="Open science journals, notes and a clear model of a human eye on a sunny desk" loading="lazy"></div>
<div><h2>Medicines and your eyes</h2>
<p class="sub">Some common medicines can blur near focus, dry the eyes, affect eye movements or, rarely, harm the retina or optic nerve. We list them with the research behind each one.</p>
<div class="callout">Never stop or change a medicine on your own. If you notice eye changes, talk to the doctor or pharmacist who prescribed it.</div>
<p style="margin-top:22px"><a class="btn" href="/medicines/">See the medicine list</a></p></div></div></section>

<section class="sec"><h2>Who we are</h2>
<p class="sub">Bright Iris is a research group, nothing more. We have no locations, no clinics and nothing to sell. We read, we summarize, and we link every source so you can check our work.</p>
{PD}</section>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"ResearchOrganization","name":"Bright Iris","url":"https://brightiris.ai/","logo":"https://brightiris.ai/img/og.jpg","description":"An eye-health research group sharing public research on everyday eye care, going without glasses, and medicines that affect the eyes. Public domain."}}</script>'''

# ---------- without glasses ----------
P = 'https://pubmed.ncbi.nlm.nih.gov/'
WG = f'''<section class="page prose"><h1>Going without glasses: what the research says</h1>
<p class="lede">Many people hope that if they stop wearing glasses, or train their eye muscles, their eyes will heal. Here is what the studies actually found, good news and bad.</p>
{NOTADVICE}

<h2>Why most blurry vision isn't a muscle problem</h2>
<p>Nearsightedness (myopia), farsightedness and astigmatism mostly come from the <b>shape</b> of the eye: how long the eyeball is and how curved the cornea is. Reading blur after about age 40 (presbyopia) comes from the lens inside the eye slowly getting stiffer. These are physical changes, so strengthening the muscles that move or focus the eye doesn't change them.</p>

<h2>Do eye exercises cure nearsightedness?</h2>
<p class="verdict">Not supported</p>
<p>A systematic review of eye-exercise studies found no clear scientific evidence that exercises improve refractive errors such as nearsightedness ({a(P+'15825744/','Rawstron et al., 2005')}). A task force of the American Academy of Ophthalmology reached the same conclusion about "vision training" for refractive error ({a('https://www.aao.org/eye-health/tips-prevention/vision-training-not-proven-to-make-vision-sharper','AAO')}; {a('https://www.aao.org/eye-health/ask-ophthalmologist-q/will-eye-exercises-cure-myopia','AAO, "Will eye exercises cure myopia?"')}).</p>

<h2>Does going without glasses let the eyes heal?</h2>
<p class="verdict">Not supported</p>
<p>Researchers have tested this in children, because their eyes are still growing. In a two-year trial, children whose myopia was deliberately under-corrected became <b>more</b> nearsighted than children in full-strength glasses, not less ({a(P+'12445849/','Chung et al., 2002')}). Another study of under-correction found no benefit ({a(P+'16907670/','Adler and Millodot, 2006')}), and a 2020 review concluded that leaving myopia uncorrected or under-corrected is not a reliable way to slow it ({a(P+'31854025/','Logan and Wolffsohn, 2020')}).</p>
<p>There is also no good evidence that wearing glasses "weakens" the eyes. The prescription often keeps changing in childhood because the eye is still growing, not because of the glasses.</p>
<p><b>Safety note:</b> if you need correction to meet the vision standard for driving, going without it on the road puts you and others at risk.</p>

<h2>Where eye exercises really do help</h2>
<p class="verdict">Supported</p>
<ul>
<li><b>Convergence insufficiency</b>, when the eyes struggle to turn inward together for close work, causing tired eyes, double vision or headaches while reading. In a large NIH-funded randomized trial, children who did office-based vision therapy with home exercises improved far more than children who did pencil push-ups alone or placebo therapy ({a(P+'18852411/','CITT Group, 2008')}; {a('https://www.nei.nih.gov/about/news-and-events/news/more-effective-treatment-identified-common-childhood-vision-disorder','NEI summary')}). A Cochrane review agrees ({a(P+'21412896/','Scheiman et al., 2011')}).</li>
<li><b>Lazy eye (amblyopia) in children.</b> Patching the stronger eye for a few hours a day trains the brain to use the weaker eye, and vision often improves a lot when started young ({a('https://www.nei.nih.gov/about/news-and-events/news/reduced-daily-eye-patching-effectively-treats-childhoods-most-common-eye-disorder','NEI')}).</li>
<li><b>Eye strain from screens.</b> Looking far away regularly and blinking fully relaxes focusing and eases dryness. It makes eyes more comfortable but does not change a prescription ({a('https://www.aao.org/eye-health/diseases/computer-usage','AAO')}).</li>
</ul>

<h2>What does slow nearsightedness in children</h2>
<ul>
<li><b>More time outdoors.</b> Adding about 40 minutes of outdoor time to the school day reduced new cases of myopia over three years ({a('https://jamanetwork.com/journals/jama/article-abstract/2441261','He et al., JAMA 2015')}), and a Taiwan trial linked the benefit to bright outdoor light ({a(P+'29371008/','Wu et al., 2018')}).</li>
<li><b>Treatments from eye doctors</b>, such as low-dose atropine eye drops and special myopia-control lenses, slowed progression in many trials ({a(P+'39945354/','Cochrane living review')}).</li>
</ul>

<h2>Our honest summary</h2>
<ul>
<li>Eye exercises help eye-teaming and focusing problems, and patching helps lazy eye in children.</li>
<li>Neither exercises nor going without glasses has been shown to heal nearsightedness, farsightedness, astigmatism or presbyopia.</li>
<li>Outdoor light, screen breaks and regular exams are the habits with the best support.</li>
<li>If new research shows otherwise, we will update this page.</li>
</ul>
<p class="sources">All sources are listed on our <a href="/research/">Research</a> page.</p>
{PD}</section>'''

# ---------- medicines ----------
DM = 'https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=5d9b2c1d-565e-4c43-96ef-e5cd2593d0a8'
REV = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11692015/'
REV2 = P + '17209665/'
AAC = P + '26535174/'
MEDS = [
 ("Anticholinergic bladder medicines", "Oxybutynin, tolterodine, solifenacin, trospium",
  "These relax the tiny focusing muscle inside the eye (the ciliary muscle), which can blur near vision, enlarge the pupil and dry the eyes. In people born with narrow drainage angles they can trigger acute angle-closure glaucoma.",
  [(REV, 'Systemic medications and their ocular side effects'), (AAC, 'Drug-induced angle closure review')]),
 ("Motion-sickness and Parkinson's anticholinergics", "Scopolamine patch, benztropine, trihexyphenidyl",
  "Same effect on focusing and pupil size. Touching a scopolamine patch and then your eye can make one pupil large and blurry for a day or more.",
  [(REV, 'Systemic medications and their ocular side effects'), (AAC, 'Drug-induced angle closure review')]),
 ("Older (sedating) antihistamines", "Diphenhydramine, chlorpheniramine, hydroxyzine, promethazine; many sleep and cold remedies",
  "Can dry the eyes and weaken near focus. They carry the same angle-closure warning for people with narrow angles.",
  [(REV, 'Systemic medications and their ocular side effects'), (AAC, 'Drug-induced angle closure review')]),
 ("Tricyclic antidepressants", "Amitriptyline, nortriptyline, imipramine, doxepin",
  "Strong anticholinergic effects: blurred near vision, dry eye and, rarely, angle closure.",
  [(REV2, 'Santaella and Fraunfelder, Drugs 2007'), (AAC, 'Drug-induced angle closure review')]),
 ("SSRI and SNRI antidepressants", "Paroxetine, fluoxetine, sertraline, venlafaxine, duloxetine",
  "Can widen the pupil and dry the eyes; rare cases of angle closure have been reported.",
  [(AAC, 'Drug-induced angle closure review'), (REV, 'Systemic medications and their ocular side effects')]),
 ("Topiramate and sulfa-type medicines", "Topiramate; also acetazolamide, hydrochlorothiazide and some sulfonamides",
  "Can cause a sudden nearsighted shift and acute angle-closure glaucoma, usually within the first month. The topiramate label carries this warning: sudden blur or eye pain needs urgent care.",
  [(DM, 'Topiramate prescribing label (DailyMed)'), (AAC, 'Drug-induced angle closure review')]),
 ("Anti-seizure medicines", "Carbamazepine, phenytoin, lamotrigine, oxcarbazepine",
  "These can affect the coordination of the eye muscles, causing double vision or jerky eye movements (nystagmus), especially at higher blood levels.",
  [(REV2, 'Santaella and Fraunfelder, Drugs 2007'), (REV, 'Systemic medications and their ocular side effects')]),
 ("Sedatives, sleep medicines, opioids and alcohol", "Benzodiazepines, z-drugs, opioid pain medicines",
  "Can slow eye movements and make it harder for the eyes to work together up close; opioids shrink the pupils.",
  [('https://pubmed.ncbi.nlm.nih.gov/18217789/', 'Li et al., Drug Safety 2008'), (REV, 'Systemic medications and their ocular side effects')]),
 ("Corticosteroids", "Prednisone pills, steroid inhalers and nasal sprays, steroid eye drops and creams near the eyes",
  "Long-term use is linked to cataracts and to raised eye pressure that can lead to glaucoma. People on long courses benefit from eye-pressure checks.",
  [(P + '28613653/', 'Steroid-induced glaucoma (StatPearls)'), ('https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8999749/', 'Inhaled and nasal steroids review')]),
 ("Hydroxychloroquine and chloroquine", "Used for lupus, rheumatoid arthritis and malaria",
  "Long-term use can damage the retina. Eye doctors recommend a baseline exam and yearly screening after five years of use.",
  [(P + '26992838/', 'AAO screening recommendations, 2016')]),
 ("Ethambutol", "A tuberculosis medicine",
  "Can harm the optic nerve, often first noticed as blurred vision or trouble telling red from green. Vision checks during treatment are standard.",
  [(P + '25159832/', 'Toxic optic neuropathies review'), ('https://eyewiki.aao.org/Ethambutol_Optic_Neuropathy', 'AAO EyeWiki')]),
 ("Amiodarone", "A heart-rhythm medicine",
  "Very commonly leaves harmless deposits on the cornea; rarely linked to optic nerve problems.",
  [(REV2, 'Santaella and Fraunfelder, Drugs 2007')]),
 ("Tamsulosin and other alpha blockers", "Tamsulosin, alfuzosin, silodosin (for prostate symptoms)",
  "Can cause 'floppy iris' during cataract surgery, even years after stopping. Tell your eye surgeon you have taken one. There is no need to stop it for this reason without your doctor.",
  [(P + '15899440/', 'Chang and Campbell, 2005')]),
 ("Semaglutide", "Ozempic, Wegovy, Rybelsus",
  "European regulators concluded in 2025 that a sudden optic nerve stroke (NAION) is a very rare side effect. Sudden vision loss in one eye needs urgent care.",
  [('https://www.ema.europa.eu/en/news/prac-concludes-eye-condition-naion-very-rare-side-effect-semaglutide-medicines-ozempic-rybelsus-wegovy', 'European Medicines Agency, 2025'), (P + '39976940/', 'JAMA Ophthalmology study')]),
 ("Isotretinoin", "An acne medicine",
  "Often causes dry eyes and contact lens discomfort, and can reduce night vision.",
  [(REV2, 'Santaella and Fraunfelder, Drugs 2007')]),
 ("Erectile dysfunction medicines", "Sildenafil, tadalafil, vardenafil",
  "Can briefly tint vision blue and increase light sensitivity.",
  [(REV2, 'Santaella and Fraunfelder, Drugs 2007')]),
 ("Digoxin", "A heart medicine",
  "At high levels can change color vision, with a yellow or green tint.",
  [('https://pubmed.ncbi.nlm.nih.gov/18217789/', 'Li et al., Drug Safety 2008')]),
]
items = []
for name, ex, txt, srcs in MEDS:
    s = ' · '.join(a(u, e(t)) for u, t in srcs)
    items.append(f'<li><h3>{e(name)}</h3><p class="ex">{e(ex)}</p><p>{e(txt)}</p><p class="src">Sources: {s}</p></li>')
MED = f'''<section class="page prose"><h1>Medicines that can affect your eyes</h1>
<p class="lede">Some everyday medicines can blur near focus, dry the eyes, change how the eye muscles work together, or, rarely, harm the retina or optic nerve. Here is what the research and drug labels say.</p>
<div class="warn"><b>Never stop or change a medicine on your own.</b> Many of these medicines are important, some are life-saving, and eye side effects are uncommon for most people. If you notice changes in your vision, talk to the doctor or pharmacist who prescribed it; they can often adjust the dose or suggest another option. <b>Sudden eye pain, red eye with halos, or sudden vision loss is an emergency:</b> get care right away.</div>
<p>This list covers the best-documented groups, not every medicine. Your pharmacist can check your own medicines against it.</p>
<ul class="meds">
{chr(10).join(items)}
</ul>
<h2>A medicine that helps</h2>
<p>Not every eye effect is bad. Low-dose atropine eye drops, an anticholinergic, are used by eye doctors to slow nearsightedness in children ({a(P+'39945354/','Cochrane living review')}).</p>
<p class="sources">All sources are also listed on our <a href="/research/">Research</a> page. Updated December 2026.</p>
{PD}</section>'''

page('/', 'Bright Iris | Eye-health research, free for everyone',
     'Bright Iris is an eye-health research group. Plain-language summaries of public research on everyday eye care, going without glasses, and medicines that affect the eyes. Public domain.',
     HOME, '<link rel="stylesheet" href="/assets/visitor-odometer.v1.css"><script defer src="/assets/visitor-odometer.v1.js"></script>')
page('/without-glasses/', 'Going without glasses: what the research says · Bright Iris',
     'Can eyes heal without glasses? Do eye exercises strengthen eye muscles? An honest summary of the studies, with every source linked.', WG)
page('/medicines/', 'Medicines that can affect your eyes · Bright Iris',
     'A researched list of medicines linked to blurred focus, dry eye, eye-muscle and optic nerve effects, with sources. Never stop a medicine without your doctor.', MED)

# ---------- desk setup ----------
OSHA = 'https://www.osha.gov/etools/computer-workstations/checklists/evaluation'
DESK = f'''<section class="page prose"><h1>Set up your desk for your eyes and neck</h1>
<p class="lede">For everyday desk work, we suggest leaving the laptop behind. Use a separate monitor with a small desktop computer, or an all-in-one computer with the screen built in, plus a separate keyboard and mouse.</p>
<div class="art" style="margin:0 0 28px"><img src="/img/desk.webp" width="1200" height="800" alt="A desk by a window with a monitor on a stand at eye level, a small desktop computer, and a separate keyboard and mouse" loading="lazy"></div>

<h2>Why a laptop on its own isn't ergonomic</h2>
<p>On a laptop the screen and keyboard are joined. If the keyboard is at a comfortable height for your hands, the screen sits too low, so you bend your head and neck down for hours. If you raise the screen to eye level, the keyboard ends up too high. Ergonomics guides from {a('https://ergo.human.cornell.edu/culaptoptips.html','Cornell University')} and the {a(OSHA,'U.S. Occupational Safety and Health Administration (OSHA)')} point this out, and posture studies found more head and neck bending with laptops and tablets than with a desktop setup ({a('https://pubmed.ncbi.nlm.nih.gov/30373975/','2018 posture study')}; {a('https://pubmed.ncbi.nlm.nih.gov/20069483/','2010 laptop posture study')}).</p>

<h2>What we suggest instead</h2>
<ul>
<li><b>A monitor and a small desktop computer</b>, or <b>an all-in-one computer</b> with the screen built in. Either way the screen can sit at eye level on its own.</li>
<li><b>A separate keyboard and mouse</b>, at elbow height, so your shoulders stay relaxed and wrists stay straight.</li>
<li><b>Top of the screen at or just below eye level</b>, so you look slightly down at the middle of it.</li>
<li><b>About an arm's length away</b> (roughly 20 to 30 inches), and bigger text instead of leaning in.</li>
<li><b>Screen at a right angle to windows</b>, and lamps that don't shine on it, to cut glare.</li>
</ul>

<h2>If you keep using a laptop</h2>
<p>Raise it on a stand or a stack of books so the top of the screen is near eye level, and plug in a separate keyboard and mouse. Save laptop-only work for short stretches.</p>

<h2>Rest your eyes, whatever the screen</h2>
<p>We blink much less while looking at screens, which dries the eyes. Every 20 minutes, look at something about 20 feet away for 20 seconds, and blink fully ({a('https://www.aao.org/eye-health/diseases/computer-usage','American Academy of Ophthalmology')}). Stand up and move every so often too.</p>

<h2>What the research does and doesn't say</h2>
<p>Good setup reduces awkward neck and shoulder postures and eases eye strain and dryness. It won't change your prescription or prevent eye disease, so keep up regular eye exams.</p>
<p class="sources">All sources are listed on our <a href="/research/">Research</a> page.</p>
{PD}</section>'''
page('/desk-setup/', 'Set up your desk for your eyes and neck · Bright Iris',
     'Why a laptop alone is not ergonomic, and a better setup: a monitor with a small computer or an all-in-one, a separate keyboard and mouse, screen height, distance and the 20-20-20 habit.', DESK)

# privacy + 404: new nav, drop LASIK wording, consistent footer
for rel in ['privacy/index.html', '404.html']:
    p = os.path.join(D, rel); s = open(p).read()
    s = re.sub(r'<header>.*?</header>', NAV, s, count=1, flags=re.S)
    s = s.replace('Decisions about your eyes, including LASIK, belong to you and a licensed eye care professional.',
                  'Decisions about your eyes and your medicines belong to you and your own eye doctor, doctor or pharmacist.')
    s = re.sub(r'<footer>.*?</footer>', FOOT, s, count=1, flags=re.S)
    open(p, 'w').write(s)

open(os.path.join(D, 'llms.txt'), 'w').write('''# Bright Iris

> Bright Iris is an eye-health research group. No locations, services, products or appointments. We summarize public research on everyday eye care (outdoor light, screen habits, food, rest), what studies say about going without glasses and eye exercises, and medicines that can affect the eyes. Everything we write is public domain (CC0). Not medical advice.

- [Home](https://brightiris.ai/)
- [Desk setup](https://brightiris.ai/desk-setup/)
- [Going without glasses](https://brightiris.ai/without-glasses/)
- [Medicines that can affect your eyes](https://brightiris.ai/medicines/)
- [Research sources](https://brightiris.ai/research/)
- [Privacy](https://brightiris.ai/privacy/)
''')
open(os.path.join(D, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url><loc>https://brightiris.ai{u}</loc></url>\n' for u in ['/', '/desk-setup/', '/without-glasses/', '/medicines/', '/research/', '/careers/', '/privacy/']) + '</urlset>\n')
print('built brightiris.ai')
