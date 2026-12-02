# Builds petgrove.ai (run from domain-sites/: python3 ../tools/petgrove-gen/build.py)
import pathlib, html, shutil, os
D = pathlib.Path("petgrove.ai")
HERE = pathlib.Path(__file__).parent
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#17301f"/><g fill="#3f8a5f"><circle cx="10.5" cy="16" r="6"/><circle cx="21.5" cy="16" r="6"/><circle cx="16" cy="11" r="7"/><circle cx="16" cy="19" r="7"/></g><g fill="#f6b26b"><ellipse cx="16" cy="19.6" rx="4.3" ry="3.5"/><circle cx="10.9" cy="14.9" r="1.75"/><circle cx="14" cy="12.5" r="1.85"/><circle cx="18" cy="12.5" r="1.85"/><circle cx="21.1" cy="14.9" r="1.75"/></g></svg>'
FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%2317301f'/%3E%3Cg fill='%233f8a5f'%3E%3Ccircle cx='10.5' cy='16' r='6'/%3E%3Ccircle cx='21.5' cy='16' r='6'/%3E%3Ccircle cx='16' cy='11' r='7'/%3E%3Ccircle cx='16' cy='19' r='7'/%3E%3C/g%3E%3Cg fill='%23f6b26b'%3E%3Cellipse cx='16' cy='19.6' rx='4.3' ry='3.5'/%3E%3Ccircle cx='10.9' cy='14.9' r='1.75'/%3E%3Ccircle cx='14' cy='12.5' r='1.85'/%3E%3Ccircle cx='18' cy='12.5' r='1.85'/%3E%3Ccircle cx='21.1' cy='14.9' r='1.75'/%3E%3C/g%3E%3C/svg%3E"
NAV = [("/services/", "Services"), ("/facility/", "Facility"), ("/live/", "Petgrove Live"), ("/fair-pay/", "Fair pay")]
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
def page(path, title, desc, og, body, solid=False, extra=""):
    nav = "".join(f'<a href="{u}"{" class=on" if u==path else ""}>{t}</a>' for u,t in NAV)
    url = "https://petgrove.ai" + path
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Petgrove"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://petgrove.ai/img/{og}"><meta property="og:image:alt" content="{html.escape(title)}"><meta name="twitter:title" content="{html.escape(title)}"><meta name="twitter:description" content="{html.escape(desc)}"><meta name="twitter:image" content="https://petgrove.ai/img/{og}">{extra}<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#17301f"><link rel="icon" href="{FAV}"><link rel="stylesheet" href="/style.css">
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="top{" solid" if solid else ""}"><div class="wrap"><a class="brand" href="/">{LOGO}Petgrove</a><nav>{nav}</nav></div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">Petgrove <span aria-hidden="true">·</span> <a href="/careers/">Careers</a> <span aria-hidden="true">·</span> <a href="/fair-pay/">Fair pay</a> <span aria-hidden="true">·</span> <a href="/privacy/">Privacy</a></div></footer>
</body></html>
'''

I.update({
 "paw":'<ellipse cx="12" cy="15.5" rx="4.5" ry="3.8"/><circle cx="6.5" cy="10" r="1.8"/><circle cx="10" cy="6.8" r="1.9"/><circle cx="14" cy="6.8" r="1.9"/><circle cx="17.5" cy="10" r="1.8"/>',
 "snow":'<path d="M12 2v20M4 7l16 10M20 7 4 17M9 4l3 2 3-2M9 20l3-2 3 2"/>', "sun":'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5 19 19M5 19l1.5-1.5M17.5 6.5 19 5"/>',
 "moon":'<path d="M20 14.5A8 8 0 1 1 9.5 4 6.5 6.5 0 0 0 20 14.5z"/>', "scissors":'<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/>',
 "cat":'<path d="M5 20V9l-1-6 5 3h6l5-3-1 6v11z"/><circle cx="9.5" cy="12" r=".8"/><circle cx="14.5" cy="12" r=".8"/><path d="M11 15.5h2"/>', "cam":'<rect x="3" y="6" width="13" height="12" rx="2"/><path d="m16 10 5-3v10l-5-3"/>',
 "bolt":'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>', "home":'<path d="M3 11 12 4l9 7v9H3z"/><path d="M9 20v-6h6v6"/>', "door":'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 14h8v7H8z"/>',
 "wind":'<path d="M3 8h11a3 3 0 1 0-3-3M3 12h16a3 3 0 1 1-3 3M3 16h8"/>', "drop":'<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>', "star":'<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 "coin":'<circle cx="12" cy="12" r="9"/><path d="M10 7v10M10 7h3.5a2.5 2.5 0 0 1 0 5H10h4a2.5 2.5 0 0 1 0 5h-4M12 5v2M12 17v2"/>', "bank":'<path d="M3 10 12 4l9 6M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20h18"/>', "key":'<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3M15 8l2 2"/>',
 "chart":'<path d="M4 20V4M4 20h16"/><path d="m7 15 4-4 3 3 5-6"/>', "receipt":'<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>', "scale":'<path d="M12 3v18M5 21h14M6 7h12M6 7l-3 7a3 3 0 0 0 6 0zM18 7l-3 7a3 3 0 0 0 6 0z"/>',
})
def ticks(items): return '<ul class="ticks">' + "".join(f"<li>{t}</li>" for t in items) + "</ul>"
def faq(items): return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in items) + "</div>"
STATUS = "Petgrove is in planning. We're designing our first facility and choosing its location now. No Petgrove is open yet, and the pictures show what we're building toward."

# ---------- Home ----------
home = hero("hero","Three happy dogs running through a shaded, fan-cooled outdoor play yard at a modern pet resort","Play. Pamper. Stay.",
  "Dog and cat care that feels like a second home.",
  "Petgrove is full-service care for dogs and cats: daycare, overnight boarding, grooming, long vacation stays, private cat suites and secure catios, all under one cool, clean, carefully watched roof.",
  [("/services/","Our services"),("/live/","Watch Petgrove Live")])
home += sec('<h2>Play. Pamper. Stay.</h2><p class="sub">Three simple promises behind everything we do.</p><div class="divs">'
  + "".join(f'<a class="div" href="{u}">{img(im,alt)}<div class="t"><p class="k">{kk}</p><h3>{h}</h3><p>{p}</p><span class="go">Learn more &rarr;</span></div></a>' for u,im,alt,kk,h,p in [
   ("/services/#daycare","indoor-play","Dogs playing in a bright, air-conditioned indoor play room","Play","Days full of friends.","Supervised daycare in cool indoor rooms, shaded outdoor yards and open fields, with playgroups matched by size and temperament."),
   ("/services/#grooming","grooming-dog","A groomer brushing a fluffy white dog on a grooming table","Pamper","Groomed with patience.","Baths, haircuts, nails and brushing for dogs and cats, done by trained groomers in calm, separate dog and cat studios."),
   ("/services/#boarding","suites","A row of quiet, softly lit private dog suites at night","Stay","Restful nights away.","Climate-controlled overnight suites for dogs, private rooms for cats and homelike suites for long vacation stays.")]) + '</div>')
home += sec(k("Everything in one place")+'<h2>Six ways we care for your pets.</h2><p class="sub">Book one, or mix them together. A day of play can end with a bath, and a long stay can include grooming before you pick them up.</p>' + cards([
  ("paw","Dog daycare","Supervised play and socialization, every weekday and weekend."),("moon","Overnight boarding","Climate-controlled suites for dogs and cats, with caregivers on site all night."),
  ("scissors","Grooming","Full grooming for dogs and cats, from a quick bath to a breed haircut."),("home","Extended vacation stays","Larger, homelike suites and extra one-on-one time for stays of a week or more."),
  ("cat","Private cat suites","Quiet cat-only rooms with climbing shelves, far from barking."),("leaf","Secure catios","Screened outdoor rooms where cats can sun, climb and watch the birds safely.")]) + '<p style="margin-top:28px"><a class="pill" style="background:var(--a);color:#fff" href="/services/">See every service</a></p>')
home += band("dog-door","A happy dog trotting through a large dog door between indoor and outdoor play areas","Built for hot summer days","Cool inside. Cool outside. Free to choose.",
  "Air-conditioned indoor rooms connect through dog doors to covered yards cooled by big fans, misting lines and shade, so during supervised play dogs can wander in and out as they please. Backup power keeps the cooling running if the grid goes down.")
home += sec('<h2>A look around.</h2><p class="sub">Every space is designed around how dogs and cats actually like to spend their day.</p>' + gal([
  (4,"covered-yard","A shaded, fan-cooled outdoor play yard with a splash pad","Covered, cooled outdoor play"),(2,"catio","Cats relaxing in a sunny screened catio","Secure catios"),
  (2,"small-dogs","Small dogs napping and playing in a gentle play room","Small and gentle dogs"),(4,"open-yard","Dogs chasing a ball across a wide fenced lawn","Open-air play fields"),
  (3,"cat-suites","A calm cat suite with climbing shelves and cubbies","Private cat suites"),(3,"bath","A soapy shaggy dog getting a warm bath","Grooming studio")]))
home += sec(split("camera","A small dome camera mounted on the wall of a dog play room", k("Petgrove Live")+'<h3>Check in any time. No login needed.</h3><p>Every play area, boarding hallway, grooming station, cat suite and catio will have a live camera you can watch for free from any phone or computer, around the clock, with night vision after dark.</p><p>No account, no app, no password. Just open the page and look for your pet.</p><p><a class="pill" style="background:var(--a);color:#fff" href="/live/">Visit Petgrove Live</a></p>'), cls="sec dark")
home += sec(split("team","Caregivers in sage green shirts sitting with relaxed dogs in a sunny play room", k("Our people")+'<h3>Fair pay. No tipping.</h3><p>Our caregivers and groomers work part-time for a guaranteed wage, with bonuses we fund ourselves. They never ask for tips, and you\'ll never see a tipping prompt.</p><p>If someone takes wonderful care of your pet, you can say so with a quick rating after your visit. It costs you nothing and it helps them directly.</p><p><a class="pill" style="background:var(--a);color:#fff" href="/fair-pay/">How our fair pay works</a></p>', rev=True))
home += status(STATUS)

# ---------- Services ----------
svc_list = [
 ("daycare","indoor-play","Dogs playing in a cool indoor play room with a caregiver","Dog daycare and supervised socialization",
  "A full day of play, rest and friends while you're at work or out for the day. Dogs are grouped by size, play style and energy, and a trained caregiver is with every group the whole time.",
  ["Cool, air-conditioned indoor play rooms","Fan-cooled, misted, covered outdoor yards and open grass fields","Dog doors between indoor and outdoor areas during supervised play","Separate groups for small, large, senior, shy and high-energy dogs","Scheduled rest time in quiet rooms so nobody gets overtired","A simple temperament visit before a dog's first day","Fresh water everywhere and midday meals or medicine if you pack them","A short note at pickup about how the day went"]),
 ("boarding","suites","Quiet climate-controlled dog suites at night","Overnight dog and cat boarding",
  "Comfortable, climate-controlled overnight stays for dogs and cats, with caregivers on site through the night. Dogs and cats sleep in completely separate wings.",
  ["Private dog suites with raised orthopedic beds and soft bedding","Temperature and humidity controlled all day and all night","Caregivers awake and on site overnight","Your pet's own food, schedule and medicines, kept exactly","Play time and outdoor breaks built into every day","Night-vision cameras in every boarding hallway on Petgrove Live","Backup power for cooling, lights and safety systems"]),
 ("grooming","grooming-dog","A groomer brushing a white poodle mix","Professional dog and cat grooming",
  "Gentle, unhurried grooming by trained groomers. Dogs and cats are groomed in separate studios, so cats never have to hear a dryer full of barking.",
  ["Baths with gentle shampoos and warm, low-noise drying","Breed haircuts, trims and hand scissoring","Nail trims, ear cleaning and paw care","De-shedding and de-matting for heavy and long coats","A quiet cat studio with soft towels and calm handling","Add a bath or a tidy-up to any daycare day or stay","Every grooming station visible on Petgrove Live"]),
 ("vacation","vacation","An older labrador relaxing in a homelike vacation suite with a caregiver","Extended vacation stays",
  "For trips of a week or longer, we keep life as close to home as we can: a bigger suite, a steady routine and extra one-on-one time with the same caregivers.",
  ["Larger, homelike suites with a couch-style bed and a window","Bring their own blanket, bed and favorite toys","The same small team of caregivers through the whole stay","Extra cuddle, walk and play sessions every day","Daycare play included when it suits your dog","A fresh bath before you come home","Watch along on Petgrove Live from wherever you are"]),
 ("cats","cat-suites","A calm private cat suite with climbing shelves and cubbies","Private cat accommodations",
  "A cat-only wing, built quiet and far from the dogs, with private rooms designed for climbing, hiding and long naps in the sun.",
  ["Private cat suites with wall shelves, cubbies and a window view","Completely separate from dogs: different wing, entrance path and air","Soft beds, scratching posts and a litter area kept apart from food","Room for two or three cats from the same home to stay together","Calm caregivers who know cats, with daily play and brushing","Cameras in every cat suite on Petgrove Live"]),
 ("catios","catio","Cats enjoying a sunny screened catio with ramps and plants","Secure outdoor catios",
  "Fully enclosed, screened outdoor rooms where cats can feel the breeze, sun on a high shelf and watch the birds, with no way out and nothing able to get in.",
  ["Fully enclosed with a solid roof and strong mesh on every side","Ramps, catwalks, shelves and cozy hideouts at every height","Cat grass and safe, leafy plants","Shade and fans for warm days; closed in bad weather","Used one cat or one family at a time, with a caregiver nearby","Catio cameras on Petgrove Live"]),
]
services = hero("bath","A soapy shaggy dog getting a warm bath from a smiling groomer","Services","Play. Pamper. Stay.",
  "Daycare, boarding, grooming, vacation stays, cat suites and catios. Mix and match whatever your dog or cat needs.",[("#daycare","Start with daycare"),("/facility/","Tour the facility")], short=True)
services += sec('<nav class="svc-nav" aria-label="Services">' + "".join(f'<a href="#{i}">{t}</a>' for i,_,_,t,_,_ in svc_list) + '</nav>', style="padding:40px 0 0")
for n,(sid,im,alt,title,lede,items) in enumerate(svc_list):
    services += sec(split(im, alt, k(f"0{n+1}") + f'<h3>{title}</h3><p>{lede}</p>' + ticks(items), rev=n%2==1), id=sid, style="padding:64px 0")
services += sec('<h2>Questions people ask.</h2>' + faq([
  ("Does my dog need to meet you first?","Yes. Before a first daycare day or stay, every dog comes in for a short, relaxed visit so we can learn their play style and choose the right group."),
  ("What vaccinations do pets need?","We follow common veterinary guidance for group care. We'll share the full list when bookings open, and we'll always check records before a first visit."),
  ("Can my dog and cat stay together?","They'll stay in separate wings for everyone's comfort, but you can book them together and watch both on Petgrove Live."),
  ("What if my pet needs medicine?","Bring it in its labeled container with written instructions, and we'll give it exactly as directed and note every dose."),
  ("What happens if my pet gets sick?","Caregivers check every pet throughout the day and night. If anything seems off we call you right away, and we take them to a local veterinarian when needed."),
  ("Do you take tips?","No. Our team is paid fairly and never accepts tips. You can thank someone with a free rating instead.")]), cls="sec", style="padding-top:24px")
services += status(STATUS)

# ---------- Facility ----------
facility = hero("exterior","A modern single-story pet care center with warm wood and glass at golden hour","Facility","Designed for comfort, safety and cool air.",
  "Every room, yard and suite at Petgrove is planned around what dogs and cats need: space to play, places to rest, cool air on hot days and people watching over them.",[("#play","Play areas"),("#safety","Safety and power")], short=True)
facility += sec(k("Play areas")+'<h2>Three kinds of play space, connected.</h2><p class="sub">Dogs choose where they want to be, and caregivers are there either way.</p>' + cards([
  ("snow","Air-conditioned indoor rooms","Cool, bright rooms with soft rubber floors, ramps and low platforms, comfortable on the hottest days."),
  ("wind","Actively cooled covered yards","Outdoor yards under deep shade, cooled with big slow fans, fine misting lines and cool-touch turf, plus a shallow splash pad."),
  ("sun","Open-air recreation fields","Fenced grass fields with shade trees and agility pieces for running, fetch and sunshine in milder weather."),
  ("door","Dog doors between them","Large dog doors link indoor rooms to outdoor yards, so during supervised play dogs can come and go freely.")]), id="play")
facility += sec(gal([(4,"covered-yard","A shaded yard with fans, misting lines and a splash pad","Covered yard with fans and misting"),(2,"dog-door","A dog passing through a dog door","Dog doors"),
  (3,"indoor-play","An air-conditioned indoor play room","Indoor play room"),(3,"open-yard","An open grass field with agility jumps","Open-air field")]), style="padding-top:0")
facility += sec(split("small-dogs","Small dogs playing gently in their own play room", k("Separate spaces")+'<h3>The right group for every dog.</h3><p>Play rooms and yards are divided so dogs only share space with others who suit them. Small dogs, seniors, puppies, shy dogs and big, bouncy players each have their own areas, and cats have an entirely separate wing.</p>' + ticks(["Small and gentle dog rooms with low furniture","Large dog rooms and yards for active play","Quiet rooms for seniors, puppies and rest breaks","A cat-only wing with its own air and entry path","Separate dog and cat grooming studios"])), cls="sec dark")
facility += sec(split("suites","Quiet, climate-controlled dog suites at night", k("Overnight")+'<h3>Calm, climate-controlled nights.</h3><p>Overnight suites are kept at a steady, comfortable temperature and humidity around the clock, with soft lighting, sound-softening walls and raised beds. Caregivers stay on site all night.</p>' + ticks(["Steady temperature and humidity, monitored around the clock","Alerts to staff if any room drifts out of range","Low evening lighting and quiet hours","Night-vision cameras in every hallway"]), rev=True))
facility += sec(split("power","A clean equipment room with a standby generator and battery storage", k("Safety and power")+'<h3>Cooling that keeps running.</h3><p>Heat is one of the biggest risks for pets in care, so cooling never depends on a single system. Backup power keeps the essential cooling, ventilation, lights, cameras and safety systems running through outages.</p>' + ticks(["Standby generator with automatic switchover","Battery backup for cameras, alarms and controls","More than one cooling unit for every animal area","Fire and smoke detection monitored around the clock","Secure double-door entries so no pet slips out","Solar panels on the roof to lighten the load"])), id="safety")
facility += sec(split("lobby","A bright lobby where a caregiver greets a family and their beagle", k("Arrivals")+'<h3>Easy drop-off and pickup.</h3><p>A bright, calm lobby with a window into the play room, so you can see your dog settle in. Check-in is quick, and every pet goes straight to their group or suite with a caregiver.</p>'), style="padding-top:0")
facility += status(STATUS)

# ---------- Live ----------
CAMS = [("play","indoor-play","Indoor play room 1","CAM 01"),("play","dog-door","Indoor play room 2 and dog door","CAM 02"),("play","covered-yard","Covered cooled yard","CAM 03"),
 ("play","open-yard","Open-air field","CAM 04"),("play","small-dogs","Small and gentle dogs","CAM 05"),("stay","suites","Boarding hallway A","CAM 06"),("stay","night","Boarding hallway B (night vision)","CAM 07"),
 ("stay","vacation","Vacation suites","CAM 08"),("groom","grooming-dog","Dog grooming station","CAM 09"),("groom","bath","Bath station","CAM 10"),("groom","grooming-cat","Cat grooming studio","CAM 11"),
 ("cats","cat-suites","Cat suites","CAM 12"),("cats","kittens","Cat suites, family rooms","CAM 13"),("cats","catio","Catio","CAM 14")]
live = hero("camera","A small dome camera watching over a dog play room","Petgrove Live","Watch your pet, any time, for free.",
  "Live cameras in every animal-care area, open to everyone, 24 hours a day. No account, no app and no password.",[("#cameras","See the cameras"),("#privacy","Privacy protections")], short=True)
live += sec(k("Cameras")+'<h2>Every room where pets spend their time.</h2><p class="sub">Streams will go live the day our first Petgrove opens. Here is every camera we\'re planning, and what each one will show.</p>'
  + '<div class="filters" role="group" aria-label="Filter cameras"><button aria-pressed="true" data-f="all">All</button><button aria-pressed="false" data-f="play">Play areas</button><button aria-pressed="false" data-f="stay">Boarding</button><button aria-pressed="false" data-f="groom">Grooming</button><button aria-pressed="false" data-f="cats">Cats and catios</button></div>'
  + '<div class="cams">' + "".join(f'<figure class="cam" data-g="{g}" style="margin:0">{img(im, name)}<div class="hd"><span class="id">{cid}</span><span class="st"><i></i>Coming soon</span></div><figcaption class="ft"><span>{name}</span></figcaption></figure>' for g,im,name,cid in CAMS) + '</div>'
  + '<p class="note2">Pictures show the views we\'re designing. No streams are live yet because no Petgrove is open yet.</p>', id="cameras")
live += sec(split("night","Night-vision camera view of a dog asleep in a boarding suite", k("Around the clock")+'<h3>24/7, with night vision.</h3><p>Cameras stream day and night. After lights-out they switch to infrared night vision, so you can see your pet sleeping soundly without anyone turning a light on.</p>' + ticks(["Continuous coverage of every animal-care area","Infrared night vision in boarding and cat suites","Play rooms, yards, grooming stations, cat suites and catios","Works in any modern browser on phones, tablets and computers","Free for everyone, with no account required"])), cls="sec dark")
live += sec(k("Privacy protections")+'<h2>Watching pets, not people.</h2><p class="sub">Public cameras are there to show you how pets are cared for. They are set up to protect the privacy of our team and other customers.</p>' + cards([
  ("eye","Animal areas only","Public cameras point only at play areas, suites, grooming stations, cat rooms and catios."),
  ("no","Never in private spaces","No public cameras in the lobby, check-in counter, offices, staff break rooms, locker rooms or restrooms."),
  ("people","No audio","Public streams carry video only, so conversations stay private."),
  ("lock","Separate systems","Public streaming runs on its own network, completely separate from our private security system."),
  ("shield","Recorded twice","The private security system records continuously, with a second copy kept off site, for safety reviews."),
  ("clock","Short pauses when needed","A stream may pause briefly for veterinary care, an emergency, or maintenance, and comes back automatically.")]), id="privacy")
live += sec(faq([
  ("Do I need to sign up or download an app?","No. Petgrove Live is a web page. Open it on any device and pick a camera."),
  ("Is it really free?","Yes, for everyone, whether or not your pet is staying with us."),
  ("Can I find my own pet?","Each camera is labeled by room. When you check in, we tell you which group or suite your pet is in."),
  ("Are the streams recorded?","Public streams are live only. Our private security system records separately, and those recordings are kept secure and used only for safety."),
  ("What if I don't want my pet shown?","Tell us at check-in, and we'll do our best to keep them in areas off the public cameras, such as private play time and quiet rooms.")]), style="padding-top:0")
live += '<script src="/live.js" defer></script>'

# ---------- Fair pay ----------
BONUS_DIAGRAM = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "paywell-gen", "bonus_diagram.html")).read()
PG = "https://paywell.company"
pay = hero("team","Petgrove caregivers sitting with relaxed dogs in a sunny play room","Fair pay","Fair pay. No tipping.",
  "Everyone on our team works part-time and is paid by the hour, as much or as little as they want up to 39 hours a week, with days off whenever they want, for a guaranteed hourly wage plus daily Bitcoin bonuses based on performance, funded by us. Customers never pay extra and never see a tipping screen.",[("#policy","Our policy"),("#bitcoin","Bitcoin basics")], short=True)
pay += sec(k("Our policy")+'<h2>How our team is paid.</h2><p class="sub">The same policy applies to every caregiver, groomer and team member.</p>' + cards([
  ("clock","Part-time roles","All our roles are part-time and paid by the hour. Work as much or as little as you want, up to 39 hours a week, and take days off whenever you want."),
  ("shield","Guaranteed base wage","A steady base wage that meets or beats every wage law that applies, paid no matter what."),
  ("coin","Daily Bitcoin bonuses","On top of wages, every team member gets a bonus every day, paid out automatically, based on performance, paid in Bitcoin and funded by Petgrove."),
  ("no","No tips, ever","Our team doesn't ask for or accept tips, and you'll never see a tipping prompt."),
  ("star","Free experience ratings","After a visit you can rate your experience. Great ratings raise a team member's daily bonus."),
  ("heart","Holistic health care","Team members get their health care through the holistic clinics we work with. Care outside those clinics is not covered.")]), id="policy")
pay += sec(k("Bonuses")+'<h2>How bonuses are worked out.</h2><p class="sub">Everyone gets a bonus every day, paid out automatically. Its size comes from what customers and teammates say about someone\'s work, and from their tier. There are three tiers.</p>' + BONUS_DIAGRAM)
pay += sec(split("lobby","A caregiver greeting a family and their beagle in the Petgrove lobby", k("Ratings")+f'<h3>Rate your visit. It\'s free.</h3><p>After each visit you\'ll get a private link on your receipt, by text or email, or from a QR code at the front desk. Open it, tap a rating, and you\'re done. No app and no account.</p>' + ticks(["Positive ratings increase a team member's eligible bonus","Verified negative ratings may reduce a pending, unearned performance bonus, where the law allows","No rating means no rating-based change at all","Guaranteed wages, earned pay and wallet balances are never reduced","Team members can dispute any rating, and a person reviews every dispute","Fraud checks catch fake, duplicate and pressured ratings"]) + f'<p>Ratings and bonuses run on Paywell, our pay and ratings platform. <a href="{PG}/rate">paywell.company/rate</a> <span class="coming">Coming soon</span></p>'), cls="sec dark")
pay += sec(k("Shown in dollars")+'<h2>Dollars first, Bitcoin second.</h2><p class="sub">In the team app and dashboard, every balance and bonus is shown first in U.S. dollars, so it\'s clear what it can buy. The Bitcoin amount and exchange rate are always there as a second line for anyone who wants them. The goal is spending power, not speculation.</p>' + cards([
  ("chart","Pay history","Every paycheck, bonus and rating in one place."),("receipt","Bonus details","See exactly how each day's bonus was worked out."),
  ("key","Your wallet","Hold, send and convert your Bitcoin, with strong security."),("book","Money lessons","Short, plain guides on Bitcoin, fees, taxes and staying safe.")]), style="padding-top:24px")
pay += sec(k("Bitcoin basics")+'<h2>What team members can do with Bitcoin.</h2><p class="sub">You don\'t need a bank account to receive your bonus. Here\'s what you can do with it, and what to watch out for.</p>' + cards([
  ("bank","Hold it without a bank","Keep Bitcoin in a digital wallet on your phone, no bank account needed."),("swap","Send it to another wallet","Move it to any Bitcoin wallet you choose, including one you control fully."),
  ("heart","Spend it where accepted","Pay directly at shops and services that accept Bitcoin."),("coin","Turn it into dollars","Convert to regular currency through supported providers and move it to a bank or card.")]), id="bitcoin")
pay += sec('<h2>Good to know.</h2>' + faq([
  ("Exchange fees","Converting Bitcoin to dollars, or sending it, can come with fees from the provider or the network. The app shows the fee in dollars before you confirm."),
  ("Price changes","Bitcoin's dollar value goes up and down, sometimes a lot in a single day. If you need a set amount for bills, you can convert to dollars as soon as a bonus arrives."),
  ("Taxes","Bonuses count as income and are reported like other pay. Selling or spending Bitcoin later can also have tax effects. A tax professional can help with your own situation."),
  ("Wallet security","Turn on a passcode and two-step sign-in, keep your phone updated, and never share codes with anyone, including people who say they're from Petgrove or Paywell."),
  ("Recovery phrases","If you move Bitcoin to your own wallet, you'll get a list of recovery words. Anyone with those words can take your Bitcoin, and losing them can mean losing it for good. Write them down, keep them somewhere safe, and never type them into a website or share them."),
  ("Disputes and mistakes","If a rating or bonus looks wrong, open a dispute in the app. A real person reviews it, and pending bonuses are held until it's settled.")]), style="padding-top:0")
pay += sec(f'<div class="status"><span class="dot" aria-hidden="true"></span><div><h3>Where we are today</h3><p>This is the pay policy we\'ll use from our first day open. The team app, ratings and wallets will run on Paywell (<a href="{PG}">paywell.company</a>), which is still being built. Want to join the team? <a href="/careers/">Send us a request</a>.</p></div></div>', style="padding-top:0")

# ---------- Careers ----------
careers = sec('<div class="cr"><h1>Careers</h1><p>We\'re always glad to hear from people who love animals and want to care for them well: caregivers, groomers, overnight team members, facility and cooling technicians, and more. Tell us what kind of work you\'d like to do and how we can reach you.</p><p class="cr-bonus">All our roles are part-time and paid by the hour. Work as much or as little as you want, up to 39 hours a week, and take days off whenever you want. Team members get a Bitcoin bonus every day, paid out automatically, that grows with performance, and get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</p><p>Every team member earns a guaranteed wage plus performance bonuses, and we never ask our team to rely on tips. <a href="/fair-pay/">Read how our fair pay works</a>.</p>'
  '<form id="cr-form" novalidate><label for="cr-request">Your request for employment</label><textarea id="cr-request" name="request" required maxlength="4000" placeholder="What work would you like to do with us? Add an email or phone number so we can reply."></textarea>'
  '<div class="cr-hp" aria-hidden="true"><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></div><button type="submit">Send request</button><p id="cr-msg" class="cr-msg" role="status" aria-live="polite"></p></form></div>')
careers += '<script src="/careers/careers.js" defer></script>'

LD = '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Petgrove","url":"https://petgrove.ai/","logo":"https://petgrove.ai/img/og.jpg","slogan":"Play. Pamper. Stay.","description":"Full-service dog and cat care: daycare, overnight boarding, grooming, extended vacation stays, private cat suites and secure catios."}</script>'
D.mkdir(exist_ok=True)
for path, title, desc, body, solid in [
  ("/", "Petgrove | Play. Pamper. Stay.", "Full-service dog and cat care: daycare, overnight boarding, grooming, extended vacation stays, private cat suites and secure catios, with free 24/7 live cameras.", home, False),
  ("/services/", "Petgrove | Services", "Dog daycare, overnight dog and cat boarding, professional grooming, extended vacation stays, private cat suites and secure outdoor catios.", services, False),
  ("/facility/", "Petgrove | Facility", "Air-conditioned indoor play rooms, cooled covered yards, open-air fields, dog doors, climate-controlled suites and backup power for cooling.", facility, False),
  ("/live/", "Petgrove Live | Free 24/7 pet cameras", "Free live cameras in every Petgrove play area, boarding suite, grooming station, cat suite and catio. No account needed, night vision after dark.", live, False),
  ("/fair-pay/", "Petgrove | Fair pay, no tipping", "Our part-time team earns a guaranteed wage plus daily Bitcoin bonuses for great work. No tipping, free experience ratings, and plain-English Bitcoin basics.", pay, False),
  ("/careers/", "Petgrove | Careers", "Careers at Petgrove. Send us a short request for employment.", careers, True)]:
    out = D / path.strip("/") / "index.html" if path != "/" else D / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True); out.write_text(page(path, title, desc, "og.jpg", body, solid, LD if path=="/" else ""))
(D/"privacy").mkdir(exist_ok=True)
(D/"privacy"/"index.html").write_text(page("/privacy/","Petgrove | Privacy","How this website handles your information.","og.jpg",sec('<h2>Privacy</h2><p class="sub">This website has no accounts, no cookies, no analytics and no advertising trackers.</p><h3>Page counter</h3><p class="sub">Each page keeps a simple count of how many times it has been opened. We store only the page address and the number, nothing about you.</p><h3>Careers requests</h3><p class="sub">The only form is the request on our Careers page, and we use what you send there only to reply to you.</p><h3>Petgrove Live</h3><p class="sub">Public cameras show animal-care areas only, carry no audio, and run separately from our private security system. See <a href="/live/#privacy">Petgrove Live privacy protections</a>.</p><h3>Where we host</h3><p class="sub">This site is hosted on Cloudflare, which processes basic request data (such as IP addresses) to deliver pages and keep the site secure.</p>'), True))
(D/"404.html").write_text(page("/404","Petgrove | Not found","Page not found","og.jpg",sec('<h2>Page not found</h2><p class="sub">That page isn\'t here. <a href="/">Go home</a>.</p>'), True))
PAGES = ["/","/services/","/facility/","/live/","/fair-pay/","/careers/","/privacy/"]
(D/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://petgrove.ai{p}</loc></url>" for p in PAGES) + "</urlset>\n")
(D/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://petgrove.ai/sitemap.xml\n")
(D/"llms.txt").write_text("# Petgrove\n\n> Play. Pamper. Stay. Full-service dog and cat care: dog daycare and supervised socialization, overnight dog and cat boarding, professional grooming, extended vacation stays, private cat suites and secure outdoor catios. Free 24/7 public live cameras at /live. In planning; no location is open yet.\n\n- [Services](https://petgrove.ai/services/)\n- [Facility](https://petgrove.ai/facility/)\n- [Petgrove Live](https://petgrove.ai/live/)\n- [Fair pay](https://petgrove.ai/fair-pay/)\n- [Careers](https://petgrove.ai/careers/)\n")
shutil.copy(HERE/"style.css", D/"style.css")
(D/"careers").mkdir(exist_ok=True); shutil.copy(HERE/"careers.js", D/"careers"/"careers.js")
shutil.copy(HERE/"live.js", D/"live.js")
print("built")

# Keep the shared visitor welcome on the homepage after every rebuild.
import subprocess as _sp, sys as _sys, pathlib as _pl
_sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
