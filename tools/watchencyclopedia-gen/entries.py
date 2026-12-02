# Every entry on Watch Encyclopedia. slug -> /slug/ ; stage code in exp/<slug>.js (apps live in the site's x/<slug>/).
CATS = {"space": "Space", "history": "History", "machines": "Machines", "physics": "Physics", "earth": "Earth", "life": "Life", "math": "Math", "computing": "Computing", "watches": "Watches"}

APPS = {
 "five-thousand-years": {"credit": "Image and source credits for every milestone are inside the atlas, under Sources and image credits."},
 "everything-launched": {"credit": "Orbit data from Jonathan McDowell's General Catalog of Artificial Space Objects (CC BY 4.0). Positions along each orbit are illustrative. Full sources are listed inside the entry."},
 "phone-teardown": {"credit": "An independent model built from published teardown work by iFixit (CC BY-NC-SA 3.0). Not affiliated with Apple or iFixit. Every number links to its source inside the entry."},
}

ENTRIES = []
def E(slug, title, cat, card, lede, see, tries=(), facts=(), **kw):
    ENTRIES.append(dict(slug=slug, title=title, cat=cat, card=card, lede=lede, see=list(see), tries=list(tries), facts=list(facts), **kw))

# ---------------------------------------------------------------- the three big ones
E("five-thousand-years", "Five Thousand Years", "history", "Spin a globe of 826 milestones in human history, from 3000 BCE to today.",
  "Human history on one globe. Drag the timeline and watch civilizations, discoveries and turning points light up where they happened.",
  ["A 3D Earth with 826 milestones placed where they happened. Each one opens a short reading and a picture of a surviving object, place or later depiction.",
   "Milestones are evenly spaced along the timeline, not spaced by the years between them, so the ancient world gets as much room as the modern one."],
  ["Drag the timeline at the bottom to travel through time.", "Push the time controller left or right and let go to keep moving at that speed.", "Use the era tabs to narrow the collection.", "Open Index to search for a place, person or idea."],
  [("Milestones", "826"), ("Span", "3000 BCE to 2026 CE"), ("Pictures", "More than 450")])
E("everything-launched", "Everything We've Ever Launched", "space", "Every tracked object in Earth orbit since 1957, on a 3D Earth you can scrub through time.",
  "Since Sputnik in 1957, people have put tens of thousands of objects into orbit. Press play and watch them pile up around the Earth.",
  ["Every dot is a tracked object: a satellite, a spent rocket stage or a piece of debris. Scrub the timeline to any day since October 1957 and the sky fills in.",
   "Tap a mission to see a 3D model of the spacecraft with its size, mass and story."],
  ["Press play and watch 1957 turn into today.", "Search for a satellite or a launch by name.", "Open a famous mission, such as Apollo 11 or the Hubble telescope, and spin its model.", "Look for the sudden bursts of dots. Those are breakups and collisions."],
  [("Objects tracked", "69,177"), ("Still in orbit", "33,884"), ("Ships with 3D models and specs", "81")])
E("phone-teardown", "Folding Phone Teardown", "machines", "Take a folding phone apart in 3D, piece by piece, in the order a repair goes.",
  "What is inside a folding phone? Take one apart in your browser, one part at a time, in the order a real repair would go.",
  ["A 3D model of the iPhone Duo, opened in the same order as a published teardown. Each step lifts out one part and tells you what it does.",
   "Screws, chips and batteries are counted as they come out, and every number links to where it came from."],
  ["Press play to watch the whole teardown.", "Step through the parts one at a time with the list on the side.", "Change the camera view to look at the hinge.", "Find the two batteries and compare their sizes."],
  [("Parts", "32"), ("Screws", "67"), ("Chips", "45")], img="img/phone-teardown.webp")

# ---------------------------------------------------------------- space
E("solar-system", "The Solar System", "space", "Eight planets circling the Sun at their true speeds. Speed up time and watch.",
  "Eight planets, one star. Speed up time and watch each planet keep its own year.",
  ["Each planet moves at its real pace compared with the others. While Neptune crawls once around the Sun, Mercury laps it 684 times.",
   "In Spread out view the orbits are squeezed so you can see every planet at once, and the planets are drawn far larger than life. Switch to True scale to feel how empty the outer Solar System really is."],
  ["Tap a planet to read about it.", "Switch to True scale. Can you still find Mercury?", "Turn the speed up until Jupiter visibly moves. One lap takes it almost 12 Earth years.", "Count how many times Earth goes around during one Mars year."],
  [("Planets", "8"), ("Sun to Neptune", "4.5 billion km"), ("Light, Sun to Earth", "8.3 minutes"), ("Light, Sun to Neptune", "4.2 hours")])

# ---------------------------------------------------------------- watches (reference pages with a live stage on top)
def WATCH(slug, title, card, img):
    ENTRIES.append(dict(slug=slug, title=title, cat="watches", card=card, lede=card, see=[], article=True, img=img))
WATCH("how-watches-work", "How Watches Work", "A running movement you can wind, slow down and point at, part by part.", "img/movement.webp")
WATCH("movements", "Movements", "Quartz and mechanical side by side, with the crystal's 32,768 beats divided down to one.", "img/quartz.webp")
WATCH("complications", "Complications", "Switch on a date, moon phase, second time zone and a working stopwatch.", "img/moonphase.webp")
WATCH("styles", "Watch Styles", "One dial that turns into a dive, pilot, field, dress or racing watch.", "img/styles.webp")
WATCH("materials", "Materials", "Scratch-test every crystal and case material against keys, sand and diamond.", "img/materials.webp")
WATCH("history", "History of the Watch", "Slide through seven centuries, from tower clocks to wrist computers.", "img/history.webp")
WATCH("care", "Caring for a Watch", "Take a watch underwater and see what each depth rating really means.", "img/care.webp")
