#!/usr/bin/env python3
"""Builds chewandrinse.com: a holistic dental research site that leads with chewing sugar-free gum.
Run: python3 tools/chewandrinse-gen/build.py, then python3 tools/research-gen/build.py chewandrinse.com
(the Research page comes from tools/research-gen/data.py). Push main; Pages atom-domain-sites deploys."""
import os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.normpath(os.path.join(HERE, '..', '..', 'domain-sites', 'chewandrinse.com'))
CAREERS_SRC = os.path.normpath(os.path.join(HERE, '..', '..', 'domain-sites', 'clearmeadow.ai', 'careers'))
NAME = 'Chew &amp; Rinse'

CSS = """*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#f4f4f1;color:#161616;font:17px/1.6 system-ui,-apple-system,sans-serif}
.shell{width:min(100%,1230px);padding:0 clamp(1rem,5vw,4rem);margin:auto}
header{display:flex;gap:1rem;justify-content:space-between;align-items:center;flex-wrap:wrap;border-bottom:1px solid #bababa;padding:1.1rem 0}
.logo{font-weight:880;letter-spacing:-.06em;font-size:1.55rem;text-decoration:none}nav{display:flex;gap:1rem;flex-wrap:wrap}nav a{font-size:.93rem;text-decoration:none}nav a:hover{text-decoration:underline}
a{color:inherit;text-underline-offset:.22em}
h1,h2{font:400 clamp(3rem,7vw,6.4rem)/.98 Georgia,serif;letter-spacing:-.06em;margin:.17em 0 .3em}h2{font-size:clamp(2.1rem,4.8vw,4.2rem)}h3{line-height:1.2;margin:.2em 0 .35em;font-size:1.2rem}
.label{font-weight:750;text-transform:uppercase;letter-spacing:.135em;font-size:.82rem}
.hero,.split{display:grid;grid-template-columns:.95fr 1.05fr;gap:clamp(1.3rem,5vw,4rem);align-items:center}
.hero{padding:clamp(2.2rem,6vw,5rem) 0}.lede{font-size:1.18rem;max-width:40ch;color:#3f3f3f}
.button{background:#161616;color:#fff;border-radius:999px;display:inline-block;font-weight:690;padding:.7rem 1.1rem;text-decoration:none;margin:.3rem .4rem .3rem 0}.button:hover{background:#363636}.button.ghost{background:transparent;color:inherit;border:1.5px solid currentColor}
figure{margin:0}img{width:100%;height:auto;display:block;aspect-ratio:3/2;object-fit:cover}figcaption{font-size:.86rem;color:#505050;margin-top:.35rem}
.section{padding:clamp(2rem,6vw,4.5rem) 0;border-top:1px solid #bababa}.sub{max-width:62ch;color:#444;font-size:1.08rem}
.big{border:2px solid #161616;border-radius:22px;padding:clamp(1.2rem,3vw,2rem);margin:1.4rem 0;max-width:820px}.big p{margin:.3rem 0}.big strong{font-size:1.1rem}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:1.1rem;margin-top:1.2rem}.cards article{border-top:2px solid #161616;padding-top:.6rem}.cards p{color:#444;margin:.2rem 0}
.steps{counter-reset:s;list-style:none;padding:0;display:grid;gap:.9rem;max-width:820px}.steps li{counter-increment:s;display:grid;grid-template-columns:2.4rem 1fr;gap:.8rem;align-items:start}
.steps li:before{content:counter(s);display:grid;place-items:center;width:2.2rem;height:2.2rem;border-radius:50%;background:#161616;color:#fff;font-weight:750}
.steps p{margin:.15rem 0;color:#444}.facts{display:grid;grid-template-columns:repeat(2,1fr);gap:1rem 2rem;max-width:960px}.facts p{margin:.2rem 0;color:#444}
.cite{font-size:.86rem;color:#555}.note{font-size:.92rem;color:#555;max-width:70ch}
footer{padding:1.3rem 0 2rem;border-top:1px solid #aaa;display:flex;gap:1rem;flex-wrap:wrap}footer a{text-decoration:none}footer a:hover{text-decoration:underline}
:focus-visible{outline:2px solid currentColor;outline-offset:4px}
@media(max-width:860px){.hero,.split,.cards,.facts{grid-template-columns:1fr}.split figure{order:2}nav{gap:.7rem}}
@media(prefers-color-scheme:dark){body{background:#161616;color:#f7f7f4}.lede,.sub,figcaption,.cards p,.steps p,.facts p,.cite,.note{color:#d4d4d4}.big{border-color:#f4f4f1}.cards article{border-color:#f4f4f1}.steps li:before{background:#f4f4f1;color:#161616}.button{background:#f4f4f1;color:#161616}.button:hover{background:#ddd}.button.ghost{background:transparent;color:inherit}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

def head(title, desc, path):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="https://chewandrinse.com{path}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Chew &amp; Rinse"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="https://chewandrinse.com{path}"><meta property="og:image" content="https://chewandrinse.com/pack.webp"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23161616'/%3E%3Cpath d='M10 9c2-2 4-1 6 0s4-2 6 0c2 3 0 7-1 11-1 3-3 3-3 0s-1-4-2-4-2 1-2 4-2 3-3 0c-1-4-3-8-1-11z' fill='%23f4f4f1'/%3E%3C/svg%3E">
<link rel="stylesheet" href="/style.css">"""

NAV = '<nav aria-label="Main"><a href="/#gum">Chew gum</a><a href="/#why">Why it works</a><a href="/#routine">Daily routine</a><a href="/#cautions">Cautions</a><a href="/research/">Research</a></nav>'
FOOT = '<footer><span>Chew &amp; Rinse</span><a href="/research/">Research</a><a href="/careers/">Careers</a><a href="/privacy/">Privacy</a></footer>'

def shell(body):
    return f'<body><div class="shell"><header><a class="logo" href="/">Chew &amp; Rinse</a>{NAV}</header><main id="main">\n{body}\n</main>{FOOT}</div></body></html>\n'

def R(n):  # link to an item on the research page
    return f'<a href="/research/#s{n}">source</a>'

HOME = f"""<section id="gum" class="hero"><div><p class="label">Holistic dental research</p>
<div class="visitor-welcome" data-visitor-odometer data-visitor-site="chewandrinse"></div>
<h1>Chew sugar-free gum. Often.</h1>
<p class="lede">It is one of the simplest things you can do for your teeth. Chewing makes your mouth wash itself: saliva flows, acid drops and teeth get a chance to repair. Decades of studies back it up, and we publish all of them here, free for anyone to share.</p>
<a class="button" href="#routine">How to do it</a><a class="button ghost" href="/research/">Read the research</a></div>
<figure><img src="pack.webp" alt="Monochrome rendering of sugar-free gum pieces in a simple dark sleeve" width="1150" height="767" fetchpriority="high"><figcaption>Our own chew is still a concept. Any sugar-free gum with the ADA Seal works today.</figcaption></figure></section>

<section class="section"><p class="label">Our recommendation</p><h2>Make gum a habit.</h2>
<div class="big"><p><strong>Chew a piece of sugar-free gum for about 20 minutes after every meal, snack and sweet drink.</strong></p>
<p>That is three to five times a day for most people, which is how most of the studies that found fewer cavities were run. Keep a pack in your pocket, your car, your desk and your kitchen so it is always close.</p></div>
<div class="cards">
<article><h3>Pick sugar-free</h3><p>Gum with sugar feeds the germs that cause cavities. Look for xylitol, sorbitol or other sugar-free sweeteners, and the ADA Seal on the pack.</p></article>
<article><h3>Time it right</h3><p>The first 20 minutes after eating are when acid is strongest. Chewing then brings the most saliva at the moment teeth need it.</p></article>
<article><h3>Keep brushing</h3><p>Gum adds to brushing and cleaning between teeth. It does not replace them. Together they do far more than either alone.</p></article></div></section>

<section id="why" class="section split"><figure><img src="lab.webp" alt="Unbranded gum pieces arranged like lab samples" width="1050" height="700" loading="lazy"><figcaption>Illustration only.</figcaption></figure>
<div><p class="label">Why it works</p><h2>Saliva is your mouth's own medicine.</h2>
<p class="sub">After you eat, germs on your teeth turn sugar into acid, and that acid pulls minerals out of enamel. Saliva fights back. Chewing gum turns saliva up.</p>
<div class="facts">
<div><h3>Much more saliva</h3><p>Chewing raises saliva flow many times over in the first minutes, and keeps it higher while you chew. {R(5)}</p></div>
<div><h3>Acid goes down</h3><p>Extra saliva carries bicarbonate that brings mouth acid back toward neutral faster after a meal. {R(5)}</p></div>
<div><h3>Teeth rebuild</h3><p>Saliva is full of calcium and phosphate. Given time, it puts minerals back into early soft spots in enamel. {R(9)}</p></div>
<div><h3>Food and germs wash away</h3><p>One study found a single piece of gum traps about 100 million bacteria in 10 minutes. {R(8)}</p></div>
</div></div></section>

<section class="section"><p class="label">What the studies found</p><h2>Fewer cavities. Less plaque.</h2>
<div class="cards">
<article><h3>About 28% fewer cavities</h3><p>A 2020 review of trials found that people who chewed sugar-free gum had noticeably fewer new cavities than people who didn't. {R(1)}</p></article>
<article><h3>Less plaque</h3><p>A 2022 review found that chewing sugar-free gum reduced the amount of plaque on teeth. {R(2)}</p></article>
<article><h3>After meals counts</h3><p>School trials where children chewed sugar-free gum after meals found fewer new cavities over two years. {R(10)}</p></article>
<article><h3>Xylitol</h3><p>Xylitol is the best studied sweetener in gum. The evidence for extra benefit over other sugar-free gums is mixed, so any sugar-free gum is a good start. {R(12)}</p></article>
<article><h3>Calcium boosters</h3><p>Gum with added calcium and phosphate (CPP-ACP) slowed early decay between back teeth in a two-year trial. {R(15)}</p></article>
<article><h3>After surgery</h3><p>Chewing gum after operations on the belly helped some people's gut start working again sooner. {R(17)}</p></article></div>
<p class="note">Many gum studies were paid for by gum makers. We list who did each study on the research page so you can judge for yourself.</p></section>

<section id="routine" class="section"><p class="label">A whole-mouth routine</p><h2>Six habits, all backed by research.</h2>
<ol class="steps">
<li><div><h3>Chew sugar-free gum after you eat</h3><p>About 20 minutes after every meal, snack or sweet drink. {R(7)}</p></div></li>
<li><div><h3>Brush twice a day with fluoride toothpaste</h3><p>Fluoride toothpaste is one of the best-proven ways to prevent cavities. Spit, don't rinse, so the fluoride stays on your teeth. {R(20)}</p></div></li>
<li><div><h3>Clean between your teeth once a day</h3><p>Floss or small interdental brushes reach where a toothbrush can't, and help gums stay healthy. {R(21)}</p></div></li>
<li><div><h3>Have sugar less often</h3><p>How often you eat sugar matters as much as how much. Keep sweets with meals, and drink water between them. {R(22)}</p></div></li>
<li><div><h3>Ask about sealants and early repair</h3><p>Sealants protect the grooves of back teeth. Early soft spots can often be stopped without drilling. {R(23)} {R(24)}</p></div></li>
<li><div><h3>Look after your gums</h3><p>Healthy gums are linked to whole-body health. Treating gum disease helps people with diabetes control their blood sugar a little better. {R(26)}</p></div></li>
</ol></section>

<section id="cautions" class="section"><p class="label">Honest cautions</p><h2>Chew a lot, but sensibly.</h2>
<div class="cards">
<article><h3>Your stomach</h3><p>Sugar alcohols such as sorbitol and xylitol can cause gas, bloating or loose stools in large amounts. A few pieces a day is fine for most people. If your stomach complains, cut back or switch gums. {R(18)}</p></article>
<article><h3>Your jaw</h3><p>If you have jaw pain, clicking or a jaw joint problem (TMD), long chewing can make it worse. Give your jaw breaks. {R(27)}</p></article>
<article><h3>Your dog</h3><p>Xylitol is very poisonous to dogs, even in small amounts. Keep gum where pets can't reach it. {R(28)}</p></article>
<article><h3>Heart questions</h3><p>A 2024 study linked high blood xylitol to clotting and heart events. It looked at large doses, not normal gum use, but people with heart disease may want to ask their doctor. {R(29)}</p></article>
<article><h3>Kids</h3><p>Gum is a choking risk for young children. Wait until a child can chew and spit out gum reliably.</p></article>
<article><h3>Not a replacement</h3><p>Gum does not remove plaque the way brushing does, and it doesn't fix a cavity that's already there. See a dentist for pain or a hole in a tooth.</p></article></div></section>

<section class="section split"><div><p class="label">Our own research</p><h2>A better daily chew.</h2>
<p class="sub">We are also developing our own sugar-free chew with added enzymes, and we will test what it really does in the lab before we say anything about it. No product is available yet. We are also following work on drill-free repair and on regrowing teeth, and we add it to our research page as it is published.</p>
<a class="button ghost" href="/research/">See all the research</a></div>
<figure><img src="lab.webp" alt="Unbranded gum pieces arranged like lab samples" width="1050" height="700" loading="lazy"><figcaption>Illustration, not an actual study or facility.</figcaption></figure></section>

<section class="section"><p class="note">Everything on this site is general health information from public research, not personal medical or dental advice. Our words are public domain (CC0): copy and share them freely. Each original study belongs to its authors.</p></section>"""

PRIV = """<section class="section" style="border-top:0;max-width:720px"><h1 style="font-size:clamp(2.6rem,6vw,4rem)">Privacy</h1>
<p class="sub">This website has no accounts and no cookies. We don't collect personal information when you visit. A simple visit counter counts page views without identifying you.</p>
<h3>Careers requests</h3><p class="sub">If you send a request on our careers page, we keep only what you write so we can reply.</p>
<h3>Where we host</h3><p class="sub">This site is hosted on Cloudflare, which processes basic request data (such as IP addresses) to deliver pages and keep the site secure.</p></section>"""

NF = '<section class="section" style="border-top:0"><h1 style="font-size:clamp(2.6rem,6vw,4rem)">Page not found</h1><p class="sub">That page isn\'t here. <a href="/">Go home</a>.</p></section>'

CAREERS = """<main class="cr">
<a class="cr-home" href="/">&larr; Chew &amp; Rinse</a>
<h1>Careers</h1>
<p>We’re always glad to hear from people who want to build with us. Tell us what kind of work you’d like to do and how we can reach you.</p>
<p class="cr-bonus">All our roles are part-time and paid by the hour. Work as much or as little as you want, up to 39 hours a week, and take days off whenever you want. Team members get a Bitcoin bonus every day, paid out automatically, that grows with performance, and get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</p>
<form id="cr-form" novalidate>
<label for="cr-request">Your request</label>
<textarea id="cr-request" name="request" required maxlength="4000" placeholder="What work would you like to do with us? Add an email or phone number so we can reply."></textarea>
<div class="cr-hp" aria-hidden="true"><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></div>
<button type="submit">Send request</button>
<p id="cr-msg" class="cr-msg" role="status" aria-live="polite"></p>
</form>
</main>
<script src="/careers/careers.js" defer></script>"""

def w(rel, text):
    p = os.path.join(D, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(text)

ODO = '<link rel="stylesheet" href="/assets/visitor-odometer.v1.css"><script defer src="/assets/visitor-odometer.v1.js"></script>'
DESC = 'Chew sugar-free gum after every meal. The public research on gum, saliva, xylitol and whole-mouth habits, summarized in plain words and free to share.'
w('style.css', CSS)
w('index.html', head('Chew &amp; Rinse | Chew sugar-free gum, often', DESC, '/') + ODO + '</head>' + shell(HOME))
w('privacy/index.html', head('Privacy | Chew &amp; Rinse', 'How Chew &amp; Rinse handles privacy.', '/privacy/') + '</head>' + shell(PRIV))
w('404.html', head('Not found | Chew &amp; Rinse', DESC, '/404') + '</head>' + shell(NF))
# careers: same one-field request form as every site; research-gen uses this page as its template
w('careers/index.html', head('Careers · Chew &amp; Rinse', 'Careers at Chew &amp; Rinse. Send us a short request to work with us.', '/careers/')
  + '<link rel="stylesheet" href="/careers/careers.css"></head><body><div class="shell"><header><a class="logo" href="/">Chew &amp; Rinse</a>' + NAV + '</header>\n'
  + CAREERS + '\n' + FOOT + '</div></body></html>\n')
for f in ['careers.css', 'careers.js']:
    shutil.copy(os.path.join(CAREERS_SRC, f), os.path.join(D, 'careers', f))
w('robots.txt', 'User-agent: *\nAllow: /\nSitemap: https://chewandrinse.com/sitemap.xml\n')
w('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://chewandrinse.com/</loc></url><url><loc>https://chewandrinse.com/research/</loc></url><url><loc>https://chewandrinse.com/careers/</loc></url><url><loc>https://chewandrinse.com/privacy/</loc></url></urlset>\n')
w('llms.txt', '# Chew & Rinse\n\n> Holistic dental research. We recommend chewing sugar-free gum for about 20 minutes after every meal, snack and sweet drink, alongside brushing with fluoride toothpaste and cleaning between teeth. Our research page summarizes the public studies (CC0).\n\n- [Home](https://chewandrinse.com/)\n- [Research](https://chewandrinse.com/research/)\n')
print('built chewandrinse.com')
