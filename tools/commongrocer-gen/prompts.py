"""Image prompts for the Common Grocer line. Pack photos carry the food's name and a recycling symbol only."""
from line import products

PACK = ('Studio product photograph of {what}. Printed on {where} in solid black: {word} "{name}" in very large, bold, '
        'uppercase, clean sans-serif letters, spelled exactly "{name}", and directly below it one very large solid black '
        'universal recycling symbol (three chasing arrows in a triangle). That is the only printing: no other words, no small '
        'print, no logo, no brand name, no barcode, no pictures of food, no color anywhere on the pack. Plain, generic, honest packaging. '
        'One single product, centered, front view, on a seamless soft light gray background with a gentle shadow, soft even daylight, '
        'photorealistic, sharp focus, square composition with space around the product.')

SCENE = ('Photorealistic editorial photograph, natural soft light, true-to-life detail, calm and warm. No text, no words, no letters, '
         'no numbers, no logos, no brand names, no signs with writing, no watermarks.')

SCENES = {
 'hens': 'A flock of brown, black and white laying hens scratching and foraging on green pasture beside a small wooden mobile coop on wheels, evergreen trees behind, soft morning light, Pacific Northwest',
 'cows': 'A small herd of cattle grazing calmly on lush green pasture, a calf standing close beside its mother, evergreen hills and a low gray sky behind, Pacific Northwest',
 'pigs': 'Three pigs rooting in a grassy field next to an open wooden shelter filled with deep golden straw, relaxed and curious, muddy snouts, soft daylight',
 'care': 'A farm worker in a plain work jacket and boots kneeling calmly beside a cow lying in a green pasture, one hand resting gently on the cow\'s neck, both relaxed, seen from the side',
 'soil': 'Close-up of two hands cupping dark, crumbly, living soil with an earthworm above a vegetable bed, clover and small flowers growing between the rows of greens',
 'field': 'A vegetable field on a small farm with rows of greens and carrots, a strip of wildflowers along the edge with bees, fine insect netting over one row, no machinery, soft daylight',
 'return': 'Inside the bright entrance of a small grocery store, a tidy return station of three plain white metal bins side by side, each marked only with one large black recycling symbol, holding empty clear glass bottles and jars, uncrushed white cans, and flattened white paper bags, wooden floor',
 'pantry': 'A wooden grocery shelf holding one neat row each of plain matte white paper bags, plain white boxes and clear glass jars with plain white labels, every pack marked only with one large black recycling symbol and nothing else, just one kind of each product, lots of calm open space',
 'dairy': 'A clean grocery cooler shelf with clear glass milk bottles wearing plain white labels marked only with one large black recycling symbol, white molded paper egg cartons, and glass jars of butter and yogurt with plain white labels, nothing else',
 'aisle': 'A calm, short grocery aisle with wide wooden shelves, each section holding just one product in plain white packs marked only with large black recycling symbols, generous empty space between sections, warm light, no shoppers',
}


def items():
    for p in products():
        what = p['c']['prompt'].format(fill=p['fill'] or 'the product')
        if p['cont'] in ('bottle', 'jar', 'tray'):
            what += '. The label is matte white with black print only'
        where = {'bottle': 'the label', 'jar': 'the label', 'tray': 'the paper band', 'carton': 'the flat lid'}.get(p['cont'], 'the front')
        word = 'the two words' if ' ' in p['name'] else 'the single word'
        yield dict(id=p['id'], dir='line', size='1024x1024', prompt=PACK.format(what=what, name=p['name'], where=where, word=word))
    for sid, text in SCENES.items():
        yield dict(id=sid, dir='scene', size='1536x1024', prompt=text + '. ' + SCENE)
