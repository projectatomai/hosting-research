from html import escape as e
import json, pathlib
SITES = {
 "evenharbor.ai": dict(name="Evenharbor", accent="#2f6f8f", tag="A community bank, built in the open.",
   lede="We're organizing an online-first U.S. community bank that puts its neighbors first: clear accounts, plain language and decisions made close to home.",
   points=[("Plain and fair","Simple accounts with terms you can read in a minute."),("Close to home","Local lending decisions made by people who know the community."),("Built in the open","We share our plans as we go, so you can follow along and help shape them.")],
   note="Evenharbor is being organized and is not open. Nothing here is an offer of banking services.", apply=True),
 "clearmeadow.ai": dict(name="Clearmeadow", accent="#3f7d5c", tag="Community clinics, at no cost to you.",
   lede="We're planning no-cost community clinics where a small, caring team takes the time to understand the whole person.",
   points=[("Whole-person care","Time to listen, and care that looks at your whole life, not one symptom."),("No cost","Visits planned at no cost to patients."),("A team you know","Licensed physicians and nurses working directly with you, from check-in on.")],
   note="Clearmeadow is in planning, and no clinic is open yet. In an emergency, call 911.", apply=True),
 "rootwardgardens.ai": dict(name="Rootward Gardens", accent="#5b7a2e", tag="Gardens and landscapes that grow with you.",
   lede="We're building a landscape and garden company: plants and trees, thoughtful installation, delivery and steady care for yards and gardens.",
   points=[("Plants and trees","Healthy plants suited to where you live."),("Design and installation","Gardens and landscapes planned with you and built to last."),("Care that keeps going","Maintenance, plant care and tree care through the seasons.")],
   note="Rootward Gardens is getting started. Services are not available yet.", apply=True),
 "commonwakemarine.org": dict(name="Commonwake Marine", accent="#1f6e8c", tag="Quiet electric boats for everyone on the water.",
   lede="We're working on small battery-electric boats and dockside charging, starting with short, sheltered routes and careful safety review.",
   points=[("Electric and quiet","Clean, calm boating without fumes or engine noise."),("Charging at the dock","Simple dockside charging planned around real routes."),("Safety first","Every step reviewed independently before anyone goes aboard.")],
   note="Commonwake Marine is in early research. No boats, rentals or rides are available yet.", apply=True),
 "carryspan.ai": dict(name="Carryspan", accent="#8a5a2b", tag="Coming soon.",
   lede="We're building Carryspan. Check back soon to see what we're making.", points=[], note="", apply=True),
 "watchencyclopedia.org": dict(name="Watch Encyclopedia", accent="#6b4c9a", tag="An open encyclopedia of things worth watching.",
   lede="We're building a free, open encyclopedia of films, shows and videos, with clear sources for every entry.",
   points=[("Free to read","Open to everyone, no account needed."),("Sourced","Every entry shows where its facts come from."),("Built together","Anyone can suggest corrections and new entries.")],
   note="Watch Encyclopedia is coming soon.", apply=True),
 "paywell.company": dict(name="Paywell", accent="#2d6a4f", tag="Coming soon.",
   lede="We're building Paywell. Check back soon to see what we're making.", points=[], note="", apply=True),
 "makeaclip.ai": dict(name="Make a Clip", accent="#c2410c", tag="Make a clip in seconds.",
   lede="We're building a simple, free tool for turning a moment from your video into a clip you can share.",
   points=[("Simple","Pick a moment, trim it, done."),("Free","No sign-up, nothing to buy."),("Private","Your videos stay yours.")],
   note="Make a Clip is coming soon.", apply=True),
 "fieldofwhy.ai": dict(name="Field of Why", accent="#7a6a1f", tag="A place for good questions.",
   lede="We're building a calm place to ask why, explore answers with sources, and learn together.",
   points=[("Ask anything","Good questions are always welcome."),("Answers with sources","Every answer shows where it comes from."),("Learn together","Questions and answers anyone can build on.")],
   note="Field of Why is coming soon.", apply=True),
}

def soon(name, accent, tag="Coming soon.", lede=None, points=()):
    return dict(name=name, accent=accent, tag=tag, lede=lede or f"We're building {name}. Check back soon to see what we're making.", points=list(points), note="", apply=True)
SITES.update({
 "brightpatchstories.com": soon("Bright Patch Stories","#c47f17","Stories that brighten the day.","We're putting together warm, hopeful stories for readers of all ages. Coming soon."),
 "calendarley.ai": soon("Calendarley","#3b6fb6","A calm calendar, coming soon.","We're building a simple, private calendar that keeps your days clear. Check back soon."),
 "champagnedamage.com": soon("Champagne Damage","#a8324a"),
 "neverwastv.com": soon("Neverwas TV","#5a3e8c","Stories that never were.","We're making original shows and stories. Check back soon."),
 "noctvrne.ai": soon("Noctvrne","#26324d"),
 "otherworldvision.com": soon("Otherworld Vision","#2f7a77"),
 "quillflow.ai": soon("Quillflow","#7a4b2a","Writing that flows.","We're building a calm, private place to write. Check back soon."),
 "tradenook.ai": soon("Tradenook","#4f6d2f","A friendly local marketplace.","We're building a simple place for neighbors to find, swap and pass along good things. Coming soon."),
 "trendii.ai": soon("Trendii","#b3367a"),
 "vexley.ai": soon("Vexley","#3d5a80"),
 "jotkey.ai": soon("Jotkey","#556270"),
})
CSS="""*{box-sizing:border-box}:root{--a:ACCENT;--bg:#fbfaf7;--fg:#1c1b19;--mut:#5f5b54;--card:#fff;--line:#e7e3db}
@media (prefers-color-scheme:dark){:root{--bg:#121211;--fg:#f2efe9;--mut:#aaa59b;--card:#1b1b19;--line:#2c2b28}}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif}
.wrap{max-width:960px;margin:0 auto;padding:0 20px}header{display:flex;align-items:center;justify-content:space-between;padding:22px 0}
.brand{display:flex;gap:10px;align-items:center;font-weight:700;font-size:19px;color:var(--fg);text-decoration:none}
.dot{width:26px;height:26px;border-radius:50%;background:var(--a);box-shadow:0 0 18px color-mix(in srgb,var(--a) 55%,transparent)}
.hero{padding:72px 0 48px}h1{font-size:clamp(36px,6vw,60px);line-height:1.08;margin:0 0 18px;letter-spacing:-.02em}
.lede{font-size:20px;color:var(--mut);max-width:640px;margin:0 0 28px}.btn{display:inline-block;padding:12px 22px;border-radius:999px;background:var(--a);color:#fff;text-decoration:none;font-weight:600}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;padding:8px 0 48px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px}.card h2{font-size:19px;margin:0 0 6px}.card p{margin:0;color:var(--mut)}
.note{color:var(--mut);font-size:15px;padding-bottom:40px}footer{border-top:1px solid var(--line);padding:24px 0 40px;color:var(--mut);font-size:14px;display:flex;flex-wrap:wrap;gap:18px;justify-content:space-between}
footer a{color:var(--mut)}section.priv{padding:40px 0}"""
def page(d,dom,body,title,desc):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="https://{dom}/">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="https://{dom}/">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='14' fill='{d['accent'].replace('#','%23')}'/%3E%3C/svg%3E">
<style>{CSS.replace('ACCENT',d['accent'])}</style></head><body><div class="wrap">
<header><a class="brand" href="/"><span class="dot"></span>{e(d['name'])}</a></header>
{body}
<footer><span>&copy; 2026 {e(d['name'])}</span><span><a href="/privacy">Privacy</a> &middot; Hosted on Cloudflare</span></footer>
</div></body></html>"""
for dom,d in SITES.items():
    out=pathlib.Path(dom); out.mkdir(exist_ok=True); (out/"privacy").mkdir(exist_ok=True)
    cards="".join(f'<div class="card"><h2>{e(h)}</h2><p>{e(p)}</p></div>' for h,p in d["points"])
    cta=f'<a class="btn" href="https://projectatom.ai/jobs?from={dom}#apply">Help us build it</a>' if d["apply"] else ""
    body=f'<section class="hero"><h1>{e(d["tag"])}</h1><p class="lede">{e(d["lede"])}</p>{cta}</section>'+(f'<section class="grid">{cards}</section>' if cards else '')+(f'<p class="note">{e(d["note"])}</p>' if d["note"] else '')
    (out/"index.html").write_text(page(d,dom,body,f'{d["name"]} | {d["tag"].rstrip(".")}' if d["tag"]!="Coming soon." else f'{d["name"]} | Coming soon',d["lede"]))
    priv=f'<section class="priv"><h1>Privacy</h1><p class="lede">This website has no accounts, no forms, no cookies and no tracking. We don\'t collect personal information when you visit.</p><h2>Where we host</h2><p>This site is hosted on Cloudflare, which processes basic request data (such as IP addresses) to deliver pages and keep the site secure.</p><p><a href="/">Back home</a></p></section>'
    (out/"privacy"/"index.html").write_text(page(d,dom,priv,f'{d["name"]} | Privacy','How this website handles your information.'))
    (out/"404.html").write_text(page(d,dom,'<section class="hero"><h1>Page not found</h1><p class="lede">That page isn\'t here. <a href="/">Go home</a>.</p></section>',f'{d["name"]} | Not found','Page not found'))
    (out/"robots.txt").write_text(f"User-agent: *\nAllow: /\n")
print("ok")
