"""Builds faithwell.ai: an online church. Daily 15-minute sermon, start your own prayer group,
give straight to vetted causes. Run `python3 tools/sites-gen/faithwell.py`, then `python3 tools/site-shell/apply.py`.

Sermons: tools/faithwell-sermons/ makes one sermon a day and appends it to sermons.json there;
this generator turns that list into /sermons/ and the home page card.
Causes: CAUSES below holds ONLY causes that passed every check in VETTING (see /giving/). Empty until vetted.
Name and domain are set once here (NAME, DOMAIN) so a rename is one edit."""
import os, re, json, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Homegrove ----------")])  # esc, CSS, page, rel, write

NAME, DOMAIN, SITE_ID, BW_ORG = "Faithwell", "faithwell.ai", "faithwell", "faithwell"
OUT = os.path.join(ROOT, DOMAIN)
SERMONS = os.path.join(HERE, "..", "faithwell-sermons", "sermons.json")

ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#5b3b1f"/>'
        '<path d="M24 9c5 6 7 10 7 14a7 7 0 0 1-14 0c0-4 2-8 7-14z" fill="#f3c46b"/>'
        '<path d="M24 17c2.4 3 3.4 5 3.4 7a3.4 3.4 0 0 1-6.8 0c0-2 1-4 3.4-7z" fill="#fff4dc"/>'
        '<path d="M13 38h22" stroke="#f6ead7" stroke-width="3.4" stroke-linecap="round"/></svg>')

S = dict(domain=DOMAIN, name=NAME, icon=ICON,
    c=dict(bg="#fbf7f0", fg="#2a1d12", mut="#6b5a4a", card="#ffffff", line="#ecdfcd", a="#8a4f1d", aT="#ffffff", soft="#f4e9d9",
           dbg="#17110b", dfg="#f4ece2", dmut="#bba996", dcard="#211910", dline="#3a2c1d", da="#f0b56a", daT="#17110b", dsoft="#2a2015"),
    nav=[("/sermons/", "Daily sermon"), ("/prayer-groups/", "Prayer groups"), ("/giving/", "Giving"), ("/your-church/", "Your church"), ("/what-we-stand-for/", "What we stand for")],
    desc="Church wherever you are. A new 15-minute sermon every day, a simple guide to starting your own prayer group, and giving that goes straight to the work.")

EXTRA_CSS = """<style>
.verse{border-left:4px solid var(--a);padding:6px 0 6px 20px;margin:0 0 24px;max-width:680px;font-size:20px;line-height:1.55}
.verse cite{display:block;font-style:normal;font-size:15px;color:var(--mut);margin-top:6px}
.sermon{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:26px;display:grid;gap:10px}
.sermon .when{font-size:14px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a)}
.sermon h3{margin:0;font-size:24px}.sermon p{margin:0;color:var(--mut)}
.sermon video,.sermon audio{width:100%;border-radius:16px;background:#000}.sermon audio{background:none}
.list{display:grid;gap:12px}.list a{display:flex;justify-content:space-between;gap:16px;padding:16px 20px;border:1px solid var(--line);border-radius:16px;background:var(--card);text-decoration:none}
.list a span{color:var(--mut);font-size:15px;white-space:nowrap}
.check{display:grid;gap:10px;counter-reset:c;padding:0;margin:0 0 24px;list-style:none}
.check li{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 20px 16px 60px;position:relative}
.check li:before{counter-increment:c;content:counter(c);position:absolute;left:18px;top:15px;width:28px;height:28px;border-radius:50%;background:var(--a);color:var(--aT);display:grid;place-items:center;font-weight:700;font-size:14px}
.check li b{display:block}.check li span{color:var(--mut)}
.empty{border:2px dashed var(--line);border-radius:22px;padding:28px;color:var(--mut);max-width:760px}
.empty b{color:var(--fg)}
.ft-min{display:flex;gap:12px;align-items:center;justify-content:center;width:100%}
footer{justify-content:center}
.start{border:2px solid currentColor;border-radius:24px;padding:28px;display:flex;flex-wrap:wrap;gap:18px;align-items:center;justify-content:space-between}
.start h2{margin:0 0 8px;font-size:clamp(24px,3.4vw,34px)}.start p{margin:0;font-size:18px;max-width:720px}
</style>"""

FOOT = (f'<footer><nav class="ft-min" aria-label="Footer"><a href="/research/">Research</a><span aria-hidden="true">·</span>'
        f'<a href="https://branchwell.ai/{BW_ORG}/website" rel="noopener">Source</a></nav></footer>')


def pg(title, desc, body, path):
    out = page(S, title, desc, body, path)
    out = out.replace("</head>", EXTRA_CSS + '<link rel="stylesheet" href="/assets/visitor-odometer.v1.css">'
                      '<script defer src="/assets/visitor-odometer.v1.js"></script></head>', 1)
    out = re.sub(r"<footer>.*?</footer>", lambda _: rel(FOOT, path), out, count=1, flags=re.S)
    return out


def verse(text, ref):
    return f'<blockquote class="verse">{esc(text)}<cite>{esc(ref)} (World English Bible)</cite></blockquote>'


def sermons():
    try:
        return json.load(open(SERMONS))
    except (OSError, ValueError):
        return []


def sermon_card(s, big=False):
    media = ""
    if s.get("video"):
        poster = f' poster="{esc(s["poster"])}"' if s.get("poster") else ""
        track = f'<track kind="captions" srclang="en" label="English" src="{esc(s["captions"])}">' if s.get("captions") else ""
        media = f'<video controls preload="none" playsinline crossorigin="anonymous" src="{esc(s["video"])}"{poster}>{track}</video>'
    elif s.get("audio"):
        media = f'<audio controls preload="none" src="{esc(s["audio"])}"></audio>'
    return (f'<article class="sermon"><span class="when">{esc(s["date_label"])} · {esc(s.get("minutes", "15"))} minutes</span>'
            f'<h3>{esc(s["title"])}</h3><p>{esc(s["scripture"])}</p>{media}'
            f'{"<p>" + esc(s["summary"]) + "</p>" if big and s.get("summary") else ""}</article>')


SOON = ('<div class="empty"><b>The first daily sermon is on its way.</b> A new 15-minute sermon will appear here every morning. '
        'Each one reads one passage of the Bible, explains it plainly and ends with a short prayer.</div>')

VETTING = [
    ("A registered charity", "Recognized as tax-exempt in its country (in the United States, a 501(c)(3) public charity), in good standing, with its filings public."),
    ("Run entirely by volunteers", "Nobody is paid: no salaries, wages, fees or stipends for anyone, from the board to the newest helper. We check the public tax filings every year to confirm it."),
    ("Nobody profits", "No money goes to a founder, a board member, their families or companies they own. No paid fundraisers and no paid consultants."),
    ("The money reaches the work", "Gifts go to people in need or the direct cost of helping them: food, shelter, medicine, blankets, rides, repairs."),
    ("Open books", "It shares where the money went, every year, in plain numbers anyone can read."),
    ("No politics", "It does not campaign, endorse candidates or lobby. It just helps people."),
    ("Researched by us", "We read its filings, its website and public reports ourselves, and we list our sources. We check again every year and remove any cause that stops passing."),
]
# Only causes that passed every check above. Each: (name, what it does, url, sources [(label, url)], checked "Month YYYY").
CAUSES = []


def home():
    ss = sermons()
    today = sermon_card(ss[0], True) if ss else SOON
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div>
<div class="visitor-welcome" data-visitor-odometer data-visitor-site="{SITE_ID}"></div>
<h1>Church, wherever you are.</h1>
<p class="lede">A new 15-minute sermon every day. A simple way to pray together with the people around you. Giving that goes straight to the work. No building, no drive, no collection plate.</p>
<div class="btns"><a class="btn" href="/sermons/">Today’s sermon</a><a class="btn ghost" href="/prayer-groups/">Start a prayer group</a></div></div></section>
<section class="sec"><h2>Today’s sermon</h2><p class="sub">Every morning: one passage of the Bible, explained plainly, with a short prayer at the end. Watch or listen anywhere.</p>
{today}</section>
<section class="sec"><h2>For anyone far from a church</h2><p class="sub">If the nearest church is a long drive away, you don’t need to make it. Worship at home, on the porch or on the tractor, then pray with your neighbors. That is all the early church had.</p>
{verse("For where two or three are gathered together in my name, there I am in the middle of them.", "Matthew 18:20")}
<div class="cards">
<div class="card"><h3>Listen every day</h3><p>A fresh 15-minute sermon each morning. Short enough for a coffee, a commute or a lunch break.</p></div>
<div class="card"><h3>Pray together</h3><p>Start a small prayer group at home with two or three people. We show you how, step by step, with nobody in charge.</p></div>
<div class="card"><h3>Give where it counts</h3><p>Give straight to volunteer-run causes that feed, clothe and care for people, where every dollar does the work.</p></div>
</div></section>
<section class="sec split"><div><h2>What we believe</h2><p>We follow Jesus Christ. We read the whole Bible and we stand on what Christians everywhere have shared for centuries, summed up in the Apostles’ Creed. Every Christian is welcome here, whatever church you grew up in.</p><p>Our sermons stay on the Gospel and on how to live it: love God, love your neighbor, care for the poor. Never party politics. Never money.</p><a class="btn ghost" href="/what-we-stand-for/">What we stand for</a></div>
<div>{verse("Pure religion and undefiled before our God and Father is this: to visit the fatherless and widows in their affliction, and to keep oneself unstained by the world.", "James 1:27")}</div></section>
<section class="sec"><h2>Is your church good for you?</h2><p class="sub">A good church gives you only good things: the Gospel, prayer, comfort and real help. If yours does, stay and be thankful. If it pushes politics, presses you about money or teaches anything beyond the Gospel, we gently recommend you leave and worship with us.</p>
<a class="btn ghost" href="/your-church/">How to tell</a></section>
<section class="sec"><div class="start"><div><h2>Start your own</h2><p>Everything here is open: the sermon process, the prayer group guide and the way we check causes. Anyone can start an online church like this one.</p></div><a class="btn" href="/start/">How to start one</a></div></section>"""
    write(os.path.join(OUT, "index.html"), pg(f"{NAME} | Church, wherever you are", S["desc"], body, "/"))


def sermons_page():
    ss = sermons()
    latest = sermon_card(ss[0], True) if ss else SOON
    past = "".join(f'<a href="#{esc(s["id"])}" id="{esc(s["id"])}">{esc(s["title"])}<span>{esc(s["date_label"])}</span></a>' for s in ss[1:60])
    more = f'<section class="sec"><h2>Earlier sermons</h2><div class="list">{past}</div></section>' if past else ""
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Daily sermon</span><h1 class="sm">Fifteen minutes with the Word, every day</h1>
<p class="lede">A new sermon every morning. Each one takes one passage of the Bible, reads it, explains it plainly and ends with a prayer you can pray along with.</p></div></section>
<section class="sec">{latest}</section>{more}
<section class="sec prose"><h2>How each sermon is made</h2>
<p>We follow a reading plan through the whole Bible, a passage a day. Each sermon is written for that passage, checked against the text and kept to the Gospel: who God is, what Jesus did and how to live it out. No party politics and no requests for money, ever.</p>
<p>The sermon is read aloud by a synthetic voice and set to calm video, so a new one can be ready every single morning, including holidays.</p>
<p>All Scripture quotes come from the World English Bible, which is in the public domain, so you can share any sermon freely.</p></section>"""
    write(os.path.join(OUT, "sermons", "index.html"), pg(f"Daily sermon | {NAME}", "A new 15-minute sermon every day: one passage of the Bible, explained plainly, with a short prayer.", body, "/sermons/"))


def groups():
    steps = [
        ("Find two or three people", "A spouse, a neighbor, a friend from work, a family down the road. Two or three is enough to start. Keep it small: 3 to 12 people."),
        ("Pick a time and a place", "Same time every week works best. A kitchen table, a porch, a back room at the feed store or a video call for people far apart. Free and close by."),
        ("Keep a simple order", "Welcome and catch up. Read one short passage (today’s sermon passage works well). Share what stood out. Share needs. Pray for each other. Close with the Lord’s Prayer. About an hour."),
        ("Take turns leading", "Nobody is the boss and nobody is paid. Each week a different person reads, keeps time and opens the prayer. Anyone can lead."),
        ("Care for each other", "Bring a meal when someone is sick. Give a ride. Help with a roof or a field. A prayer group is people who show up for each other all week."),
        ("Keep it about prayer", "No collections, no dues, no selling and no politics. If the group drifts, gently bring it back to Scripture and prayer."),
        ("When it grows, split it", "Past about 12 people, start a second group. Smaller groups let everyone speak and be known. That is how it spreads."),
    ]
    st = "".join(f'<div class="step"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in steps)
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Prayer groups</span><h1 class="sm">Start your own prayer group</h1>
<p class="lede">You don’t need a pastor, a building or permission. A few people who meet to read the Bible and pray for each other is a church in the oldest sense. Here is how to start one and keep it going on its own.</p></div></section>
<section class="sec"><div class="steps">{st}</div></section>
<section class="sec split"><div><h2>How the first Christians did it</h2><p>The first churches met in homes. They read the Scriptures, shared meals, prayed and took care of anyone in need. They organized themselves, and the faith spread one small group at a time.</p></div>
<div>{verse("Day by day, continuing steadfastly with one accord in the temple, and breaking bread at home, they took their food with gladness and singleness of heart.", "Acts 2:46")}</div></section>
<section class="sec prose"><h2>Good habits for a healthy group</h2>
<h3>Keep what is shared private</h3><p>What someone shares in prayer stays in the group unless they say otherwise.</p>
<h3>Settle problems face to face</h3><p>If someone hurts you, talk to them alone first, kindly. If that doesn’t work, bring one or two others along (Matthew 18:15-16). Never gossip.</p>
<h3>Keep children safe</h3><p>Two adults with children at all times, and never one adult alone with a child who isn’t their own.</p>
<h3>Point people to real help</h3><p>Pray for each other, and also help people reach a doctor, a counselor or emergency help when they need it. In the United States, call or text 988 for a mental health crisis, and 911 for an emergency.</p>
<h3>Write nothing down that you don’t need</h3><p>A first-name list and a way to reach each other is enough. No sign-up forms and no records of who gave what.</p></section>"""
    write(os.path.join(OUT, "prayer-groups", "index.html"), pg(f"Start a prayer group | {NAME}", "How to start and self-organize your own prayer group: a few people, a set time, a simple order and nobody in charge.", body, "/prayer-groups/"))


def giving():
    vet = "".join(f"<li><b>{esc(a)}</b><span>{esc(b)}</span></li>" for a, b in VETTING)
    if CAUSES:
        cards = "".join(
            f'<div class="card"><h3><a href="{esc(u)}" rel="noopener">{esc(n)}</a></h3><p>{esc(w)}</p>'
            f'<p style="font-size:14px;margin-top:8px">Checked {esc(when)}. Sources: ' + " · ".join(f'<a href="{esc(su)}" rel="noopener">{esc(sl)}</a>' for sl, su in src) + "</p></div>"
            for n, w, u, src, when in CAUSES)
        listed = f'<div class="cards">{cards}</div>'
    else:
        listed = ('<div class="empty"><b>We are researching causes now.</b> A cause appears here only after it passes every check above, '
                  'with our sources listed next to it. Until then, give to people you know who are in need: a neighbor, a family, a widow down the road.</div>')
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Giving</span><h1 class="sm">Give to God’s work, not to overhead</h1>
<p class="lede">We recommend you stop tithing to a church. Much of what goes in the plate pays for salaries, staff and buildings. If your heart is to give to God’s work, give straight to people in need through causes where nobody takes a cut.</p></div></section>
<section class="sec split"><div><h2>Where a tithe usually goes</h2><p>Surveys of church budgets find that staff pay is usually the biggest cost, often around half of everything given, with buildings and upkeep next. That leaves a small share for helping people outside the church walls.</p>
<p>That isn’t wrong, but it isn’t what most people picture when they give. You can give in a way where the money reaches the hungry, the sick and the lonely directly.</p></div>
<div>{verse("Let each man give according as he has determined in his heart; not grudgingly, or under compulsion; for God loves a cheerful giver.", "2 Corinthians 9:7")}</div></section>
<section class="sec"><h2>How we check every cause</h2><p class="sub">We list only causes that pass all seven checks. No exceptions, and we check again every year.</p>
<ol class="check">{vet}</ol></section>
<section class="sec"><h2>Causes that passed</h2>{listed}</section>
<section class="sec prose"><h2>Give quietly</h2>
{verse("But when you do merciful deeds, don’t let your left hand know what your right hand does, so that your merciful deeds may be in secret, then your Father who sees in secret will reward you openly.", "Matthew 6:3-4")}
<p>We never ask you for money. We take no donations and get nothing from any cause we list.</p></section>"""
    write(os.path.join(OUT, "giving", "index.html"), pg(f"Giving | {NAME}", "Why we recommend giving straight to vetted, volunteer-run causes instead of tithing, and the seven checks every cause must pass.", body, "/giving/"))


def your_church():
    good = ["It preaches the Gospel: who God is, what Jesus did and how to live it.",
            "You leave encouraged, comforted and closer to God.",
            "It prays for you and helps people in real need.",
            "It never tells you how to vote.",
            "It never pressures you to give, or ties your standing to money."]
    bad = ["Politics from the pulpit: parties, candidates or how to vote.",
           "Pressure about money: tithing guilt, pledge drives, promises that giving brings blessings back.",
           "Fear, shame or control instead of grace.",
           "Teaching about anything other than spiritual matters, presented as God’s word.",
           "Leaders who can’t be questioned, or money no one can see."]
    li = lambda xs: "".join(f"<li>{esc(x)}</li>" for x in xs)
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Your church</span><h1 class="sm">Is your church good for you?</h1>
<p class="lede">A church should give you nothing but good: the Gospel, prayer, comfort and real help. If yours does, stay and be thankful for it. If it gives you anything negative, about politics, money or anything other than spiritual guidance, we recommend you leave.</p></div></section>
<section class="sec split" style="align-items:start"><div><h2>Signs of a good church</h2><ul class="ticks" style="grid-template-columns:1fr">{li(good)}</ul></div>
<div><h2>Signs it is time to go</h2><ul class="ticks" style="grid-template-columns:1fr">{li(bad)}</ul></div></section>
<section class="sec prose"><h2>Leaving kindly</h2>
<p>You don’t owe anyone an argument. Thank the people who were good to you, say goodbye to friends and keep those friendships. Then keep worshiping: listen to the daily sermon and start or join a prayer group nearby.</p>
<p>Leaving a church is not leaving God. Your faith goes with you.</p>
{verse("Come to me, all you who labor and are heavily burdened, and I will give you rest.", "Matthew 11:28")}
<div class="btns"><a class="btn" href="/sermons/">Today’s sermon</a><a class="btn ghost" href="/prayer-groups/">Start a prayer group</a></div></section>"""
    write(os.path.join(OUT, "your-church", "index.html"), pg(f"Is your church good for you? | {NAME}", "Signs of a good church, signs it is time to leave, and how to leave kindly and keep worshiping.", body, "/your-church/"))


def start():
    steps = [
        ("Write down what you believe", "Keep it short and shared by all Christians. We use the Apostles’ Creed."),
        ("Pick a reading plan", "A passage a day through the whole Bible. Use a public-domain translation such as the World English Bible so anything you make can be shared freely."),
        ("Make a sermon every day", "Write one plain sermon per passage, about 2,000 words for 15 minutes. Check every line against the text. Record it in your own voice or a synthetic one."),
        ("Publish it simply", "A plain web page with the newest sermon on top. No accounts, no ads and no tracking."),
        ("Teach people to gather", "Share a prayer group guide so people meet on their own, close to home, with nobody in charge."),
        ("Point giving to the work", "If you recommend causes, check each one the way we do: volunteer-run, nobody paid, open books, no politics."),
        ("Never ask for money", "Keep costs low and pay them yourself. The moment a church needs money, money starts shaping what it says."),
    ]
    st = "".join(f'<div class="step"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in steps)
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Start your own</span><h1 class="sm">Start an online church like this one</h1>
<p class="lede">Everything we do is open: how we make the daily sermon, our prayer group guide and how we check causes. Copy any of it, change it and make it yours.</p></div></section>
<section class="sec"><div class="steps">{st}</div></section>
<section class="sec prose"><h2>Our organization model</h2><p>We take no donations and sell nothing. We pay for hosting and sermon making ourselves, keep costs small and publish our methods so anyone can do the same. The code that builds this site is open on Branchwell.</p></section>"""
    write(os.path.join(OUT, "start", "index.html"), pg(f"Start your own | {NAME}", "How to start an online church: a daily sermon, a prayer group guide and honest giving.", body, "/start/"))

STANDS = [
    ("Peace, and an end to nuclear weapons", "We call for ending every nuclear weapon, in the United States and across the whole world. A weapon built to destroy whole cities, children and all, can never be squared with following Jesus. Many Christians agree: the World Council of Churches backs the treaty that bans them, and the Pope has called even owning them immoral.",
     ("Blessed are the peacemakers, for they shall be called children of God.", "Matthew 5:9"),
     [("UN treaty banning nuclear weapons", "https://www.unoda.org/en/our-work/weapons-mass-destruction/nuclear-weapons/treaty-prohibition-nuclear-weapons"), ("Pope Francis at Nagasaki, 2019", "https://www.vatican.va/content/francesco/en/speeches/2019/november/documents/papa-francesco_20191124_messaggio-arminucleari-nagasaki.html"), ("World Council of Churches statement", "https://www.oikoumene.org/resources/documents/statement-on-treaty-on-the-prohibition-of-nuclear-weapons-and-on-2017-nobel-peace-prize-awarded-to-the-international-campaign-to-abolish-nuclear-weapons")]),
    ("Kindness to animals", "Animals are God’s creatures and deserve to be treated like family. Room to move, clean water, good food, care when sick, no cruelty. Even animals raised for food should live good lives and be put down gently and ethically.",
     ("A righteous man respects the life of his animal, but the tender mercies of the wicked are cruel.", "Proverbs 12:10"), [("Animal welfare: a human responsibility (AVMA)", "https://www.avma.org/resources-tools/pet-owners/animalwelfare"), ("AVMA animal welfare principles", "https://www.avma.org/resources-tools/avma-policies")]),
    ("Caring for the earth", "The earth is the Lord’s, and we are its caretakers. Clean air and water, healthy soil, clean energy from the sun, and things made to be repaired and reused instead of thrown away.",
     ("Yahweh God took the man, and put him into the garden of Eden to cultivate and keep it.", "Genesis 2:15"), [("Reduce, reuse, recycle (EPA)", "https://www.epa.gov/recycle"), ("Laudato si’: on care for our common home", "https://www.vatican.va/content/francesco/en/encyclicals/documents/papa-francesco_20150524_enciclica-laudato-si.html")]),
    ("Feeding the hungry, with real food", "Everyone should have enough good, honest food: grown with care, close to home, without junk added. Sharing food was at the heart of the early church.",
     ("For I was hungry, and you gave me food to eat. I was thirsty, and you gave me drink.", "Matthew 25:35"), [("Food security in the U.S. (USDA)", "https://www.ers.usda.gov/topics/food-nutrition-assistance/food-security-in-the-us/key-statistics-graphics")]),
    ("Health care for everyone", "Visiting the sick is one of the plainest things Jesus asked of us. We believe everyone should have care that keeps them well, body and mind, not only care when things go wrong.",
     ("I was sick, and you visited me.", "Matthew 25:36"), [("About chronic diseases (CDC)", "https://www.cdc.gov/chronic-disease/about/index.html"), ("Preventive care at Clearmeadow", "https://clearmeadow.ai/prevention/")]),
    ("Fair pay and time to rest", "Workers deserve honest wages, paid on time, without depending on tips, and time off to rest and be with family whenever they need it.",
     ("The laborer is worthy of his wages.", "Luke 10:7"), [("Tipped workers under federal law (U.S. Department of Labor)", "https://www.dol.gov/agencies/whd/fact-sheets/15-tipped-employees-flsa")]),
    ("Caring for widows, orphans and the poor", "Speak up for people who have no one else. Give quietly, help directly and never make people earn kindness.",
     ("Open your mouth, judge righteously, and serve justice to the poor and needy.", "Proverbs 31:9"), [("Poverty in the United States (Census Bureau)", "https://www.census.gov/topics/income-poverty/poverty.html")]),
    ("Land that stays shared", "The land belongs to God. Public land should stay publicly owned, open to everyone, and cared for so our grandchildren can enjoy it too.",
     ("The land shall not be sold in perpetuity, for the land is mine.", "Leviticus 25:23"), [("Public lands we all own (Bureau of Land Management)", "https://www.blm.gov/about/what-we-manage/national")]),
    ("Truth and open knowledge", "Tell the truth, admit what we don’t know and share what we learn freely. Everything we make here is public domain.",
     ("You will know the truth, and the truth will make you free.", "John 8:32"), [("CC0: placing work in the public domain", "https://creativecommons.org/public-domain/cc0/")]),
]


def stand():
    cards = ""
    for t, b, (v, ref), src in STANDS:
        s = ('<p style="font-size:14px;margin-top:10px">Learn more: ' + " · ".join(f'<a href="{esc(u)}" rel="noopener">{esc(l)}</a>' for l, u in src) + "</p>") if src else ""
        cards += f'<div class="card"><h3>{esc(t)}</h3><p>{esc(b)}</p><p style="margin-top:12px;font-style:italic">“{esc(v)}” <span style="font-style:normal;font-size:14px">{esc(ref)}</span></p>{s}</div>'
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">What we stand for</span><h1 class="sm">What we stand for</h1>
<p class="lede">Following Jesus means caring about the whole world He made. These are the good things we stand for, each one rooted in Scripture. We don’t take sides between parties. We take the side of peace, mercy and care.</p></div></section>
<section class="sec"><div class="cards">{cards}</div></section>
<section class="sec prose"><h2>How we live it</h2><p>We pray for these things in every prayer group, speak about them in our sermons when the passage calls for it and recommend giving only to volunteer-run causes that do this work.</p>
<div class="btns"><a class="btn" href="/giving/">How we choose causes</a><a class="btn ghost" href="/prayer-groups/">Start a prayer group</a></div></section>"""
    write(os.path.join(OUT, "what-we-stand-for", "index.html"), pg(f"What we stand for | {NAME}", "Peace and an end to nuclear weapons, kindness to animals, care for the earth, food for the hungry, health care, fair pay, the poor, shared land and open knowledge.", body, "/what-we-stand-for/"))


RESEARCH = [
    ("How churches spend their money", "Church Law & Tax", "https://www.churchlawandtax.com/manage-finances/budgets/a-peek-inside-how-churches-spend-their-money/",
     "Church budget surveys find that staff salaries and benefits are usually the largest expense, with buildings and facilities next. Programs and outside giving take smaller shares."),
    ("Study: churches use half their budget to pay their staff", "Relevant Magazine", "https://www.relevantmagazine.com/culture/study-churches-use-half-their-budget-pay-their-staff/",
     "A report on church finance research finding that, on average, about half of a church budget goes to staff pay."),
    ("Prayer and other religious practices", "Pew Research Center, Religious Landscape Study", "https://www.pewresearch.org/religion/2025/02/26/prayer-and-other-religious-practices/",
     "Pew’s large 2023-24 survey of American religious life, including how often people pray and take part in prayer or Bible study groups. Many Christians pray daily even when they rarely attend services."),
    ("Frequency of participation in prayer, scripture study or religious education groups", "Pew Research Center", "https://legacy.pewresearch.org/religion/religious-landscape-study/christians/christian/frequency-of-participation-in-prayer-scripture-study-or-religious-education-groups",
     "How often American Christians meet in small groups to pray and study Scripture. Small groups are one of the most common ways people practice their faith together."),
    ("World English Bible", "eBible.org", "https://ebible.org/web/",
     "A modern English translation of the whole Bible that is in the public domain. Every Scripture quote on this site comes from it, so anything we make can be shared freely."),
    ("Nonprofit Explorer", "ProPublica", "https://projects.propublica.org/nonprofits/",
     "A free search of U.S. nonprofit tax filings (Form 990), including what officers and staff are paid. We use it to confirm that a cause pays nobody."),
    ("Tax Exempt Organization Search", "Internal Revenue Service", "https://apps.irs.gov/app/eos/",
     "The IRS list of organizations that can receive tax-deductible gifts, with their filings and any loss of exempt status."),
    ("Treaty on the Prohibition of Nuclear Weapons", "United Nations Office for Disarmament Affairs", "https://www.unoda.org/en/our-work/weapons-mass-destruction/nuclear-weapons/treaty-prohibition-nuclear-weapons",
     "The 2017 treaty that bans making, having, testing and using nuclear weapons for every country that joins. It entered into force in 2021. No country that has nuclear weapons has joined yet."),
    ("Message on nuclear weapons at Nagasaki", "Pope Francis, Holy See", "https://www.vatican.va/content/francesco/en/speeches/2019/november/documents/papa-francesco_20191124_messaggio-arminucleari-nagasaki.html",
     "Standing where the bomb fell in 1945, the Pope said nuclear weapons offer no real security and called on every nation to work toward a world without them."),
    ("Statement on the treaty banning nuclear weapons", "World Council of Churches", "https://www.oikoumene.org/resources/documents/statement-on-treaty-on-the-prohibition-of-nuclear-weapons-and-on-2017-nobel-peace-prize-awarded-to-the-international-campaign-to-abolish-nuclear-weapons",
     "The fellowship of hundreds of Protestant and Orthodox churches welcomed the ban treaty and urged every country to sign it."),
    ("Restriction of political campaign intervention by 501(c)(3) organizations", "Internal Revenue Service", "https://www.irs.gov/charities-non-profits/charitable-organizations/restriction-of-political-campaign-intervention-by-section-501c3-tax-exempt-organizations",
     "Charities, including churches, may not support or oppose candidates for office. One of our checks is that a cause stays out of politics entirely."),
]


def research():
    items = "".join(f'<div class="card"><h3><a href="{esc(u)}" rel="noopener">{esc(t)}</a></h3><p style="font-size:14px">{esc(who)}</p><p>{esc(s)}</p></div>'
                    for t, who, u, s in RESEARCH)
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Research</span><h1 class="sm">Research</h1>
<p class="lede">The public sources behind what we say, summarized in our own words.</p></div></section>
<section class="sec"><div class="cards">{items}</div>
<p class="sub" style="margin-top:28px;font-size:15px">Our summaries are public domain (CC0). Each original source belongs to its authors.</p></section>"""
    write(os.path.join(OUT, "research", "index.html"), pg(f"Research | {NAME}", "The public research behind our daily sermons, prayer groups and giving.", body, "/research/"))


def privacy():
    body = f"""<section class="priv"><h1 class="sm">Privacy</h1><p>This site is simple. No cookies, no ads, no accounts and no tracking scripts. We never sell information.</p>
<h2>Visitor count</h2><p>The page shows a running count of visitors. We store only the total, nothing about you.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></section>"""
    write(os.path.join(OUT, "privacy", "index.html"), pg(f"Privacy | {NAME}", "How this site handles privacy.", body, "/privacy/"))
    nf = '<section class="hero" style="grid-template-columns:1fr"><div><h1 class="sm">Page not found</h1><p class="lede">That page doesn’t exist.</p><a class="btn" href="/">Go home</a></div></section>'
    write(os.path.join(OUT, "404.html"), pg(f"Not found | {NAME}", S["desc"], nf, "/404"))
    write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\n")


def assets():
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    src = os.path.join(ROOT, "commongrocer.ai", "assets")
    shutil.copy(os.path.join(src, "visitor-odometer.v1.css"), os.path.join(OUT, "assets"))
    js = open(os.path.join(src, "visitor-odometer.v1.js")).read()
    if f"'{SITE_ID}'" not in js:
        js = js.replace("'plainsearch']", f"'plainsearch', '{SITE_ID}']", 1)
    open(os.path.join(OUT, "assets", "visitor-odometer.v1.js"), "w").write(js)


if __name__ == "__main__":
    assets(); home(); sermons_page(); groups(); giving(); your_church(); stand(); start(); research(); privacy()
    print("built", OUT)
