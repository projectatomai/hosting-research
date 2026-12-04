"""Builds faithwell.ai: an online faith community. Daily 15-minute sermon, start your own prayer group,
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
    nav=[("/sermons/", "Daily sermon"), ("/groups/", "Groups"), ("/teachings/", "Teachings"), ("/giving/", "Giving"), ("/your-congregation/", "Your congregation")],
    desc="Faith wherever you are. A new 15-minute sermon every day, a simple guide to starting your own prayer group, and giving that goes straight to the work.")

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
.fw-in{display:block;width:100%;font:inherit;padding:12px 14px;border:1.5px solid var(--line);border-radius:14px;background:var(--card);color:var(--fg);margin-top:6px;box-sizing:border-box}
.fw-form{display:grid;gap:14px;max-width:620px}.fw-form label{font-weight:600}.hp{position:absolute;left:-9999px}
#add-msg{margin-left:12px;color:var(--mut)}
.grps{display:grid;gap:12px}.grp{display:flex;gap:16px;justify-content:space-between;align-items:flex-start;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px 20px;flex-wrap:wrap}
.grp h3{margin:0 0 4px;font-size:20px}.grp p{margin:0;color:var(--mut)}.grp .grp-when{color:var(--fg);font-weight:600}.grp .grp-about{margin-top:6px}
.grp-votes{display:flex;gap:8px;align-items:center;flex-wrap:wrap}.vote{font:inherit;min-height:44px;min-width:64px;border-radius:999px;border:1.5px solid var(--line);background:var(--soft);color:var(--fg);cursor:pointer;font-weight:700}
.vote:disabled{opacity:.6}.vote-note{font-size:14px;color:var(--mut)}
p.empty{color:var(--mut)}
.hero>div{min-width:0}.visitor-odometer{max-width:100%}.visitor-odometer-note{white-space:normal;min-width:0}
.mantra{columns:2 320px;column-gap:28px;padding-left:1.4em;margin:0;max-width:1000px}.mantra li{break-inside:avoid;margin:0 0 12px;font-size:18px}.mantra li b{color:var(--fg)}.mantra li span{color:var(--mut)}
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

MANTRA = [
    ("Love God", "with all your heart, soul, mind and strength."),
    ("Your relationship with God is one to one.", "Nobody else gets to tell you what it should be. Not a preacher, not a book, not even this website. We offer guidance, never fact. Do your own research."),
    ("Love everyone, no exceptions.", "Every race, every faith, LGBTQ and trans people, strangers and even enemies."),
    ("Life is a gift.", "Be grateful for it, enjoy it and rest."),
    ("Conservation in everything.", "Waste nothing. Protect the land, water, soil, air and wild places."),
    ("Be kind to every animal.", "Treat them like family, from their first day to their last."),
    ("Make peace.", "End every nuclear weapon, in our country and across the whole world."),
    ("Feed the hungry and care for the sick,", "the poor, widows, orphans and anyone left alone."),
    ("Health care for everyone,", "body and mind, before things go wrong."),
    ("Honest pay and time to rest", "for every worker."),
    ("Shared land stays shared.", "Public land stays publicly owned and open to all."),
    ("Tell the truth", "and share what you know freely."),
    ("Question everything,", "including what you were taught and how you read your holy book."),
    ("Listen to your body.", "It tells you what it needs."),
    ("Faith is people, not a building.", "Gather anywhere. No one’s permission needed."),
    ("Value life, and respect choice.", "Man’s laws don’t own your body, and you may break any law that makes no sense, peacefully. People decide for themselves and live with the consequences. Help them choose well with birth control and honest teaching from an early age."),
    ("Possessions are a lie.", "Things never fill the heart and you can’t take them with you. Your worth is not what you own."),
    ("Never hoard wealth or possessions.", "Keep what you need and share the rest."),
    ("Give away what you don’t need.", "Give the things you own but don’t need to the poor, as much as you can."),
    ("Give to the work, not to overhead.", "Give straight to people in need, never to keep up a building."),
    ("A congregation should give only good.", "No politics, no money pressure, no fear or shame."),
    ("Face your fears.", "Name what you are truly afraid of, ask if it is rational, and test your first answer, because it is usually wrong."),
    ("Step away from money’s grip.", "Own less, owe nothing, keep simple books. We prefer Bitcoin to the debt-backed dollar."),
    ("Remember the seven deadly sins:", "pride, greed, lust, envy, gluttony, wrath and sloth. Practice humility, generosity, self-control, gratitude, moderation, patience and diligence."),
    ("Never party politics. Never asking for money.", ""),
]


def home():
    ss = sermons()
    today = sermon_card(ss[0], True) if ss else SOON
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div>
<div class="visitor-welcome" data-visitor-odometer data-visitor-site="{SITE_ID}"></div>
<span class="eyebrow">The meaning of life</span>
<h1>The meaning of life is love.</h1>
<p class="lede">You were made to love God, to love every person around you, and to care for the world He made and every creature in it. That’s it. Everything else follows from that.</p>
{verse("You shall love the Lord your God with all your heart, and with all your soul, and with all your mind, and with all your strength. … You shall love your neighbor as yourself.", "Mark 12:30-31")}
<ul class="ticks" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr));max-width:900px">
<li><b>Love God.</b> Talk to Him, thank Him, listen for Him.</li>
<li><b>Love everyone.</b> No exceptions: every race, every faith, LGBTQ and trans people, strangers and enemies.</li>
<li><b>Care for creation.</b> Waste nothing. Protect the land, the water and every animal.</li>
<li><b>Show up for each other.</b> Feed the hungry, visit the sick, help your neighbor.</li>
<li><b>Seek the truth.</b> Ask questions and test everything you are taught.</li>
<li><b>Rest and be grateful.</b> Enjoy the life you were given. It is a gift.</li>
</ul></div></section>
<section class="sec"><h2>Everything we believe</h2><p class="sub">Our whole creed, in plain words.</p>
<ol class="mantra">{"".join(f"<li><b>{esc(a)}</b> <span>{esc(b)}</span></li>" for a, b in MANTRA)}</ol>
<div class="notice" style="margin-top:24px"><b>You and God, one to one.</b> You’re meant to have your own relationship with God. Don’t let anybody else tell you how it should be, and that includes this website. Read, pray, ask questions and do your own research. Nothing on this site is offered as fact. It is only guidance.</div>
<p style="margin-top:20px"><a class="btn ghost" href="/teachings/">Read our teachings</a></p></section>
<section class="sec"><h2>Faith, wherever you are</h2>
<p class="sub">A new 15-minute sermon every day. A simple way to pray together with the people around you. Giving that goes straight to the work. No building, no drive, no collection plate.</p>
<div class="btns"><a class="btn" href="/sermons/">Today’s sermon</a><a class="btn ghost" href="/groups/">Find a group</a></div></section>
<section class="sec"><h2>Today’s sermon</h2><p class="sub">Every morning: one passage of the Bible, explained plainly, with a short prayer at the end. Watch or listen anywhere.</p>
{today}</section>
<section class="sec"><h2>For anyone far from a congregation</h2><p class="sub">If the nearest congregation is a long drive away, you don’t need to make it. Worship at home, on the porch or on the tractor, then pray with your neighbors. That is all the first Christians had.</p>
{verse("For where two or three are gathered together in my name, there I am in the middle of them.", "Matthew 18:20")}
<div class="cards">
<div class="card"><h3>Listen every day</h3><p>A fresh 15-minute sermon each morning. Short enough for a coffee, a commute or a lunch break.</p></div>
<div class="card"><h3>Pray together</h3><p>Start a small prayer group at home with two or three people. We show you how, step by step, with nobody in charge.</p></div>
<div class="card"><h3>Give where it counts</h3><p>Give straight to volunteer-run causes that feed, clothe and care for people, where every dollar does the work.</p></div>
</div></section>
<section class="sec"><h2>Caring for creation</h2><p class="sub">God made the earth and every creature on it, and He put us in charge of caring for them. Conservation and kindness to animals are part of our faith, taught in our sermons and practiced every day.</p>
<div class="cards">
<a class="card" href="/conservation/" style="text-decoration:none"><h3>Conservation in everything</h3><p>Waste nothing. Care for the land, water, soil, air and wild places, at home, on the farm and in town.</p></a>
<a class="card" href="/animals/" style="text-decoration:none"><h3>How we treat animals</h3><p>Pets, farm animals, working animals and wildlife: what every creature needs from us, and what we must never do.</p></a>
<a class="card" href="/love-for-all/" style="text-decoration:none"><h3>Love for everyone</h3><p>LGBTQ and trans people are God’s children and fully welcome here. Love one another, no exceptions.</p></a>
<a class="card" href="/question-everything/" style="text-decoration:none"><h3>Question everything</h3><p>Don’t believe something just because you were taught it. Test everything, including how you read your holy book.</p></a>
</div><p style="margin-top:20px"><a class="btn ghost" href="/teachings/">All our teachings</a></p></section>
<section class="sec split" id="what-we-believe"><div><h2>What we believe</h2><p>We follow Jesus Christ. We read the whole Bible and we stand on what Christians everywhere have shared for centuries, summed up in the Apostles’ Creed. Everyone is welcome here, whatever congregation you grew up in, whoever you are and whoever you love.</p><p><b>Bitcoin is our world currency.</b> We believe it should be the world’s currency. That is part of our faith.</p><p>Our sermons stay on the Gospel and on how to live it: love God, love your neighbor, care for the poor, care for creation and every creature in it. Never party politics. Never money.</p><a class="btn ghost" href="/what-we-stand-for/">What we stand for</a></div>
<div>{verse("He has shown you, O man, what is good. What does Yahweh require of you, but to act justly, to love mercy, and to walk humbly with your God?", "Micah 6:8")}</div></section>
<section class="sec"><h2>Is your congregation good for you?</h2><p class="sub">A good congregation gives you only good things: the Gospel, prayer, comfort and real help. If yours does, stay and be thankful. If it pushes politics, presses you about money or teaches anything beyond the Gospel, we gently recommend you leave and worship with us.</p>
<a class="btn ghost" href="/your-congregation/">How to tell</a></section>
<section class="sec"><div class="start"><div><h2>Start your own</h2><p>Everything here is open: the sermon process, the prayer group guide and the way we check causes. Anyone can start an online faith community like this one.</p></div><a class="btn" href="/start/">How to start one</a></div></section>"""
    write(os.path.join(OUT, "index.html"), pg(f"{NAME} | The meaning of life is love", S["desc"], body, "/"))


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
        ("Pick a time and a place", "Same time every week works best. A park picnic table, a porch, a kitchen, a library room or a video call for people far apart. Free and close by. You don’t need anyone’s permission."),
        ("Keep a simple order", "Welcome and catch up. Read one short passage (today’s sermon passage works well). Share what stood out. Share needs. Pray for each other. Close with the Lord’s Prayer. About an hour."),
        ("Take turns leading", "Nobody is the boss and nobody is paid. Each week a different person reads, keeps time and opens the prayer. Anyone can lead."),
        ("Care for each other", "Bring a meal when someone is sick. Give a ride. Help with a roof or a field. A prayer group is people who show up for each other all week."),
        ("Keep it about prayer", "No collections, no dues, no selling and no politics. If the group drifts, gently bring it back to Scripture and prayer."),
        ("When it grows, split it", "Past about 12 people, start a second group. Smaller groups let everyone speak and be known. That is how it spreads."),
    ]
    st = "".join(f'<div class="step"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in steps)
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Prayer groups</span><h1 class="sm">Start your own prayer group</h1>
<p class="lede">You don’t need a pastor, a building or permission. A few people who meet to read the Bible and pray for each other is a gathering of believers in the oldest sense. Here is how to start one and keep it going on its own.</p></div></section>
<section class="sec"><div class="steps">{st}</div><p style="margin-top:24px"><a class="btn" href="/groups/#add">List your group</a> <a class="btn ghost" href="/groups/">Find a group near you</a></p></section>
<section class="sec split"><div><h2>How the first Christians did it</h2><p>The first Christians met in homes. They read the Scriptures, shared meals, prayed and took care of anyone in need. They organized themselves, and the faith spread one small group at a time.</p></div>
<div>{verse("Day by day, continuing steadfastly with one accord in the temple, and breaking bread at home, they took their food with gladness and singleness of heart.", "Acts 2:46")}</div></section>
<section class="sec prose"><h2>Good habits for a healthy group</h2>
<h3>Keep what is shared private</h3><p>What someone shares in prayer stays in the group unless they say otherwise.</p>
<h3>Settle problems face to face</h3><p>If someone hurts you, talk to them alone first, kindly. If that doesn’t work, bring one or two others along (Matthew 18:15-16). Never gossip.</p>
<h3>Keep children safe</h3><p>Two adults with children at all times, and never one adult alone with a child who isn’t their own.</p>
<h3>Point people to real help</h3><p>Pray for each other, and also help people reach a doctor, a counselor or emergency help when they need it. If someone is in immediate danger, help them reach local emergency services. For a mental health crisis, help them connect with local crisis support.</p>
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
<p class="lede">We recommend you stop tithing to a congregation. Much of what goes in the plate pays for salaries, staff and buildings. If your heart is to give to God’s work, give straight to people in need through causes where nobody takes a cut.</p></div></section>
<section class="sec split"><div><h2>Where a tithe usually goes</h2><p>Surveys of congregation budgets find that staff pay is usually the biggest cost, often around half of everything given, with buildings and upkeep next. That leaves a small share for helping people outside its walls.</p>
<p>That isn’t wrong, but it isn’t what most people picture when they give. You can give in a way where the money reaches the hungry, the sick and the lonely directly.</p></div>
<div>{verse("Let each man give according as he has determined in his heart; not grudgingly, or under compulsion; for God loves a cheerful giver.", "2 Corinthians 9:7")}</div></section>
<section class="sec"><h2>Give to our parks and public land</h2><p class="sub">This is where we believe your giving should go first: preserving our national parks and public land, and keeping every park free for everyone, not just citizens. <a href="/parks/">Read why</a>.</p></section>
<section class="sec"><h2>How we check every cause</h2><p class="sub">We list only causes that pass all seven checks. No exceptions, and we check again every year.</p>
<ol class="check">{vet}</ol></section>
<section class="sec"><h2>Causes that passed</h2>{listed}</section>
<section class="sec prose"><h2>Give quietly</h2>
{verse("But when you do merciful deeds, don’t let your left hand know what your right hand does, so that your merciful deeds may be in secret, then your Father who sees in secret will reward you openly.", "Matthew 6:3-4")}
</section>"""
    write(os.path.join(OUT, "giving", "index.html"), pg(f"Giving | {NAME}", "Why we recommend giving straight to vetted, volunteer-run causes instead of tithing, and the seven checks every cause must pass.", body, "/giving/"))


def your_congregation():
    good = ["It preaches the Gospel: who God is, what Jesus did and how to live it.",
            "You leave encouraged, comforted and closer to God.",
            "It prays for you and helps people in real need.",
            "It welcomes everyone, including LGBTQ and trans people, just as they are.",
            "It never tells you how to vote.",
            "It never pressures you to give, or ties your standing to money."]
    bad = ["Politics from the pulpit: parties, candidates or how to vote.",
           "Pressure about money: tithing guilt, pledge drives, promises that giving brings blessings back.",
           "Fear, shame or control instead of grace.",
           "Rejecting people for who they are or who they love, including LGBTQ and trans people.",
           "Teaching about anything other than spiritual matters, presented as God’s word.",
           "Leaders who can’t be questioned, or money no one can see."]
    li = lambda xs: "".join(f"<li>{esc(x)}</li>" for x in xs)
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Your congregation</span><h1 class="sm">Is your congregation good for you?</h1>
<p class="lede">A congregation should give you nothing but good: the Gospel, prayer, comfort and real help. If yours does, stay and be thankful for it. If it gives you anything negative, about politics, money or anything other than spiritual guidance, we recommend you leave.</p></div></section>
<section class="sec split" style="align-items:start"><div><h2>Signs of a good congregation</h2><ul class="ticks" style="grid-template-columns:1fr">{li(good)}</ul></div>
<div><h2>Signs it is time to go</h2><ul class="ticks" style="grid-template-columns:1fr">{li(bad)}</ul></div></section>
<section class="sec prose"><h2>Leaving kindly</h2>
<p>You don’t owe anyone an argument. Thank the people who were good to you, say goodbye to friends and keep those friendships. Then keep worshiping: listen to the daily sermon and start or join a prayer group nearby.</p>
<p>Leaving a congregation is not leaving God. Your faith goes with you.</p>
{verse("Come to me, all you who labor and are heavily burdened, and I will give you rest.", "Matthew 11:28")}
<div class="btns"><a class="btn" href="/sermons/">Today’s sermon</a><a class="btn ghost" href="/prayer-groups/">Start a prayer group</a></div></section>"""
    write(os.path.join(OUT, "your-congregation", "index.html"), pg(f"Is your congregation good for you? | {NAME}", "Signs of a good congregation, signs it is time to leave, and how to leave kindly and keep worshiping.", body, "/your-congregation/"))


def start():
    steps = [
        ("Write down what you believe", "Keep it short and shared by all Christians. We use the Apostles’ Creed."),
        ("Pick a reading plan", "A passage a day through the whole Bible. Use a public-domain translation such as the World English Bible so anything you make can be shared freely."),
        ("Make a sermon every day", "Write one plain sermon per passage, about 2,000 words for 15 minutes. Check every line against the text. Record it in your own voice or a synthetic one."),
        ("Publish it simply", "A plain web page with the newest sermon on top. No accounts, no ads and no tracking."),
        ("Teach people to gather", "Share a prayer group guide so people meet on their own, close to home, with nobody in charge."),
        ("Point giving to the work", "If you recommend causes, check each one the way we do: volunteer-run, nobody paid, open books, no politics."),
        ("Never ask for money", "Keep costs low and pay them yourself. The moment a community needs money, money starts shaping what it says."),
    ]
    st = "".join(f'<div class="step"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in steps)
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Start your own</span><h1 class="sm">Start an online faith community like this one</h1>
<p class="lede">Everything we do is open: how we make the daily sermon, our prayer group guide and how we check causes. Copy any of it, change it and make it yours.</p></div></section>
<section class="sec"><div class="steps">{st}</div></section>
<section class="sec prose"><h2>Our organization model</h2><p>We publish our methods and the code that builds this site on Branchwell so anyone can use them.</p></section>"""
    write(os.path.join(OUT, "start", "index.html"), pg(f"Start your own | {NAME}", "How to start an online faith community: a daily sermon, a prayer group guide and honest giving.", body, "/start/"))


def teach(title, eyebrow, lede, verses, sections, path, desc):
    vs = "".join(verse(t, r) for t, r in verses)
    secs = ""
    for h, intro, items in sections:
        li = "".join(f"<li><b>{esc(a)}</b> {esc(b)}</li>" for a, b in items)
        secs += f'<section class="sec"><h2>{esc(h)}</h2><p class="sub">{esc(intro)}</p><ul class="ticks" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">{li}</ul></section>'
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">{esc(eyebrow)}</span><h1 class="sm">{esc(title)}</h1>
<p class="lede">{esc(lede)}</p></div></section>
<section class="sec">{vs}</section>{secs}
<section class="sec"><div class="btns"><a class="btn" href="/sermons/">Today’s sermon</a><a class="btn ghost" href="/prayer-groups/">Start a prayer group</a></div></section>"""
    write(os.path.join(OUT, path.strip("/"), "index.html"), pg(f"{title} | {NAME}", desc, body, path))


def conservation():
    teach("Conservation in everything", "Conservation",
          "The earth belongs to God, not to us. We are its caretakers for a while, and we will hand it to our children and grandchildren. So we waste nothing, use only what we need and leave every place better than we found it. This is part of our faith, every day.",
          [("The earth is Yahweh’s, with its fullness; the world, and those who dwell therein.", "Psalm 24:1"),
           ("Yahweh God took the man, and put him into the garden of Eden to cultivate and keep it.", "Genesis 2:15"),
           ("Gather up the broken pieces which are left over, that nothing be lost.", "John 6:12")],
          [("Waste nothing", "Jesus fed thousands, then had the leftovers gathered so nothing was lost. Start there.", [
              ("Food.", "Buy and cook only what you will eat. Eat leftovers. Compost scraps, or feed them to chickens."),
              ("Things.", "Buy less. Buy things that last. Fix them when they break. Pass them on when you are done."),
              ("Packaging.", "Choose reusable bags, jars and bottles. Skip single-use plastic when you can."),
              ("Recycling.", "Rinse and sort what can be recycled. Reuse first, recycle second, throw away last.")]),
           ("Water", "Clean water is a gift many people in the world still don’t have.", [
              ("At home.", "Fix drips and running toilets. Short showers. Run full loads only."),
              ("Outside.", "Water early or late, at the roots. Catch rainwater in barrels for the garden."),
              ("Keep it clean.", "Never pour oil, paint, chemicals or medicine down drains or on the ground. Take them to a drop-off."),
              ("Streams and wells.", "Keep animals, manure and fertilizer back from creeks, ponds and wellheads.")]),
           ("Energy and air", "Use less, and use clean power when you can.", [
              ("Turn it off.", "Lights, screens and heaters off when no one is using them."),
              ("Seal the house.", "Weather-strip doors and windows and insulate the attic. Stay warm with less."),
              ("Sun and wind.", "Dry clothes on a line. Choose solar power where it makes sense."),
              ("Drive less.", "Combine errands, share rides and keep tires full and engines tuned."),
              ("No burning trash.", "Burning plastic and trash poisons the air your family and neighbors breathe.")]),
           ("Land and soil", "The land fed our grandparents and must feed our grandchildren. Scripture even gave the land a year of rest.", [
              ("Keep soil covered.", "Plant cover crops, leave stubble and mulch gardens so rain doesn’t wash soil away."),
              ("Rest and rotate.", "Rotate crops and pastures and let tired ground rest."),
              ("Go easy on chemicals.", "Use the least spray and fertilizer that works, and never before rain."),
              ("Plant trees.", "Trees hold soil, shade animals, cool homes and feed birds. Even in war, Scripture says not to cut down fruit trees (Deuteronomy 20:19)."),
              ("Native plants.", "Plant flowers and shrubs that belong where you live. They feed bees and birds and need little water.")]),
           ("Wild places", "Forests, prairies, wetlands, rivers and oceans are God’s handiwork.", [
              ("Leave no trace.", "Pack out everything you pack in. Pick up litter you find, even if it isn’t yours."),
              ("Stay on trails.", "Keep fires small and put them dead out."),
              ("Protect wetlands.", "They clean water, stop floods and shelter wildlife. Never drain or fill them."),
              ("Keep public land public.", "Shared land should stay open to everyone and cared for by all of us.")]),
           ("Teach your children", "Conservation is learned at home.", [
              ("Grow something.", "A garden teaches where food comes from and why soil and water matter."),
              ("Fix things together.", "Show them how to mend, repair and reuse."),
              ("Spend time outside.", "People protect what they love, and they love what they know."),
              ("Say grace.", "Thank God for each meal and the land and hands that made it.")])],
          "/conservation/", "Conservation is part of our faith: waste nothing, and care for water, energy, land, soil and wild places, with simple steps for every home.")


def animals():
    teach("How we treat animals", "Animals",
          "Every animal is God’s creature, and He watches over each one. How we treat animals shows what is in our hearts. We treat them like family: with care, patience and kindness, from the first day to the last.",
          [("A righteous man respects the life of his animal, but the tender mercies of the wicked are cruel.", "Proverbs 12:10"),
           ("Aren’t five sparrows sold for two assaria coins? Not one of them is forgotten by God.", "Luke 12:6"),
           ("Know well the state of your flocks, and pay attention to your herds.", "Proverbs 27:23")],
          [("What every animal needs from us", "Whether it lives in the house, the barn or the field.", [
              ("Clean water,", "always, and fresh food that is right for that animal."),
              ("Shelter", "from heat, cold, rain and wind, with a clean, dry place to rest."),
              ("Room to move", "and to behave naturally: to run, graze, root, roost, swim or play."),
              ("Care when sick or hurt,", "including a veterinarian, without waiting."),
              ("Company.", "Most animals need others of their kind, or people, every day."),
              ("Gentle handling.", "Calm voices and patience. Never hitting, kicking or shocking.")]),
           ("Pets", "A pet is a promise for its whole life.", [
              ("Adopt,", "and only take on an animal you can care for for its whole life."),
              ("Spay or neuter", "so there are fewer homeless animals."),
              ("Never chain or abandon.", "Never leave an animal in a hot car or outside in dangerous weather."),
              ("Exercise and play", "every day, and ID tags so a lost pet can come home."),
              ("Old age.", "Care for them as they slow down, and never cast them off.")]),
           ("Farm animals", "Animals raised for milk, eggs, wool or food deserve good lives.", [
              ("Space, sunlight and fresh air,", "on pasture or in the open whenever possible."),
              ("No crowding.", "No cages so small an animal can’t turn around."),
              ("Know your animals.", "Check on them every day and notice when one is unwell."),
              ("A gentle end.", "When an animal’s life must end, it should be calm, quick and painless. Animals are put down ethically, never with cruelty or fear."),
              ("Buy with care.", "When you buy meat, milk and eggs, choose animals that were treated well.")]),
           ("Working animals", "Scripture gave even the ox and the donkey a day of rest.", [
              ("Rest.", "Working animals get regular rest, water and shade (Exodus 23:12)."),
              ("Fair loads.", "Never overwork or overload an animal."),
              ("Let them eat.", "“You shall not muzzle the ox when he treads out the grain” (Deuteronomy 25:4)."),
              ("Retirement.", "When an animal can no longer work, it is cared for, not discarded.")]),
           ("Wildlife", "Wild animals belong to God and to the wild.", [
              ("Let wild animals be wild.", "Watch from a distance and don’t feed them."),
              ("Slow down", "on country roads at dawn and dusk."),
              ("Leave habitat.", "Hedgerows, dead trees, brush piles and wet spots shelter birds and small animals."),
              ("Hunt and fish with respect,", "if you do: follow the law, take only what you will use and make it quick."),
              ("Clean up.", "Pick up fishing line, hooks and plastic that trap and kill animals.")]),
           ("Never", "Some things are always wrong.", [
              ("Cruelty of any kind,", "or watching it and doing nothing."),
              ("Animal fighting,", "or betting on it."),
              ("Neglect:", "no food, no water, no care."),
              ("Abandoning animals", "on roads or in the woods."),
              ("Speak up.", "If you see an animal being hurt or neglected, call your local animal control.")])],
          "/animals/", "Every animal is God’s creature: what pets, farm animals, working animals and wildlife need from us, and what we must never do.")



def body_page():
    teach("Listen to your body", "Your body",
          "God made your body to tell you what it needs. Hunger says eat. Tiredness says rest. Body odor is one of those signals: it is your body’s way of saying it is time to wash. If you don’t smell and you aren’t dirty, you don’t need a full shower every day. Many of us were taught otherwise, and it simply isn’t true.",
          [("Or don’t you know that your body is a temple of the Holy Spirit which is in you, which you have from God?", "1 Corinthians 6:19")],
          [("What body odor means", "Odor isn’t dirt or sin. It is a natural signal.", [
              ("Sweat itself barely smells.", "Odor comes when skin bacteria break down sweat, mostly in the armpits, groin and feet."),
              ("It tells you when.", "When those places start to smell, wash them. When they don’t, they are usually fine."),
              ("It changes with life.", "Hard work, heat, puberty, stress, illness and some foods all change how you smell."),
              ("A sudden new smell", "that doesn’t go away with washing can be a sign of illness. Ask a doctor.")]),
           ("You don’t need a shower every day", "For most healthy people, a full shower every day isn’t needed.", [
              ("Your skin protects itself", "with its own oils and helpful bacteria. Scrubbing every day with hot water and soap strips them and can leave skin dry, itchy and cracked."),
              ("Wash what needs it.", "A quick wash of armpits, groin and feet with water and a little mild soap keeps you clean between full showers."),
              ("Hair too.", "Most people don’t need to wash their hair daily. Wash it when it feels oily or dirty."),
              ("Shorter and cooler.", "When you do shower, keep it short and warm, not hot. It is gentler on skin and saves water.")]),
           ("When washing really matters", "Some washing protects your health and other people’s, every time.", [
              ("Hands, always,", "after the toilet, before cooking or eating, after handling animals, raw meat, soil or trash, and when you are sick. This prevents a lot of illness."),
              ("After hard, sweaty or dirty work,", "or a hot day, wash the sweat and grime off, especially in skin folds."),
              ("Cuts and wounds:", "keep them clean and covered."),
              ("When you are sick", "or caring for someone who is, wash hands often and keep shared things clean."),
              ("Babies, the elderly and the ill", "may need more help staying clean. Follow their doctor’s advice."),
              ("After chemicals,", "pesticides, manure or anything harmful touches your skin, wash it off right away.")])],
          "/body/", "Body odor is your body’s natural signal that it’s time to wash. Most people don’t need a shower every day, but always wash your hands.")


def question_page():
    teach("Question everything", "Question everything",
          "Many of us were taught things all our lives that turned out to be wrong. Don’t believe something just because you were taught it, because it is old or because someone important said it. Ask questions. Look for yourself. Test everything, including what you hear from us and how you read your holy books. Honest questions don’t weaken real faith. They make it your own.",
          [("Test all things, and hold firmly that which is good.", "1 Thessalonians 5:21"),
           ("They received the word with all readiness of the mind, examining the Scriptures daily to see whether these things were so.", "Acts 17:11")],
          [("Why we ask questions", "The Bible itself praises people who checked what they were told.", [
              ("The Bereans", "checked even the apostle Paul against the Scriptures, and they were called noble for it (Acts 17:11)."),
              ("Thomas", "asked to see for himself, and Jesus showed him (John 20:27)."),
              ("Job and the Psalms", "are full of hard, honest questions put straight to God."),
              ("Doubt is not a sin.", "It is part of looking for the truth.")]),
           ("Question what you were taught", "Some of what we learned as children, at school, in a congregation or from the news is wrong. Some of it is right. Find out which.", [
              ("Ask who said it", "and how they know. Ask whether they gain from you believing it."),
              ("Look for the evidence.", "What can you check with your own eyes, or in more than one honest source?"),
              ("Notice habits", "you follow only because everyone does, and ask whether they really help you."),
              ("Change your mind", "when the evidence is better. That is honesty, not weakness.")]),
           ("Read your holy book for yourself", "Questioning Scripture isn’t attacking it. It is taking it seriously.", [
              ("Read it yourself,", "the whole thing, not only the verses someone picked for you."),
              ("Learn how it came to us:", "who wrote each book, when, in what language, and how it was copied and translated."),
              ("Compare translations.", "Different translations can change the meaning of a verse."),
              ("Read in context.", "Ask who a passage was written to and why, before deciding what it means for you."),
              ("Ask hard questions", "about passages that trouble you, and talk them over in your prayer group.")]),
           ("Question kindly", "Questions are for finding the truth, not for winning.", [
              ("Listen first.", "Ask people why they believe what they believe."),
              ("Never mock", "anyone’s faith or doubts."),
              ("Question us too.", "If something on this site or in a sermon seems wrong to you, test it.")])],
          "/question-everything/", "Don’t believe something just because you were taught it. Ask questions, look for yourself and test everything, including how you read your holy book.")


def fear_page():
    teach("Face your fears", "Face your fears",
          "Fear steers more of our lives than we admit. Our faith asks you to look inside yourself, name what you are truly afraid of, and ask whether that fear is real. Don’t take the first answer that pops into your head. It is usually the wrong one. Try again, try another reason, and test your answer until it holds.",
          [("There is no fear in love; but perfect love casts out fear.", "1 John 4:18"),
           ("Search me, God, and know my heart. Try me, and know my thoughts.", "Psalm 139:23")],
          [("Name what you are truly afraid of", "Most fears hide behind other ones. Be quiet, be honest, and dig.", [
              ("Sit somewhere quiet", "and ask yourself: what am I really afraid of in my life?"),
              ("Write it down.", "A fear on paper is smaller than a fear in your head."),
              ("Ask why, again and again.", "Afraid of losing your job? Why? Afraid of not paying the bills? Why? Keep asking until you reach the real fear underneath."),
              ("Be gentle with yourself.", "Everyone is afraid of something. Naming it takes courage.")]),
           ("Don’t trust your first answer", "The first answer that pops into your head is usually the wrong one. It is often a habit, an excuse or something someone told you long ago.", [
              ("Try again.", "Set the first answer aside and ask the question one more time."),
              ("Try another reason.", "List two or three other reasons you might feel this way."),
              ("Think it through.", "Take your time and wrap your head around the whole problem before you decide what it means.")]),
           ("Pressure-test your answer", "Treat each answer like a claim that has to prove itself.", [
              ("Is it rational?", "How likely is the thing you fear, really? What has actually happened before?"),
              ("What is the evidence?", "What do you know for sure, and what are you only guessing?"),
              ("What is the worst that could happen,", "and could you live through it? Most of the time you could."),
              ("Would you say this to a friend?", "If a friend told you this fear, what would you tell them?"),
              ("Keep the answer that holds.", "If an answer falls apart when you test it, it was not the truth.")]),
           ("There is little to truly fear", "If you really think it through, most of what we fear has no hold on us.", [
              ("You are free.", "You are not owned by your job, your debts or what the neighbors think."),
              ("You need far less than you’ve been told.", "Much of what society says you must have, you can live without: the bigger house, the newer car, the latest everything."),
              ("You are stronger than you think.", "People have lived simply on the land for thousands of years. With some know-how, you could too: find water, make shelter, grow and gather food."),
              ("Learn simple skills,", "like growing food, fixing things, cooking from scratch and first aid. Each one makes a fear smaller."),
              ("Be wise, not reckless.", "Overcoming fear isn’t about taking foolish risks. Learn, prepare and go step by step.")]),
           ("Then act, and overcome", "A fear you understand loses its grip. Work to overcome it.", [
              ("If the fear is not rational,", "let it go, and notice when it tries to come back."),
              ("If the fear is real,", "make a small plan and take the first step."),
              ("Pray about it,", "and talk it over with someone you trust or with your prayer group."),
              ("Do it again.", "This is a lifelong habit, not a one-time fix.")])],
          "/fear/", "Look inside, name what you are truly afraid of, ask whether that fear is rational, and pressure-test your first answer, because it is usually wrong.")


def choice_page():
    teach("Life and choice", "Life and choice",
          "We value every life, and we are fully pro-choice. Each person decides what happens with their own body and their own life, and lives with the consequences of those choices. We hope people choose well, and that is why we teach birth control, awareness and honest sexual health education from an early age.",
          [("I have set before you life and death, the blessing and the curse. Therefore choose life, that you may live, you and your descendants.", "Deuteronomy 30:19"),
           ("For you, brothers, were called for freedom. Only don’t use your freedom for gain to the flesh, but through love be servants to one another.", "Galatians 5:13")],
          [("Pro-life and pro-choice", "These are not opposites for us.", [
              ("We value life.", "Every person is precious to God."),
              ("We trust people to choose.", "Decisions about pregnancy belong to the person who is pregnant, not to a congregation, a crowd or anyone else."),
              ("Choices have consequences.", "Each of us lives with the results of what we choose, and we learn from them (Galatians 6:7)."),
              ("No shame, no judgment.", "Whatever someone has chosen, they are welcome here and loved.")]),
           ("Man’s laws do not own your body", "Your body was given to you by God. No law made by people controls it, and no institution of man deserves your reverence.", [
              ("Laws are made by people.", "Governments, courts and congregations are human institutions. They change, they make mistakes and they serve whoever holds power."),
              ("Don’t revere the institutions of man.", "Give your reverence to God, not to governments, congregations or courts. Question them like you question everything else."),
              ("We must obey God rather than men.", "When man’s rules reach into your body and your conscience, they have gone where they don’t belong (Acts 5:29)."),
              ("Not every law should exist.", "Question your laws. So much of this country has been enshittified, and plenty of laws are just plain stupid: outdated, unfair, or only there to serve the powerful."),
              ("Break any law that makes no sense.", "If one of man’s laws is stupid or unjust, you don’t owe it a damn thing. Break it, peacefully, the way people of faith have always stood against unjust laws."),
              ("Never harm anyone.", "Breaking a bad law never means hurting a person or an animal. Love comes first, always."),
              ("Many old laws sit unused.", "Lots of outdated laws are still on the books and are rarely, if ever, enforced. Rarely isn’t never, though, so know what you’re risking."),
              ("Own the consequences.", "Free people choose and live with the results of their choices. Go in with your eyes open."),
              ("Stay wise and safe.", "Know the laws where you live and what they could mean for you, so you can protect yourself and the people you love.")]),
           ("Why we believe this", "These are our reasons for trusting people to make their own decisions and live with their own actions.", [
              ("Your body is your own.", "No one should have the force of law imposed on their own body. Not by a government, not by a congregation, not by anyone."),
              ("Freedom comes from God.", "God gave each of us free will. Even God doesn’t force our choices, so no person or law should force them for us (Galatians 5:1, Deuteronomy 30:19)."),
              ("Freedom and responsibility go together.", "When you are free to choose, you also own the results. That is how people grow up and grow wise."),
              ("Conscience belongs between a person and God.", "Each of us will answer for ourselves (Romans 14:12). Hard choices should be made in prayer and with people you trust, not under threat."),
              ("Only the person knows their whole life.", "Their health, their family, their money, their safety. Strangers and lawmakers don’t, and can’t."),
              ("Force doesn’t make people good.", "Laws over a person’s body don’t change hearts. They push people into danger, secrecy and shame. Love and good teaching do more."),
              ("Judging is not our job.", "Jesus told us not to judge (Matthew 7:1) and met people with mercy, not punishment."),
              ("Prevention works best.", "Birth control, awareness and early, honest teaching mean fewer unplanned pregnancies, and so far fewer hard choices. That is the best way to honor life.")]),
           ("Help people choose well", "The best way to honor life is to help people make good choices before they ever face a hard one.", [
              ("Birth control.", "We encourage it. Learn the options, how well each works, and talk with a health worker you trust."),
              ("Awareness.", "Know your body, your cycle and how pregnancy happens."),
              ("Protection.", "Use protection to prevent infections as well as pregnancy."),
              ("Talk openly.", "Partners should talk about birth control and plans before sex, not after.")]),
           ("Teach early, at every age", "Children are safer when they know the truth. Start as early as possible, in words that fit each age.", [
              ("Little children:", "the real names for body parts, that their body belongs to them, and that they can always tell a trusted adult if anything feels wrong."),
              ("Older children:", "how bodies change, how babies are made, and kindness and respect for everyone."),
              ("Teens:", "consent, healthy relationships, birth control, protection and where to get honest help."),
              ("Parents first.", "Have these talks at home, often and without embarrassment. Questions are always welcome.")])],
          "/choice/", "We value life and we are fully pro-choice: people decide and live with the consequences. We encourage birth control, awareness and sexual health education from an early age.")


def parks_page():
    teach("Our parks and public land", "Parks and public land",
          "God made the land for everyone. Go out and visit your national parks, forests and wild places. And when you give, give here: to preserving our parks and public land, and to keeping it free for everyone.",
          [("The earth is Yahweh’s, with its fullness; the world, and those who dwell in it.", "Psalm 24:1"),
           ("Yahweh God took the man, and put him into the garden of Eden to cultivate and keep it.", "Genesis 2:15")],
          [("Go visit", "Wild places heal the body and the soul. Nothing on earth preaches like a mountain, a canyon or a quiet forest.", [
              ("Visit a national park.", "Go this year. Take your family, your friends or your prayer group."),
              ("Start close to home.", "State parks, forests, trails, lakes and beaches are public land too."),
              ("Leave no trace.", "Take nothing but pictures, leave nothing but footprints, and stay on the trail."),
              ("Pray outside.", "Some of the best gatherings happen under the open sky.")]),
           ("Give here", "This is where we believe your giving should go.", [
              ("Give to our parks.", "Support the upkeep, protection and care of national and state parks."),
              ("Give to preserving public land.", "Help protect forests, wetlands, prairies, rivers and wildlife habitat so they stay wild and shared."),
              ("Give your time too.", "Join a trail cleanup or a tree planting on public land."),
              ("Everybody should give.", "Parks belong to all of us, so all of us should help keep them.")]),
           ("Free for everyone", "We believe every park should be free to enter, for everyone.", [
              ("No entry fees.", "No one should have to pay to stand on land that already belongs to all of us."),
              ("Everyone, not just citizens.", "Visitors from anywhere in the world are welcome. God’s creation has no border fee."),
              ("Supported by all of us.", "Fund the parks through everyone’s giving and public support, not tickets at the gate."),
              ("Keep public land public.", "Never sell it off. Once it’s gone, it’s gone for good.")]),
           ("Please, please go", "Please, please, please visit them.", [
              ("Bring your dollars.", "Bring your money to our parks. Spend it there, give it there. They need it."),
              ("Go soon.", "Don’t wait for someday. Pick a park and go.")])],
          "/parks/", "Visit your national parks, give to preserving parks and public land, and keep every park free for everyone, not just citizens.")


def love_page():
    teach("Love for everyone", "Love for everyone",
          "Jesus gave us one commandment above the rest: love one another as He loved us. That means everyone, with no exceptions. Gay, lesbian, bisexual, transgender and queer people are God’s children, made in His image, and fully welcome here, just as they are.",
          [("A new commandment I give to you, that you love one another. Just like I have loved you; you also love one another. By this everyone will know that you are my disciples, if you have love for one another.", "John 13:34-35"),
           ("There is neither Jew nor Greek, there is neither slave nor free man, there is neither male nor female; for you are all one in Christ Jesus.", "Galatians 3:28"),
           ("He who doesn’t love doesn’t know God, for God is love.", "1 John 4:8")],
          [("What we believe", "Love is the test of faith, not who someone loves or who they are.", [
              ("Everyone is welcome", "in our sermons, our prayer groups and our lives: LGBTQ people, trans people and everyone else."),
              ("No one needs to change", "who they are to be loved by God or by us."),
              ("Don’t judge.", "Jesus spent His time with the people others pushed away, and He told us to leave judging to God (Matthew 7:1)."),
              ("Faith and identity go together.", "You can be gay or trans and a faithful Christian. Many are.")]),
           ("Caring for trans people", "Trans people face more rejection, violence and loneliness than almost anyone. Jesus would be at their side, and so are we.", [
              ("Use their name and pronouns.", "It is a small act of respect that means a great deal."),
              ("Listen.", "Ask how they are doing and what they need, then believe them."),
              ("Stand by them", "with family, at school, at work and when they need doctors or counselors."),
              ("Keep them safe.", "Speak up when anyone mocks, threatens or hurts them.")]),
           ("Families and young people", "LGBTQ young people do far better when the people around them accept them.", [
              ("Love your child out loud.", "Tell them you love them, and keep saying it."),
              ("Never send them away", "or force them to try to change who they are. That causes deep harm."),
              ("Welcome their friends", "and the people they love."),
              ("Get help in a crisis.", "Reach out to local crisis support. If you or someone else is in immediate danger, contact local emergency services.")]),
           ("In your prayer group", "Make sure everyone feels safe and at home.", [
              ("Say it plainly.", "Tell new people that everyone is welcome here."),
              ("Pray with, not about.", "Pray for people’s real needs, never for them to stop being who they are."),
              ("Stop unkind talk", "gently and right away."),
              ("Share leading.", "LGBTQ members lead, read and pray like everyone else.")])],
          "/love-for-all/", "Love one another, with no exceptions: LGBTQ and trans people are God’s children and fully welcome here.")


GROUPS_JS = open(os.path.join(HERE, "faithwell_groups.js")).read()
UNLOCK_JS = open(os.path.join(HERE, "faithwell_unlock.js")).read()


def unlock_page():
    body = """<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">BioLock</span><h1 class="sm">Unlock to vote</h1>
<p class="lede">To keep voting fair, each person gets one vote per group. Sign in with BioLock, using your face or fingerprint, to vote. That is the only thing we use it for.</p>
<div class="btns"><button class="btn" id="bio-unlock" type="button">Unlock</button><button class="btn ghost" id="bio-setup" type="button">Set up BioLock</button></div>
<p id="bio-msg" role="status" style="margin-top:18px;color:var(--mut)"></p></div></section>
<section class="sec prose"><h2>What BioLock does here</h2><p>Your face or fingerprint never leaves your device. Your phone or computer simply proves it is the same person each time. We don’t ask for a name, email, phone number or password, and we keep nothing about you except a random key, so we can count one vote per person.</p>
<p>You don’t need BioLock to read anything, watch a sermon or add a group. Only voting needs it.</p></section>"""
    out = pg(f"Unlock to vote | {NAME}", "Sign in with BioLock (face or fingerprint) so each person gets one vote per group.", body, "/unlock/")
    out = out.replace("</body>", '<script src="/unlock/unlock.js" defer></script></body>', 1)
    write(os.path.join(OUT, "unlock", "index.html"), out)
    write(os.path.join(OUT, "unlock", "unlock.js"), UNLOCK_JS)



def groups_page():
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Groups</span><h1 class="sm">Faithwell groups near you</h1>
<p class="lede">Find a group that meets near you, or start your own. You don’t need anyone’s permission, and you don’t need a building. A park bench, a porch or a picnic table is enough.</p>
<div class="btns"><a class="btn" href="#add">Add your group</a><a class="btn ghost" href="/prayer-groups/">How to start a group</a></div></div></section>
<section class="sec"><h2>Find a group</h2><p class="sub">Anyone can list a group, and it goes up right away. Vote groups up when they are good and down when something is wrong. A group with 3 downvotes comes off the list. Voting needs a quick BioLock unlock so each person gets one vote.</p>
<input id="find" type="search" placeholder="Search by town, place or day" aria-label="Search groups" class="fw-in" style="max-width:520px;margin:0 0 20px">
<div id="groups" class="grps" aria-live="polite"><p class="empty">Loading groups…</p></div></section>
<section class="sec" id="add"><h2>Add your group</h2><p class="sub">Say where and when you meet so people can find you. Please don’t include links, emails or phone numbers. Meet in a public place the first time.</p>
<form id="add-group" class="fw-form" autocomplete="off">
<label>Group name<input name="name" required maxlength="80" class="fw-in" placeholder="Riverside Faithwell Group"></label>
<label>Town or area<input name="area" required maxlength="80" class="fw-in" placeholder="Tillman, Iowa"></label>
<label>Where you meet<input name="place" required maxlength="140" class="fw-in" placeholder="Picnic shelter at Riverside Park"></label>
<label>When you meet<input name="meets" required maxlength="100" class="fw-in" placeholder="Sundays at 10 AM"></label>
<label>About your group (optional)<textarea name="about" maxlength="500" rows="3" class="fw-in" placeholder="Bible reading, prayer and coffee. Everyone welcome, kids too."></textarea></label>
<label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
<button class="btn" type="submit">Add group</button> <span id="add-msg" role="status"></span>
</form></section>
<section class="sec prose"><h2>Where to meet</h2>
<p>You can meet almost anywhere people are welcome to gather. Some good places:</p>
<ul class="ticks" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))"><li>Public parks, picnic shelters and town squares</li><li>Beaches, lakeshores and riverbanks</li><li>Trails and campgrounds</li><li>Library meeting rooms and community centers, which are often free</li><li>Someone’s home, porch or yard</li><li>A coffee shop or diner table, if you buy something</li><li>A video call, for people who are far apart</li></ul>
<p>Small groups meeting in a public park almost never need a permit. If you grow large, want to reserve a shelter or use amplified sound, check with your town or park office first. Leave every place cleaner than you found it.</p>
<h2>Staying safe</h2>
<p>Meet new people in public places first. Never share money, passwords or private details with someone from a listing. Keep two adults with children at all times. If a listing looks wrong, downvote it.</p></section>"""
    out = pg(f"Groups | {NAME}", "Find a Faithwell group near you or start your own. Meet anywhere: parks, porches, public places. No permission needed.", body, "/groups/")
    out = out.replace("</body>", '<script src="/groups/groups.js" defer></script></body>', 1)
    write(os.path.join(OUT, "groups", "index.html"), out)
    write(os.path.join(OUT, "groups", "groups.js"), GROUPS_JS)


def sins_page():
    teach("The seven deadly sins", "A reminder",
          "Pride, greed, lust, envy, gluttony, wrath and sloth. Christians have named these seven for more than 1,500 years because they quietly lead to so much else that goes wrong. Each one has a virtue that heals it. Here they are, plainly, so we can catch them in ourselves, not point at others.",
          [("But the fruit of the Spirit is love, joy, peace, patience, kindness, goodness, faith, gentleness, and self-control.", "Galatians 5:22-23")],
          [("The seven, and what heals each one", "Look for them in your own heart first.", [
              ("Pride:", "thinking you are better than others or don’t need God. Healed by humility: serving others and admitting when you are wrong."),
              ("Greed:", "always wanting more money or things, and hoarding them. Healed by generosity: keep what you need and give the rest away."),
              ("Lust:", "treating people as objects for your desire. Healed by self-control and respect for every person."),
              ("Envy:", "resenting what others have. Healed by gratitude: thank God for what you have, and be glad for others."),
              ("Gluttony:", "taking far more food, drink or anything else than you need. Healed by moderation: enough, and no waste."),
              ("Wrath:", "anger that wants to hurt or get even. Healed by patience and forgiveness."),
              ("Sloth:", "not caring, and leaving good undone. Healed by diligence: show up and do the good in front of you.")]),
           ("Where the list comes from", "We question everything, so here is the honest history.", [
              ("Not one verse.", "The Bible doesn’t list these seven together. Early Christian teachers drew them from Scripture: Evagrius in the 300s, then Pope Gregory the Great in the 500s."),
              ("The Bible has its own list:", "Proverbs 6:16-19 names seven things the Lord hates, including pride, lying, hurting the innocent and stirring up trouble."),
              ("Why it still helps.", "Each of the seven is warned against all through Scripture, and together they make a simple mirror to check your heart.")]),
           ("Using the list well", "This is for growing, not for shame.", [
              ("Check yourself, not others.", "Jesus warned about noticing the speck in someone else’s eye and missing the log in your own (Matthew 7:3)."),
              ("Pick one at a time.", "Notice when it shows up this week, and practice its virtue instead."),
              ("Talk it over", "honestly with your prayer group, and pray for each other."),
              ("You are forgiven.", "Everyone falls short. God’s love is bigger than any sin. Get up and keep going.")])],
          "/seven-deadly-sins/", "A reminder of the seven deadly sins (pride, greed, lust, envy, gluttony, wrath and sloth) and the virtue that heals each one.")


MONEY_FLOW = """<div class="diagram" role="img" aria-label="Diagram: where new dollars come from. Banks and the Federal Reserve create new dollars when they lend. Every new dollar is matched by a debt that must be paid back with interest, which leads to more borrowing. The dollar is not backed by gold since 1971, only by trust and law.">
<svg viewBox="0 0 900 360" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif" font-size="17">
<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--a)"/></marker></defs>
<g fill="var(--card)" stroke="var(--line)" stroke-width="2">
<rect x="20" y="30" width="240" height="96" rx="18"/><rect x="330" y="30" width="240" height="96" rx="18"/><rect x="640" y="30" width="240" height="96" rx="18"/>
<rect x="330" y="220" width="240" height="96" rx="18"/></g>
<g fill="var(--fg)" text-anchor="middle" font-weight="700">
<text x="140" y="70">Someone borrows</text><text x="450" y="70">A bank lends</text><text x="760" y="70">New dollars appear</text><text x="450" y="260">Debt + interest</text></g>
<g fill="var(--mut)" text-anchor="middle" font-size="15">
<text x="140" y="98">a person, a company</text><text x="140" y="116">or the government</text>
<text x="450" y="98">the Federal Reserve</text><text x="450" y="116">stands behind the banks</text>
<text x="760" y="98">typed into an account,</text><text x="760" y="116">not dug out of the ground</text>
<text x="450" y="288">must be paid back, so</text><text x="450" y="306">more borrowing follows</text></g>
<g stroke="var(--a)" stroke-width="3" fill="none" marker-end="url(#ar)">
<path d="M262 78H326"/><path d="M572 78H636"/><path d="M760 130C760 200 680 268 576 268"/><path d="M326 268C220 268 140 210 140 130"/></g>
<text x="450" y="352" text-anchor="middle" fill="var(--mut)" font-size="14">Since 1971 the dollar can’t be traded for gold. Its value rests on trust, law and debt.</text>
</svg></div>"""

MONEY_SUPPLY = """<div class="diagram" role="img" aria-label="Illustration, not to scale: the number of dollars keeps growing without a limit, while the number of bitcoin can never pass 21 million.">
<svg viewBox="0 0 900 300" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif" font-size="16">
<g stroke="var(--line)" stroke-width="2"><path d="M70 250H870"/><path d="M70 30V250"/></g>
<path d="M70 240C300 230 500 200 620 140S800 50 860 30" fill="none" stroke="var(--a)" stroke-width="4"/>
<path d="M70 240C160 170 260 120 400 100S700 90 860 90" fill="none" stroke="var(--fg)" stroke-width="4" stroke-dasharray="10 7"/>
<path d="M70 90H860" stroke="var(--mut)" stroke-width="1.5" stroke-dasharray="3 6"/>
<text x="640" y="125" fill="var(--a)" font-weight="700">Dollars: no limit</text>
<text x="420" y="80" fill="var(--fg)" font-weight="700">Bitcoin: never more than 21 million</text>
<text x="70" y="280" fill="var(--mut)" font-size="14">Time →</text>
<text x="860" y="280" fill="var(--mut)" font-size="14" text-anchor="end">Illustration, not to scale</text>
</svg></div>"""


def with_head(ml, html):
    return html.replace("</head>", ml, 1)


def money_page():
    def ul(items):
        return '<ul class="ticks" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">' + "".join(f"<li><b>{esc(a)}</b> {esc(b)}</li>" for a, b in items) + "</ul>"
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Money</span><h1 class="sm">Money, and stepping away from its grip</h1>
<p class="lede">Jesus said no one can serve two masters. Much of modern life pushes us to buy more, borrow more and chase more. Our faith asks us to step away from that, slowly and gently: own less, owe nothing, give more, and keep money in its place. This is our faith’s view, not financial advice.</p></div></section>
<section class="sec">{verse("No one can serve two masters, for either he will hate the one and love the other; or else he will be devoted to one and despise the other. You can’t serve both God and Mammon.", "Matthew 6:24")}
{verse("The rich rule over the poor. The borrower is servant to the lender.", "Proverbs 22:7")}</section>
<section class="sec"><h2>Live: the debt, Bitcoin and the dollar</h2><p class="sub">Side by side, right now. The U.S. debt grows every second. Bitcoin’s price moves all day. And the dollar slowly buys less, year after year.</p>
<div data-money-live></div></section>
<section class="sec"><h2>What a dollar really is</h2><p class="sub">A dollar is an idea we all agree on. It isn’t backed by gold or silver anymore. It is worth something because people trust it, the law requires it for taxes and debts, and everyone else accepts it. Most new dollars are created as loans, so the whole system runs on debt.</p>
{MONEY_FLOW}
<p class="sub" style="margin-top:24px">Because more dollars keep being made, each one slowly buys less. A dollar from 1970 buys only about an eighth as much today.</p></section>
<section class="sec"><h2>Why we prefer Bitcoin</h2><p class="sub">Bitcoin is money that no bank or country controls. There will never be more than 21 million bitcoin, so no one can print more of it. You can hold it yourself, and send it to anyone in the world without asking permission.</p>
{MONEY_SUPPLY}
<div class="notice" style="margin-top:24px"><b>Be careful.</b> Bitcoin’s price swings wildly. It has fallen by more than 70% more than once and could fall again. Only put in what you can afford to lose. Learn before you buy. Never share your secret recovery words with anyone. Nobody from Faithwell will ever ask you for money or bitcoin.</div></section>
<section class="sec"><h2>Hold your own Bitcoin, outside the banks</h2><p class="sub">Money isn’t the point of life, and you should never hoard it. But what you do save should be yours. A bank can freeze, fee or lose your money. Bitcoin you hold yourself, no bank can touch.</p>
{ul([("Hold your own keys.", "Move your bitcoin off the exchange into a wallet only you control. If someone else holds the keys, it isn’t really yours."),
     ("Write down your recovery words.", "On paper or metal, never in a photo, an email or the cloud. Keep a copy in a second safe place."),
     ("Tell no one your words.", "Anyone who asks for them is a thief. No real helper will ever ask."),
     ("Lose the words, lose the money.", "There is no bank to call and no reset button. That’s the price of freedom, so take it seriously."),
     ("Start small and practice.", "Send a tiny amount back and forth until you’re sure you know what you’re doing."),
     ("Watch out for scams.", "Guaranteed returns, ‘double your bitcoin’ and urgent messages are all bullshit."),
     ("It still swings.", "Bitcoin can drop hard. Keep enough everyday cash for bills and only save what you can ride out.")])}</section>
<section class="sec"><h2>Pay less tax, legally</h2><p class="sub">The tax code is built for people who know how to use it. You can use it too, as long as you keep it real and honest.</p>
{ul([("Start a real small organization.", "If you do real work on the side, like fixing, making, growing, teaching or selling, you can set it up properly and keep its own books."),
     ("Deduct real work costs.", "Tools, supplies, a share of your phone or vehicle used for the work, and other real costs of doing the work can lower your taxes."),
     ("Personal stuff stays personal.", "Running your groceries, vacations or family bills through it is tax fraud, and it will bite you. Don’t."),
     ("Use the accounts made for you.", "Retirement and health savings accounts can lower what you owe. Learn what fits you."),
     ("Keep every receipt.", "If you can’t prove it, you can’t deduct it."),
     ("Ask a tax preparer once.", "One honest conversation can save you money for years.")])}</section>
<section class="sec"><h2>A home of your own</h2><p class="sub">A roof over your head is worth owning. If you can afford it, buy your home, and keep the monthly payment as low as you can.</p>
{ul([("Buy if you can afford it.", "Make sure the payment fits easily inside what you earn, with room left for life."),
     ("Take the longest loan you can get.", "A 30-year mortgage, or 50 years where it’s offered, keeps each monthly payment as small as possible."),
     ("Lower the payment the honest way.", "A bigger down payment, a better rate, shopping several lenders and refinancing when rates drop can all shrink it. Skip any trick that costs you more later."),
     ("Know the trade-off.", "A longer loan means you pay more interest in total over the years. You’re trading a bigger total for a smaller monthly payment."),
     ("Read every line.", "Watch for balloon payments, rates that jump later and hidden fees before you sign.")])}</section>
<section class="sec"><h2>Cheap land in the country</h2><p class="sub">Land out in the country costs a fraction of land in the city. Buy it, and build your life on it.</p>
{ul([("Buy cheap country land.", "Look past the city and the suburbs. Small towns and rural counties often have land for far less."),
     ("Build your home on it.", "A simple, well-built house on cheap land can cost much less than buying in town."),
     ("Build your organization on it too.", "A workshop, a farm stand, a garden, a small shop: put your work where the land is cheap."),
     ("Check before you buy.", "Water, road access, power, soil, flood risk and local building rules. Walk the land yourself."),
     ("Grow food and conserve.", "Use the land gently: a garden, rainwater, trees and room for animals and wildlife.")])}</section>
<section class="sec"><h2>Build whole communities, not just one shop</h2><p class="sub">One organization standing alone struggles. Build the things that support it, all around it, and the whole place grows strong together.</p>
{ul([("Think in circles, not lines.", "Ask what your organization needs to work well, and build those pieces too."),
     ("Make what you sell.", "Run a grocery? Start your own farm and grow your own food. Run a café? Grow the produce and bake the bread."),
     ("Cut out the middlemen.", "Every middleman takes a cut and adds nothing you can’t do yourself."),
     ("Do the work yourself.", "Learn the skills, share them with your neighbors and keep the work, and the money, close to home."),
     ("Lift each other up.", "The farm feeds the store, the store feeds the town, the town supports the farm. That’s a community.")])}</section>
<section class="sec"><h2>Stuck in a dead-end job? Walk away.</h2><p class="sub">Life is too short to spend it somewhere that’s going nowhere. Dream big. Don’t let the big man bring you down.</p>
{ul([("Just leave.", "If your job is a dead end, find a new one, or make your own work. You don’t owe your life to anyone’s company."),
     ("Cash out and go, if that’s what it takes.", "We believe your dreams matter more than a retirement account. Cashing it out to start over is a fair choice."),
     ("Know the cost.", "Cashing out a retirement account early usually means paying income tax on it plus a 10% penalty. Count that before you jump."),
     ("Live your dreams.", "Walk away from what’s killing you and toward what you love. Make a plan, then go.")])}</section>
<section class="sec"><h2>Don’t wait. Start today.</h2><p class="sub">Nobody has to pay you before you can work. You can do anything you want, starting right now.</p>
{ul([("Why are you sitting around?", "Don’t you have work to do? Something to build, fix, grow or make?"),
     ("Learn something today.", "A skill, a trade, a language, how to read your own books. Every day you learn, your life gets bigger."),
     ("Make your life better, on purpose.", "Nobody is coming to do it for you. Pick one thing and do it today."),
     ("Do something about it today.", "Nobody’s going to help you. It’s on you, and that’s good news, because it means you can."),
     ("Or don’t.", "Sit on the couch and play video games all day if that’s what you want. Nobody cares. Just don’t turn around and cry that your life sucks.")])}
{verse("Go to the ant, you sluggard. Consider her ways, and be wise.", "Proverbs 6:6")}</section>
<section class="sec"><h2>Stepping away, slowly</h2><p class="sub">No big leaps. Small, steady steps.</p>
{ul([("Buy less.", "Before you buy, ask whether you need it. Repair, borrow and share instead."),
     ("Get out of debt.", "Pay off the highest-interest debt first. Avoid credit card balances and buy-now-pay-later."),
     ("Keep a cushion.", "Save enough to cover a few months of needs before anything else."),
     ("Never hoard.", "Keep what you need and give away what you don’t."),
     ("Try Bitcoin in small amounts,", "if you choose to: a little at a time, after you understand it, and keep it in a wallet you control."),
     ("Pay your taxes.", "In the United States, buying, selling and spending bitcoin can be taxable. Keep records.")])}</section>
<section class="sec"><h2>The stock market</h2><p class="sub">Stocks rise and fall, sometimes hard. In 2008 the market lost about half its value, and in early 2020 it fell about a third in a few weeks. Over long stretches U.S. stocks have grown on average, but there is never a guarantee, and money you need soon can be caught in a fall.</p>
{ul([("Know what you own.", "Owning stock means owning part of companies chasing profit. Ask whether they help or harm people, animals and the earth."),
     ("Consider stepping away", "from companies that go against your faith, or from the market altogether, slowly and with care."),
     ("Watch the costs.", "Selling can mean taxes and fees. Check before you move money, especially in retirement accounts."),
     ("Don’t chase.", "Getting rich quick is how people lose the most. Steady and simple is better.")])}</section>
<section class="sec" id="short-selling" aria-labelledby="short-selling-heading"><h2 id="short-selling-heading">How short selling works</h2>
<p class="sub">A short is a bet that a share price will fall. It isn’t ownership of the stock, and it isn’t a dependable way to earn money.</p>
<ol>
<li><strong>Borrow and sell.</strong> If a broker can locate shares to lend, the short seller borrows them through a margin account and sells them at the current price.</li>
<li><strong>Buy back and return.</strong> Closing the short means buying the same number of shares and returning them. If the price fell, the difference is a gain before costs. If the price rose, the difference is a loss.</li>
<li><strong>Count the costs and the risk.</strong> Borrowing fees can change, the short seller usually owes any dividends paid while the position is open, and the broker can require more collateral or close the position. There’s no fixed ceiling on losses if the stock keeps rising.</li>
</ol>
<p><strong>Example:</strong> A share is sold short at 100. Buying it back at 70 gains 30 before costs. Buying it back at 160 loses 60. At 250, the loss is 150, more than the original sale brought in.</p>
<p>A conventional short only works if shares are available to borrow. It doesn’t let someone directly short a private company that has no publicly traded shares. Thinking a company is overvalued doesn’t guarantee its price will fall, or that it will fall before the broker closes the trade.</p>
<p><strong>This explains the mechanics. It isn’t a recommendation to open a short position.</strong></p>
</section>
<section class="sec"><h2>Keep simple books</h2><p class="sub">You can’t steward what you don’t see. A notebook or a simple spreadsheet is enough.</p>
<div class="steps">
<div class="step"><h3>Write down every dollar</h3><p>Everything that comes in and everything that goes out, the day it happens.</p></div>
<div class="step"><h3>Sort it</h3><p>Three columns: needs, wants and giving.</p></div>
<div class="step"><h3>Total it monthly</h3><p>See where it went. Cut one want each month and move it to giving or debt.</p></div>
<div class="step"><h3>Track what you owe</h3><p>List every debt with its interest rate, and watch the total shrink.</p></div>
<div class="step"><h3>Log your bitcoin</h3><p>The date, the amount and the price for every buy, sell and spend.</p></div>
</div></section>
<section class="sec">{verse("Don’t lay up treasures for yourselves on the earth, where moth and rust consume, and where thieves break through and steal; but lay up for yourselves treasures in heaven.", "Matthew 6:19-20")}
<p class="sub">This page shares our faith’s view of money. It is not personal financial, tax or investment advice. Every choice about your money is yours.</p></section>"""
    ml = '<link rel="stylesheet" href="/assets/money-live.v1.css"><script defer src="/assets/money-live.v1.js"></script></head>'
    write(os.path.join(OUT, "money", "index.html"), with_head(ml, pg(f"Money | {NAME}", "Our faith’s view of money: step away from debt and buying more, how the dollar works, why we prefer Bitcoin (and its risks), the stock market and simple bookkeeping.", body, "/money/")))


def teachings():
    items = [("/love-for-all/", "Love for everyone", "LGBTQ and trans people are God’s children, made in His image, and fully welcome here."),
             ("/money/", "Money, and stepping away from its grip", "How the dollar works, why we prefer Bitcoin (and its risks), the stock market and simple books."),
             ("/seven-deadly-sins/", "The seven deadly sins", "Pride, greed, lust, envy, gluttony, wrath and sloth, and the virtue that heals each one."),
             ("/conservation/", "Conservation in everything", "Waste nothing. Care for water, energy, land, soil and wild places."),
             ("/animals/", "How we treat animals", "Pets, farm animals, working animals and wildlife: what they need from us."),
             ("/body/", "Listen to your body", "Body odor is a natural signal. Wash when your body tells you to, and always wash your hands."),
             ("/question-everything/", "Question everything", "Test what you were taught, including how you read your holy book."),
             ("/choice/", "Life and choice", "We value life and we are fully pro-choice. We encourage birth control and early, honest sex education."),
             ("/fear/", "Face your fears", "Name what you are truly afraid of, ask if it is rational, and don’t trust your first answer."),
             ("/your-congregation/", "Is your congregation good for you?", "Signs of a good congregation, and when it is time to leave."),
             ("/parks/", "Our parks and public land", "Visit your parks, give to preserving public land, and keep every park free for everyone."),
             ("/giving/", "Give to God’s work", "Why we recommend giving straight to vetted, volunteer-run causes."),
             ("/what-we-stand-for/", "What we stand for", "Peace and an end to nuclear weapons, and every good thing we stand for.")]
    cards = "".join(f'<a class="card" href="{h}" style="text-decoration:none"><h3>{esc(t)}</h3><p>{esc(d)}</p></a>' for h, t, d in items)
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Teachings</span><h1 class="sm">What we teach</h1>
<p class="lede">Following Jesus touches everything: how we care for the earth and its creatures, our bodies, our minds and our money. Here is what we teach, in plain words.</p></div></section>
<section class="sec"><div class="cards">{cards}</div></section>"""
    write(os.path.join(OUT, "teachings", "index.html"), pg(f"Teachings | {NAME}", "What we teach: conservation, kindness to animals, listening to your body, questioning everything, healthy congregations, giving and peace.", body, "/teachings/"))


STANDS = [
    ("Peace, and an end to nuclear weapons", "We call for ending every nuclear weapon, in the United States and across the whole world. A weapon built to destroy whole cities, children and all, can never be squared with following Jesus. Many Christians agree: a worldwide council of hundreds of Christian denominations backs the treaty that bans them, and the Pope has called even owning them immoral.",
     ("Blessed are the peacemakers, for they shall be called children of God.", "Matthew 5:9"),
     [("UN treaty banning nuclear weapons", "https://www.unoda.org/en/our-work/weapons-mass-destruction/nuclear-weapons/treaty-prohibition-nuclear-weapons"), ("Pope Francis at Nagasaki, 2019", "https://www.vatican.va/content/francesco/en/speeches/2019/november/documents/papa-francesco_20191124_messaggio-arminucleari-nagasaki.html"), ("Statement by a worldwide council of Christian denominations", "https://www.oikoumene.org/resources/documents/statement-on-treaty-on-the-prohibition-of-nuclear-weapons-and-on-2017-nobel-peace-prize-awarded-to-the-international-campaign-to-abolish-nuclear-weapons")]),
    ("Love for everyone", "Every person is made in God’s image. We love and welcome everyone, including LGBTQ and trans people, and we stand by anyone who is pushed away.",
     ("A new commandment I give to you, that you love one another.", "John 13:34"), []),
    ("Kindness to animals", "Animals are God’s creatures and deserve to be treated like family. Room to move, clean water, good food, care when sick, no cruelty. Even animals raised for food should live good lives and be put down gently and ethically.",
     ("A righteous man respects the life of his animal, but the tender mercies of the wicked are cruel.", "Proverbs 12:10"), [("Animal welfare: a human responsibility (AVMA)", "https://www.avma.org/resources-tools/pet-owners/animalwelfare"), ("AVMA animal welfare principles", "https://www.avma.org/resources-tools/avma-policies")]),
    ("Caring for the earth", "The earth is the Lord’s, and we are its caretakers. Clean air and water, healthy soil, clean energy from the sun, and things made to be repaired and reused instead of thrown away.",
     ("Yahweh God took the man, and put him into the garden of Eden to cultivate and keep it.", "Genesis 2:15"), [("Reduce, reuse, recycle (EPA)", "https://www.epa.gov/recycle"), ("Laudato si’: on care for our common home", "https://www.vatican.va/content/francesco/en/encyclicals/documents/papa-francesco_20150524_enciclica-laudato-si.html")]),
    ("Feeding the hungry, with real food", "Everyone should have enough good, honest food: grown with care, close to home, without junk added. Sharing food was at the heart of the first Christian communities.",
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
    ("How congregations spend their money", "A congregational finance journal", "https://www.churchlawandtax.com/manage-finances/budgets/a-peek-inside-how-churches-spend-their-money/",
     "Congregation budget surveys find that staff salaries and benefits are usually the largest expense, with buildings and facilities next. Programs and outside giving take smaller shares."),
    ("Study: congregations use half their budget to pay their staff", "A Christian culture magazine", "https://www.relevantmagazine.com/culture/study-churches-use-half-their-budget-pay-their-staff/",
     "A report on congregational finance research finding that, on average, about half of a congregation’s budget goes to staff pay."),
    ("Prayer and other faith practices", "A large national survey of faith in America", "https://www.pewresearch.org/religion/2025/02/26/prayer-and-other-religious-practices/",
     "A large 2023-24 survey of American faith life, including how often people pray and take part in prayer or Bible study groups. Many Christians pray daily even when they rarely attend services."),
    ("How often people join prayer and Scripture study groups", "A large national survey of faith in America", "https://legacy.pewresearch.org/religion/religious-landscape-study/christians/christian/frequency-of-participation-in-prayer-scripture-study-or-religious-education-groups",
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
    ("Statement on the treaty banning nuclear weapons", "A worldwide council of Christian denominations", "https://www.oikoumene.org/resources/documents/statement-on-treaty-on-the-prohibition-of-nuclear-weapons-and-on-2017-nobel-peace-prize-awarded-to-the-international-campaign-to-abolish-nuclear-weapons",
     "The fellowship of hundreds of Protestant and Orthodox denominations welcomed the ban treaty and urged every country to sign it."),
    ("Restriction of political campaign intervention by 501(c)(3) organizations", "Internal Revenue Service", "https://www.irs.gov/charities-non-profits/charitable-organizations/restriction-of-political-campaign-intervention-by-section-501c3-tax-exempt-organizations",
     "Charities, including congregations, may not support or oppose candidates for office. One of our checks is that a cause stays out of politics entirely."),
]


def research():
    items = "".join(f'<div class="card"><h3><a href="{esc(u)}" rel="noopener">{esc(t)}</a></h3><p style="font-size:14px">{esc(who)}</p><p>{esc(s)}</p></div>'
                    for t, who, u, s in RESEARCH)
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Research</span><h1 class="sm">Research</h1>
<p class="lede">The public sources behind what we say, summarized in our own words.</p></div></section>
<section class="sec"><div class="cards">{items}</div>
<p class="sub" style="margin-top:28px;font-size:15px">Our summaries are public domain (CC0). Each original source belongs to its authors.</p></section>
<section class="sec" id="project-atom-organization-model" aria-labelledby="project-atom-organization-model-title">
  <h2 id="project-atom-organization-model-title">Project ATOM: organization model</h2>
  <details class="card">
    <summary>Working notes on the team model</summary>
    <p>These are working notes, not a job listing or an announcement that the model is operating.</p>
    <p>The proposal separates hourly compensation for time worked from daily Bitcoin rewards. Individual contribution and how the operation performs would both inform those rewards.</p>
    <p>The benefits plan includes food during employment. Lodging, a vehicle and electronics are planned for later, for the duration of employment.</p>
  </details>
</section>"""
    write(os.path.join(OUT, "research", "index.html"), pg(f"Research | {NAME}", "The public research behind our daily sermons, prayer groups and giving.", body, "/research/"))


def privacy():
    body = f"""<section class="priv"><h1 class="sm">Privacy</h1><p>This site is simple. No cookies, no ads, no accounts and no tracking scripts. We never sell information.</p>
<h2>Visitor count</h2><p>The page shows a running count of visitors. We store only the total, nothing about you.</p>
<h2>BioLock</h2><p>We use BioLock only to make sure each person gets one vote per group, and for nothing else. Your face or fingerprint never leaves your device. We keep only a random key and which groups that key voted on. No name, email, phone number or password.</p>
<h2>Groups</h2><p>When you add a group, we publish what you type: the name, place, time and description. We keep a scrambled code made from your connection, never the address itself, to limit spam to 3 new groups a day.</p>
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
    for f in ("money-live.v1.js", "money-live.v1.css"):  # shared live money widget (tools/money-live)
        shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "money-live", f), os.path.join(OUT, "assets"))


if __name__ == "__main__":
    assets(); home(); sermons_page(); groups(); groups_page(); unlock_page(); giving(); your_congregation(); conservation(); animals(); body_page(); question_page(); love_page(); fear_page(); parks_page(); choice_page(); sins_page(); money_page(); teachings(); stand(); start(); research(); privacy()
    print("built", OUT)
