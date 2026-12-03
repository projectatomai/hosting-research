#!/usr/bin/env python3
"""Builds commongrocer.ai: home page, the one-choice line, packaging, our standard, animals, food today, start your own.

    python3 tools/commongrocer-gen/build.py
    python3 tools/research-gen/build.py commongrocer.ai   # research page (also re-adds the Start your own band)
    python3 tools/site-shell/apply.py commongrocer.ai     # careers / research / privacy keep the same header

Content: line.py (products and containers), sources.py (cited public sources), pages/*.html (page copy).
Placeholders in pages: [[src:key]] a source link, [[srcs:a,b]] a "Sources:" line, [[name]] a generated block.
The home page keeps the "Start your own" band (tools/branch-gen) and the careers band (tools/careers-template) as they are.
Rules: no prices, no branding on packs, no partner asks, say organization (never business), plain English, cited facts only.
"""
import html, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from line import products, CONTAINERS, GROUPS  # noqa: E402
from sources import S  # noqa: E402

SITE = os.path.normpath(os.path.join(HERE, '..', '..', 'domain-sites', 'commongrocer.ai'))
PAGES = os.path.join(HERE, 'pages')
e = lambda s: html.escape(s, quote=True)

ICON = ("<svg viewBox='0 0 32 32' aria-hidden='true'><rect width='32' height='32' rx='8' fill='#2f5d3a'/><circle cx='12.5' cy='13.5' r='3.2' fill='#e4572e'/>"
        "<circle cx='18.5' cy='12.8' r='3' fill='#f2b134'/><path d='M18.6 10c.9-2.3 3.2-3.1 5-2.6-.7 2-2.8 3.1-5 2.6z' fill='#8bc26a'/>"
        "<path d='M6.5 15.5h19l-2 8.7a2 2 0 0 1-2 1.6h-11a2 2 0 0 1-2-1.6z' fill='#f6f1e7'/><path d='M11 18.5v4.5M16 18.5v4.5M21 18.5v4.5' stroke='#2f5d3a' stroke-width='1.3' stroke-linecap='round'/></svg>")
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%232f5d3a'/%3E%3Ccircle cx='12.5' cy='13.5' r='3.2' fill='%23e4572e'/%3E"
           "%3Ccircle cx='18.5' cy='12.8' r='3' fill='%23f2b134'/%3E%3Cpath d='M18.6 10c.9-2.3 3.2-3.1 5-2.6-.7 2-2.8 3.1-5 2.6z' fill='%238bc26a'/%3E%3Cpath d='M6.5 15.5h19l-2 8.7a2 2 0 0 1-2 1.6h-11a2 2 0 0 1-2-1.6z' fill='%23f6f1e7'/%3E"
           "%3Cpath d='M11 18.5v4.5M16 18.5v4.5M21 18.5v4.5' stroke='%232f5d3a' stroke-width='1.3' stroke-linecap='round'/%3E%3C/svg%3E")

NAV = [('/products/', 'Products'), ('/standard/', 'Nothing added'), ('/animals/', 'Animals'), ('/food-system/', 'Food today'),
       ('/packaging/', 'Recycling'), ('/careers/', 'Careers')]

CSS = open(os.path.join(HERE, 'site.css'), encoding='utf-8').read()


# ---------------------------------------------------------------- recycling symbol
def recycle_svg_paths(cx, cy, r, sw):
    """Three chasing arrows around a triangle, as SVG elements (black). r = corner radius of the triangle, sw = band width."""
    V = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in (-90, 30, 150)]
    lerp = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    out = []
    for i in range(3):
        a, b, c = V[i - 1], V[i], V[(i + 1) % 3]
        s = lerp(a, b, 0.60)          # start on the side coming in
        k1, k2 = lerp(a, b, 0.86), lerp(b, c, 0.14)  # rounded corner
        t = lerp(b, c, 0.34)          # end of the band, where the arrow head starts
        tip = lerp(b, c, 0.56)
        dx, dy = c[0] - b[0], c[1] - b[1]; n = math.hypot(dx, dy); px, py = -dy / n, dx / n
        h = sw * 1.05
        out.append(f'<path d="M{s[0]:.1f} {s[1]:.1f}L{k1[0]:.1f} {k1[1]:.1f}Q{b[0]:.1f} {b[1]:.1f} {k2[0]:.1f} {k2[1]:.1f}L{t[0]:.1f} {t[1]:.1f}" fill="none" stroke="#000" stroke-width="{sw:.1f}" stroke-linejoin="round"/>')
        out.append(f'<path d="M{t[0] + px * h:.1f} {t[1] + py * h:.1f}L{tip[0]:.1f} {tip[1]:.1f}L{t[0] - px * h:.1f} {t[1] - py * h:.1f}Z" fill="#000"/>')
    return ''.join(out)


def recycle_icon(size=64, cls='rc'):
    return f'<svg class="{cls}" viewBox="0 0 100 100" width="{size}" height="{size}" role="img" aria-label="Recycling symbol">{recycle_svg_paths(50, 56, 42, 13)}</svg>'


# ---------------------------------------------------------------- labels (front and back of every pack)
FONT = "font-family=\"'Helvetica Neue',Helvetica,Arial,sans-serif\" font-weight=\"800\" fill=\"#000\""


def wrap(text, width):
    lines, cur = [], ''
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return lines + ([cur] if cur else [])


def label_svg(p):
    """One drawing: FRONT (name, recycling symbol, how to recycle) and BACK (ingredients, what the pack is made of, legal facts box)."""
    W, H, G = 300, 420, 20
    name = p['name']; parts = name.split(' ') if len(name) > 10 else [name]
    longest = max(len(x) for x in parts)
    fs = min(76, 262 / (0.72 * longest))
    o = [f'<svg class="lbl" viewBox="0 0 {W * 2 + G} {H}" role="img" aria-label="Label design for {e(name.title())}: front and back">']
    o.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="6" fill="#fff" stroke="#000" stroke-width="2"/>')
    y = 30 + fs * 0.8
    for part in parts:
        o.append(f'<text x="{W / 2}" y="{y:.0f}" text-anchor="middle" font-size="{fs:.0f}" {FONT} letter-spacing="-1">{e(part)}</text>'); y += fs * 0.95
    top = y - fs * 0.95 + 14
    steps = [ln for s in p['c']['steps'] for ln in wrap(s, 21)]
    sfs = 19; sh = len(steps) * (sfs + 5)
    room = H - 22 - sh - top
    r = min(74, room / 2 - 6)
    o.append(recycle_svg_paths(W / 2, top + room / 2 + r * 0.12, r, r * 0.3))
    ys = H - 22 - sh + sfs
    for ln in steps:
        o.append(f'<text x="{W / 2}" y="{ys:.0f}" text-anchor="middle" font-size="{sfs}" {FONT}>{e(ln)}</text>'); ys += sfs + 5
    # back
    x0 = W + G
    o.append(f'<rect x="{x0 + 1}" y="1" width="{W - 2}" height="{H - 2}" rx="6" fill="#fff" stroke="#000" stroke-width="2"/>')
    o.append(f'<text x="{x0 + 22}" y="46" font-size="17" {FONT} letter-spacing="1.5">INGREDIENTS</text>')
    ing = wrap(', '.join(p['ingredients']).upper() + '.', 15)
    ifs = 30 if len(ing) <= 4 else (25 if len(ing) <= 6 else 21)
    if ifs < 30: ing = wrap(', '.join(p['ingredients']).upper() + '.', 18 if ifs == 25 else 21)
    yi = 46 + ifs + 8
    for ln in ing:
        o.append(f'<text x="{x0 + 22}" y="{yi:.0f}" font-size="{ifs}" {FONT} letter-spacing="-.5">{e(ln)}</text>'); yi += ifs + 4
    o.append(f'<text x="{x0 + 22}" y="{H - 118}" font-size="13" {FONT} letter-spacing="1.2">THIS PACK</text>')
    for j, ln in enumerate(wrap(p['c']['made'].upper() + '.', 26)):
        o.append(f'<text x="{x0 + 22}" y="{H - 98 + j * 18}" font-size="15" {FONT}>{e(ln)}</text>')
    o.append(f'<rect x="{x0 + 20}" y="{H - 62}" width="{W - 40}" height="42" rx="4" fill="none" stroke="#000" stroke-width="1.5" stroke-dasharray="5 4"/>')
    o.append(f'<text x="{x0 + W / 2}" y="{H - 44}" text-anchor="middle" font-size="11" font-family="Helvetica,Arial,sans-serif" font-weight="600" fill="#000">FACTS THE LAW REQUIRES</text>')
    o.append(f'<text x="{x0 + W / 2}" y="{H - 29}" text-anchor="middle" font-size="10.5" font-family="Helvetica,Arial,sans-serif" fill="#000">Weight, nutrition, date, where it was made</text>')
    o.append('</svg>')
    return ''.join(o)


# ---------------------------------------------------------------- generated blocks
def has(rel):
    return os.path.exists(os.path.join(SITE, rel.lstrip('/')))


def pack_img(p, lazy=True):
    rel = f'/img/line/{p["id"]}.webp'
    alt = f'A plain white {p["c"]["name"].lower()} printed in black with the word {p["name"].title()} and a large recycling symbol'
    if has(rel):
        return f'<img src="{rel}" width="1024" height="1024" alt="{e(alt)}"{" loading=\"lazy\"" if lazy else ""}>'
    return f'<div class="pk-draw" role="img" aria-label="{e(alt)}"><b>{e(p["name"])}</b>{recycle_icon(96)}</div>'


def steps_html(c):
    return '<ol class="how">' + ''.join(f'<li>{e(s)}</li>' for s in c['steps']) + '</ol>'


def product_card(p):
    ing = ', '.join(p['ingredients'])
    return (f'<article class="pk" id="{p["id"]}"><div class="pk-ph">{pack_img(p)}</div><div class="pk-t"><h3>{e(p["name"].title() if " " in p["name"] else p["name"].capitalize())}</h3>'
            f'<p class="ing"><span>Ingredients</span>{e(ing)}.</p><p>{e(p["what"])}</p><p class="why">{e(p["why"])}</p></div>'
            f'<div class="pk-r"><p class="pk-c">{recycle_icon(30)}<span>{e(p["c"]["name"])}<small>{e(p["c"]["made"])}</small></span></p>{steps_html(p["c"])}</div></article>')


def block_product_grid():
    ps = list(products()); out = []
    out.append('<nav class="jump" aria-label="Sections">' + ''.join(f'<a href="#{g}">{e(n)}</a>' for g, n in GROUPS) + '</nav>')
    for g, n in GROUPS:
        items = [p for p in ps if p['group'] == g]
        out.append(f'<section class="sec" id="{g}"><h2>{e(n)}</h2><div class="pkgrid">' + ''.join(product_card(p) for p in items) + '</div></section>')
    return ''.join(out)


def block_home_line():
    ps = {p['id']: p for p in products()}
    pick = ['milk', 'eggs', 'bread', 'rice', 'oats', 'soda', 'honey', 'beef']
    return '<div class="mini">' + ''.join(f'<a href="/products/#{i}" class="mini-i">{pack_img(ps[i])}<span>{e(ps[i]["name"].capitalize())}</span></a>' for i in pick) + '</div>'


def block_labels():
    return '<div class="lblgrid">' + ''.join(f'<figure>{label_svg(p)}<figcaption>{e(p["name"].title() if " " in p["name"] else p["name"].capitalize())}: front and back</figcaption></figure>' for p in products()) + '</div>'


def block_containers():
    ps = list(products()); out = []
    for key, c in CONTAINERS.items():
        used = [p['name'].title() if ' ' in p['name'] else p['name'].capitalize() for p in ps if p['cont'] == key]
        out.append(f'<article class="ct"><div class="ct-h">{recycle_icon(54)}<div><h3>{e(c["name"])}</h3><p class="made">{e(c["made"])}</p></div></div>'
                   f'{steps_html(c)}' + (f'<p class="also">{e(c["also"])}</p>' if c['also'] else '') +
                   f'<p class="used"><b>Holds:</b> {e(", ".join(used))}.</p></article>')
    return '<div class="ctgrid">' + ''.join(out) + '</div>'


def bars(title, rows, unit='%', note=''):
    """Single-series horizontal bars with direct value labels. rows = [(label, value, emphasis)]."""
    mx = max(v for _, v, _ in rows)
    o = [f'<figure class="bars" role="group" aria-label="{e(title)}"><figcaption>{e(title)}</figcaption><div class="bars-b">']
    for label, v, em in rows:
        o.append(f'<div class="bar{" em" if em else ""}" title="{e(label)}: {v:g}{unit}"><span class="bl">{e(label)}</span><span class="bt"><i style="width:{v / mx * 100:.1f}%"></i></span><span class="bv">{v:g}{unit}</span></div>')
    o.append('</div>' + (f'<p class="bn">{note}</p>' if note else '') + '</figure>')
    return ''.join(o)


def block_rates():
    rows = [('Cardboard boxes', 96.5, True), ('Paper and paperboard packs', 80.9, True), ('Steel packaging', 73.8, True), ('Aluminum drink cans', 50.4, True),
            ('Glass containers', 31.3, True), ('Plastic bottles (PET)', 29.1, False), ('All plastic packaging', 13.6, False)]
    return bars('Share of each kind of packaging that was recycled in the United States (2018, the latest national figures)', rows,
                note='Dark bars are the materials we use. Glass is recycled least of ours, which is why our glass comes back to the store to be washed and filled again.')


BLOCKS = {'product_grid': block_product_grid, 'home_line': block_home_line, 'labels': block_labels, 'containers': block_containers,
          'rates': block_rates, 'count': lambda: str(len(list(products()))), 'rc': lambda: recycle_icon(120, 'rc big'),
          'oats_img': lambda: '<div class="ph sq">' + pack_img({p['id']: p for p in products()}['oats']) + '</div>'}


def src(key):
    label, url = S[key]
    return f'<a href="{e(url)}" rel="noopener">{e(label)}</a>'


def img(m):
    """[[img:/path|alt]] or [[img:/path|alt|/fallback]]: a photo, or the fallback photo while the first one does not exist yet."""
    parts = m.group(1).split('|')
    rel, alt = parts[0].strip(), parts[1].strip()
    if not has(rel):
        rel = parts[2].strip() if len(parts) > 2 and has(parts[2].strip()) else ''
    if not rel: return ''
    scene = '/scene/' in rel
    return f'<div class="ph"><img src="{rel}" width="{1536 if scene else 840}" height="{1024 if scene else 560}" alt="{e(alt)}" loading="lazy"></div>'


def fill(t):
    t = re.sub(r'\[\[srcs:([^\]]+)\]\]', lambda m: '<p class="src">Sources: ' + ', '.join(src(k.strip()) for k in m.group(1).split(',')) + '.</p>', t)
    t = re.sub(r'\[\[src:([^\]]+)\]\]', lambda m: src(m.group(1).strip()), t)
    t = re.sub(r'\[\[img:([^\]]+)\]\]', img, t)
    t = re.sub(r'\[\[(\w+)\]\]', lambda m: BLOCKS[m.group(1)]() if m.group(1) in BLOCKS else m.group(0), t)
    return t


# ---------------------------------------------------------------- page shell
def shell(path, title, desc, body, home=False):
    url = 'https://commongrocer.ai' + path
    head = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f'<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:site_name" content="Common Grocer">'
            f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">'
            f'<meta property="og:image" content="https://commongrocer.ai/img/og.jpg"><meta name="twitter:card" content="summary_large_image">\n'
            f'<meta name="theme-color" content="#f6f1e7"><link rel="icon" href="{FAVICON}">\n<style>{CSS}</style>')
    if home:
        head += '<link rel="stylesheet" href="/assets/visitor-odometer.v1.css"><script defer src="/assets/visitor-odometer.v1.js"></script>'
    nav = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{t}</a>' for h, t in NAV)
    return (head + '</head><body><div class="wrap">\n'
            f'<header><a class="brand" href="/">{ICON}Common Grocer</a><nav>{nav}</nav></header>\n'
            f'{body}\n<footer><a href="/research/">Research</a> <span aria-hidden="true">·</span> <a href="https://branchwell.ai/commongrocer/website" rel="noopener">Source</a></footer>\n</div></body></html>\n')


def keep(old, a, b):
    m = re.search(re.escape(a) + '.*?' + re.escape(b), old, re.S)
    return m.group(0) if m else ''


PAGELIST = [  # (file, path, title, description)
 ('home', '/', 'Common Grocer | High quality food from our own farms.',
  'A grocery store opening in Gig Harbor, Washington. We grow our own food on our own farms, sell one choice of each product with nothing added, and pack it in plain recyclable containers.'),
 ('products', '/products/', 'One of each | Common Grocer',
  'One milk, one rice, one bread, one soda. Every product we sell, with its ingredients and how to recycle its pack.'),
 ('packaging', '/packaging/', 'No branding, just how to recycle it | Common Grocer',
  'Every pack is plain black on white: the name of the food, a big recycling symbol, how to recycle it and the ingredients. Every container is recycled and recyclable.'),
 ('standard', '/standard/', 'Nothing added | Common Grocer',
  'No pesticides, no growth hormones, no preservatives and no added chemicals in anything we sell, from the seed to the shelf.'),
 ('animals', '/animals/', 'Our animals are family | Common Grocer',
  'How every animal on our farms lives: room to roam, good food, daily care, and a calm, gentle end.'),
 ('food-system', '/food-system/', 'What is wrong with food today | Common Grocer',
  'The real problems in the food system that shaped our store, with public sources, and what we do instead.'),
 ('start', '/start/', 'Start your own | Common Grocer',
  'Every step to start your own grocery store like ours, anywhere in the world. Everything we publish is public domain.'),
]


def main():
    old = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()
    branch = keep(old, '<!-- branch-note -->', '<!-- /branch-note -->')
    careers = keep(old, '<!--ct-home-->', '<!--/ct-home-->')
    for name, path, title, desc in PAGELIST:
        body = fill(open(os.path.join(PAGES, name + '.html'), encoding='utf-8').read())
        if name == 'home':
            body = body.replace('<!--BANDS-->', branch + '\n' + careers)
        else:
            body = '<main class="pg">' + body + '</main>'
        d = os.path.join(SITE, path.strip('/')); os.makedirs(d, exist_ok=True)
        out = shell(path, title, desc, body, home=(name == 'home'))
        left = re.findall(r'\[\[[^\]]*\]\]', out)
        assert not left, (name, left[:3])
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out)
        print('wrote', path, len(out))


if __name__ == '__main__':
    main()
