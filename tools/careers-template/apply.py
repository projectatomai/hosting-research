#!/usr/bin/env python3
"""One careers template for every site (Brad 2026-12-02).

- Rebuilds the content (<main>) of every domain-sites/<site>/careers/index.html from ONE
  template: "Join our team", the site's own role list, quick facts, the one-field form,
  our pay promise, how bonuses are worked out (the full-width bonus diagram from
  tools/paywell-gen/bonus_diagram.html), and fairness. Never says "application".
- Adds "Careers" to the main menu of every page that has a header menu.
- Adds a "Join our team" band to every home page, above the footer.
Run after every generator and AFTER tools/site-shell/apply.py. Idempotent.
    python3 tools/careers-template/apply.py [domain ...]
"""
import html, os, re, sys
from bs4 import BeautifulSoup

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITES = os.path.join(REPO, "domain-sites")
DIAGRAM = open(os.path.join(REPO, "tools", "paywell-gen", "bonus_diagram.html"), encoding="utf-8").read().strip()
SKIP_DIRS = {"functions", "assets"}
SKIP_PATHS = ("/x/", "/app/", "/research/img/")
GENERIC_LEDE = re.compile(r"(always glad to hear from people|tell us (what|a little)|how we can reach you|send us a short request)", re.I)
esc = html.escape

CSS = """<style id="ct-style">
main.ct-main{max-width:1180px!important;width:100%;margin:0 auto!important;padding:56px 20px 80px!important;box-sizing:border-box;display:block!important}
.ct-main .ct-eyebrow{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;opacity:.75;margin:0 0 10px}
.ct-main h1{font-size:clamp(36px,6vw,60px);line-height:1.05;margin:0 0 16px}
.ct-main h2{font-size:clamp(24px,3.4vw,34px);line-height:1.15;margin:0 0 10px}
.ct-main p{font-size:18px;line-height:1.6;margin:0 0 14px}
.ct-main .ct-lede{font-size:21px;max-width:820px}
.ct-main section{margin:0 0 56px}
.ct-facts{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:28px 0 0}
.ct-facts div{border:1px solid rgba(127,127,127,.35);border-radius:18px;padding:16px 18px;font-size:16px;line-height:1.4}
.ct-facts b{display:block;font-size:17px;margin-bottom:2px}
.ct-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:18px}
.ct-cards div{border:1px solid rgba(127,127,127,.35);border-radius:20px;padding:20px 22px}
.ct-cards h3{font-size:19px;margin:0 0 6px}.ct-cards p{font-size:16px;margin:0;opacity:.88}.ct-perks .ct-small{margin-top:10px;opacity:1;font-weight:700}
.ct-join{border:2px solid currentColor;border-radius:24px;padding:28px;max-width:760px}
.ct-join label{display:block;font-weight:700;font-size:19px;margin:0 0 10px}
.ct-row{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:14px}.ct-join input{width:100%;box-sizing:border-box;font:inherit;font-size:17px;padding:12px 16px;border-radius:14px;border:1.5px solid rgba(127,127,127,.5);background:transparent;color:inherit}
.ct-join select{width:100%;box-sizing:border-box;font:inherit;font-size:17px;padding:12px 16px;border-radius:14px;border:1.5px solid rgba(127,127,127,.5);background:transparent;color:inherit;margin-bottom:14px}
.ct-join select option{color:#000}
.ct-tech{margin:0 0 6px}.ct-tech[hidden]{display:none!important}.ct-tech .ct-small{margin:0 0 12px}
.ct-join textarea{width:100%;min-height:150px;box-sizing:border-box;font:inherit;font-size:17px;padding:14px 16px;border-radius:16px;border:1.5px solid rgba(127,127,127,.5);background:transparent;color:inherit}
.ct-join button{margin-top:14px;border:0;cursor:pointer;font:inherit;font-weight:700;font-size:17px;padding:14px 28px;border-radius:999px;background:currentColor}
.ct-join button span{color:#fff;mix-blend-mode:difference}
.ct-hp{position:absolute;left:-9999px}
.ct-main .ct-small{font-size:15px;opacity:.75}
@media (max-width:900px){.ct-facts{grid-template-columns:1fr 1fr}.ct-cards{grid-template-columns:1fr}}
@media (max-width:520px){.ct-facts,.ct-row{grid-template-columns:1fr}.ct-join{padding:20px}}
</style>"""

def site_name(soup, domain):
    t = soup.find("meta", attrs={"property": "og:site_name"})
    if t and t.get("content"): return t["content"].strip()
    title = soup.title.get_text() if soup.title else ""
    for sep in ("|", "·", "—", "-"):
        if sep in title: return title.split(sep)[-1].strip()
    return domain.split(".")[0].capitalize()

def roles_text(main):
    if not main: return ""
    if "ct-main" in (main.get("class") or []):
        r = main.find("p", class_="ct-roles")
        return r.get_text(" ", strip=True) if r else ""
    for p in main.find_all("p"):
        cls = " ".join(p.get("class") or [])
        if "ct-" in cls and "ct-roles" not in cls: continue
        t = p.get_text(" ", strip=True)
        if "ct-roles" in cls: return t
        if not t or "39 hours" in t or p.find_parent("form"): continue
        sents = [x for x in re.split(r"(?<=[.!?])\s+", t) if x and not GENERIC_LEDE.search(x)]
        return " ".join(sents)
    return ""

BUILDER_HERE = {'stockley.ai': 'At Stockley, a builder keeps a robotic warehouse running: someone who sees a jammed robot, a mislabeled bin or a better layout and fixes it without waiting to be told.', 'storewell.ai': 'At Storewell, a builder takes care of a place people trust with their things: someone who notices a flickering light or a sticky door and fixes it that day.', 'crewwell.ai': 'At Crewwell, a builder is a crew member who sees what the job needs, on a deck, a road or a storm-hit street, and does it safely.', 'mailley.ai': 'At Mailley, a builder gets things where they need to go: someone who learns a route, finds a better way and makes every delivery count.', 'vinewell.ai': 'At Vinewell, a builder is a maker: someone who tends the vines, tastes every tank and fixes what\'s off without waiting to be told.', 'popwell.ai': 'At Popwell, a builder is a maker: someone who can draw an idea, make it pop off the page and get it into the mail.', 'teawell.ai': 'At Teawell, a builder is a maker: someone who grows, blends and packs tea, and makes every batch better than the last.', 'crumbwell.ai': 'At Crumbwell, a builder is a maker: someone who bakes it right, packs it right and gets it out the door the day it\'s baked.', 'sipwell.ai': 'At Sipwell, a builder is a maker: someone who can dream up a drink, make it well and keep the line running.', 'brewwell.ai': "At Brewwell, a builder is a maker. Baristas who dial in the espresso and fix what tastes off without waiting to be told, bakers who start the dough before sunrise, and anyone who sees what a shop needs and makes it right.", 'rootwardgardens.ai': "At Rootward Gardens, a builder is a designer. We're looking for people who can build and design: who can picture a garden or yard before it exists, create that vision and put it together, plant by plant and stone by stone.", 'homegrove.ai': 'At Homegrove, a builder is a designer too. On lawns and gardens, that means someone who can picture the finished yard, create that vision and build it. In the home, it means seeing what a house needs and making it right.', 'carryspan.ai': 'At Carryspan, a builder plans the move and makes it happen: packing, loading, driving and setting up a home without waiting to be told the next step.', 'clearmeadow.ai': 'At Clearmeadow, a builder builds health: someone who sees what a person needs to feel better and helps them get there, from the front desk to the gym floor.', 'clothworks.ai': 'At Clothworks, a builder makes things people wear: someone who can take an idea for fabric or a garment and cut, sew and finish it.', 'commongrocer.ai': 'At Common Grocer, a builder grows and feeds: someone who plants, harvests, stocks and serves without waiting to be asked.', 'commonwakemarine.org': 'At Commonwake Marine, a builder makes boats and machines that work on the water: someone who can turn a drawing into a hull, a motor or a robot.', 'cypressinbloom.com': 'At Cypress in Bloom, a builder makes and serves with care: someone who builds our products right and helps every customer find what they need.', 'evenharbor.ai': "At Evenharbor, a builder builds trust: someone who solves a neighbor's money problem from start to finish, plainly and honestly.", 'everbuilt.ai': 'At Everbuilt, a builder makes buildings: someone who can read a plan, make the parts and put a home together.', 'fieldofwhy.ai': 'At Field of Why, a builder makes learning: someone who turns a question into a lesson people of any age can explore and understand.', 'freeshift.ai': 'At Freeshift, a builder is someone who walks into any of our organizations and gets to work, seeing what needs doing and doing it.', 'homeandroad.ai': 'At Home & Road, a builder sets people up to be safe: someone who works out the right cover for a family and sees it through.', 'kindpaw.ai': 'At KindPaw, a builder makes things pets love: someone who can design a product, build it and test it until it works.', 'laceless.ai': 'At Laceless, a builder makes shoes: someone who can shape a design, build it and make it fit.', 'petgrove.ai': 'At Petgrove, a builder takes care of animals like family: someone who sees what a pet needs and does it.', 'platewell.ai': 'At Platewell, a builder makes meals: someone who plans, cooks and delivers good food without waiting to be told.', 'pureloo.ai': 'At Pureloo, a builder makes our products: someone who can design a part, build it, test it and make it better.', 'rollwell.ai': 'At Rollwell, a builder makes cars: someone who can design a part, build it into a car and prove it works.', 'reformwell.ai': 'At Reformwell, a builder helps people rebuild their lives: someone who sees what a person needs to go home and stay home, and helps them get there.', 'roofwell.ai': 'At Roofwell, a builder puts a solar roof on a home: someone who can read the roof, plan the job and install it right.', 'sidestreetmakers.com': 'At Side Street Makers, a builder makes furniture: someone who can picture a piece, make it from recycled plastic and finish it.', 'stormwell.ai': 'At Stormwell, a builder protects homes: someone who measures, makes and installs shutters and storm windows that hold.', 'stridewell.ai': 'At Stridewell, a builder makes legs that help people walk: someone who can design, fit and improve a prosthetic or robotic leg.', 'swapwell.ai': 'At Swapwell, a builder makes home tech: someone who can design a device, build it and install it in a home.', 'tradenook.ai': 'At Tradenook, a builder keeps things in use: someone who sorts, repairs and finds the next home for what people bring in.'}

def careers_main(name, roles, has_fair_pay, domain=""):
    n = esc(name)
    roles_p = f'<p class="ct-lede ct-roles">{esc(roles)}</p>' if roles else ""
    more = '<p><a href="/fair-pay/">Read our full fair pay policy</a></p>' if has_fair_pay else ""
    PERKS = [("clearmeadow.ai", "Clearmeadow", "Health care", "Holistic clinics, eye care and a gym for every team member."),
             ("commongrocer.ai", "Common Grocer", "Free groceries", "All your groceries are free."),
             ("platewell.ai", "Platewell", "Free meal delivery", "Real food delivered to you, free and unlimited."),
             ("paywell.site", "Paywell", "Pay and ratings", "Your hourly pay, your daily bonus and every rating, in one place you can see."),
             ("freeshift.ai", "Freeshift", "Work anywhere we work", "Hired once, you can pick up shifts on any of our teams in any city we serve.")]
    cards = "".join(f'<div><h3>{t}</h3><p>{d}</p><p class="ct-small"><a href="{"/" if dm == domain else "https://" + dm + "/"}">{nm}</a></p></div>' for dm, nm, t, d in PERKS)
    perks = f'<section><h2>Taken care of</h2><p>Our benefits plan includes free food while you work here. Free lodging, a car and electronics are planned for later, for the duration of employment.</p><div class="ct-cards ct-perks">{cards}</div></section>'
    return f"""{CSS}
<section><span class="ct-eyebrow">Careers</span><h1>Join our team</h1>
<p class="ct-lede">We're looking for builders, or those aspiring to become one, to join our team at {n}. No résumé needed. Tell us your name, your email and what you'd like to do, and we'll get back to you.</p>
<p class="ct-lede ct-builder"><b>What is a builder?</b> Someone who takes action. A builder sees what needs doing and does it, without waiting to ask questions or ask permission.{(' ' + esc(BUILDER_HERE[domain])) if domain in BUILDER_HERE else ''}</p>
<p class="ct-lede ct-want">We're looking for curious, ambitious people who want to grow, take on hard new problems and help shape what we build. We're a crew, not an assembly line. Like a sailboat crew, we each work more than one role at a time: whoever is closest takes the helm, trims a sail or hauls a line when the wind shifts. You won't hear “that's not my job” here. If you want more than a job to clock in and out of, you'll fit right in.</p>
{roles_p}
<div class="ct-facts"><div><b>Your hours, your days off</b>Work as much or as little as you want, up to 39 hours a week, and take days off whenever you want</div><div><b>Paid hourly, in cash</b>$100 for every hour you report, taxes included, mailed to you in cash. Lost or late? We send another, no questions asked</div><div><b>Daily Bitcoin bonus</b>Paid out automatically, every day</div><div><b>Health care and food</b>Holistic clinics, plus free groceries and meal delivery</div></div></section>
<section><form id="cr-form" class="ct-join" novalidate>
<div class="ct-row"><div><label for="cr-name">Name</label><input id="cr-name" name="name" required maxlength="120" autocomplete="name"></div>
<div><label for="cr-email">Email</label><input id="cr-email" name="email" type="email" required maxlength="200" autocomplete="email"></div></div>
<label for="cr-kind">What kind of work?</label>
<select id="cr-kind" name="kind" required><option value="">Choose one</option><option value="tech">Tech: software, IT or data</option><option value="other">Everything else</option></select>
<div id="cr-tech" class="ct-tech" hidden>
<p class="ct-small">Tech roles need both: a Branchwell profile, and your own website. We don't hire for tech roles without them.</p>
<div class="ct-row"><div><label for="cr-github">Branchwell profile</label><input id="cr-github" name="github" type="url" maxlength="300" placeholder="https://branchwell.ai/yourname" autocomplete="url"></div>
<div><label for="cr-homepage">Your website</label><input id="cr-homepage" name="homepage" type="url" maxlength="300" placeholder="https://yourwebsite.com"></div></div></div>
<label for="cr-request">Message</label>
<textarea id="cr-request" name="request" required maxlength="4000" rows="6" placeholder="What work would you like to do with us?"></textarea>
<div class="ct-hp" aria-hidden="true"><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></div>
<button type="submit"><span>Join our team</span></button>
<p id="cr-msg" class="cr-msg" role="status" aria-live="polite"></p>
</form></section>
<section><h2>No managers, no bosses</h2><p>We're self-organized. The people doing the work decide how it gets done, together. Work is shared out in open circles, not departments: anyone can join a circle, pick up an open role or start something new. Teammates and customers rate the work, and nobody's pay depends on one person's opinion. Tiers show experience, not rank.</p></section>
<section><h2>Our pay promise</h2><div class="ct-cards">
<div><h3>Flexible hours, days off anytime</h3><p>All our roles are part-time and paid by the hour. Work as much or as little as you want, up to 39 hours a week, and take days off whenever you want.</p></div>
<div><h3>$100 an hour</h3><p>Every team member reports their own hours each week, just the number, and is paid $100 for every hour, taxes included, no questions asked.</p></div>
<div><h3>Pay mailed in cash</h3><p>Your pay is mailed to you in cash, in $100 bills, with a pay record showing your hours and the taxes withheld. Every payment is rounded up to the next $100, whether it comes in cash or in Bitcoin. If it gets lost in the mail, doesn't arrive, or goes missing for any other reason, we automatically send another. No questions asked.</p></div>
<div><h3>Daily Bitcoin bonuses</h3><p>On top of that wage, every team member gets a Bitcoin bonus every day, paid out automatically. It grows with how well they perform, and we fund it ourselves.</p></div>
<div><h3>A fair share for everyone</h3><p>No profiteering. What the organization earns is shared by the whole team, split by rank and performance: your rank sets your shares (Explorer 1, Builder 1½, Guide 2) and your ratings score scales them. Same rank and same score, same share.</p></div>
<div><h3>No tips, ever</h3><p>Our team does not ask for or accept tips. Customers thank great work with a free rating instead.</p></div>
<div><h3>Fair ratings</h3><p>Every team member can see each rating that affects them and can dispute it. A real person reviews every dispute.</p></div>
<div><h3>Holistic health care</h3><p>Team members get their health care through Clearmeadow, the holistic clinics we work with. Care outside those clinics is not covered.</p></div>
</div></section>
{perks}
<section class="ct-builder-sec"><h2>What makes a builder</h2>
<p>Builders think for themselves and manage themselves. Nobody here tells you what to do next. You see what needs doing and you do it.</p>
<h3>What it takes to become one</h3><ul>
<li>You take action. When something needs doing, you do it without waiting to be told or asking permission.</li>
<li>You think for yourself and work problems out on your own.</li>
<li>You manage yourself: your time, your work and your word.</li>
<li>You are honest about what you know and what you don\'t, and you learn fast.</li>
<li>You treat customers and teammates with respect.</li></ul>
<p>No degree or résumé needed. If you want to become a builder, we\'ll train you on the job.</p>
<h3>What we expect from our builders</h3><ul>
<li>Show up when you say you will, and finish what you start.</li>
<li>Fix problems when you find them, and share what you learn.</li>
<li>Keep people safe, and keep their information private.</li>
<li>Jump in wherever the work is.</li></ul>
<h3>What it takes to stay a builder</h3>
<p>We use three strikes. A strike is for one of these: not doing work you took on and not telling your team, being dishonest, treating someone with disrespect, or ignoring a safety rule. Every strike is written down and shared with you right away, with what happened and why. You can answer it, and ask for a trained reviewer from outside your team to look at it. After three strikes you leave the organization and can\'t come back for one year. After that year, you\'re welcome to join again.</p>
<p class="ct-small">Nothing the law protects is ever a strike. That includes taking medical or family leave, reporting a safety problem, raising a pay or discrimination complaint, and any other legally protected activity.</p></section>
<section><h2>How bonuses are worked out</h2><p>Everyone gets a bonus every day, paid out automatically. Its size comes from what customers and teammates say about someone's work, and from their tier. There are three tiers.</p>
{DIAGRAM}
{more}<p class="ct-small">Bitcoin bonuses are pay and are taxed like pay. Bonuses are always shown in U.S. dollars first and rounded up to the next $100.</p></section>"""

HOME_BAND = ('<!--ct-home--><section class="ct-home" style="max-width:1180px;margin:48px auto;padding:0 20px;box-sizing:border-box">'
  '<div style="border:2px solid currentColor;border-radius:24px;padding:28px 28px 24px;display:flex;flex-wrap:wrap;gap:18px;align-items:center;justify-content:space-between">'
  '<div style="max-width:720px"><h2 style="margin:0 0 8px;font-size:clamp(24px,3.4vw,34px);line-height:1.15">Join our team</h2>'
  '<p style="margin:0;font-size:18px;line-height:1.55">We\'re looking for builders, or those aspiring to become one: people who take action without waiting to ask questions or ask permission. Part-time roles paid by the hour, work as much or as little as you want, take days off whenever you want, a bonus paid out automatically every day, holistic health care, and free groceries and meal delivery.</p></div>'
  '<a href="/careers/" style="display:inline-block;padding:14px 28px;border-radius:999px;border:2px solid currentColor;font-weight:700;text-decoration:none;color:inherit;font-size:17px">See careers</a>'
  '</div></section><!--/ct-home-->')
HOME_PAT = re.compile(r"<!--ct-home-->.*?<!--/ct-home-->", re.S)

def add_nav(s):
    m = re.search(r"<header\b.*?</header>", s, re.S)
    if not m: return s
    h = m.group(0)
    if re.search(r'href="(/|\.\./|\./)?careers/?"', h): return s
    def link_like(a_tag):
        cls = re.search(r'\sclass="([^"]*)"', a_tag)
        c = cls.group(1) if cls else ""
        c = " ".join(x for x in c.split() if x not in ("active", "current", "on", "btn-primary"))
        return f'<a href="/careers/"{(" class=%s" % chr(34)+c+chr(34)) if c else ""}>Careers</a>'
    navs = list(re.finditer(r"<nav\b.*?</nav>", h, re.S))
    if navs:
        nv = navs[0].group(0)
        links = re.findall(r"<a\b[^>]*>", nv)
        if not links: return s
        # put Careers after the last plain text link (before buttons like "Get it")
        last = list(re.finditer(r"<a\b[^>]*>.*?</a>", nv, re.S))[-1]
        new_nv = nv[:last.end()] + link_like(links[-1]) + nv[last.end():]
        h2 = h[:navs[0].start()] + new_nv + h[navs[0].end():]
    else:
        anchors = list(re.finditer(r"<a\b[^>]*>.*?</a>", h, re.S))
        if len(anchors) >= 2:
            last = anchors[-1]; tag = re.match(r"<a\b[^>]*>", last.group(0)).group(0)
            h2 = h[:last.end()] + link_like(tag) + h[last.end():]
        else:
            i = h.rfind("</header>")
            h2 = h[:i] + '<nav class="ct-nav" style="margin-left:auto"><a href="/careers/" style="font-weight:700;text-decoration:none;color:inherit">Careers</a></nav>' + h[i:]
    return s[:m.start()] + h2 + s[m.end():]

def add_home_band(s):
    if HOME_PAT.search(s): return HOME_PAT.sub(lambda _: HOME_BAND, s)
    for anchor in ("<footer", "</main>", "</body>"):
        i = s.rfind(anchor)
        if i != -1: return s[:i] + HOME_BAND + s[i:]
    return s

CAREERS_JS = """(function(){var f=document.getElementById('cr-form');if(!f)return;var m=document.getElementById('cr-msg');
var E=f.elements,k=E['kind'],box=document.getElementById('cr-tech');
function sync(){var on=k&&k.value==='tech';if(box)box.hidden=!on;if(E['github'])E['github'].required=on;if(E['homepage'])E['homepage'].required=on;}
if(k){k.addEventListener('change',sync);sync();}
function url(v){v=(v||'').trim();if(v&&!/^https?:\\/\\//i.test(v))v='https://'+v;return v;}
f.addEventListener('submit',function(e){e.preventDefault();
var n=(E['name'].value||'').trim(),em=(E['email'].value||'').trim(),t=E['request'].value.trim(),kind=k?k.value:'',gh='',hp='';
if(!n){m.textContent='Please add your name.';return;}
if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(em)){m.textContent='Please add a valid email.';return;}
if(k&&!kind){m.textContent='Please choose what kind of work.';return;}
if(kind==='tech'){gh=url(E['github'].value);hp=url(E['homepage'].value);
if(!/^https:\\/\\/(www\\.)?(github\\.com|branchwell\\.ai)\\/[A-Za-z0-9_.-]+/i.test(gh.replace(/^http:/i,'https:'))){m.textContent='Tech roles need your Branchwell profile link.';return;}
if(!/^https?:\\/\\/[^\\s\\/]+\\.[^\\s\\/]{2,}/i.test(hp)||/^https?:\\/\\/(www\\.)?(github\\.com|branchwell\\.ai)(\\/|$)/i.test(hp)){m.textContent='Tech roles need a link to your own website too.';return;}}
if(!t){m.textContent='Please write a short message.';return;}
var head='Name: '+n+'\\nEmail: '+em+(kind?'\\nKind of work: '+(kind==='tech'?'Tech':'Everything else'):'')+(gh?'\\nBranchwell: '+gh:'')+(hp?'\\nWebsite: '+hp:'');
var b=f.querySelector('button');b.disabled=true;m.textContent='Sending…';
fetch('/api/request',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({request:head+'\\n\\n'+t,name:n,email:em,message:t,kind:kind,github:gh,homepage:hp,site:location.hostname,website:E['website'].value})})
.then(function(r){if(!r.ok)throw 0;f.reset();sync();m.textContent='Thanks. We got your note and will be in touch about joining our team.';})
.catch(function(){m.textContent='That didn’t go through. Please try again in a minute.';})
.then(function(){b.disabled=false;});});})();
"""

def do_careers(path, domain):
    s = open(path, encoding="utf-8").read()
    soup = BeautifulSoup(s, "html.parser")
    main = soup.find("main")
    name = site_name(soup, domain)
    roles = roles_text(main)
    body = careers_main(name, roles, os.path.isfile(os.path.join(SITES, domain, "fair-pay", "index.html")), domain)
    s = re.sub(r"<!--bonus-diagram-->.*?<!--/bonus-diagram-->", "", s, flags=re.S)
    mm = re.search(r"<main\b([^>]*)>(.*)</main>", s, re.S)
    if mm:
        attrs = mm.group(1)
        idm = re.search(r'\sid="([^"]*)"', attrs)
        keep = ' data-site-shell="1"' if "data-site-shell" in attrs else ""
        new = f'<main id="{idm.group(1) if idm else "main"}" class="ct-main"{keep}>{body}</main>'
        s = s[:mm.start()] + new + s[mm.end():]
    else:
        i = s.rfind("<footer")
        if i == -1: i = s.rfind("</body>")
        s = s[:i] + f'<main id="main" class="ct-main">{body}</main>' + s[i:]
    s = re.sub(r"<title>[^<]*</title>", f"<title>Careers | {esc(name)}</title>", s, count=1)
    s = re.sub(r'(<meta name="description" content=")[^"]*', r"\g<1>" + f"Join our team at {esc(name)}. Part-time roles paid by the hour, work as much or as little as you want, take days off whenever you want, a Bitcoin bonus paid out automatically every day, holistic health care, and free groceries and meal delivery.", s, count=1)
    return s

NO_CAREERS = {l.strip() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "no_careers.txt")) if l.strip() and not l.startswith("#")}
CAREER_LINK = re.compile(r'(\s*<span[^>]*aria-hidden="true"[^>]*>\s*(?:·|&middot;|\|)\s*</span>\s*)?<a\b[^>]*href="(?:https?://[^"/]+)?(?:/|\.\./|\./)?careers/?(?:index\.html)?"[^>]*>.*?</a>(\s*<span[^>]*aria-hidden="true"[^>]*>\s*(?:·|&middot;|\|)\s*</span>)?', re.S)

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "footer-seps"))
from fix import tidy as tidy_seps

def strip_careers(root):
    import shutil
    n = 0
    cd = os.path.join(root, "careers")
    if os.path.isdir(cd): shutil.rmtree(cd); n += 1
    for dp, dn, fn in os.walk(root):
        for f in fn:
            p = os.path.join(dp, f)
            if f.endswith(".html"):
                s = open(p, encoding="utf-8").read()
                t = fix_head(HOME_PAT.sub("", s), os.path.basename(root), "/" + os.path.relpath(p, root))
                t = re.sub(r'<h[23][^>]*>\s*Careers requests\s*</h[23]>\s*<p[^>]*>.*?</p>', "", t, flags=re.S)
                t = re.sub(r'<link[^>]*href="[^"]*careers/careers\.css"[^>]*>', "", t)
                t = re.sub(r'<script[^>]*src="[^"]*careers(/careers)?\.js"[^>]*>\s*</script>', "", t)
                t = CAREER_LINK.sub(lambda m: (m.group(1) or "") if (m.group(1) and m.group(2)) else "", t)
                t = tidy_seps(t)  # no doubled or dangling footer dots where the link was
            elif f == "sitemap.xml":
                s = open(p, encoding="utf-8").read()
                t = re.sub(r"\s*<url>\s*<loc>[^<]*/careers/?</loc>.*?</url>", "", s, flags=re.S)
            elif f == "llms.txt":
                s = open(p, encoding="utf-8").read()
                t = "\n".join(l for l in s.split("\n") if "/careers" not in l)
            else:
                continue
            if t != s: open(p, "w", encoding="utf-8").write(t); n += 1
    return n

def fix_head(s, domain, rel):
    """Non-careers pages must not carry the careers page's description or canonical."""
    if rel.startswith("/careers/"): return s
    descs = re.findall(r'<meta[^>]*name="description"[^>]*>', s)
    if len(descs) > 1:
        for d in descs:
            if "Careers at" in d or "Join our team at" in d:
                s = s.replace(d, "", 1)
    path = "/" if rel == "/index.html" else rel[:-len("index.html")] if rel.endswith("/index.html") else rel
    s = re.sub(r'(<link[^>]*rel="canonical"[^>]*href=")https://[^"/]+/careers/(")', lambda m: m.group(1) + f"https://{domain}{path}" + m.group(2), s)
    s = re.sub(r'(<link[^>]*href=")https://[^"/]+/careers/("[^>]*rel="canonical")', lambda m: m.group(1) + f"https://{domain}{path}" + m.group(2), s)
    return s

def main():
    doms = sys.argv[1:] or sorted(d for d in os.listdir(SITES) if os.path.isdir(os.path.join(SITES, d)) and d not in SKIP_DIRS)
    nc = nn = nh = 0
    for d in doms:
        root = os.path.join(SITES, d)
        if d in NO_CAREERS:
            k = strip_careers(root)
            if k: print(f"  {d}: careers removed ({k} files)")
            continue
        cp = os.path.join(root, "careers", "index.html")
        has_careers = os.path.isfile(cp)
        if has_careers:
            open(os.path.join(root, "careers", "careers.js"), "w", encoding="utf-8").write(CAREERS_JS)
            new = do_careers(cp, d)
            if new != open(cp, encoding="utf-8").read():
                open(cp, "w", encoding="utf-8").write(new); nc += 1
        if not has_careers: continue
        for dp, dn, fn in os.walk(root):
            for f in fn:
                if not f.endswith(".html"): continue
                p = os.path.join(dp, f); rel = "/" + os.path.relpath(p, root)
                if any(x in rel for x in SKIP_PATHS) or f == "404.html": continue
                s = open(p, encoding="utf-8").read(); t = add_nav(fix_head(s, d, rel))
                if rel == "/index.html": t = add_home_band(t)
                if t != s:
                    open(p, "w", encoding="utf-8").write(t); nn += 1
                    if rel == "/index.html": nh += 1
    print(f"careers template: {nc} careers pages, {nn} pages with menu/home updates ({nh} home pages)")
    # NO SEO on any site (tools/no-seo)
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "no-seo"))
    import strip as no_seo
    ns = sum(no_seo.strip_tree(os.path.join(SITES, d)) for d in doms)
    if ns: print(f"no-seo: {ns} file(s) cleaned")

if __name__ == "__main__":
    main()
