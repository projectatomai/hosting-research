# Builds commonwakemarine.org (run from domain-sites/: python3 ../tools/commonwake-gen/build.py)
import pathlib, html
D = pathlib.Path("commonwakemarine.org")
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#0b2a33"/><path d="M5 19c3 0 4-2.5 7-2.5s4 2.5 7 2.5 4-2.5 7-2.5v3c-3 0-4 2.5-7 2.5s-4-2.5-7-2.5-4 2.5-7 2.5z" fill="#5fd0c8"/><path d="M9 15l7-8 7 8z" fill="#f3efe6"/></svg>'
FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%230b2a33'/%3E%3Cpath d='M5 19c3 0 4-2.5 7-2.5s4 2.5 7 2.5 4-2.5 7-2.5v3c-3 0-4 2.5-7 2.5s-4-2.5-7-2.5-4 2.5-7 2.5z' fill='%235fd0c8'/%3E%3Cpath d='M9 15l7-8 7 8z' fill='%23f3efe6'/%3E%3C/svg%3E"
NAV = [("/cruise-ship/", "Cruise ship"), ("/electric-boats/", "Electric boats"), ("/underwater-robots/", "Underwater robots")]
I = {  # small inline icons
 "bolt":'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>', "wave":'<path d="M3 12h4l3-8 4 16 3-8h4"/>', "sound":'<path d="M11 5 6 9H3v6h3l5 4z"/><path d="M16 9a4 4 0 0 1 0 6"/>',
 "leaf":'<path d="M12 22V12"/><path d="M12 12C12 7 8 4 4 4c0 5 3 8 8 8zM12 12c0-4 3-7 8-7 0 4-3 7-8 7z"/>', "shield":'<path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/><path d="m9 12 2 2 4-4"/>',
 "shade":'<path d="M3 10c4-6 14-6 18 0"/><path d="M12 10v10"/>', "swim":'<path d="M2 16c2 0 3-2 5-2s3 2 5 2 3-2 5-2 3 2 5 2"/><path d="M4 11h16"/>', "plug":'<path d="M9 2v6M15 2v6M7 8h10v4a5 5 0 0 1-10 0z"/><path d="M12 17v5"/>',
 "eye":'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>', "cable":'<path d="M12 2v6"/><path d="M12 8c-4 0-4 6 0 6s4 6 0 6"/>', "light":'<path d="M9 18h6M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V16h8v-1.3A7 7 0 0 0 12 2z"/>', "steps":'<path d="M4 20h4v-4h4v-4h4V8h4"/>',
}
def ic(k): return f'<div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{I[k]}</svg></div>'
def cards(items): return '<div class="cards">' + "".join(f'<div class="card">{ic(k)}<h4>{h}</h4><p>{p}</p></div>' for k,h,p in items) + "</div>"
def gal(items): return '<div class="gal">' + "".join(f'<figure class="g{w}"><img src="/img/{src}.webp" alt="{html.escape(alt)}" loading="lazy"><figcaption>{cap}</figcaption></figure>' for w,src,alt,cap in items) + "</div>"
def split(src, alt, inner, rev=False, hi=False):
    p = "/img/hi/" if hi else "/img/"
    return f'<div class="split{" rev" if rev else ""}"><div class="media"><img src="{p}{src}.webp" alt="{html.escape(alt)}" loading="lazy"></div><div>{inner}</div></div>'
def hero(src, alt, kick, h1, p, pills, short=False):
    pl = "".join(f'<a class="pill{" ghost" if i else ""}" href="{u}">{t}</a>' for i,(u,t) in enumerate(pills))
    return f'<section class="hero{" short" if short else ""}"><img src="/img/hi/{src}.webp" alt="{html.escape(alt)}" fetchpriority="high"><div class="wrap"><p class="kick">{kick}</p><h1>{h1}</h1><p>{p}</p><div class="pills">{pl}</div></div></section>'
def band(src, alt, kick, h, p): return f'<section class="band"><img src="/img/{src}.webp" alt="{html.escape(alt)}" loading="lazy"><div class="wrap"><p class="kick">{kick}</p><h2>{h}</h2><p>{p}</p></div></section>'
def status(t): return f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="status"><span class="dot" aria-hidden="true"></span><div><h3>Where we are today</h3><p>{t}</p></div></div></div></section>'
def k(t): return f'<p class="kick" style="color:var(--a)">{t}</p>'
def page(path, title, desc, og, body):
    nav = "".join(f'<a href="{u}"{" class=on" if u==path else ""}>{t}</a>' for u,t in NAV)
    url = "https://commonwakemarine.org" + path
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Commonwake Marine"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://commonwakemarine.org/img/hi/{og}.webp"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b2a33"><link rel="icon" href="{FAV}"><link rel="stylesheet" href="/style.css">
</head><body>
<header class="top"><div class="wrap"><a class="brand" href="/">{LOGO}Commonwake Marine</a><nav>{nav}</nav></div></header>
{body}
<footer><div class="wrap">&copy; Commonwake Marine <span aria-hidden="true">·</span> <a href="/careers/">Careers</a></div></footer>
</body></html>
'''
def sec(inner, cls="sec", id="", style=""):
    return f'<section class="{cls}"{f" id={id}" if id else ""}{f" style={chr(34)}{style}{chr(34)}" if style else ""}><div class="wrap">{inner}</div></section>'

STEPS = '<div class="steps"><div class="step"><h4>Design</h4><p>Start from the people we serve and the water they\'ll be on.</p></div><div class="step"><h4>Test</h4><p>Try it in calm, shallow water and learn from every run.</p></div><div class="step"><h4>Review</h4><p>Independent experts and the right authorities check the work.</p></div><div class="step"><h4>Welcome aboard</h4><p>Only then do we invite people out on the water.</p></div></div>'

# ---------- Home ----------
home = hero("ship-hero", "A white cruise ship with no smokestack sailing across calm ocean at golden hour", "Commonwake Marine",
  "Quiet ships. Quiet boats. Open water for everyone.",
  "We're building three things for the sea: a nuclear-electric cruise ship with no smokestack, quiet electric boats for calm bays and rivers, and underwater robots that bring the deep ocean up to the surface.",
  [("/cruise-ship/","See the ship"),("/electric-boats/","See the boats")])
home += sec('<h2>Three ways onto the water.</h2><p class="sub">Each one is its own project, built with the same idea: clean, quiet and careful, so more people can enjoy and understand the ocean.</p><div class="divs">'
  + "".join(f'<a class="div" href="{u}"><img src="/img/{img}.webp" alt="{html.escape(alt)}" loading="lazy"><div class="t"><p class="k">{kk}</p><h3>{h}</h3><p>{p}</p><span class="go">Take a look &rarr;</span></div></a>' for u,img,alt,kk,h,p in [
   ("/cruise-ship/","ship-aerial","Aerial view of the cruise ship with garden decks","Cruise ship","A ship with no smokestack.","A nuclear-electric cruise ship with gardens where the funnels used to be, and nights quiet enough to hear the waves."),
   ("/electric-boats/","boat-hero","Electric day cruiser on a calm bay at sunrise","Electric boats","The Commonwake day cruiser.","A low, shaded electric boat for friends and family. No gas, no fumes, no outboard hanging off the back."),
   ("/underwater-robots/","rov-hero","Underwater robot with bright lights over a coral reef","Underwater robots","Eyes in the deep.","Remote-controlled robots with cameras and lights explore the deep sea while people stay safe on the surface.")]) + '</div>')
home += band("ship-night", "The ship gliding under a sky full of stars", "Why we do it", "The ocean should feel calm again.", "Engines, smoke and noise have been part of going to sea for so long that we forget it could be different. We think it can be quiet, clean and open to everyone.")
home += sec(split("boat-build","Boat builders fitting teak trim on a white hull in a bright workshop", k("How we build")+'<h3>Careful, step by step.</h3><p>Ships, boats and robots all go into a place that doesn\'t forgive mistakes, so we take our time. We design our own layouts, test in calm water first, and write down what doesn\'t work as carefully as what does.</p><p>Nothing goes to sea until independent experts have checked it.</p>') + STEPS, id="build")
home += status("All three projects are being designed. The pictures here show what we're working toward. No ship, boat or robot is on the water yet, and no trips or rentals are offered.")

# ---------- Cruise ship ----------
ship = hero("ship-hero","A white cruise ship with no smokestack sailing across calm ocean at golden hour","The cruise ship","A cruise ship with no smokestack.",
  "A small nuclear power plant deep inside the ship makes clean electricity right on board. No exhaust over the decks, very little noise, just the sea and the sky.",[("#life","Life on board"),("/electric-boats/","Electric boats")], short=True)
ship += sec(k("How it works")+'<h2>Clean power, all the way through.</h2><p class="sub">The ship\'s own power plant makes electricity. That electricity turns the propellers, lights the rooms and runs the kitchens. Nothing burns, so there is nothing to blow out of a smokestack.</p>'
  + split("ship-aerial","Aerial view of the cruise ship with garden walks and a pool on its top deck",'<h3>Built around people, not engines.</h3><p>Without big funnels and smoke, more of the ship can be open to the sky. We\'re planning long garden walks, shaded lawns and quiet corners where you can read, rest or watch the water go by.</p><p>Inside, we want warm wood, natural light and wide halls that are easy for everyone to get around, from little kids to grandparents.</p>')
  + cards([("wave","No smoke, no fumes","Electric drive from bow to stern. Fresh air on every deck."),("sound","Quiet on board","No engine rumble under your room. Sleep, talk and listen to the waves."),("leaf","Gardens at sea","Trees, lawns and open decks where funnels used to be."),("shield","Safety comes first","Independent experts and the right maritime and nuclear authorities review every part before anyone sails.")]), id="how")
ship += sec('<h2>Life on board.</h2><p class="sub">A look at the kind of ship we\'re designing: calm rooms, good food, big windows and plenty of space to breathe.</p>' + gal([
  (4,"ship-promenade","Tree-lined open promenade deck with passengers relaxing","The garden promenade"),(2,"ship-cabin","Balcony room with an ocean view","Balcony rooms"),
  (3,"ship-atrium","Bright atrium with light wood and plant walls","The atrium"),(3,"ship-dining","Dining room with tall windows over the sea at sunset","Dinner by the water")]), id="life", style="padding-top:0")
ship += band("ship-night","The ship gliding under a sky full of stars","Night at sea","So quiet you can hear the stars.","With no engines roaring and no smoke in the sky, nights on deck are dark, calm and wide open. That's the feeling we're building toward.")
ship += sec(split("ship-harbor","The ship docked at a small tropical harbor in the morning", k("Arriving")+'<h3>A gentle guest in every harbor.</h3><p>A ship that brings no smoke into port is a better neighbor to the towns it visits. We want every arrival to be good news for the people who live there.</p><p>Before any voyage, we\'ll work with the right authorities for every port and every route, and we\'ll plan for the whole life of the ship, from the first sketch to its very last day at sea.</p>', rev=True))
ship += status("The cruise ship is in early research and design. It isn't built yet, and no voyages are offered. The pictures show what we're working toward.")

# ---------- Electric boats ----------
boats = hero("boat-hero","Low electric day cruiser with a sand-colored canopy gliding across a glassy bay at sunrise","Electric boats","The Commonwake day cruiser.",
  "A low, shaded electric boat for friends and family. It slips across calm bays and rivers almost without a sound, so you hear the birds and the water instead of a motor.",[("#day","A day on the water"),("/underwater-robots/","Underwater robots")], short=True)
boats += sec(split("boat-family","A family relaxing under the canopy of an electric day cruiser",'<h3>Simple, shaded and calm.</h3><p>Open bench seating under a wide canopy keeps everyone out of the hot sun. The electric motor and water jet sit inside the hull, so there\'s no outboard hanging off the back, and the stern stays clean and open.</p><p>It\'s easy to steer, gentle at the dock and quiet enough for a real conversation.</p>')
  + cards([("bolt","All electric","No gas, no oil, no fumes on the water."),("shade","Shade for everyone","A wide canopy covers every seat."),("swim","Open stern","A swim platform and ladder, with no motor in the way."),("plug","Charges at the dock","Tie up, plug in and it's ready for the next day.")]), cls="sec dark")
boats += sec('<h2>A day on the water.</h2><p class="sub">We\'re starting where electric boats shine: calm, sheltered water like the bays, rivers and mangrove channels of Florida\'s Gulf Coast.</p>' + gal([
  (4,"boat-mangroves","Electric boat moving quietly through a mangrove channel past a heron","Quiet enough for the herons"),(2,"boat-helm","Simple helm with a wood wheel and one throttle lever","One wheel, one lever"),
  (3,"boat-stern","Friends sitting on the open swim platform at the stern","Feet in the water"),(3,"boat-dock","Electric boats plugged in at a wooden dock","Plugged in overnight"),
  (6,"boat-sunset","Three electric boats cruising together across a bay at sunset","Home by sunset")]), id="day")
boats += sec(split("boat-build","Boat builders fitting teak trim on a white hull in a bright workshop", k("How we build")+'<h3>Our own design, tested first.</h3><p>We design our own hull and layout. Before anyone rides, we test how the boat handles at low speed, how it docks, how it sheds rain and how easy it is to look after.</p><p>Every result goes in the record, the misses as well as the wins.</p>', rev=True) + STEPS, style="padding-top:0")
boats += status("The day cruiser is being designed and tested. No boats, rides or rentals are offered yet. The pictures show what we're working toward.")

# ---------- Underwater robots ----------
robots = hero("rov-hero","Underwater robot with bright lights hovering over a coral reef","Underwater robots","Eyes in the deep sea.",
  "Our remote-controlled underwater robots carry cameras and bright lights into the ocean, so everyone can see the deep while people stay safe and dry on the surface.",[("#see","What they see"),("/cruise-ship/","Cruise ship")], short=True)
robots += sec(k("How they work")+'<h2>People on the surface. Robots in the deep.</h2><p class="sub">A thin cable connects each robot to a boat above. Through it, a pilot steers in real time and watches crisp live video. Nobody has to go down with it.</p>'
  + split("rov-launch","Crew lowering an underwater robot from the stern of a research boat",'<h3>Launched from a small boat.</h3><p>The crew lowers the robot over the side with a small crane. Its cable unspools from a reel on deck, and the pilot takes it down to look around.</p><p>When the dive is done, it comes back up the same way, ready for the next one.</p>')
  + cards([("eye","Clear cameras","Sharp video and photos of reefs, wrecks and deep-sea life."),("light","Bright lights","Strong lights so we can see where the sun never reaches."),("cable","Tethered and steady","A cable carries power, control and live video between robot and boat."),("shield","No one aboard","People stay on the surface. No one rides into the deep.")]), id="how")
robots += sec('<h2>What they see.</h2><p class="sub">The deep ocean is the biggest place on Earth we\'ve barely seen. We want to bring it up to the surface for everyone.</p>' + gal([
  (4,"rov-deep","Robot lights showing glass sponges and an octopus in the deep sea","Where the sun never reaches"),(2,"rov-control","Pilots watching live underwater video in a boat's control room","Live from the deep"),
  (3,"rov-shallow","Robot being tested in clear shallow water by a dock","First, shallow water"),(3,"rov-workshop","Engineers adjusting an underwater robot in a workshop","Built and checked by hand")]), id="see", style="padding-top:0")
robots += sec(k("Step by step")+'<h2>Shallow first, then deeper.</h2><p class="sub">We start in calm, shallow water and check the cameras, the controls and getting the robot safely back. We only go deeper after each step has been proven and checked by independent experts.</p>', style="padding-top:0")
robots += status("Our underwater robots are being designed and tested in shallow water. The pictures show what we're working toward.")

D.mkdir(exist_ok=True)
for path, title, desc, og, body in [
  ("/", "Commonwake Marine | Quiet ships, electric boats and underwater robots", "We're building a nuclear-electric cruise ship with no smokestack, quiet electric boats and underwater robots, so more people can enjoy and understand the ocean.", "ship-hero", home),
  ("/cruise-ship/", "Commonwake Marine | A cruise ship with no smokestack", "Our nuclear-electric cruise ship makes clean electricity on board: no exhaust, very little noise, and gardens where the funnels used to be.", "ship-hero", ship),
  ("/electric-boats/", "Commonwake Marine | The electric day cruiser", "A low, shaded electric boat for friends and family. No gas, no fumes and no outboard motor.", "boat-hero", boats),
  ("/underwater-robots/", "Commonwake Marine | Underwater robots", "Remote-controlled underwater robots with cameras and lights explore the deep sea while people stay safe on the surface.", "rov-hero", robots)]:
    out = D / path.strip("/") / "index.html" if path != "/" else D / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True); out.write_text(page(path, title, desc, og, body))
(D/"privacy").mkdir(exist_ok=True)
(D/"privacy"/"index.html").write_text(page("/privacy/","Commonwake Marine | Privacy","How this website handles your information.","ship-hero",'<header style="height:76px;background:var(--deep)"></header>'+sec('<h2>Privacy</h2><p class="sub">This website has no accounts, no forms, no cookies and no tracking. We don\'t collect personal information when you visit.</p><h3>Where we host</h3><p class="sub">This site is hosted on Cloudflare, which processes basic request data (such as IP addresses) to deliver pages and keep the site secure.</p>')))
(D/"404.html").write_text(page("/404","Commonwake Marine | Not found","Page not found","ship-hero",'<header style="height:76px;background:var(--deep)"></header>'+sec('<h2>Page not found</h2><p class="sub">That page isn\'t here. <a href="/">Go home</a>.</p>')))
(D/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://commonwakemarine.org{p}</loc></url>" for p in ["/","/cruise-ship/","/electric-boats/","/underwater-robots/"]) + "</urlset>\n")
(D/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://commonwakemarine.org/sitemap.xml\n")
print("built")

# Keep the shared visitor welcome on the homepage after every rebuild.
import subprocess as _sp, sys as _sys, pathlib as _pl
_sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
