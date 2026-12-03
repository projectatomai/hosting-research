"""Apply Sipwell's product gallery and beverage notes after the standard site generators."""
from pathlib import Path
from html import escape
import re

ROOT = Path(__file__).resolve().parents[2] / 'domain-sites/sipwell.ai'
CSS = '<link rel="stylesheet" href="/assets/drink-catalog.css">'
PRODUCTS = [
    ('cola', 'Cola', 'Carbonated water, cane sugar, citrus peel, vanilla and spices. No added caffeine in the test recipe.'),
    ('cold-brew-coffee', 'Cold Brew Coffee', 'Coffee and filtered water. Served black in the first trial.'),
    ('oat-latte', 'Oat Latte', 'Coffee and an oat drink. The oat supplier and final ingredients are still open.'),
    ('lemon-sparkling-water', 'Lemon Sparkling Water', 'Carbonated water and lemon. The first recipe has no added sugar.'),
    ('black-iced-tea', 'Black Iced Tea', 'Black tea and water. Brewed unsweetened for the first trial.'),
    ('lemonade', 'Lemonade', 'Lemon juice, water and cane sugar. We’ll compare two sweetness levels.'),
]
RESEARCH = '''
<section id="beverage-research" class="sip-research" aria-labelledby="beverage-research-title">
<p class="eyebrow">Beverage development</p><h2 id="beverage-research-title">Why these six drinks</h2>
<p>In the 2021–2023 U.S. nutrition survey, water made up 57.3% of adults’ nonalcoholic beverage intake by weight, coffee and tea 20.1%, and sweetened drinks 11.2%. That’s consumption, not sales. In a separate U.S. coffee-industry survey in spring 2026, 18% of adults reported drinking cold brew in the previous week. <a href="https://www.cdc.gov/nchs/products/databriefs/db568.htm">CDC intake data</a> · <a href="https://www.ncausa.org/LinkClick.aspx?fileticket=Eeo61PXHEWI%3D&amp;portalid=56#page=2">Coffee survey</a></p>
<h3>What to make first</h3>
<p>Start with cola, black cold brew and lemon sparkling water. They test three different things: how much sugar the cola actually needs, whether the coffee tastes good with nothing added, and how much lemon gives sparkling water a clean finish. Compare them blind before choosing formulas. Oat latte, black iced tea and lemonade stay in development until the first batches are understood.</p>
<h3>What goes on the package</h3>
<p>The front tells you what it is, not who made it and not how to feel about it: no logo or slogan. Final retail packs will also carry the required net quantity and other required information, including ingredients, Nutrition Facts and allergen declarations where applicable. We’ll publish caffeine per container once we’ve verified it. Coffee and black tea contain caffeine naturally; we’re not adding it. Cola and lemonade are the sweetened concepts, not sugar-free drinks. <a href="https://www.fda.gov/food/buy-store-serve-safe-food/carbonated-soft-drinks-what-you-should-know">FDA soft drink labels</a> · <a href="https://www.fda.gov/food/nutrition-facts-label/added-sugars-nutrition-facts-label">Added sugars</a> · <a href="https://www.fda.gov/food/nutrition-food-labeling-and-critical-foods/food-allergies">Allergen labeling</a> · <a href="https://www.fda.gov/consumers/consumer-updates/spilling-beans-how-much-caffeine-too-much">Caffeine</a></p>
<h3>What has to be proved before bottles go out</h3>
<ul>
<li><strong>Cola and sparkling water:</strong> Compare blind taste, carbonation and sweetness. Check acidity, fill, closure and package integrity with a qualified processor. Use packaging suitable for carbonation.</li>
<li><strong>Cold brew and oat latte:</strong> Treat them as separate products. Start with a refrigerated cold-brew pilot only after a qualified processor validates sanitation, the cold chain and shelf life. A sealed bottle isn’t evidence of room-temperature safety. <a href="https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts/snapchill-llc-recalls-canned-coffee-products-due-potential-clostridium-botulinum">FDA cold-coffee recall</a> · <a href="https://www.fda.gov/food/guidance-documents-regulatory-information-topic-food-and-dietary-supplements/acidified-low-acid-canned-foods-guidance-documents-regulatory-information">FDA shelf-stable processing guidance</a></li>
<li><strong>Tea and lemonade:</strong> Check taste, acidity, lot tracking and product-specific shelf life. Verify the lemon juice supply and which juice rules apply to the final product. <a href="https://www.fda.gov/regulatory-information/search-fda-guidance-documents/small-entity-compliance-guide-juice-haccp">FDA juice guidance</a></li>
<li><strong>Bradenton pilot:</strong> Confirm the permit and processing requirements for the actual facility and sales channel. Validate the product, package, batch and storage instructions before opening sales. <a href="https://www.fdacs.gov/Business-Services/Food/Food-Establishments">Florida food establishment permits</a></li>
</ul>
<p><strong>Status:</strong> These are proposed ingredients and original concept images. No final formulas, lab results or retail availability are being announced.</p>
</section>
'''

def catalog(home=False):
    links = ('<a class="btn ghost" href="/drinks/">See the drink lineup</a>' if home else
             '<a class="btn ghost" href="/whats-inside/">Read our label standard</a>')
    tiles = []
    for name, title, note in PRODUCTS:
        alt = f'Concept packaging labeled {title}, with no logo'
        heading = f'<a href="/drinks/#{name}">{escape(title)}</a>' if home else escape(title)
        image = f'<img src="/img/{name}.webp" width="506" height="506" alt="{alt}" loading="lazy" decoding="async">'
        tiles.append(f'<article class="sip-product" id="{name}"><h3>{heading}</h3><p>{escape(note)}</p>{image}</article>')
    return ('<!--sip-catalog--><section class="sip-collection" id="lineup" aria-labelledby="lineup-title">'
            '<h2 id="lineup-title">Six drinks in development</h2>'
            '<p class="sub">Concept packaging, not finished products. Plain labels name the drink. No energy drinks.</p>'
            f'<div class="sip-grid">{"".join(tiles)}</div><div class="sip-links">{links}'
            '<a class="btn ghost" href="/research/#beverage-research">Read the beverage research</a></div>'
            '</section><!--/sip-catalog-->')

def css(s):
    return s if CSS in s else s.replace('</head>', CSS + '</head>', 1)

def replace_section(s, pat, new):
    s,n = re.subn(pat, lambda _: new, s, count=1, flags=re.S)
    if n != 1:
        raise ValueError('Expected Sipwell section missing: ' + pat)
    return s

def apply():
    p=ROOT/'index.html'
    s=css(p.read_text())
    if '<!--sip-catalog-->' not in s:
        s=replace_section(s, r'<div class="art" role="img" aria-label="A drawing of a glass of sparkling water with a slice of citrus">.*?</div></section>', '<figure class="sip-hero"><img src="/img/drinks-hero.webp" width="1200" height="800" alt="Cola, cold brew coffee and lemon sparkling water in plain-label concept packaging" fetchpriority="high"></figure></section>')
        s=replace_section(s, r'<section class="sec"><h2>What we make</h2>.*?</section>', catalog(True))
    s=s.replace('Sipwell | Healthy drinks made in Bradenton, Florida','Sipwell | Drinks in development in Bradenton, Florida')
    s=s.replace('Sipwell makes healthy drinks in Bradenton, Florida: sparkling waters with real fruit, unsweetened teas and drinks with little or no added sugar. Plain labels, open methods.','Six drink concepts from Sipwell in Bradenton: cola, cold brew, oat latte, iced tea, sparkling water and lemonade. Plain labels, open research.')
    s=s.replace('Drinks that are good for&nbsp;you.', 'Good drinks. Plain labels.')
    s=s.replace('Sipwell makes drinks you can feel good about: sparkling waters with real fruit, unsweetened teas and drinks with little or no added sugar. Made in Bradenton, sold in grocery stores, shops and cafes.', 'Cola with citrus and spice. Cold brew with just coffee and water. Six drink ideas for a small Bradenton drink works, with the contents right on the label.')
    s=s.replace('Most of our drinks have none. The rest have a little, and the grams are on the front of the label.', 'Some recipes start with no added sugar. For cola and lemonade, we’re testing how much the drink actually needs.')
    s=s.replace('Florida citrus and fruit, pressed or steeped, not flavored with chemistry.', 'We’re testing real citrus, tea, coffee and spices in place of artificial flavors and colors.')
    s=s.replace("Many drinks hide sugar behind health words. Ours put sugar grams up front, list every ingredient and never claim to cure or prevent anything.", "The front names the drink. The rest of the pack lists ingredients, nutrition and anything else you need to know. No logo, slogan or health claims on the package.")
    s=s.replace('making healthy drinks the way we do','building a drink lineup with plain labels')
    p.write_text(s)
    p=ROOT/'drinks/index.html'
    s=css(p.read_text())
    if '<!--sip-catalog-->' not in s:
        s=replace_section(s,r'(<main[^>]*>).*?</main>',re.search(r'<main[^>]*>',s).group()+'<section class="hero"><div><p class="eyebrow">Bradenton, Florida</p><h1 class="sm">A short list, made well.</h1><p class="lede">Recipes and packaging we’re testing. Nothing is for sale yet.</p></div><figure class="sip-hero"><img src="/img/drinks-hero.webp" width="1200" height="800" alt="Three plain-label beverage concepts" fetchpriority="high"></figure></section><div id="sparkling"></div><div id="tea"></div><div id="juice"></div><div id="hydrate"></div>'+catalog()+'</main>')
    s=s.replace("Sipwell's drinks: sparkling waters with real fruit, unsweetened iced teas, juice cut with water, vegetable blends and electrolyte water.", "Six concept drinks: cola, cold brew coffee, oat latte, lemon sparkling water, black iced tea and lemonade.")
    p.write_text(s)
    p=ROOT/'research/index.html'
    s=css(p.read_text())
    if 'id="beverage-research"' not in s:
        s=replace_section(s,r'(<section class="rs-plan" aria-labelledby="plan">)', RESEARCH + '<section class="rs-plan" aria-labelledby="plan">')
        s=s.replace('aria-label="On this page">','aria-label="On this page"><a href="#beverage-research">Beverage research</a>',1)
    p.write_text(s)
    p=ROOT/'whats-inside/index.html'
    s=p.read_text().replace('Here\'s exactly what we use, what we don\'t, and why.', 'What we’re testing, and what will appear on each package.')
    s=s.replace('A little cane sugar or honey in a few drinks, with the grams on the front.', 'Cane sugar in the cola and lemonade test recipes; amounts are not finalized.')
    s=s.replace('Added caffeine. Only the caffeine that\'s naturally in tea.', 'Added caffeine or energy-drink blends. Coffee and black tea naturally contain caffeine.')
    s=s.replace("Added caffeine. Only the caffeine that&#x27;s naturally in tea.", "Added caffeine or energy-drink blends. Coffee and black tea naturally contain caffeine.")
    s=replace_section(s,r'(<section[^>]*id="sugar"[^>]*>.*?<p>).*?</p>',re.search(r'<section[^>]*id="sugar"[^>]*>.*?<p>',s,re.S).group()+'We’re comparing lower-sugar recipes by taste. The label will show total and added sugars separately; the front will use the drink name and required retail information only.</p>')
    s=replace_section(s,r'(<section[^>]*id="water"[^>]*>.*?<h2>).*?</h2>.*?</p>',re.search(r'<section[^>]*id="water"[^>]*>.*?<h2>',s,re.S).group()+'Start with water</h2><p>Plain water is the baseline. Lemon sparkling water and black iced tea are the unsweetened recipes in the first lineup. <a href="/research/#beverage-research">Read the beverage research</a>.</p>')
    p.write_text(s)

if __name__ == '__main__':
    apply()
