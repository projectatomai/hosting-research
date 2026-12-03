"""Step-by-step "Start your own" guide for every organization (Brad 2026-12-03: every organization is clonable, anywhere in the world).

GUIDES[domain] = dict(
  name   = the organization's name,
  kind   = 'place' (a real place with a team: shop, clinic, crew, factory), 'software' (an app or tool), or 'guide' (research and writing),
  place  = where to start and what kind of space to look for,
  rules  = what local permission it usually takes (plain list; no legal advice),
  equip  = the space, tools and equipment it takes,
  make   = how we make what we sell ourselves,
  first  = the first small version to open with,
)
Copy rules (HARD): plain words, "we" voice, no prices or amounts, never "business", "branch", "LLC" or "government",
no partner or supplier asks, no other brand names except the shared services (Paywell, Freeshift, Clearmeadow, BioLock),
no names of people, no SEO. Common Grocer's guide is built by its own thread (left out here on purpose).
"""

GUIDES = {}

def G(domain, **kw):
    GUIDES[domain] = kw

# ---------------------------------------------------------------- places with a team
G('carryspan.ai', name='Carryspan', kind='place',
  place='Start near a port, an airport or a busy highway, in a town where people move often. One warehouse with a loading dock is enough to begin.',
  rules=['Moving and freight permits where you operate', 'Commercial vehicle registration and driver licenses', 'Customs registration before you ship across borders', 'Cargo and liability insurance'],
  equip=['A warehouse with a loading dock and shelving', 'Moving trucks with ramps and lift gates', 'Dollies, straps, pads and packing supplies', 'A labeling and tracking system for every box'],
  make='Our own team packs, moves, unpacks and furnishes. For long trips by sea or air, contract space on ships and planes that already run, and keep every door-to-door step in your own hands.',
  first='Start with local home moves in one town. Add long-distance shipping once local moves run smoothly.')

G('clearmeadow.ai', name='Clearmeadow', kind='place',
  place='Pick a neighborhood with too little everyday care nearby. A storefront or small medical office on a bus line works well.',
  rules=['Clinic license where you open', 'A licensed medical director to sign off on clinical safety', 'Licenses for every clinician on the team', 'Malpractice and liability insurance', 'Health privacy rules for records'],
  equip=['Exam rooms with standard exam equipment', 'A small lab corner for routine tests', 'An eye care room and a quiet room for mental health visits', 'A simple open gym space', 'A private, secure records system'],
  make='Our own team gives the care, with prevention first. Our prevention guides are public domain, so you can use them as they are.',
  first='Open one clinic with a small steady team. Keep it non-emergency and send emergencies to the nearest hospital.')

G('clothworks.ai', name='Clothworks', kind='place',
  place='Start in a workshop space with good light and power. Any town with people who sew is a good place.',
  rules=['Local workshop and fire safety rules', 'Clothing labeling rules where you sell (fiber content, care labels)', 'Product safety rules for children\'s clothing if you make it'],
  equip=['Industrial sewing machines and sergers', 'Cutting tables and pattern tools', 'Washing machines for fit and wear testing', 'Shelving for fabric and finished clothes', 'A bin for take-back returns'],
  make='We design and sew our own clothes and develop our own fabric. Returns come back and become yarn for new clothes.',
  first='Start with one pair of pants and one shirt in gray and black. Sew small batches and wear-test every one.')

G('commonwakemarine.org', name='Commonwake Marine', kind='place',
  place='Start in a harbor town with a boatyard or waterfront workshop. Electric boats and underwater robots come first; the ship is the long-term goal.',
  rules=['Boat building and safety standards where you build', 'Vessel registration and inspection', 'Captain and crew licenses for anyone carrying passengers', 'Marine and liability insurance', 'Nuclear power needs its own national approvals, which take years'],
  equip=['A waterfront workshop with a lift or ramp', 'Battery, motor and charging test benches', 'A test tank or protected water for robots', 'Safety gear for every person on the water'],
  make='We design and build our own boats and robots. Every design, test and safety check is public.',
  first='Build one small electric boat and one underwater robot. Test them in protected water before anyone else rides.')

G('cypressinbloom.com', name='Cypress', kind='place',
  place='Start only where cannabis is legal. Look for a storefront that meets the local distance rules from schools and parks.',
  rules=['A state or national cannabis retail license', 'Local zoning approval for the storefront', 'Security, camera and tracking rules for every product', 'Age checks at the door', 'Medical endorsement rules if you serve patients'],
  equip=['A secure storefront with a vault and cameras', 'A counter and private consult room for patients', 'A tracking system for every product', 'Our open Cypress One battery design, built to the open spec'],
  make='We design and build our own Cypress One battery and publish its open cartridge spec. The store follows its local rules for everything it carries.',
  first='Open one small store built around medical patients. Train every team member on the local rules first.')

G('evenharbor.ai', name='Evenharbor', kind='place',
  place='Start in the community you want to serve. A small office is enough, because most banking happens online.',
  rules=['A bank charter from your banking authority', 'Deposit insurance approval', 'Starting money from people who buy shares', 'A board of directors and the officers banking law requires', 'An outside auditor'],
  equip=['A small office with secure rooms', 'A core banking system and online banking', 'Strong security for every account', 'Plain-language account and loan guides'],
  make='We run the bank ourselves: lending to neighbors and local shops, and keeping deposits safe. Our plans and research are public.',
  first='Organize the founding group, raise the starting money and apply for the charter. Opening a new bank takes time, so plan for it.')

G('everbuilt.ai', name='Everbuilt', kind='place',
  place='Start in an industrial building near a highway, with room for a materials plant, a systems shop and a module line. Choose a place where finished modules can travel by truck.',
  rules=['Factory-built home approval from your building authority', 'Local building permits for each home site', 'Factory safety rules', 'Licensed trades for plumbing and electrical work', 'Product and liability insurance'],
  equip=['Recycling and sorting lines for used plastics', 'Machines that form profiles and panels', 'A module line with framing, envelope and interior stations', 'A test bay for water, air and electrical checks', 'Trucks and cranes to set modules'],
  make='We make every part ourselves: materials, panels, plumbing, electrical, heating and cooling. Nothing is cut on site.',
  first='Build one test home in the factory, test every system, then set the first home on a real site.')

G('fieldofwhy.ai', name='Field of Why', kind='place',
  place='Start in a bright, safe space close to families: a storefront, a community room or a building with a yard.',
  rules=['Local rules for learning centers and child safety', 'Background checks for every adult', 'Fire, building and health rules for the space', 'Liability insurance'],
  equip=['Open rooms for building and projects', 'Computers and tablets for AI-assisted learning', 'Tools, art supplies and a small maker corner', 'An outdoor space if you can'],
  make='Our own teachers lead every class and build our own projects and lessons. Our curriculum and research are public domain.',
  first='Open one center with a few teachers and a small group of learners. Grow class by class.')

G('freeshift.ai', name='Freeshift', kind='place',
  place='Start in a city where the organizations you staff are opening. A small office is enough; most work happens on the shift board.',
  rules=['Staffing agency registration where you operate', 'Payroll and tax registration', 'Workers\' compensation insurance', 'Work-eligibility checks for every team member'],
  equip=['A shift board (Freeshift uses Paywell)', 'A simple sign-up and onboarding flow', 'Payroll set up for daily bonuses'],
  make='We hire people once and let them work at any organization we staff, whenever they want. Team health care comes through Clearmeadow.',
  first='Start with one city and the organizations already open there. Add cities as new places open.')

G('homeandroad.ai', name='Home & Road', kind='place',
  place='Start in the state or country where you want to write policies. An office is enough; policies and claims can be handled online and by phone.',
  rules=['An insurer license from your insurance regulator', 'Enough reserves to pay claims, as your regulator requires', 'Licensed agents and claims adjusters', 'Reinsurance for big storms'],
  equip=['A policy and claims system', 'Plain-English policy documents', 'Inspection tools for homes and cars'],
  make='We write our own plain-English policies and handle our own claims. Helping people prevent losses keeps claims down.',
  first='Get licensed, start with one kind of policy in one area, and add more once claims run smoothly.')

G('homegrove.ai', name='Homegrove', kind='place',
  place='Start in a town where homeowners struggle to find good trades. A shop with parking for trucks is enough.',
  rules=['Contractor licenses for each trade you offer', 'Local permits for each job that needs one', 'Liability and workers\' compensation insurance'],
  equip=['Work trucks and trailers', 'Tools for each trade: electrical, plumbing, heating and cooling, carpentry, painting, landscaping, cleaning', 'A shop for storage and repairs', 'A booking and scheduling system'],
  make='Every trade is our own team. No handing jobs off to strangers.',
  first='Start with the trades your team already knows. Add a new trade each time you bring on someone licensed for it.')

G('kindpaw.ai', name='KindPaw', kind='place',
  place='Start in a small workshop. Anywhere with power and room for a few machines works.',
  rules=['Product safety rules for pet products where you sell', 'Labeling rules', 'Workshop safety rules'],
  equip=['3D printers and a small molding setup', 'Basic metal and wood tools', 'A testing corner (with real pets, kindly)', 'Shelves for spare parts'],
  make='We design and make our own products, and sell spare parts so nothing gets thrown away.',
  first='Start with one product for cats or dogs. Test it at home with real animals before you make more.')

G('laceless.ai', name='Laceless', kind='place',
  place='Start in a workshop with room for cutting, sewing and sole work.',
  rules=['Footwear labeling rules where you sell', 'Workshop safety rules'],
  equip=['Cutting tables and leather or textile cutters', 'Sewing machines for uppers', 'Molds and a press for soles', 'Lasts in a full range of sizes', 'A bin for take-back returns'],
  make='We design and make our own shoes. Returned shoes are ground into material for new soles.',
  first='Start with one Walk shoe in a few sizes. Wear-test every pair before you make more.')

G('petgrove.ai', name='Petgrove', kind='place',
  place='Start in a building with outdoor space, away from busy roads, in a town with lots of pets.',
  rules=['Kennel or boarding license where you open', 'Local zoning for animal care', 'Health and sanitation rules', 'Liability insurance'],
  equip=['Indoor play rooms and outdoor yards', 'Private cat suites and secure catios', 'A grooming room', 'Overnight rooms', 'Live cameras for every room'],
  make='Our own team does all of the care: play, grooming and overnight stays.',
  first='Open with daycare and grooming first. Add overnight stays once the team is settled.')

G('platewell.ai', name='Platewell', kind='place',
  place='Start on a busy road with room for a dining room and a drive-through lane, near land where you can grow food.',
  rules=['Food service permit and health inspections', 'Food safety training for the team', 'Local zoning for the drive-through', 'Farm rules for any land you grow on'],
  equip=['A full scratch kitchen', 'A dining room', 'A pickup-only drive-through window', 'Delivery vehicles', 'A website where guests order and pay ahead'],
  make='We cook everything from scratch and grow our own food. Guests order and pay on the website, so no cash is handled at the restaurant.',
  first='Open one restaurant with a short menu. Add delivery once the kitchen runs smoothly.')

G('pureloo.ai', name='Pureloo', kind='place',
  place='Start in a small workshop with room for assembly and battery work.',
  rules=['Electrical and battery safety standards where you sell', 'Plumbing product rules if your design touches the water supply (ours does not)', 'Labeling rules'],
  equip=['3D printers and small molding tools', 'Battery pack building and test benches', 'A water test station', 'Shelves for spare parts and returned packs'],
  make='We design and build our own bidet, with every part sold on its own. Worn battery packs come back to be rebuilt.',
  first='Build a few units, test them at home, then make a small batch.')

G('rollwell.ai', name='Rollwell', kind='place',
  place='Start in an industrial building with room for a small assembly line and a test track nearby.',
  rules=['Vehicle safety standards and crash testing', 'Vehicle maker registration where you sell', 'Emissions and battery rules', 'Self-driving testing permits where you test'],
  equip=['A small assembly line', 'Battery, motor and charging test benches', 'A paint and body shop', 'A service bay for repairs', 'Fast chargers'],
  make='We design and build our own cars on one shared platform, with parts made to be repaired. Our specs are open.',
  first='Build one test car on the open platform and test it on a closed track before anyone drives it on the road.')

G('roofwell.ai', name='Roofwell', kind='place',
  place='Start in a sunny town with hard weather. A yard with room for trucks, solar shingles and battery arrays is enough.',
  rules=['Roofing contractor license where you work', 'Electrical contractor license for solar and batteries', 'Building and electrical permits and inspections for every roof', 'The utility\'s rules for connecting solar to the grid', 'Liability and workers\' compensation insurance'],
  equip=['Work trucks and trailers', 'Fall protection for every installer, every day', 'Roofing and electrical tools and a dump trailer', 'Solar and battery test meters'],
  make='We install one thing: solar roofs, the whole roof system plus a battery array. We only repair roofs we installed. In the hottest months, nobody goes on a roof: the same team sells, plans and trains.',
  first='Get licensed for both roofing and electrical work first, then install one solar roof and pass every inspection before you book the next.')

G('rootwardgardens.ai', name='Rootward Gardens', kind='place',
  place='Start on a lot with room for a garden center, greenhouses and parking, in a town where people love their yards.',
  rules=['Plant nursery license where you open', 'Pesticide applicator license for any pest care', 'Landscaping contractor license where needed', 'Liability insurance'],
  equip=['Greenhouses and shade houses', 'A garden center with plants, trees, soil and pots', 'Trucks and trailers for delivery and crews', 'Planting, irrigation and tree care tools'],
  make='We grow our own plants and do our own design, planting and care. One team, start to finish.',
  first='Open the garden center first. Add design, planting and care crews as the team grows.')

G('sidestreetmakers.com', name='Side Street Makers', kind='place',
  place='Start in a workshop with room for cutting, assembly and cushion sewing.',
  rules=['Workshop safety rules', 'Furniture labeling and flammability rules where you sell'],
  equip=['Saws, drills and routers for recycled-plastic lumber', 'An assembly bench', 'Sewing machines for cushions', 'Shelves for replacement boards and bolts'],
  make='We build our own furniture from solid recycled-plastic lumber, and sell replacement parts so each piece lasts.',
  first='Build one chair, sit in it every day, then build a small batch.')

G('glintwell.ai', name='Glintwell', kind='guide')

G('lenswell.ai', name='Lenswell', kind='place',
  place='Start in a clean, temperature-steady industrial space with room for an optics shop, a small clean room and a test lab.',
  rules=['Electrical and radio rules for connected devices where you sell', 'Product safety and labeling rules', 'Privacy and security rules for home cameras', 'Workplace safety rules for glass, abrasives and coatings'],
  equip=['Lens grinding and polishing machines', 'A vacuum coating chamber', 'An interferometer and MTF test bench', 'A small clean room for sensor bonding and lens alignment', 'Calibrated lights and a camera test lab'],
  make='We design our own lenses and image sensors, grind and coat our own glass, and build every camera on one shared sensor and processing platform. Our designs and measurements are open.',
  first='Design one fixed lens, polish and test it by hand, and build a few home cameras around it before adding more.')

G('brewwell.ai', name='Brewwell', kind='place',
  place='Start on a street where people walk by in the morning. A small shop with room for a counter, a few tables and a compact kitchen is enough, as long as it can vent an oven, a fryer and a small roaster.',
  rules=['A food establishment permit from your local health department', 'A food worker card, or your state\'s food handler training, for everyone who touches food', 'Your state\'s retail food code: temperatures, handwashing, cleaning and sick workers', 'Fire rules for fryers and roasters, including a suppression system over the fryer', 'Local packaging and compost rules'],
  equip=['An espresso machine and two good grinders', 'A small coffee roaster vented outdoors', 'A deck or convection oven and a proofing cabinet', 'A countertop fryer with a lid and thermometer', 'Mixer, scales, sheet pans and a cold room or fridges', 'A counter kiosk for orders, payment and ratings'],
  make='We make everything ourselves in each shop: donuts, pastries, bread, breakfast, fillings, granola, chai and cold brew, and we roast our own coffee. Every recipe is written in grams and shared.',
  first='Open one shop with a short menu: espresso drinks, brewed coffee, two kinds of donuts, croissants and one breakfast sandwich. Add more once the team has it down.')

G('reformwell.ai', name='Reformwell', kind='place',
  place='Start where a public agency wants a better prison, jail or reentry home and will put it under contract and oversight. A small campus of houses near the towns residents come from is ideal; a transition home is a good first step.',
  rules=['A contract with the public agency responsible for people in custody', 'Every standard, inspection and reporting rule in that contract and in state law', 'The international minimum rules for the treatment of prisoners', 'Licenses for every clinician, teacher and counselor', 'Health privacy rules for records'],
  equip=['Small houses of private rooms with real doors and no bars', 'Shared kitchens, dining rooms and living rooms', 'Classrooms, trade workshops and a library', 'Clinic and counseling rooms', 'A calm separate unit with private rooms', 'A secure outer edge and a visiting center for families'],
  make='Our own staff of social workers, clinicians, teachers and peer mentors run every program, and residents cook, maintain and grow much of what the campus needs.',
  first='Open one transition home for people in their last months before release, prove the results, then grow to a full campus.')

G('stormwell.ai', name='Stormwell', kind='place',
  place='Start in a town where storms hit hard. A shop with room for trucks and stock is enough.',
  rules=['Contractor license where you work', 'Product approval for every shutter, window and door you install', 'Permits and inspections for each job', 'Liability and workers\' compensation insurance'],
  equip=['Work trucks and trailers', 'Lifts and two-person carry gear', 'Drills, anchors and install tools', 'A storage shop for shutters and frames'],
  make='Our own crews install every opening, exactly the way each product was tested.',
  first='Start with shutters. Add impact windows, doors and garage doors as the team grows.')

G('stridewell.ai', name='Stridewell', kind='place',
  place='Start in a clinic space with a workshop next door, near hospitals and rehab centers.',
  rules=['Medical device registration where you sell', 'Prosthetist and therapist licenses for the clinical team', 'Clinic license where you fit patients', 'Health privacy rules for records'],
  equip=['A fitting room with parallel bars', 'A socket workshop with scanners and 3D printers', 'Test benches for knees, ankles and feet', 'Robotic leg test equipment'],
  make='We design, build and fit our own legs, and publish every design.',
  first='Start with prosthetic legs fitted by licensed prosthetists. Add robotic legs after they pass their tests.')

G('swapwell.ai', name='Swapwell', kind='place',
  place='Start in a workshop with room for electronics, plumbing tests and module rebuilds.',
  rules=['Electrical safety listing for each product', 'Pool equipment safety standards', 'Lock security standards', 'Contractor licenses for installs where needed'],
  equip=['Electronics benches and test gear', 'A water test rig for pool equipment', 'A rebuild bench for returned modules', 'Install tools and a work van'],
  make='We design and build our own home equipment, made to be repaired, and rebuild modules that come back.',
  first='Start with the BioLock door lock. Add the pool system and home hub once the lock is solid.')

G('tradenook.ai', name='Tradenook', kind='place',
  place='Start in one neighborhood with a small, easy-to-reach space: a storefront, a corner of a community room or a covered shelter.',
  rules=['Local rules for resale and consignment', 'Rules for items you ship', 'Liability insurance for the space'],
  equip=['Swap shelves and lockers', 'A consignment area', 'A packing and shipping table', 'A repair bench and a tool wall', 'The open trading website'],
  make='Neighbors trade face to face. Consignment is split 50-50 to start, and small items can ship.',
  first='Open one nook in one neighborhood. Add the next nook when the first one is busy.')

# ---------------------------------------------------------------- apps and tools
for d, n in [('calendarley.ai', 'Calendarley'), ('clearwake.ai', 'Clearwake'), ('cyclical.systems', 'Cyclical'),
             ('groundroom.ai', 'Groundroom'), ('makeaclip.ai', 'Make a Clip'), ('paywell.site', 'Paywell'), ('vexley.ai', 'Vexley')]:
    G(d, name=n, kind='software')

# ---------------------------------------------------------------- research and reference
for d, n in [('brightiris.ai', 'Bright Iris'), ('chewandrinse.com', 'Chew & Rinse'), ('watchencyclopedia.org', 'Watch Encyclopedia')]:
    G(d, name=n, kind='guide')

# Code not on Branchwell yet (waiting on a go-ahead): the guide says the code is coming instead of linking it.
NO_SOURCE_YET = {'cyclical.systems', 'sidestreetmakers.com'}

# ---------------------------------------------------------------- sites outside atom-domain-sites
# Built with tools/start-gen/external.py into each site's own repo or Mac folder (template = one of the site's own pages).
# code = where the code lives on Branchwell (memory: apps at <company>/app, sites at <company>/website).
def BW(org, *projects):
    return [(f'The {p} code' if p not in ('research',) else 'The research files', f'https://branchwell.ai/{org}/{p}') for p in projects] + \
           [('Everything else we publish', f'https://branchwell.ai/{org}')]

for d, n, org in [('bucksley.ai', 'Bucksley', 'bucksley'), ('jobley.ai', 'Jobley', 'jobley'), ('textley.ai', 'Textley', 'textley'),
                  ('graphley.ai', 'Graphley', 'graphley'), ('pulsecanvas.ai', 'PulseCanvas', 'pulsecanvas'), ('voxley.si', 'Voxley', 'voxley'),
                  ('jotley.ai', 'Jotley', 'jotley'), ('inkspring.ai', 'Inkspring', 'inkspring'), ('opentalon.ai', 'OpenTalon', 'opentalon'),
                  ('glimmertoday.ai', 'Glimmer', 'glimmer')]:
    G(d, name=n, kind='software', external=True, code=BW(org, 'app', 'research'))

G('plainsearch.ai', name='PlainSearch', kind='software', external=True, code=BW('plainsearch', 'website', 'research'))
G('skillfarm.ai', name='Skillfarm', kind='software', external=True, code=BW('skillfarm', 'website', 'research'))

G('moontrace.ai', name='Moontrace', kind='place', external=True, code=BW('moontrace', 'website', 'research'),
  place='Start in an industrial building outside the city center, with room for an electronics line, a small machine shop and a test lab.',
  rules=['Radio and electrical safety approvals for every device you sell', 'Product safety and labeling rules where you sell', 'Factory and workplace safety rules', 'Rules for chemicals and waste if you make chips or boards'],
  equip=['An electronics assembly line: solder paste printer, pick-and-place machine, reflow oven', 'A small machine shop and 3D printers for cases', 'A test lab with power, radio and drop testing', 'Clean, well-lit benches for final assembly'],
  make='We design and assemble our own hardware: the Communicator, the Ergo Mouse, the Clicky Keyboard and the computers they plug into. Every design is open.',
  first='Build one device in small numbers, test every unit, and only then make more.')

G('hellolightwell.com', name='Lightwell', kind='place', external=True, code=BW('lightwell', 'website', 'prototype', 'research'),
  place='Start in a workshop with room for electronics benches, an extrusion cutting station and a wall to test lights on.',
  rules=['Electrical safety listing for every light and power supply', 'Outdoor (wet location) rating for exterior lights', 'Electrical permits where installs need them', 'Radio rules for wireless control'],
  equip=['Electronics benches and a soldering station', 'A cutting station for aluminum channel', 'A test wall or mock roofline', 'Power supply and water spray test gear', 'Ladders, fall protection and a work van for installs'],
  make='We design and build our own full-color lights and control them from a website or a local hub, with no app.',
  first='Light one roofline end to end, run it through a season, then build more.')

G('cypressinbloom.com', name='Cypress', kind='place', external=True, code=BW('cypressinbloom', 'website', 'research'),
  place=GUIDES['cypressinbloom.com']['place'], rules=GUIDES['cypressinbloom.com']['rules'], equip=GUIDES['cypressinbloom.com']['equip'],
  make=GUIDES['cypressinbloom.com']['make'], first=GUIDES['cypressinbloom.com']['first'])

G('vinewell.ai', name='Vinewell', kind='place',
  place='Start where grapes grow well, or near growers who sell them. You need room for a crush pad, tanks and a cool cellar.',
  rules=['A federal winery permit', 'A state winery license', 'Approved labels before selling across state lines', 'Age checks on every sale and delivery', 'Each state\'s shipping rules'],
  equip=['A crusher and a press', 'Small fermentation tanks with temperature control', 'Barrels', 'A small bottling and canning line', 'A lab bench to test sugar, acid and alcohol'],
  make='We grow grapes that suit our climate, make wine and wine coolers from them, and bottle everything ourselves. Every method is written down and shared.',
  first='Start with two or three wines and one wine cooler, made well.')
G('popwell.ai', name='Popwell', kind='place',
  place='A small studio is enough: room for a printer, a cutting machine and folding tables.',
  rules=['A business license where you work', 'Only your own art: never copy another card maker', 'Mailing rules for envelope size and thickness'],
  equip=['A good printer for card stock', 'A cutting and scoring machine', 'Bone folders and water-based glue', 'Recycled card stock and paper envelopes'],
  make='We draw every card, engineer the pop-up, then cut, fold and mail it ourselves. Our folds and templates are public.',
  first='Start with five designs for the biggest occasions: birthday, thanks, love, holidays and congratulations.')
G('teawell.ai', name='Teawell', kind='place',
  place='A small field for herbs and a clean room for drying, blending and packing.',
  rules=['Food facility registration', 'A written food safety plan', 'Accurate labels with ingredients and allergens'],
  equip=['A low-heat dryer', 'Scales and blending bins', 'A sealer and dated pouches or tins'],
  make='We grow herbs, buy true tea direct, and blend and pack it all ourselves. Every recipe is in grams and shared.',
  first='Start with one green, one black and two herbal teas.')
G('crumbwell.ai', name='Crumbwell', kind='place',
  place='A licensed, inspected kitchen. No storefront needed.',
  rules=['A food permit and inspected kitchen', 'Food handler training for everyone', 'Labels with ingredients and allergens', 'Shipping rules for food'],
  equip=['Ovens and a mixer', 'Scales, sheet pans and cooling racks', 'A sealer and paper packing'],
  make='We bake everything from scratch to order and ship it the same day. Our recipes are public.',
  first='Start with three bakes that travel well: a cookie, a brownie and a bread.')
G('sipwell.ai', name='Sipwell', kind='place',
  place='A small food plant with room for mixing tanks and a small filling line.',
  rules=['Food facility registration', 'A written juice safety plan and pasteurization for juice drinks', 'Nutrition labels with added sugars'],
  equip=['A juice press', 'Mixing tanks', 'A pasteurizer', 'A small bottling or canning line', 'A test bench for sugar and acidity'],
  make='We press fruit, brew tea, mix, bottle and test every drink ourselves. Our recipes and methods are shared.',
  first='Start with two sparkling waters and one unsweetened tea.')

G('stockley.ai', name='Stockley', kind='place',
  place='Start in a tall, plain building near highways and the people who will store things with you. Room for a dock, a robot field and a pallet area is enough.',
  rules=['Building and fire permits for a warehouse with high storage', 'Workplace safety rules for lifts and lifting', 'Insurance for stored goods', 'A plain rental agreement for people who store things'],
  equip=['Robot shelves and small floor robots', 'Packing stations with lights and scales', 'A dock with doors for trucks', 'Electric lifts for the pallet area', 'Sprinklers rated for high storage'],
  make='We plan to design and build our own robots and write our own software, and publish both.',
  first='Start with people, shelves and carts in a small space, then add robots one zone at a time.')
G('storewell.ai', name='Storewell', kind='place',
  place='Start near homes and apartments, where people need room. A building you can own, with parking and a loading area, is best.',
  rules=['Zoning that allows self-storage', 'Building and fire permits', 'Your state\'s self-storage law for rental agreements and late notices', 'Insurance'],
  equip=['Units of several sizes with solid doors', 'Climate control for indoor units', 'BioLock readers at the gate and doors', 'Carts, dollies and a loading dock', 'Cameras for gates, halls and the yard'],
  make='Our own team runs and cares for every building.',
  first='Open one small building with lockers and small and medium units, then add drive-up units.')
G('crewwell.ai', name='Crewwell', kind='place',
  place='Start where the work is: near a port, busy roads and towns that get storms. A yard for trucks and gear is enough.',
  rules=['Credentials for every crew member at sea', 'Contractor licenses where road and site work needs them', 'Workplace safety training', 'Insurance for crews and equipment'],
  equip=['Trucks and trailers', 'Hand and power tools', 'Work-zone signs, cones and barriers', 'Chainsaws, tarps and pumps for storm work', 'Marine safety gear'],
  make='Our own crews do every job with our own gear.',
  first='Start with one road and site crew. Add storm and marine crews as people are trained.')
G('mailley.ai', name='Mailley', kind='place',
  place='Start in one city with a small sorting hub near the center and a few counter kiosks around town.',
  rules=['Your country\'s postal laws on what private carriers may carry', 'Commercial vehicle registration and driver licenses', 'Insurance for packages and vehicles'],
  equip=['A sorting hub with shelves and scanners', 'Electric vans and cargo bikes', 'Counter kiosks that weigh, measure and take payment', 'Route planning software'],
  make='Our own carriers sort and deliver every package.',
  first='Start with packages in one neighborhood, then grow street by street.')
G('bookley.ai', name='Bookley', kind='software',
  place='Start anywhere. All you need is web hosting and storage for book files.',
  rules=['Copy and share only books that are public domain where you are, and check each book\'s rights'],
  equip=['Web hosting', 'Storage for book files', 'Our reader and library code'],
  make='Our own code copies, checks and serves every book.',
  first='Start with a small shelf of well-loved public domain books, then copy the rest.')
