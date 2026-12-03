"""Builds foldwell.ai. Run `python3 tools/sites-gen/foldwell.py`, then `python3 tools/research-gen/build.py foldwell.ai`,
`python3 tools/careers-template/apply.py foldwell.ai`, `python3 tools/no-brands/sweep.py foldwell.ai`, push main.

Foldwell (Brad 2026-12-03): our own pop-up greeting cards, shipped cheap, with a card designer. Every design is our own,
never copied from another brand. Made in Bradenton, Florida (manufacturing = Bradenton). No prices on the site
("ships flat in a regular envelope" instead of a dollar figure). Honest status: designer works now, ordering opens later.
The designer (/design/) is foldwell_designer.js: preview, save in the browser, free print-cut-fold template."""
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wellkit import *  # noqa

ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#e2574c"/>'
        '<path d="M8 34l16-6 16 6" fill="none" stroke="#fff6ea" stroke-width="2.8" stroke-linejoin="round"/>'
        '<path d="M24 28V12M24 12c-4-5-11-2-9 4 1 4 6 6 9 10 3-4 8-6 9-10 2-6-5-9-9-4z" fill="#fff6ea"/></svg>')
S = dict(domain="foldwell.ai", name="Foldwell", icon=ICON,
    c=dict(bg="#fdf8f1", fg="#24201c", mut="#655c53", card="#ffffff", line="#ede3d6", a="#c4423a", aT="#ffffff", soft="#f8ebe0",
           dbg="#13100e", dfg="#f7efe6", dmut="#bcae9f", dcard="#1d1916", dline="#352d27", da="#f08a7e", daT="#13100e", dsoft="#261f1b"),
    nav=[("/cards/", "Our cards"), ("/design/", "Design a card"), ("/how-pop-ups-work/", "How pop-ups work"), ("/made-here/", "Made here"), ("/model/", "Organization model")],
    desc="Foldwell makes pop-up greeting cards in Bradenton, Florida. Every design is our own. Design your own card in your browser. Cards ship flat in a regular envelope.",
    careers=("We're looking for builders, or those aspiring to become one. At Foldwell a builder is a maker: artists who draw our cards, "
             "paper engineers who make them pop, and the people who cut, fold, pack and mail every card. Our studio is coming to Bradenton, Florida."))
PRE = ('<p class="notice"><b>Getting ready.</b> Our card studio is coming to Bradenton, Florida. Ordering isn\'t open yet, '
       'but the card designer works today, and you can print your own card for free.</p>')
site = Site(S, "foldwell", PRE)


def card_art(kind, label):
    A, C, L = "var(--a)", "var(--card)", "var(--line)"
    shapes = {
        "heart": '<path d="M420 250c-30-60-120-40-110 30 10 60 70 90 110 140 40-50 100-80 110-140 10-70-80-90-110-30z" fill="#e2574c"/>',
        "cake": '<rect x="330" y="290" width="180" height="110" rx="8" fill="#f2c14e"/><rect x="355" y="230" width="130" height="60" rx="8" fill="#f6a5b8"/><path d="M390 230v-40M420 230v-50M450 230v-40" stroke="#c4423a" stroke-width="8" stroke-linecap="round"/>',
        "flowers": '<path d="M370 400V300M420 400V260M470 400V310" stroke="#5f8a4a" stroke-width="8"/><circle cx="370" cy="290" r="30" fill="#f6a5b8"/><circle cx="420" cy="250" r="36" fill="#f2c14e"/><circle cx="470" cy="300" r="28" fill="#e2574c"/>',
        "tree": '<path d="M420 180l80 110h-40l55 90H325l55-90h-40z" fill="#5f8a4a"/><rect x="405" y="380" width="30" height="30" fill="#8a5a3a"/><circle cx="420" cy="175" r="12" fill="#f2c14e"/>',
        "house": '<path d="M330 410V300l90-80 90 80v110z" fill="#f2c14e"/><rect x="400" y="350" width="40" height="60" fill="#c4423a"/><rect x="350" y="320" width="34" height="30" fill="#fff6ea"/><rect x="456" y="320" width="34" height="30" fill="#fff6ea"/>',
        "balloon": '<ellipse cx="380" cy="250" rx="40" ry="50" fill="#e2574c"/><ellipse cx="460" cy="230" rx="42" ry="52" fill="#3d7fb8"/><path d="M380 300l40 110M460 282l-40 128" stroke="#655c53" stroke-width="3" fill="none"/>',
    }
    inner = (f'<ellipse cx="420" cy="440" rx="270" ry="24" fill="{L}"/>'
             f'<path d="M170 420L420 380 670 420 640 200 420 170 200 200z" fill="{C}" stroke="{A}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M420 170v210" stroke="{A}" stroke-width="4" stroke-dasharray="10 8" opacity=".6"/>' + shapes.get(kind, shapes["heart"]))
    return frame(label, inner)


def env_art(label):
    A, C, L = "var(--a)", "var(--card)", "var(--line)"
    return frame(label, f'<ellipse cx="420" cy="440" rx="250" ry="22" fill="{L}"/><rect x="220" y="190" width="400" height="240" rx="12" fill="{C}" stroke="{A}" stroke-width="8"/>'
                 f'<path d="M220 200l200 130 200-130" fill="none" stroke="{A}" stroke-width="8"/><rect x="540" y="215" width="56" height="64" rx="4" fill="{A}" opacity=".6"/>'
                 f'<path d="M260 380h140M260 405h100" stroke="{A}" stroke-width="6" opacity=".5"/>')


home = f"""<section class="hero"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="foldwell"></div><span class="eyebrow">Pop-up cards</span><h1>Open it. Watch it&nbsp;pop.</h1>
<p class="lede">Foldwell makes pop-up greeting cards that stand up when you open them. Every design is drawn and engineered by our own team. Each card folds flat and mails in a regular envelope.</p>
{PRE}<div class="btns"><a class="btn" href="/design/">Design a card</a><a class="btn ghost" href="/cards/">See our cards</a></div></div>
{card_art("cake", "A drawing of an open pop-up card with a birthday cake standing up")}</section>
<section class="sec"><h2>Cards for every moment</h2><p class="sub">A few of our first designs. All drawn by us, never copied from anyone else.</p><div class="tiles">
<a class="d" href="/cards/#birthday">{card_art("balloon", "A pop-up card with balloons")}<div class="t"><h3>Birthday</h3><p>Balloons, cakes and confetti that jump off the page.</p></div></a>
<a class="d" href="/cards/#love">{card_art("heart", "A pop-up card with a heart")}<div class="t"><h3>Love and thanks</h3><p>Hearts and flowers for the people who matter.</p></div></a>
<a class="d" href="/cards/#holiday">{card_art("tree", "A pop-up card with a tree")}<div class="t"><h3>Holidays</h3><p>Trees, stars and homes for every season.</p></div></a>
</div></section>
<section class="sec"><h2>Why Foldwell</h2>{cards([
    ("Our own designs", "Every card is drawn and engineered by our team. We never copy another card maker's work."),
    ("Design your own", "Pick a pop-up, write your words and choose your colors right in your browser."),
    ("Mails like a normal card", "Every card folds flat and fits a regular envelope, so it costs little to send."),
    ("Paper that comes back", "Recycled card stock and plant-based inks. No glitter, no plastic, no batteries."),
    ("Print one free", "Download a print-and-fold template of your own design and make it at home."),
    ("Open, all of it", "How pop-ups work, our templates and our methods are public. Anyone can learn to make them."),
])}</section>
<section class="sec split"><div>{env_art("A drawing of a card in a stamped envelope")}</div><div><h2>Folds flat, mails cheap</h2>
<p>A good pop-up should be a surprise, not a package. Ours lie flat when closed, so they go in a regular envelope with a regular stamp. When we open for orders, we'll mail them for you, too.</p>
<a class="btn ghost" href="/how-pop-ups-work/">How we make them fold flat</a></div></section>
<section class="sec"><div class="band"><div><h2>Fair pay. No tipping.</h2><p>Everyone at Foldwell works part-time and is paid by the hour, with a Bitcoin bonus every day, funded by us.</p><a class="btn" href="/fair-pay/">How our pay works</a></div>{team_art("A drawing of three card makers")}</div></section>"""
site.W("/", "Foldwell | Pop-up greeting cards you can design yourself", S["desc"], home)

CARDS = [
    ("birthday", "Birthday", "balloon", [("Balloon bunch", "Three balloons rise as the card opens."), ("Big cake", "A layered cake with candles stands up in the middle."), ("Confetti burst", "Layers of paper confetti spring forward.")]),
    ("love", "Love and thanks", "heart", [("Open heart", "A heart that unfolds from the center fold."), ("Flower pot", "Three flowers grow out of the card."), ("Thank-you bouquet", "A bouquet with a ribbon you can write on.")]),
    ("holiday", "Holidays", "tree", [("Winter tree", "A layered tree with a star on top."), ("Home for the holidays", "A small house with lit windows."), ("Shining star", "A star that turns as you open it.")]),
    ("life", "Life's big moments", "house", [("New home", "A house with a door that opens."), ("Congratulations", "A cap and stars pop up."), ("Welcome, baby", "A crib and mobile stand up.")]),
]
cards_pg = hero("Our cards", "Our first designs", "Every card is drawn and engineered by our own team in Bradenton. We don't list prices here.", PRE + jump(CARDS)) + menu_sections(CARDS, card_art)
cards_pg += sec("own", "Our promise", "Only our own designs", "<p>We draw every card ourselves. We don't copy, trace or imitate another card maker's art, characters or pop-up designs. Pop-up folds like the V-fold are centuries old and belong to everyone; the art on our cards belongs to us, and we share our templates freely.</p>")
site.W("/cards/", "Our cards | Foldwell", "Foldwell's first pop-up card designs: birthday, love and thanks, holidays and life's big moments.", cards_pg)

designer = hero("Design a card", "Make your own pop-up card",
                "Pick a pop-up, write your words and choose your colors. Open the card to see it stand up. Save it in this browser, or download a free template to print, cut and fold at home.", PRE)
designer += """<section class="dz"><div id="designer" class="df">
<div class="df-controls">
<label>Occasion<select id="df-occ"><option value="birthday">Birthday</option><option value="thanks">Thank you</option><option value="love">Love</option><option value="congrats">Congratulations</option><option value="sympathy">Sympathy</option><option value="holiday">Holiday</option><option value="hello">Just because</option></select></label>
<fieldset><legend>Pop-up</legend><div id="df-pops" class="df-pops"></div></fieldset>
<label>Front words<input id="df-fronttxt" maxlength="60"></label>
<label>Inside message<textarea id="df-insidetxt" rows="3" maxlength="160"></textarea></label>
<div class="df-row"><label>Card<input id="df-card" type="color"></label><label>Pop-up<input id="df-popc" type="color"></label><label>Words<input id="df-ink" type="color"></label></div>
<label>Lettering<select id="df-font"><option value="classic">Classic</option><option value="clean">Clean</option><option value="hand">Handwritten</option><option value="bold">Bold</option></select></label>
<div class="btns"><button type="button" class="btn" id="df-toggle">Open the card</button><button type="button" class="btn ghost" id="df-save">Save design</button><button type="button" class="btn ghost" id="df-print">Download template</button></div>
<p id="df-msg" class="df-msg" role="status"></p>
</div>
<div class="df-preview"><div><span class="tag">Front</span><div id="df-front" class="df-card"></div></div><div><span class="tag">Inside</span><div id="df-inside" class="df-card"></div></div></div>
</div></section>"""
designer += sec("next", "What's next", "Ordering", "<p>When our studio opens, you'll be able to send us your design and we'll print, cut, fold and mail it for you. Until then, the template is yours to print for free, as many times as you like.</p>")
DESIGN_CSS = """<style>
.df{display:grid;grid-template-columns:minmax(260px,380px) 1fr;gap:32px;align-items:start}
.df-controls{display:grid;gap:14px}.df label{display:grid;gap:6px;font-weight:700;font-size:15px}
.df input,.df select,.df textarea{font:inherit;font-weight:400;padding:10px 12px;border:1.5px solid var(--line);border-radius:12px;background:var(--card);color:var(--fg);min-height:46px}
.df input[type=color]{padding:4px;width:100%;height:46px}.df-row{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.df fieldset{border:0;padding:0;margin:0}.df legend{font-weight:700;font-size:15px;margin-bottom:6px}
.df-pops{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.df-pop{display:grid;justify-items:center;gap:4px;padding:8px 4px;border:1.5px solid var(--line);border-radius:14px;background:var(--card);color:var(--fg);cursor:pointer;font:inherit;font-size:13px;min-height:48px}
.df-pop svg{width:36px;height:36px;color:var(--a)}.df-pop[aria-pressed=true]{border-color:var(--a);background:var(--soft)}
.df .btns .btn{border:0;cursor:pointer;font:inherit;font-weight:700}.df .btns .btn.ghost{border:1.5px solid var(--line)}
.df-preview{display:grid;grid-template-columns:1fr 2fr;gap:18px;position:sticky;top:12px}
.df-card svg{width:100%;height:auto;display:block;border-radius:10px;box-shadow:0 10px 30px rgba(0,0,0,.12)}
.df-msg{color:var(--mut);min-height:1.6em;margin:0}
@media (max-width:860px){.df{grid-template-columns:1fr}.df-preview{position:static;grid-template-columns:1fr}}
</style>"""
site.W("/design/", "Design a card | Foldwell", "Design your own pop-up greeting card in your browser: pick a pop-up, write your words, choose colors, and download a free print-and-fold template.",
       designer + '<script src="/design/designer.js" defer></script>', head=DESIGN_CSS)
shutil.copy(os.path.join(HERE, "foldwell_designer.js"), os.path.join(site.out, "design", "designer.js"))

how = hero("How pop-ups work", "The paper engineering behind a pop-up",
           "Pop-up cards use a few simple folds. Once you know them, you can make almost anything stand up. Here they are, free for anyone to use.")
how += sec("vfold", "Fold one", "The V-fold", "<p>Glue a folded piece across the center fold of the card at an angle, so it makes a V. When the card opens, the piece lifts and stands up. Hearts, trees and faces are often V-folds. The steeper the angle, the more the piece leans toward you.</p>")
how += sec("parallel", "Fold two", "The parallel fold (the box)", "<p>Cut two slits from the center fold and fold the strip between them the other way. When the card opens, the strip becomes a little step or box that stands straight out. Put a drawing on the front of the box and it floats in the middle of the card. Cakes, houses and steps start here.</p>")
how += sec("layers", "Fold three", "Layers and floating planes", "<p>Stack a smaller box on a bigger one, or connect two V-folds with a strip, and you get layers that rise at different heights. Keep every layer inside the card's edges so nothing pokes out when it's closed.</p>")
how += sec("rules", "Rules of thumb", "What makes a pop-up work", ul([
    "Every pop-up piece must fold flat along the center fold when the card closes.",
    "Nothing can stick out past the card's edges when it's closed, or it will tear in the mail.",
    "Folds on opposite sides of the center must be the same distance from it, or the piece twists.",
    "Score every fold first: press a dull line where the fold goes, and it folds clean.",
    "Use card stock for the card and lighter paper for the pop-up pieces.",
    "Test with a plain paper version before you cut the good paper.",
]))
how += sec("make", "Make one", "Make one now", '<p>Our <a href="/design/">card designer</a> gives you a free template: print it on card stock, cut the solid lines, fold the dashed ones and glue the two tabs to the inside of the card, one each side of the center fold.</p>')
site.W("/how-pop-ups-work/", "How pop-ups work | Foldwell", "How pop-up cards work: V-folds, parallel folds, layers and the rules that make a card fold flat. Free for anyone.", how)

made = hero("Made here", "Drawn, cut and folded in Bradenton",
            "Our studio will draw, print, cut, fold and pack every card in Bradenton, Florida. Here is how a card gets made.", PRE)
made += sec("steps", "From idea to envelope", "How a card is made", day([
    ("Draw", "An artist sketches the idea and the art, by hand and on screen."),
    ("Engineer", "A paper engineer works out the folds, then tests paper models until it opens smoothly and closes flat."),
    ("Print", "Card stock is printed with plant-based inks."),
    ("Cut and score", "A cutting machine cuts the shapes and presses every fold line, so nothing is cut by hand with a blade."),
    ("Fold and glue", "Our team folds each pop-up and glues it in with a water-based glue."),
    ("Check", "Every card is opened and closed before it's packed."),
    ("Pack and mail", "Into a recycled paper envelope, flat, and off in the mail."),
]))
made += split(env_art("A drawing of a card in a stamped envelope"), "Materials", "What our cards are made of", ul([
    "Recycled card stock from responsibly managed forests.",
    "Plant-based inks.",
    "Water-based glue.",
    "Paper envelopes. No plastic sleeves, glitter, foil or batteries, so every card can be recycled.",
]))
site.W("/made-here/", "Made here | Foldwell", "How Foldwell draws, prints, cuts, folds and mails every pop-up card in Bradenton, Florida.", made)

model = hero("Organization model", "How Foldwell is organized",
             "Foldwell is one card studio in Bradenton, Florida, run by the artists and makers who create the cards. Here is how it works, so anyone can copy it.", PRE)
model += sec("studio", "The studio", "A small studio", "<p>A drawing room, a printer, a cutting and scoring machine, folding tables and a packing station. The same team draws, makes and mails. Ordering, pay and scheduling run on shared tools.</p>")
model += sec("team", "The team", "Run by the people who make the cards", ul(TEAM_POINTS + ["Artists choose what to draw; every design is our own."]))
model += sec("sell", "Selling", "How people buy", ul(["Online, from our designs or one you made in the designer.", "Mailed flat in a regular envelope, which keeps sending cheap.", "In shops that want to carry them.", "No prices online. They're shown at checkout when we open."]))
model += sec("services", "Shared services", "The services we use", services("Foldwell"))
model += sec("grow", "Growing", "How Foldwell grows", "<p>One studio first. Anyone can start their own card studio on this model, using our <a href=\"/start/\">start-your-own guide</a>.</p>")
site.W("/model/", "Organization model | Foldwell", "How Foldwell is organized: one pop-up card studio in Bradenton, Florida, run by its makers.", model)

site.finish("Join Foldwell in Bradenton, Florida: card artists, paper engineers, printers, folders and packers. We look for builders, or those aspiring to become one.",
            ("The card designer", "Your designs stay in your own browser. We never see them unless you send one to us when ordering opens. Downloaded templates are made on your device."))
