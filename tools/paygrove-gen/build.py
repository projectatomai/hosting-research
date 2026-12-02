# Builds the static pages of domain-sites/paygrove.ai (not the app or rate pages, which are hand-written).
# python3 tools/paygrove-gen/build.py
import os, html
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "domain-sites", "paygrove.ai")
D = "https://paygrove.ai"
LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#0f3d2e"/>'
        '<circle cx="16" cy="23" r="5" fill="#e0a526"/><path d="M16 18V10" stroke="#e8f3ec" stroke-width="2" stroke-linecap="round"/>'
        '<path d="M16 13c0-4.2 3-6.6 7.4-6.6 0 4.2-3 6.6-7.4 6.6z" fill="#7fd1a3"/><path d="M16 15.2c0-3.4-2.6-5.4-6.2-5.4 0 3.4 2.6 5.4 6.2 5.4z" fill="#7fd1a3"/></svg>')
FAV = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%230f3d2e'/%3E"
       "%3Ccircle cx='16' cy='23' r='5' fill='%23e0a526'/%3E%3Cpath d='M16 18V10' stroke='%23e8f3ec' stroke-width='2' stroke-linecap='round'/%3E"
       "%3Cpath d='M16 13c0-4.2 3-6.6 7.4-6.6 0 4.2-3 6.6-7.4 6.6z' fill='%237fd1a3'/%3E%3Cpath d='M16 15.2c0-3.4-2.6-5.4-6.2-5.4 0 3.4 2.6 5.4 6.2 5.4z' fill='%237fd1a3'/%3E%3C/svg%3E")
NAV = [("/how-it-works/", "How it works"), ("/fair-pay/", "Fair pay"), ("/learn/", "Bitcoin basics"), ("/rate/", "Rate a visit"), ("/app/", "Team app")]

def head(path, title, desc, extra=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == path else ""}>{t}</a>' for h, t in NAV)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{D}{path}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Paygrove">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{D}{path}"><meta property="og:image" content="{D}/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f3d2e">
<link rel="icon" href="{FAV}">
<link rel="manifest" href="/app/manifest.webmanifest">
<link rel="stylesheet" href="/assets/site.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="wrap">
<header class="top"><a class="brand" href="/">{LOGO}Paygrove</a><nav class="main" aria-label="Main">{nav}</nav></header>
</div>
<main id="main">
'''

FOOT = '''</main>
<div class="wrap"><footer class="site">&copy; Paygrove <span aria-hidden="true">·</span> <a href="/careers/">Careers</a></footer></div>
<script src="/assets/count.js" defer></script>
</body>
</html>
'''
DIAGRAM = '''<figure class="flow" aria-label="How the weekly Bitcoin bonus is worked out">
<div class="fcol">
<div class="fbox"><b>Customer reviews</b><span>Stars from customers after each visit</span><em>60% of your score</em></div>
<div class="fbox"><b>Peer reviews</b><span>Teammates rate how you work together</span><em>40% of your score</em></div>
</div>
<div class="fop" aria-hidden="true"><span class="fa">→</span></div>
<div class="fbox mid"><b>Your score</b><span>0 to 100, from the last four weeks of reviews</span></div>
<div class="fop" aria-hidden="true">×</div>
<div class="fbox mid"><b>Your tier</b><span>Explorer, Builder or Guide. Higher tier, more bonus shares</span></div>
<div class="fop" aria-hidden="true">=</div>
<div class="fbox gold"><b>Weekly Bitcoin bonus</b><span>Paid every Friday, shown in dollars, paid by the company</span></div>
<div class="fbase"><b>Plus your guaranteed wage</b><span>At least the minimum wage where you work, through normal payroll. Reviews and tier never lower it.</span></div>
</figure>'''
RANKS_HTML = '''<div class="ranks">
<div class="rank"><i>1</i><b>Explorer</b><span>Everyone starts here, learning the work. 1 bonus share.</span></div>
<div class="rank"><i>2</i><b>Builder</b><span>Growing: steady high scores and teammates’ backing. 1½ bonus shares.</span></div>
<div class="rank"><i>3</i><b>Guide</b><span>On the way to mastery, helping others grow. 2 bonus shares.</span></div>
</div>'''

def ic(d): return f'<div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg></div>'
I_SHIELD = '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>'
I_COIN = '<circle cx="12" cy="12" r="9"/><path d="M12 7v10M9.5 9.5h4a1.5 1.5 0 010 3h-3a1.5 1.5 0 000 3h4"/>'
I_STAR = '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>'
I_HEART = '<path d="M20.5 8.5c0 5-8.5 11-8.5 11s-8.5-6-8.5-11A4.5 4.5 0 0112 6a4.5 4.5 0 018.5 2.5z"/>'
I_QR = '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3M21 14v7h-4M14 18v3"/>'
I_SCALE = '<path d="M12 3v18M5 7h14M5 7l-3 7a3.5 3.5 0 006 0zM19 7l-3 7a3.5 3.5 0 006 0z"/>'
I_LOCK = '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 018 0v3"/>'
I_BOOK = '<path d="M4 5a2 2 0 012-2h13v16H6a2 2 0 00-2 2z"/><path d="M4 19V5"/>'
I_USD = '<path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/><circle cx="12" cy="12" r="9"/>'

def write(rel, s):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(s)

ORG = '''<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Paygrove","url":"https://paygrove.ai","logo":"https://paygrove.ai/img/og.jpg","description":"Fair pay, weekly Bitcoin bonuses shown in dollars, and no-tip customer ratings."}</script>
'''

# ---------------- Home ----------------
write("index.html", head("/", "Paygrove | Fair pay you can see", "Paygrove pays team members a guaranteed wage plus weekly Bitcoin bonuses shown in dollars, and lets customers thank great service with a rating instead of a tip.", ORG) + f'''<div class="wrap">
<section class="hero">
<div>
<p class="status">In development. No real money moves yet.</p>
<h1>Fair pay you can see.</h1>
<p class="lede">A guaranteed wage, a weekly Bitcoin bonus shown in plain dollars, and a simple way for customers to say thank you without spending a cent. No tip jars. No tip screens.</p>
<div class="btns"><a class="btn" href="/how-it-works/">How it works</a><a class="btn o" href="/rate/">Rate a visit</a></div>
</div>
<div class="art"><img src="/img/hero.webp" width="1536" height="1024" alt="A dog groomer in a bright salon smiling at her phone during a short break"></div>
</section>
</div>

<section class="sec"><div class="wrap">
<p class="eyebrow">How Paygrove works</p>
<h2>Do great work, earn more Bitcoin.</h2>
<p class="sub">Your wage is always guaranteed. On top of it, a weekly Bitcoin bonus grows with what customers and teammates say about your work, and with your tier. There are only three tiers.</p>
{DIAGRAM}
{RANKS_HTML}
<p style="margin-top:22px"><a class="btn o" href="/how-it-works/">See the full rules</a></p>
</div></section>

<section class="sec"><div class="wrap split">
<div class="photo"><img src="/img/rate.webp" width="1536" height="1024" alt="A customer holding a phone above a receipt with a small printed code on a shop counter" loading="lazy"></div>
<div>
<p class="eyebrow">For customers</p>
<h2>Say thanks in ten seconds.</h2>
<p class="sub">Scan the code on your receipt or tap the link in your text or email. Pick a rating. That’s it. No app, no account, no tip.</p>
<ol class="steps">
<li><b>Open your link</b><span>Each visit gets its own one-time link.</span></li>
<li><b>Tap a rating</b><span>Big, simple buttons. Add a note if you like.</span></li>
<li><b>Done</b><span>Great ratings raise that person’s weekly bonus. The company pays it, not you.</span></li>
</ol>
<p style="margin-top:22px"><a class="btn o" href="/rate/">Rate a visit</a></p>
</div>
</div></section>

<section class="sec"><div class="wrap">
<p class="eyebrow">Our promises</p>
<h2>What a rating can never do.</h2>
<p class="sub">Ratings are a way to reward great work. They are not a way to take pay away.</p>
<div class="never">
<div>Lower your hourly wage</div><div>Take back pay you’ve earned</div><div>Touch your wallet balance</div><div>Claw back a bonus already paid</div>
</div>
<p class="sub">A low rating only counts after it is checked, and you can always dispute it. If the facts are unclear, the team member gets the benefit of the doubt. <a href="/how-it-works/#safeguards">Read the safeguards</a>.</p>
</div></section>

<section class="sec"><div class="wrap split">
<div>
<p class="eyebrow">The team app</p>
<h2>Dollars first. Always.</h2>
<p class="sub">Your bonus is held in Bitcoin, but the app shows what it’s worth in U.S. dollars, right now. Bitcoin amounts and rates are one tap away when you want them. The point is to show what your money can buy, not to get you trading.</p>
<div class="cards" style="grid-template-columns:1fr 1fr">
<div class="card"><h3>See every paycheck</h3><p>Wage, score, tier and Bitcoin bonus, week by week.</p></div>
<div class="card"><h3>Your wallet</h3><p>Hold, send, or turn Bitcoin into dollars through supported providers.</p></div>
<div class="card"><h3>Your ratings</h3><p>See each rating and dispute any you think is wrong.</p></div>
<div class="card"><h3>Learn as you go</h3><p>Short lessons on fees, price swings, taxes and keeping it safe.</p></div>
<div class="card"><h3>Team chat</h3><p>Channels for your crew, shout-outs, GIFs and shift swaps. Friendly, not corporate.</p></div>
<div class="card"><h3>Tap to pay</h3><p>Customers tap their phone to a team member’s phone to pay, then rate the visit. No kiosks, no tip screens.</p></div>
<div class="card"><h3>Passkey sign-in</h3><p>Your face or fingerprint is your login. No usernames, no passwords.</p></div>
</div>
<p style="margin-top:22px"><a class="btn" href="/app/">See the team app</a></p>
</div>
<div class="photo"><img src="/img/payday.webp" width="1536" height="1024" alt="A plumber sitting on the tailgate of a work truck at sunset, smiling at his phone" loading="lazy"></div>
</div></section>

<section class="sec"><div class="wrap split">
<div class="photo"><img src="/img/crew.webp" width="1536" height="1024" alt="A home-repair crew of four having a cheerful morning huddle beside a service van" loading="lazy"></div>
<div>
<p class="eyebrow">Fair pay. No tipping.</p>
<h2>One policy, every company.</h2>
<p class="sub">Every company that pays through Paygrove follows the same promise: part-time roles up to 39 hours a week, a guaranteed wage, weekly performance bonuses funded by the company, and no tips asked for or accepted. Customers never see a tip prompt.</p>
<p><a class="btn o" href="/fair-pay/">Read the fair pay policy</a></p>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="callout"><b>Where things stand.</b> Paygrove is being built now. The site, the team app preview and the rating pages are live so people can see exactly how it will work. Wages and bonuses will go through a licensed payroll provider, and no real money moves through Paygrove until every legal and tax check is done.</div>
</div></section>
''' + FOOT)

# ---------------- How it works ----------------
write("how-it-works/index.html", head("/how-it-works/", "How Paygrove works | Wages, bonuses and ratings", "How Paygrove pays a guaranteed wage plus a weekly Bitcoin bonus based on customer reviews, peer reviews and one of three tiers, and how reviews are checked, disputed and protected from fraud.") + f'''<div class="wrap">
<section class="hero" style="padding-bottom:40px">
<div>
<p class="eyebrow">How it works</p>
<h1 class="sm">Simple rules, written down.</h1>
<p class="lede">Here is exactly how pay, bonuses and ratings fit together, and how we keep the system fair for team members and customers.</p>
</div>
<div class="art"><img src="/img/crew.webp" width="1536" height="1024" alt="A home-repair crew having a morning huddle beside a service van"></div>
</section>
</div>

<section class="sec"><div class="wrap prose">
<h2 id="pay">1. Your pay each week</h2>
<p>Your pay has two parts. The wage is fixed. The Bitcoin bonus grows with your reviews and your tier.</p>
''' + DIAGRAM + '''
<table class="t">
<tr><th>Part</th><th>How it’s paid</th><th>Can reviews change it?</th></tr>
<tr><td><b>Guaranteed wage</b></td><td>Hourly, in U.S. dollars, through regular payroll with normal tax withholding. At or above the legal minimum wage where you work, plus overtime as the law requires.</td><td>Never.</td></tr>
<tr><td><b>Weekly Bitcoin bonus</b></td><td>Your score × your tier’s bonus shares × the value of one share, set by your company and shown to the team. Paid every Friday in Bitcoin to your wallet, shown in dollars.</td><td>Only the current week’s unpaid bonus. It never goes below zero.</td></tr>
</table>
<p>Bonuses are wages too. They show on your pay stub at their dollar value on the day they’re paid, and taxes are withheld and reported the same way as the rest of your pay.</p>

<h2 id="score">2. Your score: customers and teammates</h2>
<p>Your score runs from 0 to 100 and uses the last four weeks of reviews, so one bad day can’t sink it.</p>
<table class="t">
<tr><th>Part of your score</th><th>Where it comes from</th><th>Weight</th></tr>
<tr><td><b>Customer reviews</b></td><td>After each visit, the customer can give 1 to 5 stars through a one-time link. No app, no account, no tip.</td><td>60%</td></tr>
<tr><td><b>Peer reviews</b></td><td>Each week, teammates who worked with you can give 1 to 5 stars on teamwork, care and reliability, with an optional note.</td><td>40%</td></tr>
</table>
<p>Five stars counts as 100 and one star counts as 0. Customer reviews of 1 or 2 stars count only after they’re checked. No reviews in a week? Your score stays where it was.</p>
<ul>
<li><b>Peer reviews are private.</b> You see the stars and notes, not who wrote them. Managers can’t see who wrote what either.</li>
<li><b>One review per teammate per week.</b> You can’t review yourself, and trading five-star reviews or ganging up on someone is flagged and removed.</li>
</ul>
<div class="callout"><b>Example.</b> Maya’s customers gave her 4.8 stars on average (that’s 95) and her teammates 4.6 stars (that’s 90). Her score is 95 × 60% + 90 × 40% = 93. She’s a Builder (tier 2), so her bonus this week is 93% of 1½ shares.</div>

<h2 id="tiers">3. Three tiers</h2>
<p>There are only three tiers. Your tier sets how many bonus shares you get each week.</p>
''' + RANKS_HTML + '''
<ul>
<li><b>Moving up</b> is reviewed every three months. It looks at your score over that time and at what your teammates say.</li>
<li><b>Moving down</b> only happens after a full three months of low scores, with written notice first and the right to dispute it.</li>
<li>Your tier never lowers your wage.</li>
</ul>

<h2 id="safeguards">4. Safeguards for team members</h2>
<div class="never">
<div>No cut to hourly wages</div><div>No cut to earned pay</div><div>No cut to wallet balances</div><div>No clawback of paid bonuses</div>
</div>
<ul>
<li><b>Low ratings are checked first.</b> A 1 or 2 star rating is held for review before it counts. The reviewer looks at the visit record and any note from the customer.</li>
<li><b>You see every rating.</b> Each one shows in your app with the date, the visit and any comment. Customer contact details stay private.</li>
<li><b>Things outside your control don’t count against you.</b> Prices, wait times caused by scheduling, weather and company policies are filtered out.</li>
<li><b>Ratings only follow the law.</b> Where local law limits how bonuses can change, the stricter rule wins, and a low rating simply won’t lower anything.</li>
</ul>

<h2 id="disputes">5. Disputing a review</h2>
<div class="split top" style="gap:28px">
<ol class="steps">
<li><b>Tap “Dispute”</b><span>Any rating in your app, within 14 days. Say what happened in your own words.</span></li>
<li><b>The rating is paused</b><span>A disputed rating has no effect on your bonus while it’s reviewed.</span></li>
<li><b>Someone fair reviews it</b><span>A trained reviewer outside your own team, never your direct manager.</span></li>
<li><b>Decision in 5 business days</b><span>You get the reason in writing. If it’s unclear, you win.</span></li>
</ol>
<div class="photo"><img src="/img/dispute.webp" width="1536" height="1024" alt="Two coworkers talking calmly at a break room table" loading="lazy"></div>
</div>
<p>Disputes never count against you, and nobody can be punished for raising one. You can also ask for a second review by a different person.</p>

<h2 id="fraud">6. Keeping reviews honest</h2>
<ul>
<li><b>One visit, one link.</b> Each rating link is signed, tied to one real completed visit, works once, and expires after 14 days.</li>
<li><b>Links go to the customer.</b> Links are sent only to the contact the customer gave, or printed on their receipt. Team members can’t send or see them.</li>
<li><b>Unusual patterns are flagged.</b> Bursts of ratings, many ratings from one device, or ratings from people connected to the team member are set aside for review.</li>
<li><b>Nobody can edit a rating.</b> Not managers, not team members. Every change, review and decision is logged.</li>
<li><b>No personal tracking.</b> We don’t use ad trackers. Rating pages keep only what’s needed to check the rating.</li>
</ul>

<h2 id="wallet">7. Your wallet, your choice</h2>
<p>When you sign up, you choose where your Bitcoin goes: <b>we create a wallet for you</b> with your account (your passkey locks its backup, nothing to write down), or <b>you paste the address of a wallet you already have</b> and bonuses go straight there. You can switch any time.</p>
<p>Bonuses paid to your Paygrove wallet land in the app. You can keep them there, send them to another wallet you control, spend them where Bitcoin is accepted, or turn them into dollars through a supported provider. <a href="/learn/">Learn the basics</a> before you move anything.</p>
</div></section>
''' + FOOT)

# ---------------- Fair pay ----------------
write("fair-pay/index.html", head("/fair-pay/", "Fair pay. No tipping. | Paygrove", "The fair pay policy every Paygrove company follows: part-time roles, a guaranteed wage, weekly company-funded Bitcoin bonuses, and no tips.") + f'''<div class="wrap">
<section class="hero" style="padding-bottom:40px">
<div>
<p class="eyebrow">Our employment policy</p>
<h1 class="sm">Fair pay. No tipping.</h1>
<p class="lede">The same promise at every company that pays through Paygrove. Good work is rewarded by the company, never by asking customers for more.</p>
</div>
<div class="art"><img src="/img/payday.webp" width="1536" height="1024" alt="A plumber smiling at his phone on the tailgate of his truck"></div>
</section>
</div>
<section class="sec"><div class="wrap prose">
<h2>The policy</h2>
<div class="never yes">
<div>Part-time, up to 39 hours</div><div>A guaranteed wage</div><div>Weekly Bitcoin bonuses</div><div>Rewards paid by the company</div><div>Thanks through ratings</div>
</div>
<ol class="steps">
<li><b>Part-time roles.</b><span>Every role is part-time, up to 39 hours a week.</span></li>
<li><b>A guaranteed wage.</b><span>Every team member gets a steady hourly wage that meets or beats every wage law where they work, paid through normal payroll.</span></li>
<li><b>Weekly Bitcoin bonuses.</b><span>On top of that wage, team members get a bonus every week, shown in dollars and paid in Bitcoin. It grows with customer reviews, peer reviews and tier (there are three).</span></li>
<li><b>No tips.</b><span>Team members don’t ask for or accept tips. Customers never see a tip jar, tip line or tip screen.</span></li>
<li><b>Thanks without spending.</b><span>Customers who loved the service can leave a rating. Great ratings raise that person’s bonus.</span></li>
<li><b>The company pays the reward.</b><span>Every bonus comes from the company. Customers never pay extra for good service.</span></li>
<li><b>Holistic health care.</b><span>Team members get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</span></li>
</ol>
<h2>What it means for customers</h2>
<p>The price you see is the whole price. Nobody will hand you a screen asking for 20%. If someone did a great job, a quick rating is the best way to thank them, and it costs you nothing.</p>
<h2>What it means for team members</h2>
<p>You know what you’ll earn before the week starts. Great weeks earn more. Hard weeks never take away what you’re owed. You can always dispute a rating, and you can always see how your bonus was worked out. <a href="/how-it-works/">See the full rules</a>.</p>
<h2>Bonuses and taxes</h2>
<p>Bonuses are part of your pay. They are reported at their dollar value when paid, and taxes are withheld the same way as your wage, so there are no surprises at tax time.</p>
<h2>New to Bitcoin?</h2>
<p>Read <a href="/learn/">Bitcoin basics</a>: what it is, how to keep it safe, how to turn it into dollars, and what fees, price swings and taxes mean for you.</p>
</div></section>
''' + FOOT)

# ---------------- Learn ----------------
lessons = [
("hold", "Hold Bitcoin without a bank", "Bitcoin lives in a wallet, not a bank account. Your Paygrove wallet works on your phone. You don’t need a bank account to receive your bonus or to keep it.",
 "<p>A wallet holds the keys that prove the Bitcoin is yours. Think of it like the key to a safe: whoever has the key can open it. That’s why your Paygrove wallet keeps a locked backup, opened only by your passkey.</p>"),
("send", "Send it to another wallet", "You can move your Bitcoin to any other wallet you control, like a hardware wallet or another app.",
 "<p>Every wallet has an address, a long string of letters and numbers or a QR code. Always copy and paste or scan it, never type it by hand, and send a small test amount first. Bitcoin sent to the wrong address can’t be pulled back.</p><p>Sending uses a network fee. The app shows the fee in dollars before you confirm.</p>"),
("spend", "Spend it where it’s accepted", "Some shops, websites and services take Bitcoin directly. You scan their code and confirm the amount in dollars.",
 "<p>Most places still want dollars, so spending usually means converting first. Spending Bitcoin can count as selling it for tax purposes, so the app keeps a record for you.</p>"),
("convert", "Turn it into dollars", "Supported providers can convert your Bitcoin into U.S. dollars and send them to a bank account or debit card.",
 "<p>The app will show the provider’s rate and fee in dollars before you agree, so you know exactly how many dollars you’ll get. Providers are licensed and may ask you to verify your identity the first time.</p>"),
]
L = "".join(f'<div class="card" id="{i}"><h3>{t}</h3><p>{p}</p></div>' for i, t, p, _ in lessons)
LD = "".join(f'<h3>{t}</h3>{d}' for i, t, p, d in lessons)
write("learn/index.html", head("/learn/", "Bitcoin basics | Paygrove", "Plain-English Bitcoin basics for team members: holding, sending, spending and converting Bitcoin, plus fees, price swings, taxes, wallet security and passkey-locked backups.") + f'''<div class="wrap">
<section class="hero" style="padding-bottom:40px">
<div>
<p class="eyebrow">Bitcoin basics</p>
<h1 class="sm">What your bonus is, and what you can do with it.</h1>
<p class="lede">Plain English, no hype. Your bonus is paid in Bitcoin and always shown in dollars. Here’s what that means for you.</p>
</div>
<div class="art"><img src="/img/learn.webp" width="1536" height="1024" alt="A young woman at a kitchen table carefully writing on a small paper card"></div>
</section>
</div>
<section class="sec"><div class="wrap">
<h2>Four things you can do</h2>
<p class="sub">It’s your money. You choose what happens to it.</p>
<div class="cards">{L}</div>
</div></section>
<section class="sec"><div class="wrap prose">
{LD}
<h2 id="fees">Fees</h2>
<p>Moving Bitcoin isn’t free. Sending it pays a network fee that changes with how busy the network is. Converting it to dollars usually has a provider fee or a spread. Paygrove always shows the full cost in dollars before you confirm. Paying your bonus into your wallet costs you nothing.</p>
<h2 id="volatility">Price swings</h2>
<p>Bitcoin’s price in dollars moves up and down, sometimes a lot in a single day. A bonus worth $100 today could be worth more or less next week. That’s why the app shows today’s dollar value first. If you need that money for rent or bills, you can turn it into dollars soon after it arrives. Holding Bitcoin is your choice, not a requirement, and we’ll never push you to trade.</p>
<div class="callout warn"><b>Good rule of thumb:</b> don’t hold more in Bitcoin than you could handle seeing drop by half. Keep money for bills in dollars.</div>
<h2 id="taxes">Taxes</h2>
<ul>
<li><b>When you get it:</b> your bonus is taxable pay at its dollar value on the day it’s paid. It shows on your pay stub and your year-end tax form, and taxes are withheld for you.</li>
<li><b>When you sell, spend or convert it:</b> if the price went up since you got it, the gain may be taxable. If it went down, you may have a loss.</li>
<li><b>Records:</b> the app keeps the date and dollar value of everything that comes in and goes out, so you or your tax preparer have what you need.</li>
</ul>
<p class="small">This is general information, not tax advice. Rules differ by state and change over time.</p>
<h2 id="security">Keeping your wallet safe</h2>
<div class="split top" style="gap:28px">
<ul>
<li>Lock the app with your phone’s face, fingerprint or passcode.</li>
<li>Sign in with your passkey (your face or fingerprint). There’s no password to steal.</li>
<li>Never share a passkey setup link or any recovery words with anyone, including anyone who says they work for us. We will never ask.</li>
<li>Watch out for messages that rush you or promise to double your money. Those are scams.</li>
<li>Check addresses carefully, and send a small test first.</li>
</ul>
<div class="photo"><img src="/img/secure.webp" width="1536" height="1024" alt="A small fireproof box on a shelf holding a folded paper card and a steel plate" loading="lazy"></div>
</div>
<h2 id="recovery">Your backup, locked by your passkey</h2>
<p>Every wallet has secret keys. Most apps make you write down 12 or 24 recovery words and keep them safe forever. With Paygrove you don’t have to.</p>
<ul>
<li>When you create your wallet, your phone locks a backup of its keys with your passkey (your face or fingerprint) and stores the locked backup with us.</li>
<li>Only your passkey can open it. We keep a locked box we can’t open, so nobody here can see or move your Bitcoin.</li>
<li>Your passkey syncs through your phone’s password manager. On a new phone, sign in with it and your wallet comes back.</li>
<li>Keep your phone’s password manager account safe, and add a second device you trust, so you never lose your passkey.</li>
</ul>
<p>Moving from another wallet app? Enter its recovery words once, and from then on your passkey keeps the backup.</p>
<h2>Questions?</h2>
<p>The team app has short lessons on each of these, and you can ask your own AI assistant to explain anything here in more detail.</p>
</div></section>
''' + FOOT)

# ---------------- Privacy ----------------
write("privacy/index.html", head("/privacy/", "Privacy | Paygrove", "How Paygrove handles information on this site, the rating pages and the team app.") + '''<div class="wrap"><section class="prose" style="padding:24px 0 60px">
<h1 class="sm">Privacy</h1>
<p>We keep this short because we keep very little.</p>
<h2>This website</h2>
<p>No ad trackers, no analytics scripts and no cookies for tracking. We count page views as a single number per page, with no cookies and no personal details. The site is hosted on Cloudflare, which keeps standard server logs for security.</p>
<h2>Rating pages</h2>
<p>When you rate a visit we keep the rating, any note you write, the visit it belongs to, and the time. We use basic signals such as how many ratings come from one network to stop fraud, and we don’t sell or share them. Team members see your rating and note, never your contact details.</p>
<h2>Team app</h2>
<p>Team chat messages are visible to your company’s team and kept until they’re deleted. Sign-in uses passkeys, so we never hold a password; your face or fingerprint never leaves your device.</p>
<p>For team members we keep what’s needed to pay you correctly and follow the law: pay records, bonus records, ratings, disputes, wallet activity and tax records. Payroll and money conversion are handled by licensed partners who follow their own privacy rules. Your wallet backup is locked on your phone with your passkey before it reaches us. We store it but can’t open it, and only you can get it back.</p>
<h2>Careers requests</h2>
<p>If you send a request on our Careers page, we keep your message so we can reply.</p>
<h2>Your choices</h2>
<p>You can ask us to show you, correct or delete what we hold about you, except records the law requires us to keep, such as pay and tax records.</p>
</section></div>
''' + FOOT)

# ---------------- Careers ----------------
write("careers/index.html", head("/careers/", "Careers | Paygrove", "Careers at Paygrove. Send us a short request to work with us.", '<link rel="stylesheet" href="/careers/careers.css">\n') + '''<div class="cr">
<h1>Careers</h1>
<p>We’re always glad to hear from people who want to build with us. Tell us what kind of work you’d like to do and how we can reach you.</p>
<p class="cr-bonus">All our roles are part-time, up to 39 hours a week. Team members can earn Bitcoin bonuses based on performance, and get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</p>
<form id="cr-form" novalidate>
<label for="cr-request">Your request</label>
<textarea id="cr-request" name="request" required maxlength="4000" placeholder="What work would you like to do with us? Add an email or phone number so we can reply."></textarea>
<div class="cr-hp" aria-hidden="true"><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></div>
<button type="submit">Send request</button>
<p id="cr-msg" class="cr-msg" role="status" aria-live="polite"></p>
</form>
</div>
<script src="/careers/careers.js" defer></script>
''' + FOOT)

# ---------------- 404 ----------------
write("404.html", head("/404", "Page not found | Paygrove", "This page doesn’t exist.") + '''<div class="wrap"><section style="padding:60px 0 90px"><h1 class="sm">We couldn’t find that page.</h1><p class="lede">If you were trying to rate a visit, check the link on your receipt, text or email, or enter your code.</p><div class="btns"><a class="btn" href="/rate/">Rate a visit</a><a class="btn o" href="/">Home</a></div></section></div>
''' + FOOT)

# ---------------- Rate ----------------
write("rate/index.html", head("/rate/", "Rate your visit | Paygrove", "Rate a visit in seconds. No app, no account, no tip. Great ratings raise the team member’s bonus, paid by the company.", '<meta name="robots" content="noindex">\n<link rel="stylesheet" href="/assets/rate.css">\n') + """<div class="wrap rate">
<section id="r-start">
<p class="eyebrow">Rate your visit</p>
<h1 class="sm">Say thanks in ten seconds.</h1>
<p class="lede">No app, no account and no tip. Your rating is the thank-you.</p>
<div id="r-loading" class="callout" hidden>Checking your link…</div>
<div id="r-err" class="callout warn" role="alert" hidden></div>
<form id="r-code" class="r-codeform">
<label for="r-code-in">Enter the code from your receipt</label>
<div class="r-row"><input id="r-code-in" name="code" autocomplete="off" autocapitalize="characters" inputmode="text" placeholder="K7Q2-M9XA" maxlength="40"><button class="btn" type="submit">Continue</button></div>
<p class="small">Or scan the QR code on your receipt, or tap the link in your text or email.</p>
</form>
<p id="r-sample-wrap"><button id="r-sample" class="btn o" type="button">Try a sample visit</button></p>
</section>

<section id="r-form-wrap" hidden>
<p class="r-sample-badge" id="r-test" hidden>Sample visit. Nothing is recorded.</p>
<p class="eyebrow" id="r-where"></p>
<h1 class="sm" id="r-q">How was your visit?</h1>
<form id="r-form">
<fieldset class="stars"><legend class="small">Tap a rating</legend>
<div class="r-stars" role="radiogroup">
<label><input type="radio" name="stars" value="5"><span><b>★★★★★</b>Great</span></label>
<label><input type="radio" name="stars" value="4"><span><b>★★★★</b>Good</span></label>
<label><input type="radio" name="stars" value="3"><span><b>★★★</b>Okay</span></label>
<label><input type="radio" name="stars" value="2"><span><b>★★</b>Not good</span></label>
<label><input type="radio" name="stars" value="1"><span><b>★</b>Poor</span></label>
</div></fieldset>
<label for="r-note" class="r-notelabel">Anything you’d like to add? <span class="small">(optional)</span></label>
<textarea id="r-note" name="note" maxlength="1000" rows="3" placeholder="What stood out?"></textarea>
<div class="r-hp" aria-hidden="true"><label>Leave empty <input name="website" tabindex="-1" autocomplete="off"></label></div>
<button class="btn r-send" type="submit">Send rating</button>
<p id="r-ferr" class="r-ferr" role="alert"></p>
</form>
<p class="small">Your rating and note go to the team. Your contact details never do. <a href="/privacy/">Privacy</a></p>
</section>

<section id="r-done" hidden>
<h1 class="sm" id="r-done-h">Thank you!</h1>
<p class="lede" id="r-done-p"></p>
<div class="callout" id="r-done-test" hidden>This was a sample, so nothing was recorded. When Paygrove opens, the link on your receipt, text or email works the same way.</div>
<p class="small" style="margin-top:20px">Ratings never lower anyone’s wage, earned pay or savings. <a href="/how-it-works/#safeguards">How ratings work</a></p>
</section>

<section class="sec r-how">
<div class="cards">
<div class="card"><h3>No tip, ever</h3><p>The price you paid is the whole price. Great service is rewarded by the company.</p></div>
<div class="card"><h3>Great ratings help</h3><p>A 4 or 5 star rating raises that person’s weekly bonus right away.</p></div>
<div class="card"><h3>Low ratings are checked</h3><p>A 1 or 2 star rating is reviewed first, and the team member can respond.</p></div>
</div>
</section>
</div>
<script src="/assets/rate.js" defer></script>
""" + FOOT)

# ---------------- Team app ----------------
write("app/index.html", head("/app/", "Team app | Paygrove", "The Paygrove team app: your pay, weekly Bitcoin bonus, ratings and team chat, always in dollars first, with passkey sign-in. Preview with sample numbers.", '<link rel="stylesheet" href="/app/app.css">\n<meta name="apple-mobile-web-app-capable" content="yes">\n') + """<div class="wrap">
<div class="app-intro">
<div><p class="eyebrow">Team app preview</p><h1 class="sm">Your pay, in plain dollars.</h1>
<p class="lede">Pay, ratings, wallet and team chat in one place, with passkey sign-in. It runs here on the web and on any phone, and you can add it to your home screen. The numbers below are samples, and nothing here moves real money.</p></div>
</div>
<div class="app" id="app">
<nav class="tabs" aria-label="Team app">
<button data-tab="home" aria-current="page">Home</button><button data-tab="team">Team chat</button><button data-tab="take">Take payment</button><button data-tab="pay">Pay</button><button data-tab="ratings">Ratings</button><button data-tab="wallet">Wallet</button><button data-tab="activity">Activity</button><button data-tab="learn">Learn</button><button data-tab="security">Security</button>
</nav>
<div class="panel" id="panel" tabindex="-1" aria-live="polite"></div>
</div>
<p class="small" style="margin:18px 0 40px">Sample team member and sample Bitcoin price. iPhone and Android apps are in development; this web app will be the same app on every device.</p>
</div>
<script src="/app/app.js" defer></script>
""" + FOOT)

# ---------------- Pay (opened by an NFC tap or QR from a Paygrove phone) ----------------
write("pay/index.html", head("/pay/", "Pay | Paygrove", "Pay with Bitcoin by tapping phones. Shown in dollars.", '<meta name="robots" content="noindex">\n<link rel="stylesheet" href="/assets/rate.css">\n') + """<div class="wrap rate">
<p class="status">Test mode: test coins only, no real value.</p>
<section id="p-none"><h1 class="sm">Pay by tapping phones</h1><p class="lede">Hold your phone to a Paygrove phone, or scan its code. This page opens with the payment ready.</p></section>
<section id="p-req" hidden>
<p class="eyebrow">Payment request</p>
<h1 class="sm" id="p-usd"></h1>
<p class="lede" id="p-for"></p>
<p class="small" id="p-btc"></p>
<div class="btns"><a class="btn" id="p-open" href="#">Pay in my Bitcoin wallet</a><button class="btn o" id="p-copy" type="button">Copy address</button></div>
<p class="small" style="margin-top:14px">The Paygrove app pays with one tap and your face or fingerprint. Any Bitcoin wallet works too.</p>
<div id="p-rate" hidden class="callout" style="margin-top:28px"><b>After you pay:</b> how was your visit? No tip. A great rating raises their bonus, and the company pays it.<p style="margin:14px 0 0"><a class="btn" id="p-rate-a" href="#">Rate your visit</a></p></div>
</section>
</div>
<script src="/assets/pay.js" defer></script>
""" + FOOT)

pages = ["/", "/how-it-works/", "/fair-pay/", "/learn/", "/rate/", "/app/", "/careers/", "/privacy/"]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{D}{p}</loc></url>\n" for p in pages) + "</urlset>\n")
write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /r/\nSitemap: https://paygrove.ai/sitemap.xml\n")
write("llms.txt", """# Paygrove
> Paygrove is a pay and customer-ratings platform in development. Team members get a guaranteed wage through normal payroll, a weekly company-funded Bitcoin bonus always shown in U.S. dollars, that grows with customer reviews (60%), peer reviews (40%) and tier (three tiers). Customers rate visits through a one-time link (receipt QR code, text or email) with no app, no account and no tip.

- [How it works](https://paygrove.ai/how-it-works/): pay parts, score, three tiers, safeguards, disputes, fraud checks
- [Fair pay. No tipping.](https://paygrove.ai/fair-pay/): the employment policy every Paygrove company follows
- [Bitcoin basics](https://paygrove.ai/learn/): holding, sending, spending, converting, fees, price swings, taxes, security, passkey-locked wallet backup
- [Rate a visit](https://paygrove.ai/rate/): customer rating page
- [Team app](https://paygrove.ai/app/): employee dashboard preview

Ratings never lower wages, earned pay, wallet balances or paid bonuses. Status: in development; no real money moves yet.
""")
print("built", ROOT)
