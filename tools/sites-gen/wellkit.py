"""Shared helpers for the small "-well" product brand sites (vinewell, foldwell, teawell, crumbwell, sipwell).
Each site file defines S, SITE_ID, PRE and its pages, then calls finish(). Same look as brewwell.py
(grove.py base CSS + drawn inline-SVG art), so nothing can break and no photos are needed.
Rules: no outside brand names, no credits/outbound links, no prices, no SEO, "organization model" wording,
footer = Research · Source (middleware), plain English, honest status."""
import os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Homegrove ----------")])  # esc, CSS, page, write, fair_pay, careers, CAREERS_JS, ROOT

EXTRA_CSS = """<style>
.dz{border-top:1px solid var(--line);padding:56px 0}.dz:first-of-type{border-top:0}
.dz h2{margin-bottom:10px}.tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}.jump a{padding:8px 16px;border-radius:999px;background:var(--soft);text-decoration:none;font-weight:600;font-size:15px}
.prose ul,.prose ol{padding-left:22px}.prose li{margin:0 0 8px}.prose b{color:var(--fg)}
.kv{display:grid;grid-template-columns:minmax(150px,260px) 1fr;border:1px solid var(--line);border-radius:16px;overflow:hidden;background:var(--card);margin:12px 0 24px;max-width:880px}
.kv div{padding:12px 16px;border-bottom:1px solid var(--line)}.kv div:nth-child(odd){font-weight:700}.kv div:nth-child(even){color:var(--mut)}
.kv div:nth-last-child(-n+2){border-bottom:0}
@media (max-width:620px){.kv{grid-template-columns:1fr}.kv div:nth-child(odd){border-bottom:0;padding-bottom:2px}}
.art{border-radius:28px;overflow:hidden;background:var(--soft)}.art svg{display:block;width:100%;height:auto}
.d .art{border-radius:0}
.day{list-style:none;padding:0;margin:0;display:grid;gap:10px;max-width:820px}
.day li{display:grid;grid-template-columns:120px 1fr;gap:16px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px 18px}
.day b{color:var(--a);font-size:17px}.day span{color:var(--mut)}
@media (max-width:520px){.day li{grid-template-columns:1fr;gap:4px}}
</style>"""


class Site:
    def __init__(self, S, site_id, pre):
        self.S, self.id, self.pre = S, site_id, pre
        self.out = os.path.join(ROOT, S["domain"])

    def pg(self, title, desc, body, path, head=""):
        out = page(self.S, title, desc, body, path)
        h = EXTRA_CSS + head
        if path == "/":
            h += '<link rel="stylesheet" href="/assets/visitor-odometer.v1.css"><script defer src="/assets/visitor-odometer.v1.js"></script>'
        return out.replace("</head>", h + "</head>", 1)

    def W(self, path, title, desc, body, head=""):
        f = os.path.join(self.out, path.strip("/"), "index.html") if path != "/" else os.path.join(self.out, "index.html")
        write(f, self.pg(title, desc, body, path, head))

    def finish(self, careers_desc, privacy_shop, privacy_extra=""):
        S, n = self.S, self.S["name"]
        self.W("/fair-pay/", f"Fair pay and Bitcoin bonuses | {n}", f"How {n} pays its team: part-time roles paid by the hour, daily Bitcoin bonuses, no tipping.", fair_pay(S))
        self.W("/careers/", f"Careers | {n}", careers_desc, careers(S))
        write(os.path.join(self.out, "careers", "careers.js"), CAREERS_JS)
        open(os.path.join(self.out, "careers", "index.html"), "a").write('<script src="careers.js" defer></script>\n')
        priv = hero("Privacy", "Privacy", "This site has no accounts, no ads and no tracking cookies.") + f"""<section class="priv"><div class="prose">
<h2>Visitor count</h2><p>The home page shows a simple visitor count. It stores a running total and a number in your own browser, nothing about who you are.</p>
<h2>What you send us</h2><p>If you send us a careers request, we keep only your name, email and what you write, and use them only to reply.</p>
{privacy_extra}<h2>{esc(privacy_shop[0])}</h2><p>{privacy_shop[1]}</p>
<h2>Sign-in</h2><p>This site has no accounts. Any sign-in we add will use BioLock only: your fingerprint or face, with no passwords.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></div></section>"""
        self.W("/privacy/", f"Privacy | {n}", f"How {n} handles privacy.", priv)
        nf = hero("Not found", "This page doesn't exist", 'Try the <a href="/">home page</a>.')
        write(os.path.join(self.out, "404.html"), self.pg(f"Not found | {n}", "Page not found.", nf, "/404"))
        write(os.path.join(self.out, "robots.txt"), "User-agent: *\nAllow: /\n")
        os.makedirs(os.path.join(self.out, "assets"), exist_ok=True)
        for f in ("visitor-odometer.v1.css", "visitor-odometer.v1.js"):
            shutil.copy(os.path.join(ROOT, "brewwell.ai", "assets", f), os.path.join(self.out, "assets", f))
        js = os.path.join(self.out, "assets", "visitor-odometer.v1.js")
        s = open(js).read()
        if f"'{self.id}'" not in s:
            open(js, "w").write(re.sub(r"'(\w+)'\]\)", rf"'\1', '{self.id}'])", s, count=1))
        print(S["domain"], "built")


def hero(eyebrow, h1, lede, extra=""):
    return (f'<section class="hero" style="grid-template-columns:1fr"><div class="prose"><span class="eyebrow">{esc(eyebrow)}</span>'
            f'<h1 class="sm">{esc(h1)}</h1><p class="lede">{lede}</p>{extra}</div></section>')


def sec(id_, tag, h2, inner):
    return f'<section class="dz" id="{id_}"><div class="prose"><span class="tag">{esc(tag)}</span><h2>{esc(h2)}</h2>{inner}</div></section>'


def ul(items):
    return '<ul class="ticks" style="grid-template-columns:1fr">' + "".join(f"<li>{esc(x)}</li>" for x in items) + "</ul>"


def cards(items):
    return '<div class="cards">' + "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in items) + "</div>"


def kv(items):
    return '<div class="kv">' + "".join(f"<div>{esc(a)}</div><div>{esc(b)}</div>" for a, b in items) + "</div>"


def day(items):
    return '<ol class="day">' + "".join(f"<li><b>{esc(t)}</b><span>{esc(x)}</span></li>" for t, x in items) + "</ol>"


def split(art_html, tag, h2, inner, flip=False):
    return f'<section class="dz"><div class="split{" flip" if flip else ""}"><div>{art_html}</div><div><span class="tag">{esc(tag)}</span><h2>{esc(h2)}</h2>{inner}</div></div></section>'


def frame(label, inner):
    return (f'<div class="art" role="img" aria-label="{esc(label)}"><svg viewBox="0 0 840 560" xmlns="http://www.w3.org/2000/svg">'
            '<rect width="840" height="560" fill="var(--soft)"/>'
            '<rect y="430" width="840" height="130" fill="var(--line)" opacity=".7"/>' + inner + '</svg></div>')


def team_art(label="A drawing of three team members at work"):
    A, C = "var(--a)", "var(--card)"
    return frame(label, f'<rect x="160" y="300" width="520" height="40" rx="10" fill="{A}" opacity=".5"/>'
                 + "".join(f'<circle cx="{x}" cy="200" r="34" fill="{C}" stroke="{A}" stroke-width="8"/><path d="M{x-48} 300a48 56 0 0 1 96 0" fill="{C}" stroke="{A}" stroke-width="8"/>' for x in (260, 420, 580)))


def menu_sections(groups, art_fn):
    """groups: [(id, title, art_kind, [(name, desc), ...])] -> alternating split sections with a kv list."""
    out = []
    for i, (k, title, a, items) in enumerate(groups):
        out.append(f'<section class="dz" id="{k}"><div class="split{" flip" if i % 2 else ""}" style="align-items:start"><div>{art_fn(a, title)}</div>'
                   f'<div><span class="tag">{esc(title)}</span><h2>{esc(title)}</h2>{kv(items)}</div></div></section>')
    return "".join(out)


def jump(groups):
    return '<div class="jump">' + "".join(f'<a href="#{g[0]}">{esc(g[1])}</a>' for g in groups) + "</div>"


def services(name, extra=()):
    base = [("https://paywell.site/", "Paywell", f"Pays the {name} team by the hour plus daily bonuses, and runs ratings in place of tips."),
            ("https://freeshift.ai/", "Freeshift", "Finds and places people in part-time shifts, so we never run our own hiring office."),
            ("https://clearmeadow.ai/", "Clearmeadow", "Gives everyone on our team preventive health care at its clinics.")] + list(extra)
    return (f'<p>{esc(name)} uses a few shared services, so our team can focus on the work:</p><div class="cards">'
            + "".join(f'<div class="card"><h3><a href="{u}">{esc(t)}</a></h3><p>{esc(d)}</p></div>' for u, t, d in base) + "</div>")


TEAM_POINTS = [
    "Everyone is part-time, paid by the hour, and works as much or as little as they want, up to 39 hours a week.",
    "Days off whenever you need them. Just say so.",
    "Everyone gets a daily Bitcoin bonus, funded by us, never by tips.",
    "No managers watching over shoulders. Builders who take action and fix what's broken.",
]
