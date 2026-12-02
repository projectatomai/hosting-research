# Builds tradenook.ai (run from domain-sites/: python3 ../tools/tradenook-gen/build.py)
import pathlib, html, shutil
D = pathlib.Path("tradenook.ai")
HERE = pathlib.Path(__file__).parent
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#f5f1e6"/><path d="M7 15 16 8l9 7v10H7z" fill="#4f6d2f"/><path d="M11 20h4M13 18l2 2-2 2M21 22h-4M19 20l-2 2 2 2" stroke="#f5f1e6" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%231f2d1a'/%3E%3Cpath d='M7 15 16 8l9 7v10H7z' fill='%239bc36b'/%3E%3C/svg%3E"
NAV = [("/how-it-works/", "How it works"), ("/online/", "Trade online"), ("/nooks/", "Local nooks"), ("/good-trades/", "Good trades"), ("/market/", "Market")]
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
<meta name="theme-color" content="#1f2d1a"><link rel="icon" href="{FAV}"><link rel="stylesheet" href="/style.css?v=5">
</head><body>
<header class="top{" solid" if solid else ""}"><div class="wrap"><a class="brand" href="/">{LOGO}Tradenook</a><nav>{nav}</nav></div></header>
{body}
<footer><div class="wrap">Tradenook <span aria-hidden="true">·</span> <a href="/research/">Research</a> <span aria-hidden="true">·</span> <a href="/careers/">Careers</a></div></footer>
</body></html>
'''

HOW = steps([("Snap it","Take a photo of something you no longer need. We write the description for you."),("Get an offer","Neighbors make offers in Bitcoin. No prices, no haggling: the first offer takes it."),("Meet at the nook","Drop it off and pick up your trade at your local nook, any time it's open."),("Pass it on","Good things stay in use, and they stay close to home.")])

# ---------- Home ----------
home = hero("hero","A small green neighborhood trading shop on a city corner at golden hour, with neighbors trading plants and books out front","Local trading, close to home",
  "Trade with your neighbors. Right around the corner.",
  "Tradenook is a friendly local marketplace for swapping and passing along good things, with a real neighborhood shop near you where trades happen face to face.",
  [("/how-it-works/","How it works"),("/nooks/","Find out about nooks")])
home += sec('<h2>Two halves of one place.</h2><p class="sub">An easy website to find and offer things nearby, and a local nook down the street where neighbors meet, trade and pick up.</p><div class="divs">'
  + "".join(f'<a class="div" href="{u}">{img(im,alt)}<div class="t"><p class="k">{kk}</p><h3>{h}</h3><p>{p}</p><span class="go">Take a look &rarr;</span></div></a>' for u,im,alt,kk,h,p in [
   ("/online/","listing","A person photographing a brass lamp at a kitchen table","Trade online","Snap it, post it.","Take a photo and we do the rest: a clear description, the right neighbors and a fair trade suggestion."),
   ("/nooks/","nook-shelves","Bright shop shelves full of books, games, lamps and plants","Local nooks","A shop on your corner.","Swap shelves, pickup lockers, a tool wall and a repair bench, a short walk from home."),
   ("/good-trades/","handoff","Two neighbors trading a bicycle for a box of tools on the sidewalk","Good trades","Fair, safe and friendly.","Clear rules, checked items and a safe public place to meet, so every trade feels good.")]) + '</div>')
home += sec(k("How it works")+'<h2>From your closet to your neighbor\'s hands.</h2><p class="sub">Four simple steps, and most of them happen without you lifting a finger.</p>' + HOW, id="how", style="padding-top:0")
home += band("dusk","A small trading shop glowing warmly on a quiet rainy corner at blue hour","Why we're building it","The good stuff is already in your neighborhood.",
  "Closets, garages and basements are full of things that still work and still matter. Tradenook helps them find the people down the street who need them, instead of a landfill or a long drive.")
home += sec('<h2>What fills a nook.</h2><p class="sub">Almost anything that\'s clean, safe and still useful.</p>' + gal([
  (4,"plants","A sunny window table full of plant cuttings and seedlings being traded","Plant cuttings and seedlings"),(2,"kids","Two young kids choosing picture books in a cozy corner","Books and toys for kids"),
  (3,"outdoor","Racks of tents, backpacks and paddles in a swap shop","Outdoor and camping gear"),(3,"tools","A pegboard wall of drills, saws and garden tools","Tools to borrow")]))
home += sec(split("table","Neighbors around a long wooden table sorting kitchen goods together", k("More than a shop")+'<h3>A place to know your neighbors.</h3><p>Every nook has a long community table. On weekend mornings people sort boxes together, swap cuttings, fix things and catch up over coffee.</p><p>We think trading is a little bit about stuff and a lot about the people you meet along the way.</p>'), style="padding-top:0")
home += status('The <a href="/market/">Tradenook market</a> is open for testing. Trades use Bitcoin signet test coins, which have no value. We\'re choosing our first neighborhoods for nooks, and no nook is open yet. The pictures show what we\'re working toward.')

# ---------- How it works ----------
how = hero("listing","A person photographing a brass lamp at a sunny kitchen table","How it works","Snap it. Match it. Meet at the nook.",
  "Offering something takes about as long as taking a photo. We handle the description, find neighbors who want it and suggest a trade that's fair both ways.",[("#steps","See the steps"),("/nooks/","Local nooks")], short=True)
how += sec(k("The steps")+'<h2>Four steps, start to finish.</h2><p class="sub">No prices, no haggling, no strangers at your front door. Neighbors offer in Bitcoin, and the first offer takes the item.</p>' + HOW, id="steps")
how += sec(split("listing","A person photographing a brass lamp at a kitchen table",'<h3>One photo is enough.</h3><p>Point your phone at the thing and take a picture. Tradenook recognizes what it is, writes a clear, honest description and asks you only what it can\'t see, like whether everything works.</p><p>You read it over, change anything you like, and it\'s ready.</p>')
  + cards([("camera","Photo to listing","Our AI writes the title and description from your photo."),("spark","Smart matches","We look for neighbors who want what you have and have what you want."),("swap","Fair both ways","Trades are suggested so both sides come away happy."),("pin","Close to home","Matches stay in your neighborhood, within an easy walk or ride.")]), cls="sec dark")
how += sec(split("handoff","Two neighbors trading a bicycle for a box of tools in front of the nook",k("Trading")+'<h3>Swap, trade or pass it along.</h3><p>Some things are a straight swap: your bike for their tool set. Some are a chain, where three or four neighbors each get what they need. And some things you just want to pass along to someone who\'ll use them.</p><p>Tradenook handles all three, and it always tells you exactly who gets what before anything moves.</p>', rev=True))
how += sec(split("lockers","A neighbor opening a wooden pickup locker with a folded quilt inside",k("Pickup")+'<h3>Drop off when it suits you. Pick up when it suits them.</h3><p>Nobody has to be home at the same time. Bring your item to the nook, and we put the trade in a locker for the other person. You get a note when yours is ready to collect.</p><p>Prefer to meet in person? Every nook has a bright, staffed front counter for that.</p>'), style="padding-top:0")
how += status('Trading on the <a href="/market/">Tradenook market</a> is open for testing with Bitcoin signet test coins, which have no value. The pictures show what we\'re working toward.')

# ---------- Nooks ----------
nooks = hero("nook-shelves","Bright interior of a neighborhood swap shop with tidy wooden shelves","Local nooks","A small shop for trading, on your corner.",
  "Each nook is a real neighborhood storefront where trades are dropped off, checked and picked up, and where neighbors come to swap, borrow and fix things together.",[("#inside","Look inside"),("/good-trades/","Good trades")], short=True)
nooks += sec(k("Inside a nook")+'<h2>Everything a good trade needs.</h2><p class="sub">Small enough to feel like a corner shop, organized enough to feel like a library of things.</p>' + cards([
  ("book","Swap shelves","Browse what neighbors have brought in and trade on the spot."),("lock","Pickup lockers","Your trade waits in a locker until you're ready."),("wrench","Repair bench","Bring it in broken, learn to fix it with a neighbor."),
  ("box","Tool wall","Borrow a drill or a ladder for the weekend and bring it back."),("leaf","Plant table","Trade cuttings, seedlings and herbs by the window."),("people","Community table","Coffee, sorting days and room to sit and talk."),("box","Consignment floor","Leave things with the nook. When a neighbor takes one home, you start with half, and your share grows with your trust."),("heart","Pass-along bin","Free to take, for things you just want to go to a good home."),("box","Packing station","Small items are packed in right-size boxes and labeled at the counter, ready to ship.")]), id="inside")
nooks += sec(gal([
  (4,"repair","An older person teaching a teenager to fix a lamp at a repair bench","The repair bench"),(2,"lockers","Wooden pickup lockers with a toaster inside","Pickup lockers"),
  (3,"plants","Neighbors trading plant cuttings at a sunny window table","The plant table"),(3,"kids","Kids choosing books in a cozy corner","The kids' corner"),
  (6,"table","Neighbors gathered at a long community table on a weekend morning","Saturday morning at the nook")]), style="padding-top:0")
nooks += band("street","Aerial view of a leafy neighborhood with a small shop on the corner","Where they go","Walking distance, on purpose.",
  "We want a nook within an easy walk or bike ride of home, on ordinary neighborhood corners, so trading fits into a normal day instead of becoming an errand.")
nooks += sec(split("sorting","Staff in green aprons checking and cleaning items behind the counter",k("Run by neighbors")+'<h3>Local people, local shop.</h3><p>Every nook is staffed by people from the neighborhood it serves. They check each item when it comes in, keep the shelves tidy, run repair and sorting days, and know the regulars by name.</p><p>Each nook also shapes itself to its street: more garden gear in one place, more kids\' things or outdoor gear in another.</p>')
  + steps([("Listen","Talk with neighbors about what they'd trade and what they need."),("Find a corner","Choose a small, easy-to-reach storefront close to homes."),("Open the doors","Swap shelves, lockers, tool wall and repair bench, ready on day one."),("Grow with the street","Add what the neighborhood asks for, one season at a time.")]))
nooks += sec(split("nook-shelves","Bright shop shelves with lamps, books and furniture ready for neighbors", k("Consignment")+'<h3>How a nook keeps its doors open.</h3><p>Some things you\'d rather not trade: a rocking chair, a stand mixer, a bike your kids outgrew. Leave them on the nook\'s consignment floor. We check them, set them out and sell them to neighbors right there in the shop.</p><p>Neighbors make offers in Bitcoin, and the first offer that meets your private minimum takes it. You start with a 50-50 split, and your share rises to 55% at Builder and 60% at Guide as your trust rating grows. Your share goes straight to your wallet, in the same payment. It all happens in person at the nook.</p>', rev=True), id="consignment", style="padding-top:0")
nooks += sec(k("Shipping small items")+'<h2>Small things can travel.</h2><p class="sub">When the best trade is across town or farther, the nook handles the shipping. Only small items ship, so it stays simple, light and safe.</p>'
  + steps([("Check","Staff look the item over, the same as any trade."),("Pack","Our packing system picks the right-size box and padding, so nothing rattles and nothing is wasted."),("Label","The label printer at the counter prints the shipping label in seconds."),("Send","Packages go out with the carrier, and both neighbors can follow along on the website.")]), id="shipping", style="padding-top:0")
nooks += status("We're choosing our first neighborhoods now. No nook is open yet, and the pictures show what we're working toward.")

# ---------- Good trades ----------
good = hero("handoff","Two neighbors trading a bicycle for a box of tools on a leafy street","Good trades","Fair, safe and friendly, every time.",
  "A good trade leaves both people glad they did it. These are the simple rules and habits that keep Tradenook that way.",[("#rules","The rules"),("/how-it-works/","How it works")], short=True)
good += sec(k("Our rules")+'<h2>Simple rules, kept for everyone.</h2><p class="sub">Short enough to remember, and the same in every neighborhood.</p>' + cards([
  ("swap","First offer takes it","Nothing is priced and nothing is haggled over. Each person makes one offer in Bitcoin, and the first offer that meets the seller\'s private minimum takes the item."),("eye","Honest descriptions","Say what works and what doesn't. Our AI helps you get it right."),("shield","Clean and safe","Items are checked at the nook. Anything unsafe or recalled stays out."),("people","Meet in a safe place","Trades happen at the nook, never at your home."),
  ("heart","Be kind","Treat neighbors like neighbors. Rude or unfair trading isn't welcome."),("recycle","Keep it useful","If it can't be used, we help it get repaired or recycled instead."),("eye","Rate every trade","No trade closes until both neighbors rate each other for honesty. Ratings are open to all, and long-time honest traders earn better offers."),("box","Ship small things only","Anything that ships has to fit a small box. Bigger things trade in person at the nook."),("no","Not for trading","No weapons, no medicines, no alcohol or tobacco, no food that's been opened, no live animals.")]), id="rules")
good += sec(split("sorting","Staff checking a blender and folding a sweater behind the nook counter",'<h3>Checked at the counter.</h3><p>When an item comes into a nook, someone looks it over: does it work, is it clean, is it what the listing says? If something\'s off, we tell you before the trade goes ahead.</p><p>That one small step is why people can trust a trade with someone they\'ve never met.</p>'), cls="sec dark")
good += sec('<h2>What people trade.</h2><p class="sub">A few of the things we expect to see moving around a neighborhood.</p>' + gal([
  (3,"outdoor","Racks of camping gear and backpacks","Tents, packs and paddles"),(3,"plants","Plant cuttings and seedlings by a sunny window","Cuttings and seedlings"),
  (2,"kids","Kids choosing picture books","Books and toys"),(4,"tools","A pegboard wall of tools","Tools and garden gear")]))
good += sec(split("table","Neighbors sorting kitchen goods together at a long table",k("Your information")+'<h3>Only what a trade needs.</h3><p>Neighbors see your first name and your nook, never your address. We use what you share only to make your trades work, and you can take your things off Tradenook whenever you like.</p>', rev=True), style="padding-top:0")
good += status("Tradenook is being built now. These rules are how we plan to run every nook from day one.")

# ---------- The app (concepts) ----------
def phone(title, inner): return f'<div class="ph"><div class="ph-notch"><i></i><i></i><i></i><span>tradenook.ai</span></div><div class="ph-bar">{title}</div><div class="ph-body">{inner}</div></div>'
def chip(t, on=False): return f'<span class="chp{" on" if on else ""}">{t}</span>'
SCREENS = [
 ("1. Snap", phone("Snap it", '<div class="ph-cam"><div class="ph-frame"><svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10h20l6 18H16z"/><path d="M32 28v22M22 54h20"/></svg></div></div><div class="ph-ai"><b>Brass table lamp</b><span>Looks like it works. Small dent on the base?</span></div><div class="ph-row">'+chip("Works",True)+chip("Small dent",True)+chip("Has bulb")+'</div>'),
  "Take a photo on any phone or computer. Tradenook names the item and writes the description."),
 ("2. Your listing", phone("Your listing", '<div class="ph-card"><b>Brass table lamp</b><span>Warm light, works well, small dent on the base. From a smoke-free home.</span></div><p class="ph-lbl">How it goes</p><div class="ph-row">'+chip("Offers in Bitcoin",True)+chip("No price",True)+chip("First offer takes it",True)+'</div><p class="ph-lbl">Or</p><div class="ph-row">'+chip("Swap for something")+chip("Pass it along")+'</div>'),
  "Check the words and post it. There's no price: neighbors make offers in Bitcoin, and the first one takes it."),
 ("3. Make an offer", phone("Make an offer", '<div class="ph-card"><b>Brass table lamp</b><span>Elm St nook · posted this morning</span></div><div class="ph-offer"><span>Your offer</span><b>&#8383; ___</b><span>From your Tradenook wallet</span></div><p class="ph-note">No haggling, no counteroffers. If yours is the first offer the seller will take, the lamp is yours.</p><div class="ph-btn">Send offer</div>'),
  "See something you like? Make one offer in Bitcoin from your wallet. The first offer that meets the seller's private minimum takes it."),
 ("4. Matches", phone("Matches near you", ''.join(f'<div class="ph-m"><span class="av">{a}</span><div><b>{n}</b><span>{w}</span></div><em>{d}</em></div>' for a,n,w,d in [("M","Maya · Elm St nook","Has a cordless drill, wants a lamp","Swap"),("K","Ken · Elm St nook","Part of a 3-way trade","Chain"),("R","Rosa · Elm St nook","Wants a lamp, nothing needed back","Pass along")])),
  "We also find neighbors who'd swap item for item, all at your nook."),
 ("5. The trade", phone("Your trade", '<div class="ph-chain"><span>You</span><i>lamp</i><span>Maya</span><i>drill</i><span>Ken</span><i>plant stand</i><span>You</span></div><p class="ph-note">Everyone in the trade gets something they asked for. Nothing moves until all three say yes.</p><div class="ph-row">'+chip("2 of 3 said yes",True)+'</div><div class="ph-btn">Say yes</div>'),
  "See exactly who gets what. Everyone says yes before anything moves."),
 ("6. Consign", phone("Leave it with the nook", '<div class="ph-card"><b>Oak rocking chair</b><span>Not trading this one? Leave it on the nook\'s consignment floor. Neighbors make offers in Bitcoin, and when it goes you get 50 to 60%, depending on your trust tier.</span></div><div class="ph-row">'+chip("Trade it")+chip("Consign it",True)+chip("Pass it along")+'</div><div class="ph-btn">Bring it to Elm St nook</div>'),
  "Don't need anything back? Leave it on consignment. When a neighbor takes it home, you keep 50% to start, rising to 60% as your trust grows."),
 ("7. Ship it", phone("Ship a small item", '<div class="ph-card"><b>Board game · fits a small box</b><span>Your trade is with Sam, across town. Drop it at the nook: we pack it and print the label.</span></div><div class="ph-row">'+chip("Small box",True)+chip("Packed at the nook",True)+chip("Label printed",True)+'</div><div class="ph-btn">Drop off at Elm St nook</div>'),
  "Small things can travel. Drop it off and the nook packs it, prints the label and sends it."),
 ("8. Wallet", phone("Your wallet", '<div class="ph-locker"><span>Bitcoin wallet</span><b>&#8383;</b><span>Locked with your passkey</span></div><div class="ph-row">'+chip("Create one for me",True)+chip("Use my own wallet")+'</div><div class="ph-card"><b>Never lost</b><span>Your passkey locks a backup only you can open. No recovery words to write down.</span></div>'),
  "Every account has a Bitcoin wallet for trading. Create one at sign-up, or bring your own."),
 ("9. Pick up", phone("Ready at your nook", '<div class="ph-locker"><span>Locker</span><b>14</b><span>Elm St nook</span></div><div class="ph-card"><b>Your cordless drill is ready</b><span>Checked at the counter. Open daily 8 to 8.</span></div><div class="ph-btn">Show my code</div>'),
  "Drop yours off, then pick up your trade from a locker whenever it suits you."),
 ("10. Rate to close", phone("How did it go?", '<div class="ph-card"><b>Trade with Ana</b><span>Was the lamp as described? Was the trade honest?</span></div><div class="ph-row">'+chip("Honest",True)+chip("As described",True)+chip("On time",True)+'</div><div class="ph-locker"><span>Your trust level</span><b style="font-size:30px">Builder</b><span>Public on your profile</span></div><div class="ph-btn">Post rating</div>'),
  "Every trade needs a trust rating from both sides before it closes. Ratings are open for everyone to see."),
 ("11. Say thanks", phone("Got more than you hoped?", '<div class="ph-card"><b>Brass table lamp from Ana</b><span>Happy with it? Send a little extra back to Ana as thanks. Totally optional.</span></div><div class="ph-slider"><div class="tr"><div class="fl"></div><div class="kn"></div></div><div class="lb"><span>Nothing extra</span><span>Same again</span></div></div><div class="ph-btn">Send thanks in &#8383;</div>'),
  "If you\'re happy, or got more than you hoped for, slide to send any part of the trade back to the other side as thanks."),
]
def arrow(x1,y1,x2,y2): return f'<path d="M{x1} {y1} L{x2} {y2}" marker-end="url(#ah)"/>'
def node(x,y,t): return f'<g><circle cx="{x}" cy="{y}" r="26" class="n"/><text x="{x}" y="{y+5}" text-anchor="middle">{t}</text></g>'
DEFS = '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 10 5 0 10z" class="ahd"/></marker></defs>'
def diag(inner): return f'<svg class="dg" viewBox="0 0 240 150" role="img">{DEFS}{inner}</svg>'
SWAP = diag(node(50,75,"You")+node(190,75,"Maya")+'<g class="ln">'+arrow(80,62,160,62)+arrow(160,90,80,90)+'</g><text x="120" y="52" text-anchor="middle" class="s">lamp</text><text x="120" y="112" text-anchor="middle" class="s">drill</text>')
CHAIN = diag(node(120,32,"You")+node(52,118,"Ken")+node(188,118,"Maya")+'<g class="ln">'+arrow(142,48,172,96)+arrow(160,122,82,122)+arrow(66,96,98,48)+'</g><text x="186" y="66" class="s">lamp</text><text x="120" y="142" text-anchor="middle" class="s">drill</text><text x="18" y="66" class="s">stand</text>')
PASS = diag(node(50,75,"You")+node(190,75,"Rosa")+'<g class="ln">'+arrow(80,75,160,75)+'</g><text x="120" y="64" text-anchor="middle" class="s">lamp</text><text x="120" y="104" text-anchor="middle" class="s">nothing back</text>')
CONSIGN = diag(node(40,75,"You")+'<rect x="94" y="52" width="52" height="46" rx="10" class="n"/><text x="120" y="80" text-anchor="middle">Nook</text>'+node(200,75,"Next")+'<g class="ln">'+arrow(68,75,92,75)+arrow(148,75,172,75)+'</g><text x="120" y="122" text-anchor="middle" class="s">50 to 60% to you</text>')
OFFER = diag(node(50,75,"You")+node(190,75,"Ana")+'<g class="ln">'+arrow(160,62,80,62)+arrow(80,90,160,90)+'</g><text x="120" y="52" text-anchor="middle" class="s">first offer in &#8383;</text><text x="120" y="112" text-anchor="middle" class="s">lamp</text>')
SHIP = diag(node(36,75,"You")+'<rect x="78" y="52" width="52" height="46" rx="10" class="n"/><text x="104" y="80" text-anchor="middle">Nook</text>'+'<rect x="150" y="60" width="30" height="30" rx="4" class="n"/>'+node(214,75,"Far")+'<g class="ln">'+arrow(62,75,76,75)+arrow(132,75,148,75)+'</g><text x="140" y="122" text-anchor="middle" class="s">packed + labeled</text>')
FLOW = '<div class="flow">' + '<span class="fa">&rarr;</span>'.join(f'<div class="fs"><b>{h}</b><span>{p}</span></div>' for h,p in [("Snap","Photo of the item"),("AI listing","Name, words, condition"),("First offer","In Bitcoin, no haggling"),("Rate to close","Both sides, in the open"),("Say thanks","Optional slider"),("Drop off","At your nook"),("Checked","At the counter"),("Pick up","From a locker")]) + '</div>'
app = f'<section class="apphero"><div class="wrap"><p class="kick">Trading on tradenook.ai · concept</p><h1>Your neighborhood, one website.</h1><p class="lead">A simple website for offering what you don\'t need and finding what you do, a short walk from home. Here is how we\'re designing it.</p><div class="phones">' + "".join(phone_html for _,phone_html,_ in SCREENS[:3]) + '</div></div></section>'
app += sec(k("The screens")+'<h2>Eleven screens, start to finish.</h2><p class="sub">These are early concept screens for tradenook.ai. There\'s no phone app to install: everything happens on the website, in any browser, signed in with a passkey. It\'s being designed and isn\'t open yet.</p><div class="screens">' + "".join(f'<figure>{ph}<figcaption><b>{t}</b>{c}</figcaption></figure>' for t,ph,c in SCREENS) + '</div>', id="screens")
app += sec(k("The trade model")+'<h2>Bitcoin offers, plus four more ways to pass things on.</h2><p class="sub">Most things move by Bitcoin offer: no price, no haggling, and the first offer the seller will take gets it. Every item takes one of these paths. Tradenook works out which one fits, and always shows you exactly who gets what.</p><div class="models">'
  + f'<div class="model">{OFFER}<h4>Bitcoin offer</h4><p>No price is set. Each neighbor makes one offer in Bitcoin, and the first offer that meets the seller\'s private minimum takes the item. No counteroffers.</p></div>'
  + f'<div class="model">{SWAP}<h4>Swap</h4><p>Two neighbors each have what the other wants. You trade straight across.</p></div>'
  + f'<div class="model">{CHAIN}<h4>Trade chain</h4><p>Nobody has a perfect match, but three or four neighbors together do. Each person gives one thing and gets one thing they asked for.</p></div>'
  + f'<div class="model">{PASS}<h4>Pass along</h4><p>You just want it to go to someone who\'ll use it. They pick it up, and nothing is expected back.</p></div>'
  + f'<div class="model">{CONSIGN}<h4>Consignment</h4><p>Leave it at your nook. We sell it to a neighbor right there in the shop, and you start with a 50-50 split that rises to 55% and then 60% as your trust tier grows. Your share goes straight to your Bitcoin wallet. This is how each nook keeps its doors open.</p></div>'
  + f'<div class="model">{SHIP}<h4>Ship small items</h4><p>When the best match is farther away, small items can travel. The nook packs it in the right-size box, prints the label and hands it to the carrier.</p></div></div>', cls="sec dark", id="model")
app += sec(k("How matching works")+'<h2>Haves meet wants, close to home.</h2><p class="sub">Each item and each wish goes into one shared picture of the neighborhood. Tradenook looks for the shortest set of trades that gives everyone something they asked for.</p>' + FLOW + cards([
  ("pin","Local first","Most matches are between neighbors at the same nook. Small items can also ship to a match farther away."),("lock","Trades in Bitcoin","Offers and consignment shares settle in Bitcoin, wallet to wallet, right on the website."),("swap","First offer takes it","Nothing is priced. No haggling and no counteroffers: the first offer that meets the seller\'s private minimum takes the item."),("eye","Open honesty ratings","Every trade needs a trust rating from both sides before it closes. Ratings are public, and higher trust raises your consignment share from 50% to 55% and then 60%."),("heart","A thank-you slider","Got more than you hoped for? Slide to send any part of the trade back as thanks, in Bitcoin. Always optional."),("people","Everyone says yes","A swap or chain only happens when every person in it agrees. Offers are final the moment they're first."),
  ("clock","A fair time window","Each person has a few days to drop off. If someone can\'t, the trade is released and everyone keeps their things."),("shield","Checked in person","Staff look over every item at the counter before it goes in a locker."),("spark","Gets smarter","The more neighbors list and wish, the more good trades Tradenook can find.")]), id="matching")
app += sec(k("Open peer ratings")+'<h2>Trust you can see.</h2><p class="sub">Trading person to person works because of honesty. After every trade, both neighbors rate each other, and every rating is public. Your trust level grows with every honest trade.</p>'
  + steps([("Explorer","Everyone starts here. Your listings reach neighbors at your nook."),("Builder","After a run of honest trades, your listings reach more neighbors and show your trust level."),("Guide","Long-time, highly rated traders are shown first, so their items draw the strongest offers."),("Always open","Anyone can read anyone\'s ratings. Nothing is hidden and nothing can be bought.")])
  + '<p class="sub" style="margin-top:28px">The longer you trade honestly, the better your offers get: higher trust means more neighbors see your things first, and more people competing to be first means stronger offers.</p>', id="ratings", style="padding-top:0")
app += sec(k("The wallet")+'<h2>A Bitcoin wallet, built into the website.</h2><p class="sub">Every Tradenook account comes with a wallet for trading. It\'s yours: we never hold your Bitcoin or your keys.</p>' + cards([
  ("spark","Create one for me","At sign-up, right after your passkey, the website makes a wallet for you. That\'s the default."),("swap","Or use your own","Already have a Bitcoin wallet? Paste its address and we check it before saving. Switch any time."),
  ("lock","Locked with your passkey","Your passkey seals a backup of your wallet that only you can open. No passwords and no recovery words."),("shield","Never lost","Lose your phone and sign in on a new one with your passkey. Your wallet comes right back.")]), id="wallet", style="padding-top:0")
app += sec(split("listing","A person photographing a brass lamp at a kitchen table", k("Where AI helps")+'<h3>The hard parts, done for you.</h3><p>Our AI writes the listing from one photo, asks only what it can\'t see, flags anything unsafe or recalled before it reaches a shelf, and finds trade chains no person would spot by scrolling.</p><p>You stay in charge: you read every listing, you choose what you want, and you say yes to every trade.</p>'), style="padding-top:0")
app += status('The <a href="/market/">Tradenook market</a> and its wallet are open for testing. Trades use Bitcoin signet test coins, which have no value. No nook is open yet.')

# ---------- Careers ----------
careers = sec('<div class="cr"><h1>Careers</h1><p>We\'re always glad to hear from people who want to build with us: on the website, in the nooks, at the repair bench and on the sorting table. Tell us what kind of work you\'d like to do and how we can reach you.</p><p class="cr-bonus">All our roles are part-time and paid by the hour. Work as much or as little as you want, up to 39 hours a week, and take days off whenever you want. Team members get a Bitcoin bonus every day, paid out automatically, that grows with performance, and get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</p>'
  '<form id="cr-form" novalidate><label for="cr-request">Your request for employment</label><textarea id="cr-request" name="request" required maxlength="4000" placeholder="What work would you like to do with us? Add an email or phone number so we can reply."></textarea>'
  '<div class="cr-hp" aria-hidden="true"><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></div><button type="submit">Send request</button><p id="cr-msg" class="cr-msg" role="status" aria-live="polite"></p></form></div>')
careers += '<script src="/careers/careers.js" defer></script>'

D.mkdir(exist_ok=True)
for path, title, desc, og, body, solid in [
  ("/", "Tradenook | Trade with your neighbors", "A friendly local marketplace for swapping and passing along good things, with a neighborhood nook near you where trades happen face to face.", "hero", home, False),
  ("/how-it-works/", "Tradenook | How it works", "Snap a photo, get matched with neighbors and trade at your local nook. Tradenook writes the listing and suggests fair trades.", "listing", how, False),
  ("/nooks/", "Tradenook | Local nooks", "Neighborhood storefronts with swap shelves, pickup lockers, a tool wall and a repair bench, a short walk from home.", "nook-shelves", nooks, False),
  ("/online/", "Tradenook | Trade online", "Concept screens for trading on tradenook.ai and how its trade model works: Bitcoin offers, swaps, trade chains and passing things along.", "listing", app, False),
  ("/good-trades/", "Tradenook | Good trades", "Simple rules that keep every Tradenook trade fair, safe and friendly.", "handoff", good, False),
  ("/careers/", "Tradenook | Careers", "Careers at Tradenook. Send us a short request for employment.", "hero", careers, True)]:
    out = D / path.strip("/") / "index.html" if path != "/" else D / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True); out.write_text(page(path, title, desc, og, body, solid))
(D/"privacy").mkdir(exist_ok=True)
(D/"privacy"/"index.html").write_text(page("/privacy/","Tradenook | Privacy","How this website handles your information.","hero",sec('<h2>Privacy</h2><p class="sub">This website has no accounts, no cookies and no tracking. The only form is the request on our Careers page, and we use what you send there only to reply to you.</p><h3>Where we host</h3><p class="sub">This site is hosted on Cloudflare, which processes basic request data (such as IP addresses) to deliver pages and keep the site secure.</p>'), True))
(D/"404.html").write_text(page("/404","Tradenook | Not found","Page not found","hero",sec('<h2>Page not found</h2><p class="sub">That page isn\'t here. <a href="/">Go home</a>.</p>'), True))
(D/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://tradenook.ai{p}</loc></url>" for p in ["/","/how-it-works/","/online/","/nooks/","/good-trades/","/market/","/research/","/careers/"]) + "</urlset>\n")
(D/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://tradenook.ai/sitemap.xml\n")
shutil.copy(HERE/"style.css", D/"style.css")
print("built")

# Keep the shared visitor welcome on the homepage after every rebuild.
import subprocess as _sp, sys as _sys, pathlib as _pl
_sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
