# Builds tradenook.ai (run from domain-sites/: python3 ../tools/tradenook-gen/build.py)
import pathlib, html, shutil
D = pathlib.Path("tradenook.ai")
HERE = pathlib.Path(__file__).parent
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#f5f1e6"/><path d="M7 15 16 8l9 7v10H7z" fill="#4f6d2f"/><path d="M11 20h4M13 18l2 2-2 2M21 22h-4M19 20l-2 2 2 2" stroke="#f5f1e6" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%231f2d1a'/%3E%3Cpath d='M7 15 16 8l9 7v10H7z' fill='%239bc36b'/%3E%3C/svg%3E"
NAV = [("/how-it-works/", "How it works"), ("/nooks/", "Local nooks"), ("/good-trades/", "Good trades")]
I = {
 "camera":'<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>', "swap":'<path d="M4 8h13l-3-3M20 16H7l3 3"/>', "pin":'<path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 "spark":'<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>', "shield":'<path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/><path d="m9 12 2 2 4-4"/>',
 "box":'<path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>', "wrench":'<path d="M14.5 6.5a4 4 0 0 0 5 5L12 19a2.1 2.1 0 0 1-3-3l7.5-7.5a4 4 0 0 0-2-2z"/>', "leaf":'<path d="M12 22V12"/><path d="M12 12C12 7 8 4 4 4c0 5 3 8 8 8zM12 12c0-4 3-7 8-7 0 4-3 7-8 7z"/>',
 "people":'<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-3.5 2.7-6 6-6s6 2.5 6 6M15 14.5c3 0 6 2 6 5.5"/>', "clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "heart":'<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>', "recycle":'<path d="M7 19H4l3-5M17 19h3l-3-5M9 5l3-2 3 2M8 14l-2-3 3-5M16 14l2-3-3-5M9 19h6"/>',
 "book":'<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/>', "lock":'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>', "eye":'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>', "no":'<circle cx="12" cy="12" r="9"/><path d="M6 6l12 12"/>',
}
def img(src, alt, cls="", hi=False, pri=False):
    p = "/img/hi/" if hi else "/img/"
    return f'<img src="{p}{src}.webp" alt="{html.escape(alt)}"{" fetchpriority=high" if pri else " loading=lazy"} onerror="this.style.opacity=0">'
def ic(k): return f'<div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{I[k]}</svg></div>'
def cards(items): return '<div class="cards">' + "".join(f'<div class="card">{ic(k)}<h4>{h}</h4><p>{p}</p></div>' for k,h,p in items) + "</div>"
def gal(items): return '<div class="gal">' + "".join(f'<figure class="g{w}">{img(src,alt)}<figcaption>{cap}</figcaption></figure>' for w,src,alt,cap in items) + "</div>"
def split(src, alt, inner, rev=False): return f'<div class="split{" rev" if rev else ""}"><div class="media">{img(src,alt)}</div><div>{inner}</div></div>'
def hero(src, alt, kick, h1, p, pills, short=False):
    pl = "".join(f'<a class="pill{" ghost" if i else ""}" href="{u}">{t}</a>' for i,(u,t) in enumerate(pills))
    return f'<section class="hero{" short" if short else ""}">{img(src,alt,hi=True,pri=True)}<div class="wrap"><p class="kick">{kick}</p><h1>{h1}</h1><p>{p}</p><div class="pills">{pl}</div></div></section>'
def band(src, alt, kick, h, p): return f'<section class="band">{img(src,alt,hi=True)}<div class="wrap"><p class="kick">{kick}</p><h2>{h}</h2><p>{p}</p></div></section>'
def status(t): return f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="status"><span class="dot" aria-hidden="true"></span><div><h3>Where we are today</h3><p>{t}</p></div></div></div></section>'
def k(t): return f'<p class="kick" style="color:var(--a)">{t}</p>'
def sec(inner, cls="sec", id="", style=""):
    return f'<section class="{cls}"{f" id={id}" if id else ""}{f" style={chr(34)}{style}{chr(34)}" if style else ""}><div class="wrap">{inner}</div></section>'
def steps(items): return '<div class="steps">' + "".join(f'<div class="step"><h4>{h}</h4><p>{p}</p></div>' for h,p in items) + '</div>'
def page(path, title, desc, og, body, solid=False):
    nav = "".join(f'<a href="{u}"{" class=on" if u==path else ""}>{t}</a>' for u,t in NAV)
    url = "https://tradenook.ai" + path
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Tradenook"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://tradenook.ai/img/hi/{og}.webp"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1f2d1a"><link rel="icon" href="{FAV}"><link rel="stylesheet" href="/style.css?v=2">
</head><body>
<header class="top{" solid" if solid else ""}"><div class="wrap"><a class="brand" href="/">{LOGO}Tradenook</a><nav>{nav}</nav></div></header>
{body}
<footer><div class="wrap">&copy; Tradenook <span aria-hidden="true">·</span> <a href="/research/">Research</a> <span aria-hidden="true">·</span> <a href="/careers/">Careers</a></div></footer>
</body></html>
'''

HOW = steps([("Snap it","Take a photo of something you no longer need. We write the description for you."),("Match it","We show it to neighbors nearby and suggest fair trades both ways."),("Meet at the nook","Drop it off and pick up your trade at your local nook, any time it's open."),("Pass it on","Good things stay in use, and they stay close to home.")])

# ---------- Home ----------
home = hero("hero","A small green neighborhood trading shop on a city corner at golden hour, with neighbors trading plants and books out front","Local trading, close to home",
  "Trade with your neighbors. Right around the corner.",
  "Tradenook is a friendly local marketplace for swapping and passing along good things, with a real neighborhood shop near you where trades happen face to face.",
  [("/how-it-works/","How it works"),("/nooks/","Find out about nooks")])
home += sec('<h2>Two halves of one place.</h2><p class="sub">An easy app to find and offer things nearby, and a local nook down the street where neighbors meet, trade and pick up.</p><div class="divs">'
  + "".join(f'<a class="div" href="{u}">{img(im,alt)}<div class="t"><p class="k">{kk}</p><h3>{h}</h3><p>{p}</p><span class="go">Take a look &rarr;</span></div></a>' for u,im,alt,kk,h,p in [
   ("/how-it-works/","listing","A person photographing a brass lamp at a kitchen table","The app","Snap it, match it.","Take a photo and we do the rest: a clear description, the right neighbors and a fair trade suggestion."),
   ("/nooks/","nook-shelves","Bright shop shelves full of books, games, lamps and plants","Local nooks","A shop on your corner.","Swap shelves, pickup lockers, a tool wall and a repair bench, a short walk from home."),
   ("/good-trades/","handoff","Two neighbors trading a bicycle for a box of tools on the sidewalk","Good trades","Fair, safe and friendly.","Clear rules, checked items and a safe public place to meet, so every trade feels good.")]) + '</div>')
home += sec(k("How it works")+'<h2>From your closet to your neighbor\'s hands.</h2><p class="sub">Four simple steps, and most of them happen without you lifting a finger.</p>' + HOW, id="how", style="padding-top:0")
home += band("dusk","A small trading shop glowing warmly on a quiet rainy corner at blue hour","Why we're building it","The good stuff is already in your neighborhood.",
  "Closets, garages and basements are full of things that still work and still matter. Tradenook helps them find the people down the street who need them, instead of a landfill or a long drive.")
home += sec('<h2>What fills a nook.</h2><p class="sub">Almost anything that\'s clean, safe and still useful.</p>' + gal([
  (4,"plants","A sunny window table full of plant cuttings and seedlings being traded","Plant cuttings and seedlings"),(2,"kids","Two young kids choosing picture books in a cozy corner","Books and toys for kids"),
  (3,"outdoor","Racks of tents, backpacks and paddles in a swap shop","Outdoor and camping gear"),(3,"tools","A pegboard wall of drills, saws and garden tools","Tools to borrow")]))
home += sec(split("table","Neighbors around a long wooden table sorting kitchen goods together", k("More than a shop")+'<h3>A place to know your neighbors.</h3><p>Every nook has a long community table. On weekend mornings people sort boxes together, swap cuttings, fix things and catch up over coffee.</p><p>We think trading is a little bit about stuff and a lot about the people you meet along the way.</p>'), style="padding-top:0")
home += status("Tradenook is being built now. The app is in development and we're choosing our first neighborhoods for nooks. The pictures show what we're working toward. No nook is open yet.")

# ---------- How it works ----------
how = hero("listing","A person photographing a brass lamp at a sunny kitchen table","How it works","Snap it. Match it. Meet at the nook.",
  "Offering something takes about as long as taking a photo. We handle the description, find neighbors who want it and suggest a trade that's fair both ways.",[("#steps","See the steps"),("/nooks/","Local nooks")], short=True)
how += sec(k("The steps")+'<h2>Four steps, start to finish.</h2><p class="sub">No haggling, no long messages, no strangers at your front door.</p>' + HOW, id="steps")
how += sec(split("listing","A person photographing a brass lamp at a kitchen table",'<h3>One photo is enough.</h3><p>Point your phone at the thing and take a picture. Tradenook recognizes what it is, writes a clear, honest description and asks you only what it can\'t see, like whether everything works.</p><p>You read it over, change anything you like, and it\'s ready.</p>')
  + cards([("camera","Photo to listing","Our AI writes the title and description from your photo."),("spark","Smart matches","We look for neighbors who want what you have and have what you want."),("swap","Fair both ways","Trades are suggested so both sides come away happy."),("pin","Close to home","Matches stay in your neighborhood, within an easy walk or ride.")]), cls="sec dark")
how += sec(split("handoff","Two neighbors trading a bicycle for a box of tools in front of the nook",k("Trading")+'<h3>Swap, trade or pass it along.</h3><p>Some things are a straight swap: your bike for their tool set. Some are a chain, where three or four neighbors each get what they need. And some things you just want to pass along to someone who\'ll use them.</p><p>Tradenook handles all three, and it always tells you exactly who gets what before anything moves.</p>', rev=True))
how += sec(split("lockers","A neighbor opening a wooden pickup locker with a folded quilt inside",k("Pickup")+'<h3>Drop off when it suits you. Pick up when it suits them.</h3><p>Nobody has to be home at the same time. Bring your item to the nook, and we put the trade in a locker for the other person. You get a note when yours is ready to collect.</p><p>Prefer to meet in person? Every nook has a bright, staffed front counter for that.</p>'), style="padding-top:0")
how += status("The Tradenook app is in development and not available yet. The pictures show what we're working toward.")

# ---------- Nooks ----------
nooks = hero("nook-shelves","Bright interior of a neighborhood swap shop with tidy wooden shelves","Local nooks","A small shop for trading, on your corner.",
  "Each nook is a real neighborhood storefront where trades are dropped off, checked and picked up, and where neighbors come to swap, borrow and fix things together.",[("#inside","Look inside"),("/good-trades/","Good trades")], short=True)
nooks += sec(k("Inside a nook")+'<h2>Everything a good trade needs.</h2><p class="sub">Small enough to feel like a corner shop, organized enough to feel like a library of things.</p>' + cards([
  ("book","Swap shelves","Browse what neighbors have brought in and trade on the spot."),("lock","Pickup lockers","Your trade waits in a locker until you're ready."),("wrench","Repair bench","Bring it in broken, learn to fix it with a neighbor."),
  ("box","Tool wall","Borrow a drill or a ladder for the weekend and bring it back."),("leaf","Plant table","Trade cuttings, seedlings and herbs by the window."),("people","Community table","Coffee, sorting days and room to sit and talk.")]), id="inside")
nooks += sec(gal([
  (4,"repair","An older person teaching a teenager to fix a lamp at a repair bench","The repair bench"),(2,"lockers","Wooden pickup lockers with a toaster inside","Pickup lockers"),
  (3,"plants","Neighbors trading plant cuttings at a sunny window table","The plant table"),(3,"kids","Kids choosing books in a cozy corner","The kids' corner"),
  (6,"table","Neighbors gathered at a long community table on a weekend morning","Saturday morning at the nook")]), style="padding-top:0")
nooks += band("street","Aerial view of a leafy neighborhood with a small shop on the corner","Where they go","Walking distance, on purpose.",
  "We want a nook within an easy walk or bike ride of home, on ordinary neighborhood corners, so trading fits into a normal day instead of becoming an errand.")
nooks += sec(split("sorting","Staff in green aprons checking and cleaning items behind the counter",k("Run by neighbors")+'<h3>Local people, local shop.</h3><p>Every nook is staffed by people from the neighborhood it serves. They check each item when it comes in, keep the shelves tidy, run repair and sorting days, and know the regulars by name.</p><p>Each nook also shapes itself to its street: more garden gear in one place, more kids\' things or outdoor gear in another.</p>')
  + steps([("Listen","Talk with neighbors about what they'd trade and what they need."),("Find a corner","Choose a small, easy-to-reach storefront close to homes."),("Open the doors","Swap shelves, lockers, tool wall and repair bench, ready on day one."),("Grow with the street","Add what the neighborhood asks for, one season at a time.")]))
nooks += status("We're choosing our first neighborhoods now. No nook is open yet, and the pictures show what we're working toward.")

# ---------- Good trades ----------
good = hero("handoff","Two neighbors trading a bicycle for a box of tools on a leafy street","Good trades","Fair, safe and friendly, every time.",
  "A good trade leaves both people glad they did it. These are the simple rules and habits that keep Tradenook that way.",[("#rules","The rules"),("/how-it-works/","How it works")], short=True)
good += sec(k("Our rules")+'<h2>Simple rules, kept for everyone.</h2><p class="sub">Short enough to remember, and the same in every neighborhood.</p>' + cards([
  ("eye","Honest descriptions","Say what works and what doesn't. Our AI helps you get it right."),("shield","Clean and safe","Items are checked at the nook. Anything unsafe or recalled stays out."),("people","Meet in a safe place","Trades happen at the nook, never at your home."),
  ("heart","Be kind","Treat neighbors like neighbors. Rude or unfair trading isn't welcome."),("recycle","Keep it useful","If it can't be used, we help it get repaired or recycled instead."),("no","Not for trading","No weapons, no medicines, no alcohol or tobacco, no food that's been opened, no live animals.")]), id="rules")
good += sec(split("sorting","Staff checking a blender and folding a sweater behind the nook counter",'<h3>Checked at the counter.</h3><p>When an item comes into a nook, someone looks it over: does it work, is it clean, is it what the listing says? If something\'s off, we tell you before the trade goes ahead.</p><p>That one small step is why people can trust a trade with someone they\'ve never met.</p>'), cls="sec dark")
good += sec('<h2>What people trade.</h2><p class="sub">A few of the things we expect to see moving around a neighborhood.</p>' + gal([
  (3,"outdoor","Racks of camping gear and backpacks","Tents, packs and paddles"),(3,"plants","Plant cuttings and seedlings by a sunny window","Cuttings and seedlings"),
  (2,"kids","Kids choosing picture books","Books and toys"),(4,"tools","A pegboard wall of tools","Tools and garden gear")]))
good += sec(split("table","Neighbors sorting kitchen goods together at a long table",k("Your information")+'<h3>Only what a trade needs.</h3><p>Neighbors see your first name and your nook, never your address. We use what you share only to make your trades work, and you can take your things off Tradenook whenever you like.</p>', rev=True), style="padding-top:0")
good += status("Tradenook is being built now. These rules are how we plan to run every nook from day one.")

# ---------- Careers ----------
careers = sec('<div class="cr"><h1>Careers</h1><p>We\'re always glad to hear from people who want to build with us: in the app, in the nooks, at the repair bench and on the sorting table. Tell us what kind of work you\'d like to do and how we can reach you.</p><p class="cr-bonus">All our roles are part-time, up to 39 hours a week. Team members can earn Bitcoin bonuses based on performance, and get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</p>'
  '<form id="cr-form" novalidate><label for="cr-request">Your request for employment</label><textarea id="cr-request" name="request" required maxlength="4000" placeholder="What work would you like to do with us? Add an email or phone number so we can reply."></textarea>'
  '<div class="cr-hp" aria-hidden="true"><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></div><button type="submit">Send request</button><p id="cr-msg" class="cr-msg" role="status" aria-live="polite"></p></form></div>')
careers += '<script src="/careers/careers.js" defer></script>'

D.mkdir(exist_ok=True)
for path, title, desc, og, body, solid in [
  ("/", "Tradenook | Trade with your neighbors", "A friendly local marketplace for swapping and passing along good things, with a neighborhood nook near you where trades happen face to face.", "hero", home, False),
  ("/how-it-works/", "Tradenook | How it works", "Snap a photo, get matched with neighbors and trade at your local nook. Tradenook writes the listing and suggests fair trades.", "listing", how, False),
  ("/nooks/", "Tradenook | Local nooks", "Neighborhood storefronts with swap shelves, pickup lockers, a tool wall and a repair bench, a short walk from home.", "nook-shelves", nooks, False),
  ("/good-trades/", "Tradenook | Good trades", "Simple rules that keep every Tradenook trade fair, safe and friendly.", "handoff", good, False),
  ("/careers/", "Tradenook | Careers", "Careers at Tradenook. Send us a short request for employment.", "hero", careers, True)]:
    out = D / path.strip("/") / "index.html" if path != "/" else D / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True); out.write_text(page(path, title, desc, og, body, solid))
(D/"privacy").mkdir(exist_ok=True)
(D/"privacy"/"index.html").write_text(page("/privacy/","Tradenook | Privacy","How this website handles your information.","hero",sec('<h2>Privacy</h2><p class="sub">This website has no accounts, no cookies and no tracking. The only form is the request on our Careers page, and we use what you send there only to reply to you.</p><h3>Where we host</h3><p class="sub">This site is hosted on Cloudflare, which processes basic request data (such as IP addresses) to deliver pages and keep the site secure.</p>'), True))
(D/"404.html").write_text(page("/404","Tradenook | Not found","Page not found","hero",sec('<h2>Page not found</h2><p class="sub">That page isn\'t here. <a href="/">Go home</a>.</p>'), True))
(D/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://tradenook.ai{p}</loc></url>" for p in ["/","/how-it-works/","/nooks/","/good-trades/","/research/","/careers/"]) + "</urlset>\n")
(D/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://tradenook.ai/sitemap.xml\n")
shutil.copy(HERE/"style.css", D/"style.css")
print("built")

# Keep the shared visitor welcome on the homepage after every rebuild.
import subprocess as _sp, sys as _sys, pathlib as _pl
_sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
