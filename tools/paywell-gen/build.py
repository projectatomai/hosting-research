# Builds the static pages of domain-sites/paywell.site (not the app or rate pages, which are hand-written).
# python3 tools/paywell-gen/build.py
import os, html
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "domain-sites", "paywell.site")
D = "https://paywell.site"
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#0f3d2e"/><circle cx="16" cy="14.5" r="8.5" fill="#e0a526"/><circle cx="16" cy="14.5" r="6.6" fill="none" stroke="#0f3d2e" stroke-opacity=".35" stroke-width="1"/><path d="M16 9.6l1.5 3.1 3.4.5-2.5 2.4.6 3.4-3-1.6-3 1.6.6-3.4-2.5-2.4 3.4-.5z" fill="#0f3d2e"/><path d="M8.5 25.5c2.2 1.6 4.7 2.4 7.5 2.4s5.3-.8 7.5-2.4" fill="none" stroke="#7fd1a3" stroke-width="2.2" stroke-linecap="round"/></svg>'
FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%230f3d2e'/%3E%3Ccircle cx='16' cy='14.5' r='8.5' fill='%23e0a526'/%3E%3Ccircle cx='16' cy='14.5' r='6.6' fill='none' stroke='%230f3d2e' stroke-opacity='.35' stroke-width='1'/%3E%3Cpath d='M16 9.6l1.5 3.1 3.4.5-2.5 2.4.6 3.4-3-1.6-3 1.6.6-3.4-2.5-2.4 3.4-.5z' fill='%230f3d2e'/%3E%3Cpath d='M8.5 25.5c2.2 1.6 4.7 2.4 7.5 2.4s5.3-.8 7.5-2.4' fill='none' stroke='%237fd1a3' stroke-width='2.2' stroke-linecap='round'/%3E%3C/svg%3E"
NAV = [("/how-it-works/", "How it works"), ("/model/", "Organization model"), ("/fair-pay/", "Fair pay"), ("/learn/", "Bitcoin basics"), ("/rate/", "Rate a visit"), ("/app/", "Team app"), ("/open/", "Open code")]

def head(path, title, desc, extra=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == path else ""}>{t}</a>' for h, t in NAV)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Paywell">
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
<header class="top"><a class="brand" href="/">{LOGO}Paywell</a><nav class="main" aria-label="Main">{nav}</nav></header>
</div>
<main id="main">
'''

FOOT = '''</main>
<div class="wrap"><footer class="site">Paywell</footer></div>
</body>
</html>
'''
DIAGRAM = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bonus_diagram.html'), encoding='utf-8').read().strip()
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

ORG = '''
'''

# ---------------- Home ----------------
write("index.html", head("/", "Paywell | Fair pay you can see", "Paywell pays $100 for every hour worked, taxes included, plus daily Bitcoin bonuses shown in dollars. Free and open to everyone, with no banks, and lets customers thank great service with a rating instead of a tip.", ORG + '<link rel="stylesheet" href="/assets/money-live.v1.css">\n<script defer src="/assets/money-live.v1.js"></script>\n') + f'''<div class="wrap">
<section class="hero">
<div>
<p class="status">Open now in test mode. Test coins only, no real money moves.</p>
<h1>Fair pay you can see.</h1>
<p class="lede">$100 for every hour you work, with your taxes taken care of out of it, a daily Bitcoin bonus shown in plain dollars, and a simple way for customers to say thank you without spending a cent. No tip jars. No tip screens.</p>
<div class="btns"><a class="btn" href="/app/">Start a test team</a><a class="btn o" href="/how-it-works/">How it works</a></div>
</div>
<div class="art"><img src="/img/hero.webp" width="1536" height="1024" alt="A dog groomer in a bright salon smiling at her phone during a short break"></div>
</section>
</div>

<section class="sec"><div class="wrap">
<p class="eyebrow">How Paywell works</p>
<h2>Do great work, earn more Bitcoin.</h2>
<p class="sub">You tell us your hours each week and get $100 for every one, taxes included, no questions asked. On top of it, a daily Bitcoin bonus grows with what customers and teammates say about your work, and with your tier. There are only three tiers.</p>
{DIAGRAM}
{RANKS_HTML}
<p style="margin-top:22px"><a class="btn o" href="/how-it-works/">See the full rules</a></p>
</div></section>

<section class="sec"><div class="wrap split">
<div class="photo"><img src="/img/rate.webp" width="1536" height="1024" alt="A customer tapping a rating on a tablet kiosk at a café counter while the barista smiles" loading="lazy"></div>
<div>
<p class="eyebrow">For customers</p>
<h2>Say thanks in ten seconds.</h2>
<p class="sub">At the end of your visit, the kiosk at the counter asks how it went. Tap a rating. That’s it. Nothing to do on your phone, and no app, no account, no tip.</p>
<ol class="steps">
<li><b>Finish your visit</b><span>The kiosk at the counter opens a rating for your visit only.</span></li>
<li><b>Tap a rating</b><span>Big, simple buttons. Add a note if you like.</span></li>
<li><b>Done</b><span>Great ratings raise that person’s daily bonus. The company pays it, not you.</span></li>
</ol>
<p style="margin-top:22px"><a class="btn o" href="/rate/">Try the kiosk</a></p>
</div>
</div></section>

<section class="sec"><div class="wrap split">
<div>
<p class="eyebrow">Daily check-in</p>
<h2>Thirty seconds at the end of each shift.</h2>
<p class="sub">Before you head home, rate each teammate you worked with today: one to five stars and a kind, honest note if you like. It takes less than a minute, and it is how good teamwork gets noticed.</p>
<ol class="steps">
<li><b>Only people you worked with</b><span>One check-in per teammate per day. You can’t rate yourself.</span></li>
<li><b>Private to your company</b><span>Check-ins stay inside your own team. Nobody outside it ever sees them, and teammates see the stars and notes, not who wrote them.</span></li>
<li><b>Skipping is fine</b><span>A missing check-in is never counted as a yes or a no. It simply doesn’t count.</span></li>
</ol>
</div>
<div class="photo"><img src="/img/checkin.webp" width="1536" height="1024" alt="Two coworkers at a café counter after closing, one tapping stars on a phone while the other smiles" loading="lazy"></div>
</div></section>

<section class="sec"><div class="wrap">
<p class="eyebrow">Our promises</p>
<h2>What a rating can never do.</h2>
<p class="sub">Ratings are a way to reward great work. They are not a way to take pay away.</p>
<div class="never">
<div>Lower your hourly wage</div><div>Move your payday</div><div>Take back pay you’ve earned</div><div>Touch your wallet balance</div><div>Claw back a bonus already paid</div>
</div>
<p class="sub">A low rating only counts after it is checked, and you can always dispute it. If the facts are unclear, the team member gets the benefit of the doubt. <a href="/how-it-works/#safeguards">Read the safeguards</a>.</p>
</div></section>

<section class="sec"><div class="wrap split">
<div>
<p class="eyebrow">The team app</p>
<h2>Dollars first. Always.</h2>
<p class="sub">Your bonus is held in Bitcoin, but the app shows what it’s worth in U.S. dollars, right now. Bitcoin amounts and rates are one tap away when you want them. The point is to show what your money can buy, not to get you trading.</p>
<div class="cards" style="grid-template-columns:1fr 1fr">
<div class="card"><h3>See every paycheck</h3><p>Wage, score, tier and Bitcoin bonus, day by day.</p></div>
<div class="card"><h3>Cash in the mail</h3><p>Your pay is mailed to you in cash, rounded up to the next $100. If it’s lost or never arrives, we send another automatically. No questions asked.</p></div>
<div class="card"><h3>Your wallet, your keys</h3><p>We make a wallet that only you can open, or you use your own. Hold it, send it, or turn it into dollars through a licensed provider.</p></div>
<div class="card"><h3>Your ratings</h3><p>See each rating and dispute any you think is wrong.</p></div>
<div class="card"><h3>Learn as you go</h3><p>Short lessons on fees, price swings, taxes and keeping it safe.</p></div>
<div class="card"><h3>Team chat</h3><p>Channels for your crew, shout-outs, GIFs and shift swaps. Friendly, not corporate.</p></div>
<div class="card"><h3>Take payment</h3><p>The customer pays at the kiosk on the counter, then rates the visit right there. Nothing to do on their phone, and no tip screens.</p></div>
<div class="card"><h3>Daily check-in</h3><p>Rate the teammates you worked with today, in under a minute.</p></div>
<div class="card"><h3>BioLock sign-in</h3><p>Your face or fingerprint is your login. No usernames, no passwords.</p></div>
</div>
<p style="margin-top:22px"><a class="btn" href="/app/">Open the team app</a></p>
</div>
<div class="photo"><img src="/img/payday.webp" width="1536" height="1024" alt="A plumber sitting on the tailgate of a work truck at sunset, smiling at his phone" loading="lazy"></div>
</div></section>

<section class="sec"><div class="wrap split">
<div class="photo"><img src="/img/crew.webp" width="1536" height="1024" alt="A home-repair crew of four having a cheerful morning huddle beside a service van" loading="lazy"></div>
<div>
<p class="eyebrow">Fair pay. No tipping.</p>
<h2>One policy, every company.</h2>
<p class="sub">Every company that pays through Paywell follows the same promise: part-time roles paid by the hour, as much or as little as each person wants up to 39 hours a week, days off whenever they want, $100 for every hour worked, taxes included, daily performance bonuses, paid out automatically funded by the company, and no tips asked for or accepted. Customers never see a tip prompt.</p>
<p><a class="btn o" href="/fair-pay/">Read the fair pay policy</a></p>
</div>
</div></section>

<section class="sec" id="money"><div class="wrap">
<p class="eyebrow">Live</p>
<h2>The dollar, the debt and Bitcoin, right now.</h2>
<p class="sub">Your bonus is paid in Bitcoin. Here is why that matters: the U.S. debt, ticking up live, next to the Bitcoin price and what a dollar still buys.</p>
<div data-money-live style="--ml-accent:#e0a526;--ml-up:#c2410c"></div>
</div></section>

<section class="sec"><div class="wrap">
<div class="callout"><b>Where things stand.</b> The team app works today in test mode: start a team, invite teammates, check in, send rating links, take test payments and chat. It uses Bitcoin’s test network, so the coins have no value. Real pay will be cash in the mail and Bitcoin to your own wallet, with no banks, and no real money moves through Paywell until every legal and tax check is done. Everything we build is open for anyone to copy: <a href="/open/">see the code</a>.</div>
</div></section>
''' + FOOT)

# ---------------- How it works ----------------
write("how-it-works/index.html", head("/how-it-works/", "How Paywell works | Wages, bonuses and ratings", "How Paywell pays $100 an hour, taxes included, plus a daily Bitcoin bonus based on customer reviews, peer reviews and one of three tiers, and how reviews are checked, disputed and protected from fraud.") + f'''<div class="wrap">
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
<h2 id="pay">1. Your pay</h2>
<p>Your pay has two parts. The hourly pay is fixed: $100 for every hour you report, taxes included. The Bitcoin bonus grows with your reviews and your tier.</p>
''' + DIAGRAM + '''
<table class="t">
<tr><th>Part</th><th>How it’s paid</th><th>Can reviews change it?</th></tr>
<tr><td><b>$100 an hour</b></td><td>Each week you report how many hours you worked, just the number, nothing about what you did. You get $100 for every hour, no questions asked. Your taxes are built into that $100: we pay them out of it for you, and you get the rest. Mailed to you in cash, in $100 bills, on the same payday every time, with a pay record.</td><td>Never. Hourly pay and payday never depend on ratings.</td></tr>
<tr><td><b>Daily Bitcoin bonus</b></td><td>Your score × your tier’s bonus shares × the value of one share, set by your company and shown to the team. Paid automatically every day in Bitcoin to your wallet, shown in dollars, and rounded up to the next $100.</td><td>Only today’s bonus, before it’s paid. It never goes below zero.</td></tr>
</table>
<p>Bonuses are wages too. They show on your pay stub at their dollar value on the day they’re paid, and taxes are withheld and reported the same way as the rest of your pay. If you work overtime, these bonuses are counted in your regular rate, so your overtime pay goes up with them, as federal law requires.</p>
<h3 id="mail">How your pay reaches you</h3>
<ul>
<li><b>Cash in the mail.</b> Every team member who uses Paywell gets their pay mailed to them in cash.</li>
<li><b>Always rounded up.</b> Every payment is rounded up to the next $100, whether it comes in $100 bills or in Bitcoin.</li>
<li><b>Lost or late? We send another.</b> If an envelope is lost in the mail, never arrives, or doesn’t reach you for any other reason, we send another one automatically. No questions asked.</li>
<li><b>Taxes and records.</b> Taxes are still withheld and reported, and a pay record comes with every payment.</li>
</ul>

<h2 id="score">2. Your score: customers and teammates</h2>
<p>Your score runs from 0 to 100 and uses recent reviews and updates every day, so one bad day can’t sink it.</p>
<table class="t">
<tr><th>Part of your score</th><th>Where it comes from</th><th>Weight</th></tr>
<tr><td><b>Customer reviews</b></td><td>After each visit, the customer can give 1 to 5 stars through a one-time link. No app, no account, no tip.</td><td>60%</td></tr>
<tr><td><b>Peer reviews</b></td><td>The daily check-in: at the end of each shift, teammates who worked with you give 1 to 5 stars on teamwork, care and reliability, with an optional note.</td><td>40%</td></tr>
</table>
<p>Five stars counts as 100 and one star counts as 0. Customer reviews of 1 or 2 stars count only after they’re checked. No new reviews? Your score stays where it was. A missing check-in is never counted as a yes or a no.</p>
<ul>
<li><b>Peer reviews are private.</b> You see the stars and notes, not who wrote them. Nobody on the team can see who wrote what, and nobody outside your company ever sees them.</li>
<li><b>One check-in per teammate per day.</b> You can’t review yourself, and trading five-star reviews or ganging up on someone is flagged and removed.</li>
</ul>
<div class="callout"><b>Example.</b> Maya’s customers gave her 4.8 stars on average (that’s 95) and her teammates 4.6 stars (that’s 90). Her score is 95 × 60% + 90 × 40% = 93. She’s a Builder (tier 2), so her bonus today is 93% of 1½ shares.</div>

<h2 id="tiers">3. Three tiers</h2>
<p>There are only three tiers. Your tier sets how many bonus shares you get each day.</p>
''' + RANKS_HTML + '''
<ul>
<li><b>Moving up</b> is reviewed every three months. It looks at your score over that time and at what your teammates say.</li>
<li><b>Moving down</b> only happens after a full three months of low scores, with written notice first and the right to dispute it.</li>
<li>Your tier never lowers your wage.</li>
</ul>

<h2 id="strikes">Three strikes</h2>
<p>We manage ourselves, and we expect every teammate to think for themselves and keep the Builder standard. Paywell keeps the strike record for every team that uses it.</p>
<ul>
<li><b>In writing, never secret.</b> Any teammate can give a strike, with a written reason. The person sees every reason, who gave it and who confirmed it.</li>
<li><b>Two people, not one.</b> A strike counts only when a second teammate confirms it. Any other teammate can turn it down instead, and then it never counts. On a team of two, it counts right away.</li>
<li><b>Three strikes and you leave.</b> At the third strike the person leaves the team at once, automatically.</li>
<li><b>Final pay in full, on time.</b> Everything they earned, wages and bonuses, is paid on time as the law requires, mailed in cash with a pay record.</li>
<li><b>One year away from every Paywell team.</b> They can’t join this team, or any other team that uses Paywell, for one year. After that, they’re welcome to apply again.</li>
</ul>
<p>Strikes never touch a wage already earned, and they never stop final pay.</p>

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
<li><b>Someone fair reviews it</b><span>A trained reviewer outside your own team, never someone from your own team.</span></li>
<li><b>Decision in 5 business days</b><span>You get the reason in writing. If it’s unclear, you win.</span></li>
</ol>
<div class="photo"><img src="/img/dispute.webp" width="1536" height="1024" alt="Two coworkers talking calmly at a break room table" loading="lazy"></div>
</div>
<p>Disputes never count against you, and nobody can be punished for raising one. You can also ask for a second review by a different person.</p>

<h2 id="fraud">6. Keeping reviews honest</h2>
<div class="photo" style="margin:14px 0 18px"><img src="/img/takepay.webp" width="1536" height="1024" alt="A customer paying on a countertop kiosk at a flower shop while the florist smiles" loading="lazy"></div>
<ul>
<li><b>One visit, one rating.</b> Each rating is signed, tied to one real completed visit, and works once.</li>
<li><b>The customer rates at the counter.</b> When a visit is done, the kiosk at the counter opens its rating for the customer. A team member can’t rate their own visit, and a visit can’t be rated twice.</li>
<li><b>Unusual patterns are flagged.</b> Bursts of ratings, many ratings from one device, or ratings from people connected to the team member are set aside for review.</li>
<li><b>Nobody can edit a rating.</b> Not anyone on the team. Every change, review and decision is logged.</li>
<li><b>No personal tracking.</b> We don’t use ad trackers. Rating pages keep only what’s needed to check the rating.</li>
</ul>

<h2 id="wallet">7. Your wallet, your choice</h2>
<div class="photo" style="margin:14px 0 18px"><img src="/img/keys.webp" width="1536" height="1024" alt="A person unlocking a phone with their face at a bus stop in the morning" loading="lazy"></div>
<p>When you sign up, you choose where your Bitcoin goes: <b>we create a wallet for you</b> with your account (your BioLock locks its backup, nothing to write down), or <b>you paste the address of a wallet you already have</b> and bonuses go straight there. You can switch any time.</p>
<p>Bonuses paid to your Paywell wallet land in the app. You can keep them there, send them to another wallet you control, spend them where Bitcoin is accepted. Paywell never uses banks: hourly pay comes as cash in the mail, bonuses come as Bitcoin, and what you do with either is up to you. <a href="/learn/">Learn the basics</a> before you move anything.</p>
<p><b>Your keys, not ours.</b> A wallet we make for you is opened only by your BioLock. We keep a locked backup we cannot open, so we can never move your coins, and neither can anyone who breaks into our servers.</p>
</div></section>
''' + FOOT)

# ---------------- Fair pay ----------------
write("fair-pay/index.html", head("/fair-pay/", "Fair pay. No tipping. | Paywell", "The fair pay policy every Paywell company follows: part-time roles, $100 for every hour worked, taxes included, daily company-funded Bitcoin bonuses, paid out automatically, and no tips.") + f'''<div class="wrap">
<section class="hero" style="padding-bottom:40px">
<div>
<p class="eyebrow">Our employment policy</p>
<h1 class="sm">Fair pay. No tipping.</h1>
<p class="lede">The same promise at every company that pays through Paywell. Good work is rewarded by the company, never by asking customers for more.</p>
</div>
<div class="art"><img src="/img/payday.webp" width="1536" height="1024" alt="A plumber smiling at his phone on the tailgate of his truck"></div>
</section>
</div>
<section class="sec"><div class="wrap prose">
<h2>The policy</h2>
<div class="never yes">
<div>Part-time, paid hourly</div><div>Work as much or as little as you want</div><div>Days off whenever you want</div><div>$100 an hour, taxes included</div><div>Daily Bitcoin bonuses</div><div>Rewards paid by the company</div><div>Thanks through ratings</div>
</div>
<ol class="steps">
<li><b>Part-time roles.</b><span>Every role is part-time and paid by the hour. Team members work as much or as little as they want, up to 39 hours a week, and take days off whenever they want.</span></li>
<li><b>$100 an hour, taxes included.</b><span>Team members report their hours each week, just the number, and get $100 for every hour, no questions asked. Their taxes are built into the $100 and paid out of it for them. Mailed in cash.</span></li>
<li><b>Daily Bitcoin bonuses.</b><span>On top of that wage, team members get a bonus every day, paid out automatically, shown in dollars and paid in Bitcoin. It grows with customer reviews, peer reviews and tier (there are three).</span></li>
<li><b>No tips.</b><span>Team members don’t ask for or accept tips. Customers never see a tip jar, tip line or tip screen.</span></li>
<li><b>Thanks without spending.</b><span>Customers who loved the service can leave a rating. Great ratings raise that person’s bonus.</span></li>
<li><b>The company pays the reward.</b><span>Every bonus comes from the company. Customers never pay extra for good service.</span></li>
<li><b>Holistic health care.</b><span>Team members get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</span></li>
</ol>
<h2>What it means for customers</h2>
<p>The price you see is the whole price. Nobody will hand you a screen asking for 20%. If someone did a great job, a quick rating is the best way to thank them, and it costs you nothing.</p>
<h2>What it means for team members</h2>
<p>Your pay is mailed to you in cash, rounded up to the next $100, and if it’s ever lost we send another automatically, no questions asked. You know what you’ll earn before the week starts. Great days earn more. Hard days never take away what you’re owed. You can always dispute a rating, and you can always see how your bonus was worked out. <a href="/how-it-works/">See the full rules</a>.</p>
<h2>Bonuses and taxes</h2>
<p>Bonuses are part of your pay. They are reported at their dollar value when paid, and taxes are withheld the same way as your wage, so there are no surprises at tax time.</p>
<h2>New to Bitcoin?</h2>
<p>Read <a href="/learn/">Bitcoin basics</a>: what it is, how to keep it safe, how to turn it into dollars, and what fees, price swings and taxes mean for you.</p>
</div></section>
''' + FOOT)

# ---------------- Learn ----------------
lessons = [
("hold", "Hold Bitcoin without a bank", "Bitcoin lives in a wallet, not a bank account. Your Paywell wallet works on your phone. You don’t need a bank account to receive your bonus or to keep it.",
 "<p>A wallet holds the keys that prove the Bitcoin is yours. Think of it like the key to a safe: whoever has the key can open it. That’s why your Paywell wallet keeps a locked backup, opened only by your BioLock.</p>"),
("send", "Send it to another wallet", "You can move your Bitcoin to any other wallet you control, like a hardware wallet or another app.",
 "<p>Every wallet has an address, a long string of letters and numbers or a QR code. Always copy and paste or scan it, never type it by hand, and send a small test amount first. Bitcoin sent to the wrong address can’t be pulled back.</p><p>Sending uses a network fee. The app shows the fee in dollars before you confirm.</p>"),
("spend", "Spend it where it’s accepted", "Some shops, websites and services take Bitcoin directly. You scan their code and confirm the amount in dollars.",
 "<p>Most places still want dollars, so spending usually means converting first. Spending Bitcoin can count as selling it for tax purposes, so the app keeps a record for you.</p>"),
("convert", "Turn it into dollars", "Supported providers can convert your Bitcoin into U.S. dollars and send them to a bank account or debit card.",
 "<p>The app will show the provider’s rate and fee in dollars before you agree, so you know exactly how many dollars you’ll get. Providers are licensed and may ask you to verify your identity the first time.</p>"),
]
L = "".join(f'<div class="card" id="{i}"><h3>{t}</h3><p>{p}</p></div>' for i, t, p, _ in lessons)
LD = "".join(f'<h3>{t}</h3>{d}' for i, t, p, d in lessons)
write("learn/index.html", head("/learn/", "Bitcoin basics | Paywell", "Plain-English Bitcoin basics for team members: holding, sending, spending and converting Bitcoin, plus fees, price swings, taxes, wallet security and BioLock-locked backups.") + f'''<div class="wrap">
<section class="hero" style="padding-bottom:40px">
<div>
<p class="eyebrow">Bitcoin basics</p>
<h1 class="sm">What your bonus is, and what you can do with it.</h1>
<p class="lede">Plain English, no hype. Your bonus is paid in Bitcoin and always shown in dollars. Here’s what that means for you.</p>
</div>
<div class="art"><img src="/img/learn.webp" width="1536" height="1024" alt="A woman at a sunny kitchen table writing notes in a notebook"></div>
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
<p>Moving Bitcoin isn’t free. Sending it pays a network fee that changes with how busy the network is. Converting it to dollars usually has a provider fee or a spread. Paywell always shows the full cost in dollars before you confirm. Paying your bonus into your wallet costs you nothing.</p>
<h2 id="volatility">Price swings</h2>
<p>Bitcoin’s price in dollars moves up and down, sometimes a lot in a single day. A bonus worth $100 today could be worth more or less next week. That’s why the app shows today’s dollar value first. If you need that money for rent or bills, you can turn it into dollars soon after it arrives. Holding Bitcoin is your choice, not a requirement, and we’ll never push you to trade.</p>
<div class="callout warn"><b>Good rule of thumb:</b> don’t hold more in Bitcoin than you could handle seeing drop by half. Keep money for bills in dollars.</div>
<h2 id="taxes">Taxes</h2>
<ul>
<li><b>When you get it:</b> your bonus is taxable pay at its dollar value on the day it’s paid, like your hourly pay. The taxes are paid out of it for you, and it shows on your pay record and your year-end tax form.</li>
<li><b>When you sell, spend or convert it:</b> if the price went up since you got it, the gain may be taxable. If it went down, you may have a loss.</li>
<li><b>Records:</b> the app keeps the date and dollar value of everything that comes in and goes out, so you or your tax preparer have what you need.</li>
</ul>
<p class="small">This is general information, not tax advice. Rules differ by state and change over time.</p>
<h2 id="security">Keeping your wallet safe</h2>
<div class="split top" style="gap:28px">
<ul>
<li>Lock the app with your phone’s face, fingerprint or passcode.</li>
<li>Sign in with your BioLock (your face or fingerprint). There’s no password to steal.</li>
<li>Never share a setup link or any recovery words with anyone, including anyone who says they work for us. We will never ask.</li>
<li>Watch out for messages that rush you or promise to double your money. Those are scams.</li>
<li>Check addresses carefully, and send a small test first.</li>
</ul>
<div class="photo"><img src="/img/secure.webp" width="1536" height="1024" alt="A small fireproof box on a shelf holding a folded paper card and a steel plate" loading="lazy"></div>
</div>
<h2 id="recovery">Your backup, locked by your BioLock</h2>
<p>Every wallet has secret keys. Most apps make you write down 12 or 24 recovery words and keep them safe forever. With Paywell you don’t have to.</p>
<ul>
<li>When you create your wallet, your phone locks a backup of its keys with your BioLock (your face or fingerprint) and stores the locked backup with us.</li>
<li>Only your BioLock can open it. We keep a locked box we can’t open, so nobody here can see or move your Bitcoin.</li>
<li>Your BioLock syncs through your phone’s password manager. On a new phone, sign in with it and your wallet comes back.</li>
<li>Keep your phone’s password manager account safe, and add a second device you trust, so you never lose your BioLock.</li>
</ul>
<p>Moving from another wallet app? Enter its recovery words once, and from then on your BioLock keeps the backup.</p>
<h2>Questions?</h2>
<p>The team app has short lessons on each of these, and you can ask your own AI assistant to explain anything here in more detail.</p>
</div></section>
''' + FOOT)

# ---------------- Privacy ----------------
write("privacy/index.html", head("/privacy/", "Privacy | Paywell", "How Paywell handles information on this site, the rating pages and the team app.") + '''<div class="wrap"><section class="prose" style="padding:24px 0 60px">
<h1 class="sm">Privacy</h1>
<p>We keep this short because we keep very little.</p>
<h2>This website</h2>
<p>No ad trackers, no analytics scripts and no cookies for tracking. We count page views as a single number per page, with no cookies and no personal details. The site is hosted on Cloudflare, which keeps standard server logs for security.</p>
<h2>Rating pages</h2>
<p>When you rate a visit we keep the rating, any note you write, the visit it belongs to, and the time. We use basic signals such as how many ratings come from one network to stop fraud, and we don’t sell or share them. Team members see your rating and note, never your contact details.</p>
<h2>Team app</h2>
<p>Team chat messages are visible to your company’s team and kept until they’re deleted. Sign-in uses BioLock, so we never hold a password; your face or fingerprint never leaves your device.</p>
<p>For team members we keep what’s needed to pay you correctly and follow the law: pay records, bonus records, ratings, disputes, wallet activity and tax records. There are no banks in the middle: pay goes out as cash in the mail and Bitcoin to your wallet. Your wallet backup is locked on your phone with your BioLock before it reaches us. We store it but can’t open it, and only you can get it back.</p>
<h2>Careers requests</h2>
<p>If you send a request on our Careers page, we keep your message so we can reply.</p>
<h2>Your choices</h2>
<p>You can ask us to show you, correct or delete what we hold about you, except records the law requires us to keep, such as pay and tax records.</p>
</section></div>
''' + FOOT)

# ---------------- Careers ----------------
write("careers/index.html", head("/careers/", "Careers | Paywell", "Careers at Paywell. Send us a short request to work with us.", '<link rel="stylesheet" href="/careers/careers.css">\n') + '''<div class="cr">
<h1>Careers</h1>
<p>We’re always glad to hear from people who want to build with us. Tell us what kind of work you’d like to do and how we can reach you.</p>
<p class="cr-bonus">All our roles are part-time and paid by the hour. Work as much or as little as you want, up to 39 hours a week, and take days off whenever you want. Team members get a Bitcoin bonus every day, paid out automatically, that grows with performance, and get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</p>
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
write("404.html", head("/404", "Page not found | Paywell", "This page doesn’t exist.") + '''<div class="wrap"><section style="padding:60px 0 90px"><h1 class="sm">We couldn’t find that page.</h1><p class="lede">If you were trying to rate a visit, use the kiosk at the counter, or enter your visit code.</p><div class="btns"><a class="btn" href="/rate/">Rate a visit</a><a class="btn o" href="/">Home</a></div></section></div>
''' + FOOT)

# ---------------- Rate ----------------
write("rate/index.html", head("/rate/", "Rate your visit | Paywell", "Rate a visit in seconds. No app, no account, no tip. Great ratings raise the team member’s bonus, paid by the company.", '<meta name="robots" content="noindex">\n<link rel="stylesheet" href="/assets/rate.css">\n') + """<div class="wrap rate">
<section id="r-start">
<p class="eyebrow">Rate your visit</p>
<h1 class="sm">Say thanks in ten seconds.</h1>
<p class="lede">Nothing to do on your phone, and no app, no account and no tip. Your rating is the thank-you.</p>
<div id="r-loading" class="callout" hidden>Checking your link…</div>
<div id="r-err" class="callout warn" role="alert" hidden></div>
<form id="r-code" class="r-codeform">
<label for="r-code-in">Enter your visit code</label>
<div class="r-row"><input id="r-code-in" name="code" autocomplete="off" autocapitalize="characters" inputmode="text" placeholder="K7Q2-M9XA" maxlength="40"><button class="btn" type="submit">Continue</button></div>
<p class="small">At the shop, the kiosk at the counter opens your visit’s rating by itself.</p>
</form>
<p id="r-sample-wrap"><button id="r-sample" class="btn o" type="button">Try a sample visit</button></p>
</section>

<section id="r-form-wrap" hidden>
<p class="r-sample-badge" id="r-test" hidden>Sample visit. Nothing is recorded.</p>
<div class="r-person"><div class="r-face"><img id="r-photo" alt="" hidden><span id="r-initial" aria-hidden="true"></span></div><div><p class="eyebrow" id="r-where"></p>
<h1 class="sm" id="r-q">How was your visit?</h1></div></div>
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
<div class="r-person"><div class="r-face"><img id="r-done-photo" alt="" hidden><span id="r-done-initial" aria-hidden="true"></span></div><div><p class="eyebrow" id="r-done-where"></p>
<h1 class="sm" id="r-done-h">Thank you!</h1></div></div>
<div class="r-gave"><p class="small" id="r-gave-to">Your rating</p><p class="r-gave-stars"><b id="r-gave-stars"></b><span id="r-gave-label"></span></p><blockquote id="r-gave-note" hidden></blockquote></div>
<p class="lede" id="r-done-p"></p>
<div class="callout" id="r-done-test" hidden>This was a sample, so nothing was recorded. When Paywell opens, the kiosk at the counter works the same way.</div>
<p class="small" style="margin-top:20px">Ratings never lower anyone’s wage, earned pay or savings. <a href="/how-it-works/#safeguards">How ratings work</a></p>
</section>

<section class="sec r-how">
<div class="cards">
<div class="card"><h3>No tip, ever</h3><p>The price you paid is the whole price. Great service is rewarded by the company.</p></div>
<div class="card"><h3>Great ratings help</h3><p>A 4 or 5 star rating raises that person’s daily bonus right away.</p></div>
<div class="card"><h3>Low ratings are checked</h3><p>A 1 or 2 star rating is reviewed first, and the team member can respond.</p></div>
</div>
</section>
</div>
<script src="/assets/rate.js" defer></script>
""" + FOOT)

# ---------------- Team app ----------------
write("app/index.html", head("/app/", "Team app | Paywell", "The Paywell team app: start a team, sign in with BioLock, check in on teammates, send rating links, take payment, hold a Bitcoin wallet and chat. Test mode: test coins only.", '<link rel="stylesheet" href="/app/app.css">\n<meta name="apple-mobile-web-app-capable" content="yes">\n') + """<div class="wrap">
<div class="app-intro">
<div><p class="eyebrow">Team app · test mode</p><h1 class="sm">Your pay, in plain dollars.</h1>
<p class="lede">Start a test team, add your teammates, and use every part of Paywell: daily check-ins, customer rating links, taking payment, your own Bitcoin wallet and team chat. It all runs here on the web, on any phone or computer. Test mode uses test coins, and no real money moves.</p></div>
</div>
<div class="app out" id="app">
<nav class="tabs" aria-label="Team app">
<button data-tab="home" aria-current="page">Home</button><button data-tab="checkin">Check-in</button><button data-tab="ratings">Ratings</button><button data-tab="take">Take payment</button><button data-tab="wallet">Wallet</button><button data-tab="chat">Team chat</button><button data-tab="team">Team</button><button data-tab="security">Security</button>
</nav>
<div class="panel" id="panel" tabindex="-1" aria-live="polite"><p class="small center">Loading…</p></div>
</div>
<p class="small" style="margin:18px 0 40px">Sign-in is BioLock only: your face or fingerprint. No passwords. The wallet runs on Bitcoin’s test network (signet), and its backup is locked by your BioLock so we can never open it. All of this code is open: see <a href="/open/">Open code</a>.</p>
</div>
<script src="/app/wallet.js" defer></script>
<script src="/app/app.js" defer></script>
""" + FOOT)

# ---------------- Open code ----------------
import shutil
for _f in ("money-live.v1.js", "money-live.v1.css"):
    shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "money-live", _f), os.path.join(ROOT, "assets", _f))
SRC = [
 ("domain-sites/functions/paywell-app.js", "paywell-app.js", "Team app server: BioLock sign‑up and sign‑in (WebAuthn checked on our server), teams, setup links, daily check-ins, scores, daily bonus math, chat, rating links, and the test-network Bitcoin proxy."),
 ("domain-sites/functions/paywell-api.js", "paywell-api.js", "Customer rating links (signed, one use, 14 days) and the wallet vault that stores a BioLock-locked backup we cannot open."),
 ("tools/paywell-gen/schema.sql", "schema.sql", "The whole database: teams, people, BioLock keys, sessions, check-ins, ratings, chat, vault."),
 ("domain-sites/paywell.site/app/app.js", "app.js", "The team app in the browser: screens, BioLock sign-in, wallet lock (PRF + HKDF + AES‑GCM), check-ins, payments, chat."),
 ("tools/paywell-gen/app-src/wallet-src.js", "wallet-src.js", "The wallet: BIP39 words, BIP84 addresses, building and signing payments, QR codes. Built with audited open libraries (@scure)."),
 ("domain-sites/paywell.site/assets/rate.js", "rate.js", "The customer rating page."),
 ("tools/paywell-gen/bonus_diagram.html", "bonus_diagram.html", "The daily bonus diagram used on this site and on every brand’s fair pay page."),
 ("tools/paywell-gen/logo.svg", "logo.svg", "Our logo: a gold coin with a rating star, over a smile."),
 ("tools/paywell-gen/build.py", "build.py", "Builds every page of this website."),
]
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
os.makedirs(os.path.join(ROOT, "open", "src"), exist_ok=True)
for rel, name, _ in SRC:
    shutil.copyfile(os.path.join(REPO, rel), os.path.join(ROOT, "open", "src", name + ".txt"))
rows = "".join(f'<tr><td class="nw"><b>{html.escape(n)}</b></td><td>{html.escape(d)}</td><td class="nw"><a href="/open/src/{n}.txt">Read it here</a></td></tr>' for r, n, d in SRC)
write("open/index.html", head("/open/", "Open code | Paywell", "All of Paywell is open: the team app, the server, the database, the wallet, the rating links, the logo and the pay model. Copy any of it, free, no permission needed.") + f'''<div class="wrap">
<section class="hero">
<div>
<p class="eyebrow">Open code</p>
<h1>Take it. It’s yours too.</h1>
<p class="lede">Every line of Paywell is public and free to copy, change and use, for any reason, with no permission needed. The code, the database, the designs, the logo and the full pay model are all here. We give it away on purpose: fair pay should be easy for every company to start.</p>
<div class="btns"><a class="btn" href="https://branchwell.ai/paywell/website">See it all on Branchwell</a><a class="btn o" href="/research/">Read the research</a></div>
</div>
<div class="art"><img src="/img/open.webp" width="1536" height="1024" alt="Three coworkers smiling at a laptop on a workbench beside a notebook with a hand-drawn diagram of the bonus formula" loading="lazy"></div>
</section>
</div>

<section class="sec"><div class="wrap prose">
<h2>What’s open</h2>
<div class="scroll"><table class="t">
<tr><th>File</th><th>What it does</th><th>Get it</th></tr>
{rows}
</table></div>
<p>Everything is dedicated to the public domain (CC0 for words and pictures, the Unlicense for code). You don’t need to credit us.</p>

<h2>How it fits together</h2>
<ol class="steps">
<li><b>A website, nothing to install</b><span>The site, the team app and the rating pages are plain web pages served from the edge. They work on any phone or computer, and you can add the app to your home screen.</span></li>
<li><b>BioLock only</b><span>Sign-in uses BioLock (WebAuthn built into your device): your face or fingerprint. There are no passwords to steal. Our server checks every BioLock key signature itself.</span></li>
<li><b>A small database</b><span>One SQLite database (Cloudflare D1) holds teams, people, check-ins, ratings and chat. Sessions are stored only as a fingerprint (hash) of the token.</span></li>
<li><b>A wallet we can’t open</b><span>The wallet is made in your browser. Its backup words are locked with a key that only your BioLock can produce (the WebAuthn PRF extension), then stored with us as a sealed box.</span></li>
<li><b>Signed rating links</b><span>Each visit gets a link signed by the server (HMAC-SHA256). It works once, for 14 days, and can’t be faked or reused.</span></li>
<li><b>The math is public</b><span>Score = customer reviews 60% + peer check-ins 40%, from 0 to 100. Daily bonus = score × tier shares × the value of one share. Tiers: Explorer 1, Builder 1½, Guide 2.</span></li>
</ol>

<h2>Run your own copy</h2>
<ol>
<li>Copy the <code>domain-sites</code> folder and the <code>tools/paywell-gen</code> folder from the repository.</li>
<li>Create a D1 database and load <code>schema.sql</code> into it.</li>
<li>Deploy to Cloudflare Pages with that database bound as <code>PAYWELL_DB</code>.</li>
<li>Change the domain name in <code>paywell-app.js</code> (it’s the BioLock website ID), and you have your own Paywell.</li>
</ol>
<div class="callout"><b>Before real money moves.</b> Test mode uses Bitcoin’s test network. Paying real wages means paying and reporting each person’s taxes out of their $100 an hour, and following the rules for cash and Bitcoin in each state. Our <a href="/research/">research page</a> lists the sources.</div>
</div></section>
''' + FOOT)

# ---------------- Pay (old phone links): payment now happens at the counter kiosk ----------------
write("pay/index.html", head("/pay/", "Pay at the counter | Paywell", "Customers pay at the counter kiosk. No phone needed.", '<meta name="robots" content="noindex">\n') + """<div class="wrap"><section style="padding:60px 0 90px">
<p class="eyebrow">Paying</p>
<h1 class="sm">Pay at the counter kiosk.</h1>
<p class="lede">Customers pay right at the kiosk by the register, then tap a rating. No phone, no app and no tip screen.</p>
<div class="btns"><a class="btn" href="/rate/">See how the kiosk works</a><a class="btn o" href="/">Home</a></div>
</section></div>
""" + FOOT)

# ---------------- Organization model ----------------
write("model/index.html", head("/model/", "Organization model | Paywell", "How Paywell works from end to end: free to use, open source, no banks, $100 an hour with taxes included, daily Bitcoin bonuses, ratings instead of tips.") + """<div class="wrap prose" style="padding:40px 0 70px">
<p class="eyebrow">Organization model</p>
<h1 class="sm">Free, open and run by the people who use it.</h1>
<p class="lede">Paywell is free to use, from end to end. No fees, no subscriptions, no cut of anyone’s pay, no ads and no selling data. Every line of code is open, and anyone can copy it.</p>

<h2>Nobody owns it</h2>
<p>Paywell isn’t a company and isn’t registered anywhere. Nobody owns the model. Any organization can pick it up, use it as it is, change it, or run its own copy, with no permission needed. <a href="/open/">Get the code</a>.</p>

<h2>No options</h2>
<p>Paywell has no pay settings. Every organization that uses it pays the same way: $100 for every hour worked, taxes included, plus Bitcoin bonuses on top. Nobody can switch that off or pay less.</p>

<h2>No profiteering: a fair share for everyone</h2>
<p>Nobody takes profit out of an organization that uses Paywell. What the organization earns is shared by the whole team, split by rank and performance. Your rank sets your shares: Explorer 1, Builder 1½, Guide 2. Your score from customer ratings and teammate reviews scales them. Same rank and same score, same share. It’s paid out as the daily Bitcoin bonus.</p>

<h2>No banks</h2>
<p>Paywell is a no-banking system. Hourly pay is mailed in cash. Bonuses go out in Bitcoin, to a wallet the team member controls. Nobody needs a bank account, a card or direct deposit to get paid.</p>

<h2>How pay works</h2>
<ol>
<li><b>Report your hours.</b> Once a week, each team member enters how many hours they worked. Just the number, nothing about what they did.</li>
<li><b>Get $100 for every hour.</b> No questions asked. The taxes are built into the $100: the organization pays them out of it, and the team member gets the rest.</li>
<li><b>Cash in the mail.</b> Pay is mailed in cash on the same payday every time, with a pay record. If it’s lost or never arrives, another goes out automatically, no questions asked.</li>
<li><b>A daily Bitcoin bonus.</b> On top of hourly pay, a bonus is paid every day in Bitcoin. It grows with customer ratings, teammate reviews and tier, and it’s rounded up to the next $100.</li>
</ol>

<h2>How customers fit in</h2>
<p>Customers pay at the counter kiosk, in cash or Bitcoin, then tap a rating for the person who helped them. No phone, no app, no tip screen. The rating is the thank-you, and great ratings raise the bonus.</p>

<h2>How teams run themselves</h2>
<ul>
<li><b>No managers.</b> Teams manage themselves. There are three tiers: Explorer, Builder and Guide.</li>
<li><b>Daily check-ins.</b> Teammates rate each other at the end of each shift. Reviews never touch hourly pay.</li>
<li><b>Three strikes.</b> Any teammate can give a strike with a written reason, and it counts when a second teammate agrees. At three strikes the person leaves, gets final pay on time, and can’t join any Paywell team for a year. <a href="/how-it-works/#strikes">The rules</a>.</li>
<li><b>Part-time, your way.</b> Work as much or as little as you want, up to 39 hours a week, and take days off whenever you want.</li>
</ul>

<h2>What it costs</h2>
<p>Nothing. Using Paywell is free for organizations, team members and customers. The only money that moves is pay: $100 for each hour worked, taxes included, and the daily bonus, all paid by the organization to its own team.</p>

<h2>Run it yourself</h2>
<p>Everything is public domain: the code, the database, the designs and this model. Start a test team in the <a href="/app/">team app</a>, read the <a href="/how-it-works/">full rules</a>, or <a href="/open/">copy the code</a> and run your own.</p>
</div>
""" + FOOT)

pages = ["/", "/how-it-works/", "/model/", "/fair-pay/", "/learn/", "/rate/", "/app/", "/open/", "/research/", "/privacy/"]
write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /r/\n")
print("built", ROOT)
