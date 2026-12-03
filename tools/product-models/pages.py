#!/usr/bin/env python3
"""Web pages for our product lines: every model as a CAD drawing, a turnable 3D view and downloads.

    python3 tools/product-models/pages.py          (after build.py; rootwardgardens.ai uses models_body() from sites-gen/rootward.py)

sidestreetmakers.com/models/ is built here on that site's own page template (header, nav, footer kept).
Public domain (Unlicense).
"""
import html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SITES = os.path.normpath(os.path.join(HERE, "..", "..", "domain-sites"))
esc = lambda s: html.escape(str(s), quote=True)

CSS = """<style id="pm-css">
.pm-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:22px;margin:26px 0 10px}
.pm-card{border:1px solid rgba(127,127,127,.28);border-radius:22px;overflow:hidden;background:rgba(255,255,255,.04);display:flex;flex-direction:column}
.pm-fig{background:#fbfaf6;aspect-ratio:4/3;display:grid;place-items:center;border-bottom:1px solid rgba(127,127,127,.2)}
.pm-fig img{width:100%;height:100%;object-fit:contain;display:block}.pm-fig canvas.v3d{width:100%;height:100%;display:block;cursor:grab;background:#f3f1ea}
.pm-body{padding:16px 20px 20px;display:flex;flex-direction:column;gap:8px;flex:1}.pm-body h3{margin:0;font-size:20px}
.pm-dims{font-size:15px;opacity:.75;margin:0}.pm-body p{margin:0}
.pm-acts{display:flex;flex-wrap:wrap;gap:8px;margin-top:auto;padding-top:8px}
.pm-acts a,.pm-acts button{font:inherit;font-size:14px;font-weight:600;padding:9px 16px;border-radius:999px;border:1.5px solid rgba(127,127,127,.4);background:transparent;color:inherit;text-decoration:none;cursor:pointer;min-height:44px;display:inline-flex;align-items:center}
.pm-acts button{background:var(--a,#2f6a3a);border-color:var(--a,#2f6a3a);color:var(--aT,#fff)}
.pm-card details{font-size:14px}.pm-card details summary{cursor:pointer;font-weight:600;padding:4px 0}.pm-card details ul{margin:6px 0 0;padding-left:18px}
.pm-note{padding:14px 18px;border-radius:16px;border:1px solid rgba(127,127,127,.3);max-width:760px;margin:14px 0}
.pm-cat{margin:40px 0 0;font-size:24px}
</style>"""


def fmt_in(v):
    q = round(v * 4) / 4
    return (str(int(q)) if q == int(q) else "%g" % q) + " in"


def card(m):
    d = m["dims_in"]
    cuts = "".join(f"<li>{r['qty']} x {' x '.join(fmt_in(v) for v in r['size_in'])} ({esc(r['material'])})</li>" for r in m["cut_list"])
    box = "pm-" + m["id"]
    return f"""<article class="pm-card" id="{esc(m['id'])}"><div class="pm-fig" id="{box}"><img src="{esc(m['id'])}.svg" alt="CAD drawing of the {esc(m['name'].lower())}: top, front and side views with overall sizes" loading="lazy" width="800" height="600"></div>
<div class="pm-body"><h3>{esc(m['name'])}</h3><p class="pm-dims">{fmt_in(d['w'])} wide · {fmt_in(d['d'])} deep · {fmt_in(d['h'])} tall</p><p>{esc(m['note'])}</p>
<p class="pm-dims">{esc(', '.join(m['materials']))}</p>
{('<details><summary>Cut list</summary><ul>' + cuts + '</ul></details>') if cuts else ''}
<div class="pm-acts"><button type="button" data-view-3d="{esc(m['id'])}.glb" data-target="{box}" aria-pressed="false">Turn it in 3D</button><a href="{esc(m['id'])}.glb" download>3D model (.glb)</a><a href="{esc(m['id'])}.dxf" download>CAD (.dxf)</a><a href="{esc(m['id'])}.svg" download>Drawing (.svg)</a></div></div></article>"""


def models_body(manifest, kind_word, intro, extra=""):
    cats = []
    for m in manifest["items"]:
        if m["cat"] not in cats:
            cats.append(m["cat"])
    parts = []
    for c in cats:
        parts.append(f'<h2 class="pm-cat">{esc(c)}</h2><div class="pm-grid">' + "".join(card(m) for m in manifest["items"] if m["cat"] == c) + "</div>")
    return f"""{CSS}<section class="pm"><span class="eyebrow">Our {esc(kind_word)} line</span><h1 class="sm">Designed by us. Open to everyone.</h1>
<p class="lede">{esc(intro)}</p>
<p class="pm-note"><b>In development.</b> These are our own designs. Nothing here is for sale yet, and every piece will be built and tested before it is.</p>
{extra}
{''.join(parts)}
<p class="pm-note">Every model is public domain. The 3D files are standard .glb, the CAD drawings are .dxf in inches, and <a href="models.json">models.json</a> lists every piece with its sizes and cut list.</p></section>
<script src="viewer.js" defer></script>"""


def sidestreet():
    d = "sidestreetmakers.com"
    man = json.load(open(os.path.join(SITES, d, "models", "models.json")))
    tpl = open(os.path.join(SITES, d, "designs", "index.html")).read()
    head, rest = tpl.split("<main", 1)
    tail = rest.split("</main>", 1)[1]
    body = models_body(man, "furniture", "Every chair, table and bed we make, as a turnable 3D model and a CAD drawing with a cut list. Download them, change them, build your own.")
    body = body.replace('<span class="eyebrow">', '<span class="eyebrow" style="display:block;font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;margin:0 0 10px">')
    out = head + '<main class="dz" style="max-width:1240px;margin:0 auto;padding:40px 24px 80px;box-sizing:border-box">' + body + "</main>" + tail
    out = re.sub(r"<title>.*?</title>", "<title>3D models and CAD drawings | Side Street Makers</title>", out, count=1, flags=re.S)
    out = re.sub(r'(<meta name="description" content=")[^"]*', r"\1Our furniture as open 3D models and CAD drawings: the Lanai chair, loveseat and tables, the Lowline chair and leg rest, and the Lowline bed. Public domain.", out, count=1)
    os.makedirs(os.path.join(SITES, d, "models"), exist_ok=True)
    open(os.path.join(SITES, d, "models", "index.html"), "w").write(out)
    # nav link on every page of the site
    link = '<a href="/models/">3D models</a>'
    for root, _, files in os.walk(os.path.join(SITES, d)):
        for f in files:
            if f.endswith(".html"):
                p = os.path.join(root, f)
                s = open(p).read()
                if link not in s and "<nav>" in s:
                    s2 = re.sub(r"(<header>.*?<nav>.*?)(</nav>)", lambda m: m.group(1) + link + m.group(2), s, count=1, flags=re.S)
                    if s2 != s:
                        open(p, "w").write(s2)
    print("built", d, "/models/")


if __name__ == "__main__":
    sidestreet()
