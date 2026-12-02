# Builds domain-sites/watchencyclopedia.org: the encyclopedia you watch.
#   python3 tools/watchencyclopedia-gen/build.py     then push main (Pages atom-domain-sites deploys).
# Entries live in entries.py (words) and exp/<slug>.js (the interactive stage, drawn with we.js).
# Card pictures: node tools/watchencyclopedia-gen/shots.js  (screenshots every stage into thumb/).
# The three big apps (five-thousand-years, everything-launched, phone-teardown) sit in the site's x/ folder
# and are framed by their entry page. The wristwatch reference pages come from watches.py.
import os, json, shutil, re, subprocess, sys, pathlib
from html import escape as e
import watches as W
from entries import ENTRIES, CATS, APPS

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = W.SITE
NAME, URL = W.NAME, W.URL
TAG = "The encyclopedia you watch"

NAV = [("/#explore", "Explore"), ("/watches/", "Watches"), ("/glossary/", "Glossary"), ("/about/", "About")]

CSS = W.CSS + """
.stage{background:#0d0f13;color:#f1ece2;border-radius:24px;overflow:hidden;border:1px solid #23272f;margin:0 0 28px;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;position:relative}
.stage .scr{position:relative;aspect-ratio:16/9;max-height:76vh;width:100%}.stage.short .scr{aspect-ratio:21/9;max-height:56vh}
.stage canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.stage .fs{position:absolute;top:10px;right:10px;width:38px;height:38px;border-radius:999px;border:1px solid #333944;background:rgba(13,15,19,.7);color:#f1ece2;font-size:17px;cursor:pointer}
.stage .cap{margin:0;padding:12px 18px 0;font-size:15.5px;color:#cfc8b8;min-height:24px;line-height:1.45}.stage .cap b{color:#d5a35a;font-weight:650}
.stage .ctl{display:flex;flex-wrap:wrap;gap:10px 14px;align-items:flex-end;padding:12px 18px 18px}
.stage .ctl:empty{padding:0 0 12px}
.c-sl{display:flex;flex-direction:column;gap:2px;min-width:150px;flex:1 1 150px;max-width:260px;font-size:13px;color:#9a927f}
.c-lab{display:flex;justify-content:space-between;gap:10px;font-size:13px;color:#9a927f}.c-lab b{color:#f1ece2;font-weight:600;font-variant-numeric:tabular-nums}
.c-sl input{width:100%;accent-color:#d5a35a;height:26px;margin:0}
.c-in input{height:38px;border-radius:999px;border:1px solid #363c47;background:#171b22;color:#f1ece2;padding:0 14px;font:inherit;font-size:15px}
.c-tg,.c-bt,.c-row button{font:inherit;font-size:14px;padding:8px 15px;border-radius:999px;border:1px solid #363c47;background:#171b22;color:#f1ece2;cursor:pointer;min-height:38px}
.c-bt{background:#d5a35a;border-color:#d5a35a;color:#17130c;font-weight:650}
.c-tg[aria-pressed=true],.c-row button[aria-pressed=true]{background:#f1ece2;border-color:#f1ece2;color:#14161a}
.c-seg{display:flex;flex-direction:column;gap:4px}.c-row{display:flex;flex-wrap:wrap;gap:6px}
.c-note{font-size:13px;color:#9a927f;align-self:center}
.stage:fullscreen{border-radius:0;display:flex;flex-direction:column}.stage:fullscreen .scr{flex:1;max-height:none;aspect-ratio:auto}
.stage button:focus-visible,.stage input:focus-visible{outline:2px solid #d5a35a;outline-offset:2px}
.entry-h{padding:30px 0 20px;max-width:820px}.entry-h h1{font-size:clamp(34px,5vw,56px);margin-bottom:12px}.entry-h .lede{margin-bottom:0}
.below{display:grid;grid-template-columns:1.25fr 1fr;gap:20px;margin:0 0 56px}
.below .panel h2{font-size:22px;margin-bottom:8px}.below .panel p{margin:0 0 12px}.below ul{margin:0;padding-left:20px}.below li{margin-bottom:8px}
.below .facts{margin-top:0;background:none;border:0;padding:0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px}
.tile{background:var(--card);border:1px solid var(--line);border-radius:20px;overflow:hidden;text-decoration:none;display:flex;flex-direction:column;transition:transform .15s,border-color .15s}
.tile:hover{border-color:var(--accent);transform:translateY(-2px)}
.tile .th{aspect-ratio:16/9;background:#0d0f13 center/cover no-repeat;display:block}
.tile .tb{padding:14px 18px 18px}.tile h3{font-size:20px;margin:0 0 4px}.tile p{margin:0;color:var(--mut);font-size:15.5px;line-height:1.45}
.tile .k{font-size:11.5px;margin-bottom:5px}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px}
.filters button{font:inherit;font-family:system-ui,sans-serif;font-size:14.5px;padding:8px 16px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}
.filters button[aria-pressed=true]{background:var(--fg);color:var(--bg);border-color:var(--fg)}
.finder{width:100%;max-width:420px;font-size:16px;padding:11px 18px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--fg);margin:0 0 14px;font-family:system-ui,sans-serif}
.hero2{padding:26px 0 8px}.hero2 h1{max-width:900px}.hero2 .lede{max-width:700px}
.frame{border-radius:24px;overflow:hidden;border:1px solid var(--line);background:#0d0f13;margin:0 0 14px}
.frame iframe{display:block;width:100%;height:min(86vh,900px);min-height:560px;border:0}
.frame-links{display:flex;gap:12px;flex-wrap:wrap;margin:0 0 28px}
@media (prefers-reduced-motion:reduce){.tile{transition:none}}
@media (max-width:860px){.below{grid-template-columns:1fr}.stage .scr,.stage.short .scr{aspect-ratio:1/1;max-height:none}.stage{border-radius:18px;margin-left:-8px;margin-right:-8px}.frame{margin-left:-8px;margin-right:-8px;border-radius:18px}.frame iframe{height:82vh}}
"""

def page(path, title, desc, body, full_title=None, schema=None, scripts="", image=None):
    t = full_title or f"{title} | {NAME}"
    navh = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{n}</a>' for h, n in NAV)
    og = image or (f"{URL}/img/og.jpg" if os.path.exists(os.path.join(SITE, "img", "og.jpg")) else "")
    ld = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{URL}{path}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{URL}{path}">{f'<meta property="og:image" content="{og}"><meta name="twitter:card" content="summary_large_image">' if og else ''}
<meta name="theme-color" content="#f6f2ea" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#121110" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{W.FAV}"><link rel="stylesheet" href="/assets/site.css?v={VER}">{ld}</head><body><div class="wrap">
<header><a class="brand" href="/">{W.LOGO}{NAME}</a><button class="menu" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav">{navh}</nav></header>
{body}
<footer><span>&copy; {NAME}</span><span><a href="/about/">About</a> &middot; <a href="/careers/">Careers</a> &middot; <a href="/privacy/">Privacy</a></span></footer>
</div><script>(function(){{var b=document.querySelector('.menu'),n=document.getElementById('nav');b.addEventListener('click',function(){{var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}})}})();</script>{scripts}</body></html>"""

W.page = page  # the wristwatch pages use the new shell

def stage(slug, label, cls=""):
    return f'<section class="stage {cls}" data-exp="{slug}"><div class="scr"><canvas role="img" aria-label="{e(label)}"></canvas><button class="fs" type="button" aria-label="Full screen" title="Full screen">&#x26F6;</button></div><p class="cap" aria-live="polite"></p><div class="ctl"></div></section>'

def exp_scripts(slug):
    return f'<script src="/assets/we.js?v={VER}"></script><script src="/exp/{slug}.js?v={VER}"></script>'

def thumb(en):
    slug = en["slug"]
    for p in (f"thumb/{slug}.webp", en.get("img", "")):
        if p and os.path.exists(os.path.join(SITE, p)): return "/" + p
    return ""

def tile(en):
    th = thumb(en)
    style = f' style="background-image:url({th})"' if th else ""
    return f'<a class="tile" href="/{en["slug"]}/" data-cat="{en["cat"]}" data-t="{e((en["title"] + " " + en["lede"] + " " + en["cat"]).lower())}"><span class="th"{style} role="img" aria-label="{e(en["title"])}"></span><span class="tb"><p class="k">{e(CATS[en["cat"]])}</p><h3>{e(en["title"])}</h3><p>{e(en["card"])}</p></span></a>'

def related(en):
    same = [x for x in ENTRIES if x["cat"] == en["cat"] and x["slug"] != en["slug"]]
    rest = [x for x in ENTRIES if x["cat"] != en["cat"]]
    i = ENTRIES.index(en)
    picks = (same + rest[i % max(1, len(rest)):] + rest)[:3]
    return f'<section class="sec-b"><p class="k">Keep watching</p><h2>More to explore</h2><div class="grid">{"".join(tile(x) for x in picks)}</div></section>'

def below(en):
    see = "".join(f"<p>{p}</p>" for p in en["see"])
    tries = "".join(f"<li>{t}</li>" for t in en.get("tries", []))
    facts = W.facts(en["facts"]) if en.get("facts") else ""
    right = (f'<div class="panel"><h2>Try this</h2><ul>{tries}</ul></div>' if tries else "") + (f'<div class="panel" style="margin-top:20px"><h2>Numbers</h2>{facts}</div>' if facts else "")
    return f'<div class="below"><div class="panel"><h2>What you are seeing</h2>{see}</div><div>{right}</div></div>'

def entry_page(en):
    path = f'/{en["slug"]}/'
    head = f'<div class="entry-h"><div class="crumbs"><a href="/">Home</a> / <a href="/#explore">{e(CATS[en["cat"]])}</a></div><h1>{e(en["title"])}</h1><p class="lede">{en["lede"]}</p></div>'
    th = thumb(en)
    schema = {"@context": "https://schema.org", "@type": "LearningResource", "name": en["title"], "description": en["card"], "learningResourceType": "Interactive simulation", "isAccessibleForFree": True, "publisher": {"@type": "Organization", "name": NAME}}
    if en["slug"] in APPS:
        a = APPS[en["slug"]]
        body = head + f'<div class="frame"><iframe src="/x/{en["slug"]}/" title="{e(en["title"])}" allow="fullscreen; accelerometer; gyroscope" allowfullscreen loading="eager"></iframe></div><div class="frame-links"><a class="btn" href="/x/{en["slug"]}/">Open full screen</a></div>' + below(en) + (f'<p class="note" style="max-width:760px;margin:-30px 0 50px">{a["credit"]}</p>' if a.get("credit") else "") + related(en)
        return page(path, en["title"], en["card"], body, schema=schema, image=(URL + th) if th else None)
    body = head + stage(en["slug"], en["title"] + ", interactive") + below(en) + related(en)
    return page(path, en["title"], en["card"], body, schema=schema, scripts=exp_scripts(en["slug"]), image=None)

def home():
    cats = [c for c in CATS if any(x["cat"] == c for x in ENTRIES)]
    chips = '<button type="button" data-c="" aria-pressed="true">All</button>' + "".join(f'<button type="button" data-c="{c}" aria-pressed="false">{e(CATS[c])}</button>' for c in cats)
    tiles = "".join(tile(x) for x in ENTRIES)
    body = f"""<section class="hero2"><p class="k">{len(ENTRIES)} interactive entries and growing</p><h1>The encyclopedia you watch.</h1>
<p class="lede">Don't just read how the world works. See it move, take it apart and play with it. Every entry is something you can watch and touch.</p></section>
{stage("solar-system", "The Solar System in motion, interactive", "short")}
<section class="sec-b" id="explore" style="border-top:0;padding-top:20px"><p class="k">Explore</p><h2>Pick anything and press play</h2>
<input class="finder" type="search" id="find" placeholder="Search entries" aria-label="Search entries"><div class="filters" id="filters">{chips}</div>
<div class="grid" id="grid">{tiles}</div><p class="note" id="none" hidden>Nothing matches that search yet.</p></section>
<section class="sec-b"><p class="k">How it works</p><h2>Watch first. Words second.</h2><div class="cards"><div class="card"><h3>Everything moves</h3><p>Each entry opens on a live model, not a wall of text. Press, drag and slide to change it.</p></div><div class="card"><h3>Real numbers</h3><p>The models run on real figures and real rules, and we say plainly where a picture is simplified.</p></div><div class="card"><h3>Plain language</h3><p>A short note under each entry says what you are seeing and what to try next.</p></div><div class="card"><h3>Free to use</h3><p>No account and nothing to sign up for. Open an entry and start.</p></div></div></section>
<script>(function(){{var g=[].slice.call(document.querySelectorAll('#grid .tile')),f=document.getElementById('filters'),q=document.getElementById('find'),n=document.getElementById('none'),c='';
function run(){{var v=q.value.trim().toLowerCase(),k=0;g.forEach(function(t){{var s=(!c||t.dataset.cat===c)&&(!v||t.dataset.t.indexOf(v)>-1);t.hidden=!s;if(s)k++}});n.hidden=k>0}}
f.addEventListener('click',function(ev){{var b=ev.target.closest('button');if(!b)return;c=b.dataset.c;[].forEach.call(f.children,function(x){{x.setAttribute('aria-pressed',x===b)}});run()}});q.addEventListener('input',run)}})();</script>"""
    schema = {"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": URL + "/", "description": "A free interactive encyclopedia. Watch, drag and explore how the world works."}
    return page("/", "", "A free interactive encyclopedia. Watch how the world works: space, history, machines, science and math you can play with.", body, full_title=f"{NAME} | {TAG}", schema=schema, scripts=exp_scripts("solar-system"))

def watches_hub():
    items = [x for x in ENTRIES if x["cat"] == "watches"]
    body = f"""<div class="entry-h"><div class="crumbs"><a href="/">Home</a> / Watches</div><p class="k">Timekeeping</p><h1>Watches, running in front of you</h1><p class="lede">Wind a movement, switch on complications, change the dial and dive to depth. Then read the full reference underneath each one.</p></div>
{stage("movement", "A mechanical watch movement running, interactive")}
<div class="grid" style="margin-bottom:56px">{"".join(tile(x) for x in items)}<a class="tile" href="/glossary/"><span class="th" style="background-image:url(/img/anatomy.webp)"></span><span class="tb"><p class="k">Watches</p><h3>Glossary</h3><p>Every watch word, explained in plain language and searchable.</p></span></a></div>"""
    return page("/watches/", "Watches", "Interactive watch reference: a running movement, complications, styles, materials, history and care.", body, scripts=exp_scripts("movement"))

def watch_article(slug, html):
    """Put the live stage above the article and load its script."""
    st = stage(slug, "Interactive model")
    html = html.replace('<div class="layout">', st + '<div class="layout">', 1)
    return html.replace("</body>", exp_scripts(slug) + "</body>", 1)

def about_page():
    body = """<div class="page-h"><div class="crumbs"><a href="/">Home</a> / About</div><p class="k">About</p><h1>About Watch Encyclopedia</h1><p class="lede">We're building an encyclopedia you watch and play with, not one you only read.</p></div>
<article style="padding-bottom:64px"><h2>What it is</h2><p>Every entry opens on a live model: a planet in orbit, an engine turning, a globe of history, a phone coming apart. You can press, drag and slide to change what you see. A short note underneath says what is going on.</p>
<h2>How we build entries</h2><p>The models use real figures and real rules wherever we can. When a picture is simplified so it fits on a screen, such as planet sizes or the speed of an animation, we say so in the entry.</p>
<h2>Independent</h2><p>Watch Encyclopedia isn't tied to any maker or seller. We don't run ads or take placements. Where an entry builds on other people's published work, we credit them inside that entry.</p>
<h2>Free for everyone</h2><p>Every entry is free to use, with no account and nothing to sign up for.</p>
<h2>Growing</h2><p>We add new entries all the time, across space, history, machines, science, math and timekeeping.</p></article>"""
    return page("/about/", "About", "Watch Encyclopedia is a free interactive encyclopedia you watch and play with.", body)

def nf_page():
    body = f"""<section class="hero"><div><p class="k">404</p><h1>This page has stopped.</h1><p class="lede">We couldn't find that page. It may have moved, or it hasn't been made yet.</p><div class="btns"><a class="btn" href="/">See every entry</a></div></div><div>{W.dial_svg(360, 4, 4, 0, False)}</div></section>"""
    return page("/404", "Page not found", "That page could not be found.", body)

def write(rel, s):
    p = os.path.join(SITE, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(s)

def main():
    global VER
    VER = subprocess.run(["git", "-C", HERE, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip() or "1"
    VER = str(int(VER, 16) + 1)[:8]  # changes every commit, so browsers pick up new stage code
    W.make_og()
    write("assets/site.css", CSS)
    shutil.copyfile(os.path.join(HERE, "we.js"), os.path.join(SITE, "assets", "we.js"))
    os.makedirs(os.path.join(SITE, "exp"), exist_ok=True)
    for f in os.listdir(os.path.join(SITE, "exp")): os.remove(os.path.join(SITE, "exp", f))
    for f in sorted(os.listdir(os.path.join(HERE, "exp"))):
        shutil.copyfile(os.path.join(HERE, "exp", f), os.path.join(SITE, "exp", f))
    missing = [x["slug"] for x in ENTRIES if x["slug"] not in APPS and not x.get("article") and not os.path.exists(os.path.join(HERE, "exp", x["slug"] + ".js"))]
    if missing: sys.exit("no stage code for: " + ", ".join(missing))
    write("index.html", home())
    for en in ENTRIES:
        if not en.get("article"): write(f'{en["slug"]}/index.html', entry_page(en))
    # wristwatch reference pages, each with a live stage on top
    write("watches/index.html", watches_hub())
    write("how-watches-work/index.html", watch_article("movement", W.how_page()))
    write("movements/index.html", watch_article("quartz", W.article_page("/movements/", "Engines", "Movements", "The movement is the engine inside a watch. Watch quartz and mechanical keep time side by side, then read how every kind works.", W.movements_page(), "Every kind of watch movement explained: hand-wound, automatic, quartz, solar, radio-controlled, spring-driven hybrid and smart.")))
    write("complications/index.html", watch_article("complications", W.article_page("/complications/", "Beyond the time", "Complications", "Any function beyond hours, minutes and seconds is a complication. Switch them on and off on the dial, then read about each.", W.complications_page(), "Watch complications explained: date, chronograph, GMT, moon phase, perpetual calendar, tourbillon, minute repeater and more.")))
    write("styles/index.html", watch_article("watch-styles", W.article_page("/styles/", "Families", "Watch styles", "Most watches belong to a family shaped by the job it was first made for. Change the dial to see what sets each one apart.", W.styles_page(), "Watch styles explained: dive, pilot, field, dress, racing chronograph, travel, digital and smart.")))
    write("materials/index.html", watch_article("materials", W.article_page("/materials/", "What they are made of", "Materials", "Case metals, crystals, straps and glowing paint each change how a watch looks, feels, wears and ages. Run the scratch test first.", W.materials_page(), "Watch materials explained: steel, titanium, gold, ceramic, bronze, carbon, crystals, straps and lume.")))
    write("history/index.html", watch_article("watch-history", page("/history/", "History", "A short history of the watch, from tower clocks and pocket watches to quartz and smartwatches.", W.history_page())))
    write("care/index.html", watch_article("water-resistance", W.article_page("/care/", "Keep it running", "Caring for a watch", "A little care keeps a watch accurate, sealed and good-looking for decades. Start by taking one underwater.", W.CARE, "How to care for a watch: water resistance, winding, servicing, magnetism, cleaning and checking accuracy.")))
    write("glossary/index.html", page("/glossary/", "Glossary", "A plain-language glossary of watch terms, from amplitude to winding stem.", W.glossary_page()))
    write("about/index.html", about_page())
    write("careers/index.html", W.careers_page().replace("people who love watches and clear writing: writers, editors, illustrators, photographers, watchmakers, historians and developers", "people who love explaining how things work: writers, editors, illustrators, animators, teachers, historians and developers"))
    write("privacy/index.html", W.privacy_page())
    write("404.html", nf_page())
    paths = ["/"] + [f'/{x["slug"]}/' for x in ENTRIES] + ["/watches/", "/glossary/", "/about/", "/careers/", "/privacy/"]
    paths = list(dict.fromkeys(paths))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in paths) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /x/\nSitemap: {URL}/sitemap.xml\n")
    write("llms.txt", f"# {NAME}\n\n> {TAG}. A free interactive encyclopedia: every entry is a live model you can watch and play with.\n\n" + "".join(f'- [{x["title"]}]({URL}/{x["slug"]}/): {x["card"]}\n' for x in ENTRIES))
    print("built", SITE, len(ENTRIES), "entries")

if __name__ == "__main__":
    main()
    # Keep the shared visitor welcome on the homepage after every rebuild.
    subprocess.run([sys.executable, str(pathlib.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
    # Bring back the Research page, its footer links and the branch note (research-gen also runs branch-gen).
    subprocess.run([sys.executable, str(pathlib.Path(__file__).resolve().parents[2] / "tools/research-gen/build.py"), "watchencyclopedia.org"], check=True)
