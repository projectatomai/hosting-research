"""Builds glintwell.ai (multi-page). Run `python3 tools/sites-gen/glintwell.py`, then
`python3 tools/research-gen/build.py glintwell.ai` (runs start-gen, branch-gen and site-shell),
`python3 tools/no-brands/sweep.py glintwell.ai`, push main.

Glintwell makes open language models, and publishes everything it learns: how to gather and clean data,
pretrain, post-train, distill, run and measure models. All of it is the public research of the field
(including the large body of work published in Chinese), rewritten in our own words.
Rules: no outside brand or model names, no credits or outbound links (source URLs live only in
tools/research-gen/data.py and more/glintwell_ai.py), no prices, no careers (we are not hiring), no SEO.
Honest status: we have not released a model yet.
Images are drawn diagrams (inline SVG), so the site never shows a broken image."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Shared: fair pay")])  # esc, CSS, img, page, rel, write

D = "glintwell.ai"
SITE_ID = "glintwell"
ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#15182b"/>'
        '<path d="M24 8 L27.2 20.8 L40 24 L27.2 27.2 L24 40 L20.8 27.2 L8 24 L20.8 20.8 Z" fill="#f5c451"/>'
        '<circle cx="36" cy="12" r="2.6" fill="#f5c451" opacity=".7"/></svg>')

S = dict(domain=D, name="Glintwell", icon=ICON,
    c=dict(bg="#f6f5f1", fg="#15182b", mut="#555a6e", card="#ffffff", line="#e2e0d8", a="#2f3a8f", aT="#ffffff", soft="#e9eaf3",
           dbg="#0d0f1a", dfg="#eceef7", dmut="#a6abc2", dcard="#151829", dline="#262a40", da="#f5c451", daT="#14161f", dsoft="#1b1f35"),
    nav=[("/pretraining/", "Pretraining"), ("/post-training/", "Post-training"), ("/distillation/", "Distillation"),
         ("/running/", "Running models"), ("/evaluation/", "Evaluation"), ("/field/", "The field"), ("/train/", "Train your own")],
    desc="Glintwell makes open language models and publishes everything we learn: data, pretraining, post-training, distillation, running and measuring models.")

EXTRA_CSS = """<style>
.dz{border-top:1px solid var(--line);padding:56px 0}.dz:first-of-type{border-top:0}
.dz .split{align-items:start}.dz h2{margin-bottom:10px}.tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}.jump a{padding:8px 16px;border-radius:999px;background:var(--soft);text-decoration:none;font-weight:600;font-size:15px}
.prose ul,.prose ol{padding-left:22px}.prose li{margin:0 0 8px}.prose b{color:var(--fg)}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin:8px 0 28px}
.facts div{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px}.facts b{display:block;font-size:28px;letter-spacing:-.02em;color:var(--a)}.facts span{color:var(--mut);font-size:15px}
.kv{display:grid;grid-template-columns:minmax(150px,240px) 1fr;gap:0;border:1px solid var(--line);border-radius:16px;overflow:hidden;background:var(--card);margin:12px 0 24px;max-width:860px}
.kv div{padding:12px 16px;border-bottom:1px solid var(--line)}.kv div:nth-child(odd){font-weight:700}.kv div:nth-child(even){color:var(--mut)}
.kv div:nth-last-child(-n+2){border-bottom:0}
@media (max-width:620px){.kv{grid-template-columns:1fr}.kv div:nth-child(odd){border-bottom:0;padding-bottom:2px}}
.gl dt{font-weight:700;margin-top:18px;font-size:18px}.gl dd{margin:4px 0 0;color:var(--mut);font-size:17px}
.tl{list-style:none;padding:0;margin:0;border-left:3px solid var(--a);max-width:820px}
.tl li{position:relative;padding:0 0 22px 24px}.tl li:before{content:"";position:absolute;left:-9px;top:6px;width:15px;height:15px;border-radius:50%;background:var(--bg);border:3px solid var(--a)}
.tl b{display:block;color:var(--a)}.tl span{color:var(--mut)}
.hero-art{border-radius:28px;overflow:hidden;background:var(--soft)}.hero-art svg{display:block;width:100%;height:auto}
.formula{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--soft);border-radius:12px;padding:12px 16px;display:inline-block;margin:4px 0 14px;font-size:16px}
</style>"""


def pg(title, desc, body, path):
    out = page(S, title, desc, body, path)
    head = EXTRA_CSS
    if path == "/":
        head += '<link rel="stylesheet" href="/assets/visitor-odometer.v1.css"><script defer src="/assets/visitor-odometer.v1.js"></script>'
    out = out.replace("</head>", head + "</head>", 1)
    out = re.sub(r"<footer>.*?</footer>", lambda _: rel('<footer><a href="/glossary/">Glossary</a><a href="/research/">Research</a><a href="/privacy/">Privacy</a></footer>', path), out, count=1, flags=re.S)
    return out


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


def diagram(svg, label):
    return f'<figure class="diagram" role="img" aria-label="{esc(label)}" style="margin:8px 0 28px">{svg}</figure>'


def flow(labels, sub=None, w=1100):
    """A left-to-right chain of rounded boxes with arrows."""
    n = len(labels); gap = 26; bw = (w - 40 - gap * (n - 1)) / n; h = 150 if sub else 110
    parts = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">']
    for i, t in enumerate(labels):
        x = 20 + i * (bw + gap)
        parts.append(f'<rect x="{x:.0f}" y="20" width="{bw:.0f}" height="{h-40}" rx="16" fill="var(--soft)" stroke="var(--a)" stroke-width="2"/>')
        parts.append(f'<text x="{x+bw/2:.0f}" y="{58 if sub else 62}" text-anchor="middle" font-size="17" font-weight="700" fill="var(--fg)">{esc(t)}</text>')
        if sub:
            for j, line in enumerate(sub[i].split("|")):
                parts.append(f'<text x="{x+bw/2:.0f}" y="{84+j*20}" text-anchor="middle" font-size="13.5" fill="var(--mut)">{esc(line)}</text>')
        if i < n - 1:
            ax = x + bw + 4
            parts.append(f'<path d="M{ax:.0f} {h/2:.0f} h{gap-10}" stroke="var(--a)" stroke-width="2.5"/><path d="M{ax+gap-10:.0f} {h/2-6:.0f} l7 6 -7 6" fill="none" stroke="var(--a)" stroke-width="2.5"/>')
    parts.append("</svg>")
    return "".join(parts)


# ---------- Diagrams ----------
HERO_ART = """<svg viewBox="0 0 840 560" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
<defs><radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#f5c451" stop-opacity=".9"/><stop offset="1" stop-color="#f5c451" stop-opacity="0"/></radialGradient></defs>
<rect width="840" height="560" fill="var(--soft)"/>
<g stroke="var(--a)" stroke-opacity=".28" stroke-width="1.4">
""" + "".join(
    f'<line x1="{120+170*i}" y1="{90+76*a}" x2="{290+170*i}" y2="{90+76*b}"/>'
    for i in range(3) for a in range(6) for b in range(6) if (a + b + i) % 2 == 0) + """
</g>
<g fill="var(--a)">""" + "".join(
    f'<circle cx="{120+170*i}" cy="{90+76*a}" r="9"/>' for i in range(4) for a in range(6)) + """</g>
<circle cx="630" cy="242" r="120" fill="url(#glow)"/>
<path d="M630 170 L645 227 L702 242 L645 257 L630 314 L615 257 L558 242 L615 227 Z" fill="#f5c451"/>
</svg>"""

PIPE = flow(["Data", "Tokenizer", "Pretrain", "Mid-train", "Post-train", "Distill", "Evaluate", "Serve"],
            ["Gather,|clean, mix", "Text into|numbers", "Predict the|next token", "Best data,|long context", "Follow, reason,|use tools", "Big teaches|small", "Measure|honestly", "Fast and|cheap"])

DATA_FUNNEL = """<svg viewBox="0 0 1000 420" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">""" + "".join(
    f'<rect x="{60+i*44}" y="{20+i*62}" width="{880-i*88}" height="48" rx="12" fill="var(--soft)" stroke="var(--a)" stroke-width="2"/>'
    f'<text x="500" y="{50+i*62}" text-anchor="middle" font-size="17" font-weight="600" fill="var(--fg)">{esc(t)}</text>'
    for i, t in enumerate(["Raw web crawl, code, books, papers, math (hundreds of trillions of tokens)",
                           "Extract text, identify language, drop boilerplate",
                           "Rule filters: length, symbols, repetition, bad words",
                           "Remove duplicates: exact, then near-duplicate (MinHash)",
                           "Quality classifier keeps the most useful pages",
                           "Remove private data and test-set leaks"])) + """
<text x="500" y="408" text-anchor="middle" font-size="16" fill="var(--a)" font-weight="700">What is left: a clean mix of tens of trillions of tokens</text></svg>"""

BLOCK = """<svg viewBox="0 0 520 560" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">
<rect x="70" y="40" width="380" height="440" rx="22" fill="none" stroke="var(--a)" stroke-width="2" stroke-dasharray="6 6"/>
<text x="260" y="30" text-anchor="middle" font-size="15" fill="var(--mut)">One block, stacked dozens of times</text>
""" + "".join(
    f'<rect x="130" y="{y}" width="260" height="46" rx="12" fill="{f}" stroke="var(--a)" stroke-width="2"/><text x="260" y="{y+29}" text-anchor="middle" font-size="16" font-weight="600" fill="var(--fg)">{t}</text>'
    for y, t, f in [(410, "RMS normalization", "var(--soft)"), (330, "Attention (grouped or latent heads)", "var(--card)"),
                    (240, "RMS normalization", "var(--soft)"), (160, "Feed-forward (gated, or many experts)", "var(--card)")]) + """
<path d="M260 540 V456 M260 410 V376 M260 330 V286 M260 240 V206 M260 160 V60" stroke="var(--a)" stroke-width="2.5"/>
<path d="M460 520 H475 V300 H462 M460 300 H475 V100 H462" fill="none" stroke="var(--mut)" stroke-width="2"/>
<text x="488" y="420" font-size="13" fill="var(--mut)" transform="rotate(-90 488 420)">add back (residual)</text>
<text x="260" y="555" text-anchor="middle" font-size="14" fill="var(--mut)">tokens in, with rotary positions</text></svg>"""

MOE = """<svg viewBox="0 0 900 330" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">
<rect x="20" y="135" width="130" height="60" rx="14" fill="var(--soft)" stroke="var(--a)" stroke-width="2"/><text x="85" y="171" text-anchor="middle" font-size="16" font-weight="700" fill="var(--fg)">Token</text>
<rect x="200" y="135" width="130" height="60" rx="14" fill="var(--card)" stroke="var(--a)" stroke-width="2"/><text x="265" y="171" text-anchor="middle" font-size="16" font-weight="700" fill="var(--fg)">Router</text>
<path d="M150 165 H196" stroke="var(--a)" stroke-width="2.5"/>
""" + "".join(
    f'<rect x="{400+(i%8)*58}" y="{40+(i//8)*62}" width="46" height="46" rx="10" fill="{"var(--a)" if i in (3, 12, 21, 30) else "var(--soft)"}" stroke="var(--a)" stroke-width="1.5"/>'
    for i in range(32)) + "".join(
    f'<path d="M330 165 L{423+(i%8)*58} {63+(i//8)*62}" stroke="var(--a)" stroke-width="2"/>' for i in (3, 12, 21, 30)) + """
<rect x="400" y="290" width="452" height="34" rx="10" fill="var(--soft)" stroke="var(--a)" stroke-width="1.5"/><text x="626" y="312" text-anchor="middle" font-size="14" fill="var(--fg)">Shared expert: every token uses it</text>
<text x="85" y="250" text-anchor="middle" font-size="14" fill="var(--mut)">Only a few experts</text><text x="85" y="270" text-anchor="middle" font-size="14" fill="var(--mut)">run for each token</text></svg>"""

RL_LOOP = """<svg viewBox="0 0 900 300" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">
""" + "".join(
    f'<rect x="{x}" y="{y}" width="200" height="70" rx="16" fill="var(--soft)" stroke="var(--a)" stroke-width="2"/><text x="{x+100}" y="{y+32}" text-anchor="middle" font-size="16" font-weight="700" fill="var(--fg)">{t}</text><text x="{x+100}" y="{y+53}" text-anchor="middle" font-size="13" fill="var(--mut)">{s}</text>'
    for x, y, t, s in [(40, 30, "Prompt", "a math or code task"), (350, 30, "Model answers", "8 to 64 tries each"),
                       (660, 30, "Check each try", "right answer? tests pass?"), (350, 200, "Update the model", "more of the better tries")]) + """
<path d="M240 65 H346 M550 65 H656" stroke="var(--a)" stroke-width="2.5"/><path d="M760 100 V235 H554" fill="none" stroke="var(--a)" stroke-width="2.5"/><path d="M350 235 H140 V104" fill="none" stroke="var(--a)" stroke-width="2.5"/>
<text x="760" y="170" font-size="13" fill="var(--mut)" text-anchor="middle">score vs. group average</text></svg>"""

KD = """<svg viewBox="0 0 900 300" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">
<rect x="40" y="40" width="250" height="220" rx="24" fill="var(--soft)" stroke="var(--a)" stroke-width="2"/><text x="165" y="140" text-anchor="middle" font-size="22" font-weight="800" fill="var(--fg)">Teacher</text><text x="165" y="168" text-anchor="middle" font-size="14" fill="var(--mut)">large, slow, strong</text>
<rect x="640" y="95" width="200" height="110" rx="20" fill="var(--card)" stroke="var(--a)" stroke-width="2"/><text x="740" y="148" text-anchor="middle" font-size="20" font-weight="800" fill="var(--fg)">Student</text><text x="740" y="172" text-anchor="middle" font-size="14" fill="var(--mut)">small, fast</text>
<path d="M290 110 H636" stroke="var(--a)" stroke-width="2.5"/><path d="M290 190 H636" stroke="var(--a)" stroke-width="2.5" stroke-dasharray="7 6"/>
<text x="463" y="98" text-anchor="middle" font-size="14" fill="var(--fg)">answers and reasoning to copy</text>
<text x="463" y="220" text-anchor="middle" font-size="14" fill="var(--fg)">how likely every next word is</text></svg>"""

KVMEM = """<svg viewBox="0 0 900 260" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">
""" + "".join(
    f'<text x="20" y="{y+30}" font-size="15" font-weight="700" fill="var(--fg)">{t}</text><rect x="260" y="{y+8}" width="{wd}" height="34" rx="8" fill="var(--a)" opacity="{op}"/><text x="{270+wd}" y="{y+31}" font-size="14" fill="var(--mut)">{n}</text>'
    for y, t, wd, op, n in [(10, "Every head keeps its own", 520, ".9", "most memory"), (70, "Groups of heads share", 130, ".75", "about 1/4 to 1/8"),
                            (130, "One compressed latent", 60, ".6", "far less still"), (190, "8-bit cache on top", 30, ".5", "half again")]) + """</svg>"""

# ---------- Home ----------
home = f"""<section class="hero"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="{SITE_ID}"></div>
<span class="eyebrow">Open language models</span><h1>We make language models, in the open.</h1>
<p class="lede">Glintwell builds language models from scratch and gives away everything we learn: how we gather and clean data, how we train, how we teach small models from big ones, and how we measure them.</p>
<div class="btns"><a class="btn" href="/train/">Train your own</a><a class="btn ghost" href="/pretraining/">How models are made</a></div></div>
<div class="hero-art">{HERO_ART}</div></section>
<p class="notice"><b>Just starting.</b> We have not released a model yet. Everything here is the public research we build on, written in our own words, and it grows as we work.</p>
<section class="sec"><h2>How a language model is made</h2><p class="sub">Eight stages, from raw text to a model you can run. Each one has its own page.</p>
{diagram(PIPE, "The stages of making a language model: data, tokenizer, pretraining, mid-training, post-training, distillation, evaluation and serving")}
<div class="cards">
<a class="card" href="/pretraining/" style="text-decoration:none"><h3>Pretraining</h3><p>Data, tokenizers, the transformer, mixtures of experts, scaling laws, optimizers, precision and running thousands of chips as one.</p></a>
<a class="card" href="/post-training/" style="text-decoration:none"><h3>Post-training</h3><p>Turning a text predictor into a helpful model: instruction tuning, preference learning and reinforcement learning for reasoning.</p></a>
<a class="card" href="/distillation/" style="text-decoration:none"><h3>Distillation</h3><p>How a large model teaches a small one, from copying answers to scoring every word the student writes.</p></a>
<a class="card" href="/running/" style="text-decoration:none"><h3>Running models</h3><p>Memory, batching, 4-bit and 8-bit weights, speculative decoding and long context, so a model is fast and cheap to use.</p></a>
<a class="card" href="/evaluation/" style="text-decoration:none"><h3>Evaluation</h3><p>What the tests measure, how they mislead, and how we keep our own scores honest.</p></a>
<a class="card" href="/field/" style="text-decoration:none"><h3>The field</h3><p>What the open research world has learned since 2017, including the large body of work published in Chinese.</p></a>
<a class="card" href="/train/" style="text-decoration:none"><h3>Train your own</h3><p>A step-by-step path from a tiny model on one graphics card to a real one, with every stage spelled out.</p></a>
<a class="card" href="/glossary/" style="text-decoration:none"><h3>Glossary</h3><p>Every term on this site in one or two plain sentences.</p></a>
</div></section>
<section class="sec split"><div><h2>What we have decided</h2>
<ul class="ticks" style="grid-template-columns:1fr">
<li>Open weights. Every model we finish is free to download, run and change.</li>
<li>Open recipes. Our data filters, mixtures, training settings and evaluation configs are published with each model.</li>
<li>Small first. We start with small models we can train often, and use distillation to make them strong.</li>
<li>Honest numbers. We publish every score, including the bad ones, with the exact settings used.</li>
<li>Clean data only. We train on public data whose terms allow it, and we remove private details.</li>
<li>We only learn from models whose terms allow it.</li>
</ul></div>
<div class="card"><h3>Why open</h3><p style="margin-bottom:12px">Language models are becoming basic tools, like search or a spreadsheet. We think the knowledge of how to make them should be as open as the knowledge of how to make a bridge.</p>
<h3>Why we write it all down</h3><p>Most of what makes a model good is not secret. It is scattered across thousands of papers, reports and code notes in many languages. We gather it, test it and explain it plainly so anyone can use it.</p></div></section>"""
W("/", "Glintwell | Open language models", S["desc"], home)

# ---------- Pretraining ----------
pre = hero("Pretraining", "Pretraining a language model",
    "Pretraining is where a model learns almost everything it knows. It reads trillions of words and practices one task over and over: guess the next piece of text. This page covers every part of it.",
    jump([("data", "Data"), ("tokenizer", "Tokenizer"), ("arch", "Architecture"), ("moe", "Experts"), ("scale", "Scaling laws"),
          ("optim", "Optimizers"), ("precision", "Precision"), ("parallel", "Parallelism"), ("stable", "Stability"), ("long", "Long context"), ("anneal", "Mid-training")]))

pre += sec("data", "Step 1", "Data: the biggest lever", f"""
<p>The data decides what a model can know. Teams that publish their recipes agree that cleaning and choosing data matters more than almost any change to the model itself.</p>
{diagram(DATA_FUNNEL, "The data cleaning funnel")}
<h3>Where the text comes from</h3>
<ul><li><b>Web crawls.</b> Public snapshots of billions of web pages, collected every month or two. This is the bulk of every model's data.</li>
<li><b>Code.</b> Public source code, with licenses checked. Code teaches structure and step-by-step logic, and helps reasoning even outside programming.</li>
<li><b>Math and science.</b> Math pages pulled out of the web, papers, textbooks and worked problems.</li>
<li><b>Books and reference.</b> Public-domain books, encyclopedias and other long, edited text.</li>
<li><b>Many languages.</b> Recent open models train on more than 100 languages. Chinese is the second-largest share in most bilingual models, and Chinese teams have published large cleaned Chinese web sets.</li>
<li><b>Synthetic data.</b> Text written by other models: rewritten web pages, textbook-style lessons, worked math and code exercises. Used carefully, it raises quality; overused, it narrows what the model knows.</li></ul>
<h3>How it is cleaned</h3>
<ol><li><b>Extract</b> the main text from each page and drop menus, ads and boilerplate.</li>
<li><b>Identify the language</b> of each document with a small fast classifier.</li>
<li><b>Rule filters</b> remove pages that are too short, mostly symbols, full of repeated lines, or machine-made spam.</li>
<li><b>Remove duplicates.</b> Exact copies first, then near-copies found with MinHash (a fast way to spot documents that share most of their word groups). The web is full of copies, and training on them wastes compute and makes models repeat themselves.</li>
<li><b>Quality filter.</b> A small classifier, trained to recognize "educational" or "reference-like" text, scores every page. Keeping only the top slice of pages has given some of the largest gains reported in open work.</li>
<li><b>Remove private data</b> such as email addresses and phone numbers, and toxic content.</li>
<li><b>Decontaminate:</b> delete anything that overlaps with the test sets used to measure models, or the scores mean nothing.</li></ol>
<h3>Mixing</h3>
<p>The final mix sets how much of each kind of text the model sees: for example mostly web text, a sizable slice of code, and smaller slices of math, books and multilingual text. Teams find good mixes by training many small models on different mixes and scaling up the winner. Late in training, the mix shifts toward the highest-quality data.</p>
<div class="facts"><div><b>15 to 36T</b><span>tokens used to train recent open models</span></div><div><b>100+</b><span>languages in recent multilingual mixes</span></div><div><b>Top 10%</b><span>of pages often kept by quality filters</span></div></div>""")

pre += sec("tokenizer", "Step 2", "The tokenizer: turning text into numbers", """
<p>A model does not read letters. It reads <b>tokens</b>: common chunks of text, each with a number. "Running" might be one token; a rare word might be three.</p>
<ul><li><b>Byte-pair encoding</b> is the standard method. Start from single bytes, then repeatedly merge the most common pair into a new token, until the vocabulary reaches its target size.</li>
<li><b>Working at the byte level</b> means any text in any language can be encoded, with no "unknown" symbol.</li>
<li><b>Vocabulary size</b> has grown from about 32,000 tokens to 100,000 to 250,000 in multilingual models. A bigger vocabulary packs more text into each token, which matters a lot for languages like Chinese, where a small vocabulary would spend one or more tokens per character.</li>
<li><b>Numbers</b> are often split into single digits so the model can do arithmetic more reliably.</li>
<li>The tokenizer is fixed before training and can't be changed later without retraining, so it is worth testing on every language and kind of text you care about.</li></ul>""")

pre += sec("arch", "Step 3", "Architecture: the transformer", f"""
<div class="split"><div>
<p>Almost every language model is a <b>decoder-only transformer</b>: a stack of identical blocks. Each block lets every token look back at the tokens before it (<b>attention</b>), then passes each token through a small neural network (<b>feed-forward</b>).</p>
<p>The design has settled on a common set of choices, each tested in public:</p>
<ul><li><b>Normalize before each layer</b> (pre-norm) with RMS normalization. It keeps training stable as models get deep.</li>
<li><b>Gated feed-forward layers</b> (SwiGLU) instead of the original simple ones: a little better for the same compute.</li>
<li><b>Rotary position embeddings.</b> Positions are encoded by rotating parts of each query and key by an angle that depends on position. This method was first described in Chinese in 2021 and is now in nearly every model.</li>
<li><b>Grouped-query attention</b>: several attention heads share one set of keys and values, which shrinks the memory needed when the model writes text.</li>
<li><b>Multi-head latent attention</b>: keys and values are squeezed into one small shared vector and expanded when needed, cutting that memory much further. Introduced in an open Chinese model in 2024.</li>
<li><b>No bias terms</b>, and often normalization of queries and keys (QK-norm) to stop attention values from blowing up.</li></ul>
</div>{diagram(BLOCK, "One transformer block: normalization, attention, normalization, feed-forward, with residual connections")}</div>""")

pre += sec("moe", "Step 4", "Mixture of experts", f"""
<p>In a <b>mixture-of-experts</b> model, the feed-forward part of each block is split into many smaller "experts". A small router picks a few experts for each token. The model can hold a huge amount of knowledge while each token only uses a small part of it.</p>
{diagram(MOE, "A router sends each token to a few of many experts, plus one shared expert")}
<ul><li><b>Total vs. active size.</b> Open models now reach about 1 trillion total parameters with only about 30 to 40 billion active per token. One such model trained on 14.8 trillion tokens with about 2.8 million accelerator-hours, far less than a dense model of similar quality.</li>
<li><b>Fine-grained experts.</b> Using many small experts (for example 256, with 8 picked per token) works better than a few big ones.</li>
<li><b>Shared experts</b> that every token uses hold common knowledge, so the routed experts can specialize.</li>
<li><b>Load balancing.</b> If the router sends everything to a few experts, the rest go unused. Older models added a penalty to the loss. A newer method adds a small adjustable bias to each expert's routing score instead, nudging traffic toward idle experts without hurting quality.</li>
<li><b>The cost:</b> all experts must sit in memory, and sending tokens between chips to reach their experts needs careful engineering.</li></ul>""")

pre += sec("scale", "Step 5", "Scaling laws: how big, how long", """
<p>Loss (how wrong the model's guesses are) falls smoothly and predictably as you add parameters, data and compute. That lets teams test ideas on small models and predict the large one.</p>
<p class="formula">training compute ≈ 6 × parameters × tokens</p>
<ul><li><b>Compute-optimal:</b> for a fixed training budget, the best result comes from about <b>20 tokens per parameter</b>. A 10-billion-parameter model would see about 200 billion tokens.</li>
<li><b>Train longer for cheaper use.</b> A model is trained once but used billions of times. So teams now train small models far past that point: 7 to 8 billion parameter models on 15 trillion tokens or more, over 1,000 tokens per parameter. They keep improving.</li>
<li><b>Running out of data.</b> High-quality public text is finite. This is why data cleaning, reuse of the best data for a few passes, and synthetic data matter more each year.</li>
<li><b>Predicting from small runs.</b> Fit a curve to a series of small models, then check the big run against it. A run that drifts off the curve has a problem.</li></ul>""")

pre += sec("optim", "Step 6", "Optimizers and schedules", """
<ul><li><b>AdamW</b> is the default optimizer: it adapts the step size for each weight and decays weights slightly to keep them small.</li>
<li><b>Warmup:</b> start with a tiny learning rate and raise it over the first few thousand steps.</li>
<li><b>Cosine decay</b> lowers the learning rate smoothly to near zero by the end. Its downside: you must pick the total length in advance.</li>
<li><b>Warmup-stable-decay</b> holds the learning rate flat for most of training, then drops it quickly at the end. You can branch off a finished model at any point, keep training without restarting, and test data mixes cheaply during the decay. This schedule came out of open small-model work in China and is now common.</li>
<li><b>Muon</b> is a newer optimizer that makes each update matrix "orthogonal" (balanced in every direction). Published work showed it scaling to a trillion-parameter model with about twice the efficiency of AdamW, with a clipping trick on attention scores to prevent loss spikes.</li>
<li><b>Hyperparameter transfer.</b> With careful scaling rules for initialization and learning rates (often called μP), the best settings found on a small model carry over to a large one.</li>
<li><b>Batch size</b> grows during training: small batches early, larger later, often reaching millions of tokens per step.</li></ul>""")

pre += sec("precision", "Step 7", "Number precision", """
<ul><li>Training in <b>16-bit</b> numbers (bfloat16) is the standard. Master copies of the weights and optimizer state are kept in 32-bit.</li>
<li><b>8-bit training</b> (FP8) roughly doubles speed and halves memory for the heavy matrix math. The trick that made it work at very large scale is <b>fine-grained scaling</b>: each small tile of numbers gets its own scale factor, so a few large values don't wreck the precision of the rest. Sums are kept in higher precision.</li>
<li>Some numbers stay in higher precision no matter what: normalization, the router in expert models, the final output layer and the loss.</li></ul>""")

pre += sec("parallel", "Step 8", "Running thousands of chips as one", f"""
{kv([("Data parallel", "Every chip holds a copy and trains on different data; results are averaged. Sharding (splitting weights, gradients and optimizer state across chips) removes the copies to save memory."),
     ("Tensor parallel", "Each big matrix is split across several chips in the same machine, which work on it together."),
     ("Pipeline parallel", "Different layers live on different machines; small batches flow through like an assembly line. Clever schedules overlap the forward and backward passes so chips are rarely idle."),
     ("Sequence / context parallel", "A very long text is split across chips, so each holds only part of it."),
     ("Expert parallel", "In expert models, different experts live on different chips and tokens are sent to them. Fast all-to-all communication is the bottleneck."),
     ("Recomputation", "Throw away some intermediate results during the forward pass and recompute them during the backward pass, trading compute for memory.")])}
<p>The measure of success is <b>utilization</b>: the share of the chips' peak math speed actually used. Good large runs reach roughly 35 to 55 percent. Overlapping communication with computation is most of the work. Several Chinese teams have open-sourced their communication libraries, pipeline schedules, matrix-math kernels and even a distributed file system built for training.</p>""")

pre += sec("stable", "Step 9", "Keeping a run stable", """
<ul><li><b>Loss spikes</b> are sudden jumps in error. Small ones recover; big ones can ruin a run.</li>
<li>Common fixes: lower the learning rate, clip gradients, normalize queries and keys, add a small penalty that keeps output scores from drifting (z-loss), and skip the batch that caused the spike.</li>
<li>Save checkpoints often. When a run breaks, roll back to the last good checkpoint and continue with a different data order.</li>
<li>Watch hardware: at the scale of thousands of chips, a failed chip or a silent math error happens every few days. Automatic restarts and health checks are essential.</li>
<li>Track many signals, not just the loss: gradient size, the size of the largest activations, and small evaluations every few thousand steps.</li></ul>""")

pre += sec("long", "Step 10", "Long context", """
<p>Training on very long texts is expensive, because attention cost grows with the square of the length. So models are trained mostly on short texts (4,000 to 8,000 tokens) and then extended in stages: to 32,000, then 128,000, sometimes 1 million tokens.</p>
<ul><li><b>Stretch the positions.</b> Raising the base frequency of the rotary embeddings, or rescaling them in smarter ways, lets the model handle positions it never saw.</li>
<li><b>Train on real long documents</b> (books, long code files, papers) for a few billion tokens at each new length.</li>
<li><b>Cheaper attention:</b> some layers look only at a sliding window of recent tokens; some models replace most attention layers with linear attention, which costs the same per token no matter how long the text, and keep a few full attention layers. Others pick the most relevant earlier tokens for each query (sparse attention).</li></ul>""")

pre += sec("anneal", "Step 11", "Mid-training and annealing", """
<p>Between pretraining and post-training, many teams run a <b>mid-training</b> stage: a few hundred billion to a few trillion tokens of the best data they have, as the learning rate falls to zero. Math, code, reasoning examples, long documents and instruction-like text get a much larger share. This step often brings the biggest jump in test scores for the compute spent.</p>
<p>Some models also learn to predict <b>several future tokens at once</b> during pretraining. It gives a denser learning signal and the extra prediction heads can be reused later to speed up text generation.</p>""")
W("/pretraining/", "Pretraining a language model | Glintwell", "Data, tokenizers, the transformer, mixtures of experts, scaling laws, optimizers, precision, parallelism, stability and long context.", pre)

# ---------- Post-training ----------
post = hero("Post-training", "From text predictor to helpful model",
    "A pretrained model can continue any text, but it does not follow instructions, hold a conversation or reason carefully on its own. Post-training teaches it to. Today it is where much of a model's ability is unlocked.",
    jump([("sft", "Instruction tuning"), ("pref", "Preferences"), ("rl", "Reinforcement learning"), ("reason", "Reasoning"), ("agents", "Tools and agents"), ("safe", "Safety"), ("infra", "Infrastructure")]))

post += sec("sft", "Stage 1", "Supervised fine-tuning", """
<p>Show the model examples of a prompt and a great answer, in a fixed chat format, and train it to produce the answer. The loss is counted only on the answer, not the prompt.</p>
<ul><li><b>Quality beats quantity.</b> A few thousand carefully written examples can teach the format and style. Broad skill needs hundreds of thousands to a few million examples across writing, coding, math, reasoning, multilingual chat and tool use.</li>
<li><b>Where examples come from:</b> people write them; strong models write them and people or automatic checks filter them; or the model being trained writes many answers and only the verified-correct ones are kept (rejection sampling).</li>
<li><b>Mix carefully.</b> Too much of one skill makes others slip. Teams track a broad set of tests after every change to the mix.</li>
<li><b>Chat format</b>: special tokens mark the system message, user turns, model turns and tool calls. Pick it once and keep it.</li></ul>""")

post += sec("pref", "Stage 2", "Learning from preferences", """
<p>It is easier for people to say which of two answers is better than to write a perfect one. Preference learning uses those comparisons.</p>
<ul><li><b>Reward model plus reinforcement learning.</b> The classic method: train a reward model to predict which answer people prefer, then optimize the language model against it with a reinforcement learning method (often PPO), while a penalty keeps it close to where it started.</li>
<li><b>Direct preference optimization.</b> Skip the separate reward model. Train directly on pairs of a preferred and a rejected answer, pushing up the odds of the first relative to the second. It is simpler and stable, and became the most common open method. Many variants exist: some need only a thumbs up or down, some drop the reference model, some add length control.</li>
<li><b>AI feedback.</b> A strong model judges answers against a written list of principles, replacing much of the human labeling.</li>
<li><b>Watch for reward hacking.</b> Models learn to please the judge rather than be right: longer answers, flattery, confident tone. Length controls, varied judges and held-out human checks help.</li></ul>""")

post += sec("rl", "Stage 3", "Reinforcement learning with checkable answers", f"""
<p>For math, code and logic, you don't need a judge at all: you can <b>check</b> the answer. The final number matches, or the code passes its tests. This makes reinforcement learning cheap, honest and hard to fool.</p>
{diagram(RL_LOOP, "The reinforcement learning loop: prompt, many answers, check each answer, update the model")}
<ul><li><b>Group relative policy optimization.</b> For each prompt, sample a group of answers (say 16). Score each one. An answer's advantage is how much better it scored than the group's average. No separate value model is needed, which saves memory and simplifies training. This method was published in 2024 by a Chinese team for math and became the standard for reasoning training.</li>
<li><b>Practical fixes</b> published since: let the update raise unlikely tokens more than lower likely ones (so the model keeps exploring), skip prompts where every answer is right or every answer is wrong (they teach nothing), average the loss over tokens rather than answers so long answers count fairly, and penalize answers that run past the length limit gently.</li>
<li><b>Good prompts matter most.</b> Use problems the model solves sometimes but not always. Drop the ones it always gets right, and gradually make the set harder.</li>
<li><b>Rewards:</b> correctness, plus small rewards for following the answer format and for staying in the user's language.</li></ul>""")

post += sec("reason", "Stage 4", "Reasoning models", """
<p>A reasoning model writes out a long chain of thought before it answers: trying ideas, checking its work, backing up when it is wrong. In early 2025 an open Chinese report showed that this behavior can <b>emerge from reinforcement learning alone</b> on a pretrained model, with only checkable rewards. As training went on, the model's answers got longer and it began to re-check and correct itself on its own.</p>
<h3>A published recipe in four stages</h3>
<ol><li><b>Cold start:</b> fine-tune on a few thousand clean, readable long reasoning examples, so the model starts with a good format.</li>
<li><b>Reasoning RL</b> on math, code, science and logic with checkable rewards, plus a reward for keeping one language.</li>
<li><b>Rejection sampling:</b> generate many answers with the improved model, keep the correct and readable ones (hundreds of thousands), add general chat data, and fine-tune again.</li>
<li><b>Final RL</b> over everything: checkable rewards for reasoning tasks and preference rewards for general helpfulness and safety.</li></ol>
<h3>What else has been learned</h3>
<ul><li><b>Thinking on and off.</b> One model can answer quickly or think at length, switched by an instruction, and can be given a thinking budget in tokens.</li>
<li><b>More thinking, better answers</b>, roughly in proportion to the log of the tokens spent, up to a point. Forcing the model to keep going when it tries to stop can improve hard answers.</li>
<li><b>Small datasets can go far:</b> about a thousand very hard, well-chosen problems with careful solutions taught strong reasoning to a mid-size model.</li>
<li><b>Overthinking</b> is a real cost: reasoning models can spend thousands of tokens on easy questions. Length penalties and mixed training help.</li></ul>""")

post += sec("agents", "Stage 5", "Tools and agents", """
<ul><li>Models learn to call tools (search, a code runner, a calculator, other programs) through a fixed format for tool calls and tool results.</li>
<li>Training data is built at scale by simulating thousands of tools and tasks, letting models attempt them, and keeping successful runs that a checker or judge approves.</li>
<li>Reinforcement learning in real environments, such as fixing real software issues with tests that must pass, trains models to take many steps, read errors and recover.</li>
<li>Long multi-step tasks stress memory and context length, so agent models are usually trained with long context from the start.</li></ul>""")

post += sec("safe", "Stage 6", "Safety and behavior", """
<ul><li>Teach the model to decline clearly harmful requests and to help fully with everything else. Over-refusing is a failure too.</li>
<li>Write down the principles the model should follow and use them to generate and judge training data.</li>
<li>Test with people and automated attackers who try to break the rules, and add what they find to training.</li>
<li>Keep honesty central: the model should say when it does not know.</li></ul>""")

post += sec("infra", "Under the hood", "Post-training infrastructure", """
<ul><li>Reinforcement learning spends most of its time <b>generating</b> answers, not learning from them. So training systems run a fast inference engine for rollouts next to the trainer, and copy new weights over after each update.</li>
<li><b>Asynchronous</b> setups keep generating with slightly older weights while the trainer updates, so no chip waits.</li>
<li>Very long reasoning answers make batches uneven; systems split and pack them to keep chips busy.</li>
<li>Several open frameworks for this, and for fine-tuning in general, have been published by Chinese teams, along with step-by-step guides in Chinese.</li></ul>""")
W("/post-training/", "Post-training | Glintwell", "Instruction tuning, preference learning, reinforcement learning with checkable answers, reasoning models, tools and agents.", post)

# ---------- Distillation ----------
dist = hero("Distillation", "How a big model teaches a small one",
    "Distillation trains a small, fast model (the student) to act like a large, strong one (the teacher). It is how most small models today get much of their skill, and it is central to how we work.",
    jump([("why", "Why"), ("kinds", "Kinds"), ("onpolicy", "On-policy"), ("prune", "Prune and distill"), ("recipe", "Our recipe"), ("limits", "Limits")]))
dist += sec("why", "Why", "Why distill", f"""
{diagram(KD, "A teacher model passes answers and word probabilities to a student model")}
<ul><li>A small model trained only on raw text learns slowly from a weak signal: one right next word at a time. A teacher gives a richer signal: which answers are good, how to reason step by step, and how likely every possible next word is.</li>
<li>Small models are cheap to run, can run on a laptop or phone, and answer faster.</li>
<li>Reports from open teams show that distilled small models beat small models trained with reinforcement learning directly, for the same compute. Long reasoning distilled from a strong teacher into models from 1.5 to 70 billion parameters gave large jumps in math and code.</li></ul>""")
dist += sec("kinds", "Kinds", "The main kinds of distillation", f"""
{kv([("Soft labels (logits)", "The student learns to match the teacher's full probability for every next token, softened by a temperature so small probabilities still carry information. Needs the same tokenizer for both, and access to the teacher's outputs, not just its text."),
     ("Sequence level", "The teacher writes complete answers and the student is fine-tuned on them. Simple, works with any teacher whose terms allow it, and is the most common method in practice, including for long reasoning."),
     ("On-policy", "The student writes the answer, and the teacher scores every token of the student's own attempt. Fixes the student's real mistakes rather than ones it would never make."),
     ("Hidden states", "The student also learns to match the teacher's internal layers. Used mostly when the two share a design."),
     ("During pretraining", "A small model is pretrained on the teacher's top predictions for each token instead of the single real next token. Several small open models were made this way and beat same-size models trained normally."),
     ("Self-distillation", "A model learns from its own best answers, for example after thinking longer or voting across many tries.")])}""")
dist += sec("onpolicy", "On-policy", "Why on-policy distillation works so well", """
<p>When a student only copies the teacher's answers, it never sees its own mistakes during training. At use time, one early slip can send it somewhere it has never been. On-policy distillation fixes this: the student generates, and the teacher grades each token of that exact answer.</p>
<ul><li>The usual loss is a <b>reverse KL</b>: it pushes the student toward the teacher's most likely choices rather than spreading thin across everything the teacher might say.</li>
<li>It gives a dense signal on every token, unlike reinforcement learning, which gives one score per answer. Published comparisons find it reaches similar results with far less compute.</li>
<li>It works well as a final step after sequence-level distillation, and for recovering skills a model lost during other training.</li></ul>""")
dist += sec("prune", "Compression", "Prune, then distill", """
<p>Instead of training a small model from scratch, start from a large one and cut it down: remove whole layers, attention heads, or part of each layer's width, choosing the parts that matter least on sample data. Then distill from the original to recover the lost skill.</p>
<ul><li>Published results recovered most of the quality using a small fraction (a few percent) of the tokens needed to train from scratch.</li>
<li>Cutting width (narrower layers) usually works better than cutting depth (fewer layers), but depth cuts give bigger speedups.</li>
<li>Done step by step (cut a little, distill, cut again) it can make a family of sizes from one big model.</li></ul>""")
dist += sec("recipe", "How we do it", "Our distillation recipe", """
<ol><li><b>Pick a teacher</b> whose license and terms allow its outputs to train other models. This matters: some do not.</li>
<li><b>Build the prompt set:</b> hundreds of thousands of real tasks across math, code, science, writing, chat and tool use, with test sets removed.</li>
<li><b>Generate</b> several answers per prompt, including the reasoning.</li>
<li><b>Filter:</b> keep answers that are correct (checked automatically where possible), readable, in one language and not padded. Drop near-duplicates.</li>
<li><b>Fine-tune the student</b> on what is left, for two to three passes.</li>
<li><b>Finish on-policy:</b> let the student answer and the teacher grade each token, or run a short round of reinforcement learning with checkable rewards.</li>
<li><b>Measure</b> on held-out tests and publish everything.</li></ol>""")
dist += sec("limits", "Limits", "What distillation can't do", """
<ul><li><b>The capacity gap.</b> A very small student can't absorb everything a huge teacher knows. A mid-size "teaching assistant" model in between can help, and very small students do better with shorter, simpler reasoning.</li>
<li><b>Different tokenizers</b> block soft-label distillation. Use sequence-level instead, or methods that align the two vocabularies.</li>
<li><b>The teacher's flaws carry over,</b> including wrong facts and bad habits. Filtering and checking catch some of them.</li>
<li>A student rarely passes its teacher. To go further, you still need pretraining scale or reinforcement learning.</li></ul>""")
W("/distillation/", "Distillation | Glintwell", "How large language models teach small ones: soft labels, sequence-level, on-policy, pruning and our recipe.", dist)

# ---------- Running ----------
run = hero("Running models", "Making a model fast and cheap to use",
    "Training happens once. Running the model happens billions of times. This page covers how models generate text, where the memory goes, and the methods that make them fast.",
    jump([("how", "How it works"), ("kv", "Memory"), ("batch", "Batching"), ("quant", "Smaller numbers"), ("spec", "Speculative decoding"), ("moe", "Expert models"), ("tune", "Cheap fine-tuning"), ("local", "On your computer")]))
run += sec("how", "Basics", "Two phases: reading and writing", """
<ul><li><b>Prefill:</b> the model reads the whole prompt at once. This is heavy math and runs fast on modern chips.</li>
<li><b>Decode:</b> the model writes one token at a time, each depending on the last. Every step must read all the model's weights from memory, so speed depends on memory bandwidth, not math.</li>
<li>Because the two phases stress different things, large services sometimes run them on separate machines.</li></ul>""")
run += sec("kv", "Memory", "The key-value cache", f"""
<p>To avoid redoing work, the model stores the keys and values for every earlier token: the <b>KV cache</b>. For long texts and many users, this cache can need more memory than the model itself.</p>
{diagram(KVMEM, "How grouped heads, latent attention and 8-bit caches shrink the key-value cache")}
<p>That is why attention designs that shrink the cache (grouped heads, compressed latents, sliding windows, linear attention) matter so much in practice.</p>""")
run += sec("batch", "Throughput", "Batching and paged memory", """
<ul><li><b>Continuous batching:</b> new requests join the running batch as soon as others finish, instead of waiting for the whole batch.</li>
<li><b>Paged attention:</b> the cache is stored in small fixed-size pages, like computer memory, so it wastes almost no space and requests can share pages for common prompts.</li>
<li><b>Prefix caching:</b> a system prompt used by many requests is computed once and reused.</li></ul>""")
run += sec("quant", "Smaller numbers", "Quantization", """
<ul><li>Store weights in <b>8 bits</b> instead of 16: half the memory, nearly no quality loss.</li>
<li><b>4-bit</b> weights: a quarter of the memory. Smart methods choose how to round each group of weights using a little sample data, and protect the small share of weights that matter most. Quality loss is small for most uses.</li>
<li><b>Outliers</b> (a few huge activation values) are the main obstacle; methods that move that difficulty from activations into weights, or rotate the numbers first, make low-bit math work.</li>
<li>The KV cache can be quantized too, to 8 or even 4 bits.</li>
<li>Some models are trained with low precision in mind from the start, so they lose almost nothing when quantized.</li></ul>""")
run += sec("spec", "Speed", "Speculative decoding", """
<p>A small, fast draft model guesses the next several tokens; the big model checks them all in one pass and keeps the ones it agrees with. The output is exactly what the big model would have written, only faster, often 2 to 3 times.</p>
<ul><li>The draft can be a separate small model, extra prediction heads on the big model, or the multi-token prediction heads trained during pretraining.</li></ul>""")
run += sec("moe", "Expert models", "Serving mixture-of-experts models", """
<ul><li>Only a few experts run per token, so expert models are fast for their size, but all experts must sit in memory.</li>
<li>Large services spread experts across many chips and balance the load by copying popular experts.</li>
<li>On a single machine, rarely used experts can live in slower memory.</li></ul>""")
run += sec("tune", "Adapting", "Cheap fine-tuning with adapters", """
<ul><li><b>Low-rank adapters:</b> freeze the model and train two small matrices next to each big one. You train well under 1 percent of the weights, and can swap adapters for different tasks.</li>
<li><b>Quantized adapters:</b> keep the frozen model in 4 bits while training the adapter, so a large model can be fine-tuned on a single graphics card.</li></ul>""")
run += sec("local", "Local", "Running a model on your own computer", """
<ul><li>A rough rule: a model needs about 2 bytes per parameter in 16-bit, 1 byte in 8-bit, and a little over half a byte in 4-bit, plus room for the cache. A 7-billion-parameter model in 4-bit fits in about 5 GB.</li>
<li>Open tools can run quantized models on an ordinary laptop's processor or graphics chip, entirely offline.</li>
<li>Small distilled models (1 to 8 billion parameters) are the sweet spot for local use.</li></ul>""")
W("/running/", "Running models | Glintwell", "How language models generate text, the key-value cache, batching, quantization, speculative decoding and running models locally.", run)

# ---------- Evaluation ----------
ev = hero("Evaluation", "Measuring a model honestly",
    "Test scores decide which ideas survive, so bad tests lead to bad models. Here is what the common tests measure, how they mislead, and the rules we follow.",
    jump([("what", "What we test"), ("pitfalls", "Pitfalls"), ("rules", "Our rules")]))
ev += sec("what", "Tests", "What the common tests measure", kv([
    ("Knowledge", "Multiple-choice exams across dozens of subjects, from high school to professional level. Chinese teams built matching exams from Chinese school, university and professional tests."),
    ("Math", "Grade-school word problems, competition math, and recent olympiad problems that came out after the model's training data."),
    ("Code", "Write a function that passes hidden unit tests; fix real issues in real software projects so their tests pass; solve recent programming contest problems."),
    ("Reasoning", "Very hard graduate-level science questions written so that searching the web doesn't help."),
    ("Long context", "Find a fact hidden deep in a long text; answer questions that need several facts spread across it."),
    ("Instruction following", "Follow exact, checkable instructions: word counts, formats, things to include or leave out."),
    ("Tools and agents", "Complete multi-step tasks using tools, browsers or a command line."),
    ("People's preferences", "People compare two anonymous models' answers side by side, and the votes are turned into a ranking.")]))
ev += sec("pitfalls", "Pitfalls", "How scores mislead", """
<ul><li><b>Contamination:</b> test questions leak into training data from the web. Scores rise without the model getting smarter. New, dated test sets help.</li>
<li><b>Prompt sensitivity:</b> small changes to wording, examples or answer format can move scores by several points.</li>
<li><b>One try or many:</b> "pass@1" (first answer right) and "pass@k" (any of k answers right) are very different numbers. Reasoning models should be scored over several samples and averaged.</li>
<li><b>Saturation:</b> once every model scores 90 percent, a test can no longer tell them apart.</li>
<li><b>Model judges</b> prefer longer answers and answers that sound like their own.</li>
<li><b>Overfitting to tests:</b> tuning a model against the same tests over and over makes them stop measuring anything general.</li></ul>""")
ev += sec("rules", "Our rules", "How we keep our numbers honest", """
<ol><li>Publish the exact prompts, settings and code for every score.</li>
<li>Remove anything overlapping test sets from training data, by checking long shared word sequences, and say how.</li>
<li>Keep a private, never-published test set for our own decisions.</li>
<li>Report averages over several samples, with how much they vary.</li>
<li>Publish bad results too.</li>
<li>Read real outputs by hand. Numbers alone miss a lot.</li></ol>""")
W("/evaluation/", "Evaluation | Glintwell", "What language model tests measure, how scores mislead, and how we keep our own numbers honest.", ev)

# ---------- The field ----------
field = hero("The field", "What the open research world has learned",
    "Language models are built on a shared public record of papers, reports and code. Here is the short history, and the major contributions published in Chinese, described by what they found.",
    jump([("history", "History"), ("china", "Work published in Chinese"), ("open", "What is open")]))
field += sec("history", "History", "From 2017 to now", """<ol class="tl">
<li><b>2017</b><span>The transformer: attention alone, with no recurrence, beats earlier designs for translation and trains much faster.</span></li>
<li><b>2018 to 2019</b><span>Pretrain on lots of text, then fine-tune for each task. Larger models trained on the web start writing fluent paragraphs.</span></li>
<li><b>2020</b><span>Scaling laws show loss falls predictably with size. A 175-billion-parameter model does new tasks from a few examples in the prompt.</span></li>
<li><b>2021</b><span>Rotary position embeddings are published. Mixture-of-experts models reach a trillion parameters. Code models learn to write working functions.</span></li>
<li><b>2022</b><span>Compute-optimal training: about 20 tokens per parameter. Instruction tuning and learning from human feedback turn text predictors into assistants. Chain-of-thought prompting improves reasoning.</span></li>
<li><b>2023</b><span>Strong open-weight models spread. Direct preference optimization simplifies alignment. Adapters and 4-bit methods let anyone fine-tune on one graphics card. Grouped-query attention and paged memory make serving cheaper.</span></li>
<li><b>2024</b><span>Open web datasets with quality filtering reach 15 trillion tokens. Fine-grained expert models and latent attention cut costs sharply. An open expert model of 671 billion parameters is trained in 8-bit for about 2.8 million accelerator-hours. Group relative policy optimization is published.</span></li>
<li><b>2025</b><span>Reasoning emerges from reinforcement learning with checkable rewards, shown openly. Reasoning distilled into small models. Hybrid linear attention reaches a million tokens of context. A new optimizer trains a trillion-parameter model without a single loss spike. Agent models train on thousands of simulated tools. Sparse attention picks the most useful earlier tokens.</span></li>
<li><b>2026</b><span>On-policy distillation becomes a standard final step. Open models compete at the frontier in code and agent tasks. Surveys of the methods multiply as the field moves into the open.</span></li></ol>""")
field += sec("china", "Published in Chinese", "Major contributions from Chinese research", """
<p>A large share of the most useful open work of the last few years was published by teams in China, often with weights, code and detailed reports. Much of it first appeared in Chinese: technical blogs, course notes and documentation. Here is what it contributed, in plain terms.</p>
<h3>Architecture</h3>
<ul><li><b>Rotary position embeddings,</b> first written up on a Chinese technical blog, then as a paper. Now in nearly every model.</li>
<li><b>Fine-grained experts with shared experts,</b> and a bias-based way to balance experts without hurting quality.</li>
<li><b>Multi-head latent attention,</b> compressing the key-value cache into one small vector.</li>
<li><b>Hybrid linear attention</b> at very large scale, with a million-token context; and <b>sparse attention</b> that selects the most relevant earlier tokens, both trainable and fast.</li></ul>
<h3>Training</h3>
<ul><li><b>8-bit training</b> at the largest scale with fine-grained scaling, plus a pipeline schedule that overlaps computation and communication almost completely.</li>
<li>Open-sourced <b>communication libraries, matrix-math kernels, attention kernels and a distributed file system</b> built for training, released together in one week.</li>
<li>The <b>warmup-stable-decay</b> learning-rate schedule and careful small-model scaling studies.</li>
<li>Showing a <b>matrix-orthogonalizing optimizer</b> scales to a trillion parameters, with a clipping fix for attention scores.</li>
<li><b>Multi-token prediction</b> as a training goal at scale, reused for faster generation.</li></ul>
<h3>Post-training and reasoning</h3>
<ul><li><b>Group relative policy optimization:</b> reinforcement learning without a value model.</li>
<li>Showing <b>reasoning emerges from reinforcement learning alone,</b> then a four-stage recipe that makes it readable, and distilling it into small dense models.</li>
<li>Practical fixes for large-scale reasoning RL (higher clipping for rare tokens, dynamic sampling, token-level loss), released with full code and data.</li>
<li>A <b>clipped importance-sampling</b> variant for very long reasoning, and long-to-short methods that make reasoning models more concise.</li>
<li>Large-scale <b>agent training</b> with synthetic tools and environments.</li></ul>
<h3>Data and measurement</h3>
<ul><li>Large, cleaned <b>Chinese web corpora</b> with published filtering pipelines, and fully open bilingual models released with every data and training detail.</li>
<li><b>Chinese exam benchmarks</b> covering dozens of school, university and professional subjects.</li></ul>
<h3>Learning resources</h3>
<ul><li>Open <b>from-scratch tutorials in Chinese</b> that walk through building, pretraining, fine-tuning and aligning a language model step by step. One trains a 26-million-parameter model on a single consumer graphics card in about two hours.</li>
<li>Widely used open toolkits for fine-tuning and reinforcement learning, documented in Chinese and English.</li></ul>""")
field += sec("open", "Open", "What is open, and what is not", """
<ul><li><b>Open weights</b> means you can download and run the model. Many models are released this way.</li>
<li><b>Open data and code</b> means you can also rebuild it. Far fewer are released this way; a handful of fully open models publish every token of data, every line of training code and every checkpoint.</li>
<li>Licenses differ a lot. Some allow anything; some limit commercial use or using outputs to train other models. Always read the license.</li>
<li>Our aim is the fully open kind.</li></ul>""")
W("/field/", "The field | Glintwell", "A short history of open language model research and the major contributions published in Chinese.", field)

# ---------- Train your own ----------
train = hero("Train your own", "Train your own language model, step by step",
    "You can train a small working language model on one graphics card in an afternoon. The same steps, scaled up, make the large ones. Here is the full path.",
    jump([("levels", "Three sizes"), ("steps", "The steps"), ("compute", "Compute"), ("checklist", "Checklist")]))
train += sec("levels", "Sizes", "Three sizes of project", kv([
    ("Tiny: 10 to 100 million parameters", "One consumer graphics card, a few hours to a day, a few billion tokens. It writes simple, fluent text and can follow a basic chat format. The best way to learn every step."),
    ("Small: 0.5 to 3 billion parameters", "A machine with 8 data-center chips for days to weeks, hundreds of billions to a few trillion tokens. Useful on its own, and a strong student for distillation."),
    ("Large: 7 billion and up", "Hundreds to thousands of chips for weeks or months, 10 trillion tokens or more. Needs everything on our pretraining page: parallelism, stability work and a team watching it.")]))
train += sec("steps", "Steps", "The steps", """
<ol><li><b>Choose your data.</b> Start from a public, already-filtered web dataset plus code and math. For a tiny model, a few gigabytes of clean text is enough.</li>
<li><b>Train a tokenizer</b> on a sample of that data with byte-level byte-pair encoding. 6,000 tokens is enough for a tiny model; 100,000 or more for a multilingual one.</li>
<li><b>Tokenize everything</b> once and store it as packed arrays of numbers, so training reads it fast.</li>
<li><b>Write the model:</b> a decoder-only transformer with RMS normalization, gated feed-forward layers, rotary positions and grouped-query attention. A tiny model might have 8 layers and a width of 512.</li>
<li><b>Pretrain:</b> AdamW, warmup then warmup-stable-decay or cosine schedule, 16-bit math, gradient clipping. Watch the loss fall; save checkpoints.</li>
<li><b>Mid-train</b> on your best data as the learning rate falls.</li>
<li><b>Fine-tune for chat</b> on instruction examples in a fixed chat format, counting the loss only on answers.</li>
<li><b>Prefer good answers:</b> run direct preference optimization on pairs of better and worse answers.</li>
<li><b>Add reasoning:</b> distill reasoning from a teacher whose terms allow it, then run reinforcement learning with checkable math and code rewards.</li>
<li><b>Evaluate</b> on held-out tests and by reading outputs.</li>
<li><b>Quantize and run</b> it in 4-bit or 8-bit on your own computer.</li>
<li><b>Share it:</b> publish the weights, data recipe, settings and scores.</li></ol>""")
train += sec("compute", "Compute", "Working out the compute", """
<p class="formula">training compute ≈ 6 × parameters × tokens</p>
<ul><li>A 100-million-parameter model on 2 billion tokens needs about 1.2 × 10<sup>18</sup> operations: hours on one modern graphics card.</li>
<li>A 1-billion-parameter model on 1 trillion tokens needs about 6 × 10<sup>21</sup>: weeks on 8 data-center chips.</li>
<li>Real speed is roughly 35 to 55 percent of the chips' peak. Plan for it.</li>
<li>Memory for training is about 16 to 20 bytes per parameter with AdamW in mixed precision, before activations. Sharding spreads it across chips.</li></ul>""")
train += sec("checklist", "Checklist", "Before a big run", """
<ul class="ticks" style="grid-template-columns:1fr">
<li>Test the full pipeline end to end on a tiny model first.</li>
<li>Fit a scaling curve from 4 or 5 small runs and predict the big one.</li>
<li>Decontaminate data against every test you will report.</li>
<li>Set up automatic checkpoints, restarts and alerts for loss spikes.</li>
<li>Write down every setting before you start, and publish it after.</li></ul>""")
W("/train/", "Train your own language model | Glintwell", "A step-by-step path to training your own language model, from a tiny model on one graphics card to a large one.", train)

# ---------- Glossary ----------
TERMS = [
    ("Token", "A chunk of text, often part of a word, that a model reads and writes as a number."),
    ("Tokenizer", "The fixed rule set that splits text into tokens and turns them into numbers."),
    ("Byte-pair encoding", "The usual way to build a tokenizer: repeatedly merge the most common pair of pieces into a new token."),
    ("Parameter", "One number inside a model that is learned in training. Large models have billions."),
    ("Transformer", "The model design behind nearly all language models: stacked blocks of attention and feed-forward layers."),
    ("Attention", "The step where each token looks at earlier tokens and decides which ones matter for predicting the next."),
    ("Feed-forward layer", "A small neural network applied to each token on its own, inside every block."),
    ("Residual connection", "Adding a layer's input back to its output, so information and gradients flow easily through deep models."),
    ("RMS normalization", "Rescaling each token's numbers to a steady size before a layer, which keeps training stable."),
    ("Rotary position embedding", "Encoding a token's position by rotating parts of its query and key vectors by a position-dependent angle."),
    ("Grouped-query attention", "Several attention heads share one set of keys and values to save memory."),
    ("Latent attention", "Keys and values are compressed into one small vector per token and expanded when needed, saving much more memory."),
    ("Mixture of experts", "A design where each token uses only a few of many expert sub-networks, chosen by a router."),
    ("Router", "The small part of an expert model that picks which experts handle each token."),
    ("Active parameters", "In an expert model, the parameters actually used for one token, much fewer than the total."),
    ("Loss", "A number measuring how wrong the model's predictions are. Training tries to make it smaller."),
    ("Gradient", "The direction and amount to change each parameter to reduce the loss."),
    ("Optimizer", "The rule that turns gradients into parameter updates, such as AdamW or Muon."),
    ("Learning rate", "How big each update step is. Usually warmed up, then lowered over training."),
    ("Warmup-stable-decay", "A learning-rate schedule that stays flat most of the time and drops quickly at the end."),
    ("Batch", "The group of examples processed together in one training step."),
    ("Epoch", "One full pass over the training data. Large models often see most data only once."),
    ("Scaling law", "A predictable relationship between model size, data, compute and loss."),
    ("Compute-optimal", "The balance of model size and training data that gives the best result for a fixed budget: about 20 tokens per parameter."),
    ("Mixed precision", "Doing most math in 16-bit or 8-bit numbers while keeping key values in 32-bit."),
    ("FP8", "An 8-bit number format used to train and run models faster with less memory."),
    ("Data parallelism", "Copies of the model on many chips, each training on different data."),
    ("Tensor parallelism", "Splitting each big matrix across several chips."),
    ("Pipeline parallelism", "Putting different layers on different machines and streaming data through them."),
    ("Checkpoint", "A saved copy of a model and its training state, to resume from or release."),
    ("Loss spike", "A sudden jump in loss during training that can derail a run."),
    ("Deduplication", "Removing repeated or nearly repeated documents from training data."),
    ("MinHash", "A fast way to find documents that share most of their word groups."),
    ("Quality classifier", "A small model that scores how useful a document is, used to filter training data."),
    ("Contamination", "When test questions leak into training data, inflating scores."),
    ("Synthetic data", "Training data written by models rather than people."),
    ("Context length", "How many tokens a model can read at once."),
    ("KV cache", "Stored keys and values for earlier tokens, so they aren't recomputed for each new token."),
    ("Prefill", "The phase where the model reads the whole prompt at once."),
    ("Decode", "The phase where the model writes one token at a time."),
    ("Mid-training", "A stage near the end of pretraining that focuses on the best data and longer texts."),
    ("Supervised fine-tuning", "Training on example prompts and good answers."),
    ("Chat template", "The fixed format, with special tokens, that marks who is speaking in a conversation."),
    ("Rejection sampling", "Generating many answers and keeping only the ones that pass a check."),
    ("Reward model", "A model trained to score answers the way people would."),
    ("Learning from human feedback", "Training a model with people's judgments of which answers are better."),
    ("Direct preference optimization", "Training directly on pairs of better and worse answers, without a separate reward model."),
    ("Reinforcement learning", "Learning by trying, getting a score, and doing more of what scored well."),
    ("Verifiable reward", "A score that can be checked automatically, like a correct math answer or passing tests."),
    ("Group relative policy optimization", "Reinforcement learning that scores each answer against the average of a group of answers to the same prompt."),
    ("Chain of thought", "Step-by-step reasoning written out before the final answer."),
    ("Reasoning model", "A model trained to think at length before answering."),
    ("Reward hacking", "When a model finds ways to score well without actually doing the task well."),
    ("Distillation", "Training a smaller model to imitate a larger one."),
    ("Teacher and student", "In distillation, the large model that teaches and the small model that learns."),
    ("Logits", "A model's raw scores for every possible next token, before they become probabilities."),
    ("Temperature", "A setting that sharpens or softens a model's probabilities, used in sampling and distillation."),
    ("KL divergence", "A measure of how different two probability distributions are, used to keep one model close to another."),
    ("On-policy distillation", "The student writes answers and the teacher scores every token of them."),
    ("Pruning", "Removing parts of a model that matter least, to make it smaller."),
    ("Quantization", "Storing a model's numbers with fewer bits, such as 8 or 4, to save memory and run faster."),
    ("Low-rank adapter", "Small extra matrices trained alongside a frozen model, for cheap fine-tuning."),
    ("Speculative decoding", "A fast draft model guesses ahead and the main model checks the guesses in one pass."),
    ("Continuous batching", "Adding new requests to a running batch as others finish."),
    ("Paged attention", "Storing the KV cache in small pages to waste almost no memory."),
    ("Linear attention", "Attention that costs the same per token no matter how long the text is."),
    ("Sparse attention", "Attention that looks only at a chosen subset of earlier tokens."),
    ("Multi-token prediction", "Training a model to predict several future tokens at once."),
    ("pass@k", "The share of problems where at least one of k answers is right."),
    ("Benchmark", "A fixed set of test questions used to compare models."),
    ("Open weights", "A model whose trained parameters anyone can download and run."),
    ("Fully open", "A model released with its weights, training data, code and settings."),
]
gl = hero("Glossary", "Glossary", "Every term on this site, in one or two plain sentences.")
gl += '<section class="dz" style="border-top:0"><div class="prose"><dl class="gl">' + "".join(f"<dt>{esc(t)}</dt><dd>{esc(d)}</dd>" for t, d in TERMS) + "</dl></div></section>"
W("/glossary/", "Glossary | Glintwell", "Plain definitions of the terms used in making language models.", gl)

# ---------- Privacy ----------
priv = hero("Privacy", "Privacy", "This site has no accounts, no ads and no tracking cookies.") + """<section class="priv"><div class="prose">
<h2>What we collect</h2><p>Our visitor counter counts visits to the home page. It does not set cookies or build a profile of you.</p>
<h2>What we don't do</h2><p>We don't sell data, show ads or use outside trackers.</p></div></section>"""
W("/privacy/", "Privacy | Glintwell", "Glintwell's privacy notes.", priv)

nf = hero("Not found", "This page doesn't exist", 'Try the <a href="/">home page</a>.')
write(os.path.join(OUT, "404.html"), pg("Not found | Glintwell", "Page not found.", nf, "/404"))
write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\n")

# visitor counter assets (shared widget, copied from a live site)
import shutil
for n in ("visitor-odometer.v1.css", "visitor-odometer.v1.js"):
    src = os.path.join(ROOT, "stormwell.ai", "assets", n)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    shutil.copy(src, os.path.join(OUT, "assets", n))
print("glintwell.ai built")
