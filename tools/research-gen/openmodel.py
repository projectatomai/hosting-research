"""Our open model, per brand: what it costs to run, how to set one up, and the shared services it uses.
Brad 2026-12-03: every site publishes its full open model so anyone can copy it. Never the word "business",
no prices or amounts, no teams or org charts. Shared services are the one allowed cross-link (Paywell, Clearmeadow,
Freeshift, BioLock); support services link each other.
"""
SERVICES = {
    'freeshift': ('Freeshift', 'https://freeshift.ai/', 'hires people once and places them in part-time shifts, so we never run our own hiring office'),
    'paywell': ('Paywell', 'https://paywell.site/', 'pays everyone $100 an hour with taxes included plus daily performance bonuses, and lets customers rate great service instead of tipping'),
    'clearmeadow': ('Clearmeadow', 'https://clearmeadow.ai/', 'gives everyone who works with us preventive health care at its clinics'),
    'biolock': ('BioLock', 'https://biolock.dev/', 'lets people sign in with a fingerprint or their face, with no passwords'),
}
STAFFED = ['freeshift', 'paywell', 'clearmeadow']

APP_COSTS = ['Our own time to design, build and test each release.', 'Web hosting for the site and downloads.',
             'Developer memberships with the app stores we publish on.', 'Test devices.']
APP_SETUP = [('Get the code', 'Every line is open. Download it and build it on your own computer.'),
             ('Make it yours', 'Change the name, the look and anything else you like.'),
             ('Publish', 'Sign it with your own developer account and share it.'),
             ('Keep it free', 'No ads and no selling of data: that is what keeps people trusting it.')]
MEDIA_COSTS = ['Our own time to research, write and check every page.', 'Web hosting.', 'Drawings and photos.']
MEDIA_SETUP = [('Pick a topic you know', 'Start with one subject people keep asking about.'),
               ('Read the research', 'Read public research and put it in your own words.'),
               ('Write it plainly', 'Short pages, plain words, honest about what is not known.'),
               ('Publish and keep it current', 'Fix mistakes in public and date every update.')]

M = {}
def add(d, costs, setup, services=None):
    M[d] = dict(costs=costs, setup=setup, services=STAFFED if services is None else services)

add('sidestreetmakers.com', ['Recycled-plastic lumber and stainless hardware.', 'A small workshop with saws, drills and a cushion sewing table.', 'Part-time pay and bonuses.', 'Cushion fabric and foam.', 'Delivery.'],
    [('Find a lumber supplier', 'Buy solid recycled-plastic boards in standard sizes.'), ('Set up a small shop', 'A saw, drills and a clean bench are enough to start.'), ('Build from our drawings', 'Every board size and bolt is in the designs.'), ('Sell direct', 'Sell to neighbors and keep spare parts on hand.')])
add('tradenook.ai', ['A neighborhood drop-off room with shelves and a photo corner.', 'Packing supplies and shipping.', 'Part-time pay and bonuses.', 'Web hosting for the trading site.'],
    [('Find a small room', 'A storefront or a spare room works.'), ('Take in goods on consignment', 'Neighbors bring things in; the split is 50-50 when they trade.'), ('List with a photo', 'Snap it, let the site write the listing, take the first fair offer.'), ('Hand off or ship', 'Meet face to face or pack and ship.')])
add('clothworks.ai', ['Recycled polyester yarn and fabric.', 'Cut-and-sew work in our own shop.', 'Take-back shipping and recycling.', 'Part-time pay and bonuses.'],
    [('Choose one fabric', 'Start with one recyclable fabric for everything.'), ('Make a few basics', 'Tees and long sleeves in a few colors.'), ('Take clothes back', 'Collect worn pieces and send them to be made into yarn again.'), ('Sell direct', 'No middle steps.')])
add('laceless.ai', ['TPU and recycled foam.', 'Molds for soles and uppers.', 'Wear testing.', 'Take-back and grinding.', 'Part-time pay and bonuses.'],
    [('Pick one material', 'One recyclable plastic for the whole shoe.'), ('Make molds', 'Start with one walking shoe.'), ('Test on real feet', 'Walk, run and hike in them for months.'), ('Take shoes back', 'Grind returns into new soles.')])
add('kindpaw.ai', ['Materials and molds.', 'Testing with real pets.', 'Spare parts stock.', 'Part-time pay and bonuses.'],
    [('Start with one problem', 'Clean water or a calm meal, for example.'), ('Design for cleaning and repair', 'Every part comes apart and can be replaced.'), ('Test with pets', 'Watch how animals really use it.'), ('Sell parts too', 'So nothing gets thrown away.')])
add('commongrocer.ai', ['Store rent and utilities.', 'Farmland, seed and animals.', 'Shelving, coolers and registers.', 'Part-time pay and bonuses.', 'Food safety checks.'],
    [('Get farmland', 'Buy land near your store and farm it yourself.'), ('Rent a small store', 'One neighborhood, walkable.'), ('Sell one of each', 'One choice of each food in a plain recyclable pack, with nothing added.'), ('Get your food permits', 'Local health rules come first.')])
add('rootwardgardens.ai', ['Garden center lot and greenhouse.', 'Plants and trees from growers.', 'Trucks and tools.', 'Part-time pay and bonuses.', 'Licenses for pest control and landscaping.'],
    [('Grow or buy local plants', 'Pick plants suited to your climate.'), ('Open a small garden center', 'Plants, advice and delivery.'), ('Add design and care', 'Plan yards and keep them healthy through the seasons.'), ('Get licensed', 'Follow local rules for pest control and digging.')])
add('evenharbor.ai', ['Starting capital from local investors.', 'A small neighborhood office.', 'Banking systems and security.', 'Audits and examinations.', 'Part-time pay and bonuses.'],
    [('Form a founding group', 'Local people with real banking experience.'), ('Write the plan', 'A three-year plan built around your neighborhood.'), ('Apply for a charter and deposit insurance', 'Work with your state and federal regulators.'), ('Open one office', 'Then add online banking.')])
add('homeandroad.ai', ['Capital held to pay claims.', 'Reinsurance.', 'Claims handling.', 'State filings and audits.', 'Part-time pay and bonuses.'],
    [('Pick one state', 'Insurance is licensed state by state.'), ('Raise the capital regulators require', 'Claims must always be payable.'), ('Write plain policies', 'Every line in everyday words.'), ('File and get approved', 'Then open for auto and home.')])
add('paywell.site', ['Web hosting for the app (free to use, no fees).', 'Hourly pay: $100 an hour, taxes included, mailed in cash.', 'Daily Bitcoin bonuses and pay records.', 'Our own time to build and test.'],
    [('Use the open code', 'The app is open; run your own copy.'), ('Pay by the hour', 'Each person reports their hours weekly and gets $100 an hour, taxes included, in cash. No banks.'), ('Add daily bonuses', 'Based on customer and teammate ratings, taxed as wages.'), ('Replace tips with ratings', 'Customers thank people with a rating.')],
    ['freeshift', 'clearmeadow', 'biolock'])
add('cypressinbloom.com', ['Storefront rent and security.', 'Product bought from licensed growers.', 'Tracking and testing required by state rules.', 'Part-time pay and bonuses.', 'Cart recycling.'],
    [('Take over an existing license', 'New licenses are scarce; an existing one is the practical start.'), ('Follow state tracking rules', 'Every product is tracked from seed to sale.'), ('Choose safer formats', 'Live rosin vapes and edibles over smoking, reusable batteries.'), ('Recycle carts', 'Take empties back at the counter.')])
add('sunlaid.com', ['Panels, roof tiles, batteries and inverters.', 'Trucks, ladders and safety gear.', 'Electrical licenses and permits.', 'Part-time pay and bonuses.'],
    [('Get licensed', 'Solar work needs local electrical and roofing licenses.'), ('Train for safety', 'Roof work and high voltage come first.'), ('Start with installs', 'Panels, roofs and batteries for homes near you.'), ('Service what you install', 'Keep every system running for its life.')])
add('hellolightwell.com', ['Lights, drivers and controls.', 'Testing for comfort and safety.', 'Web hosting for the control site.', 'Part-time pay and bonuses.'],
    [('Start with one room', 'Warm, dimmable light that follows the day.'), ('Control from the web', 'No app needed.'), ('Test with real homes', 'Comfort, glare and sleep.'), ('Publish your settings', 'Share what works.')],
    STAFFED + ['biolock'])
add('carryspan.ai', ['Moving trucks, dollies, pads and packing supplies.', 'Our own trucks, and later ships and aircraft.', 'Warehouse space and vans.', 'Mover registration, customs and insurance.', 'Part-time pay and bonuses.'],
    [('Start with local moves', 'Register as a household mover and move homes nearby with your own crew.'), ('Start with one route', 'Run it with your own trucks and crew.'), ('Add pickup and delivery', 'Door to door at both ends.'), ('Handle customs well', 'Clear paperwork saves days.'), ('Grow route by route', 'Only add what you can run reliably.')])
add('commonwakemarine.org', ['Design and engineering time.', 'Prototype boats and underwater robots.', 'Testing and certification.', 'Part-time pay and bonuses.'],
    [('Start small', 'Quiet electric boats and inspection robots first.'), ('Test in the water', 'Safety and certification before anything carries people.'), ('Publish the designs', 'So others can build and improve them.'), ('Work toward the big ship', 'Only with the right approvals.')])
add('clearmeadow.ai', ['Clinic space and equipment.', 'Clinician and staff pay.', 'Medicines and supplies.', 'Licensing and malpractice coverage.'],
    [('Find a small space', 'A storefront clinic in a neighborhood that needs one.'), ('Hire licensed clinicians', 'Prevention first: time with each patient.'), ('Get licensed', 'Follow your state health rules.'), ('Keep care free to patients', 'Fund it through the teams it cares for.')],
    ['freeshift', 'paywell'])
add('freeshift.ai', ['Recruiting and onboarding.', 'Payroll and insurance.', 'Scheduling software.', 'Training.'],
    [('Hire once', 'Bring people on a single time, then place them anywhere.'), ('Staff your own teams', 'Shops and crews that need flexible help.'), ('Let people pick shifts', 'Part-time, any city you serve.'), ('Pay well', 'Guaranteed wage plus daily bonuses.')],
    ['paywell', 'clearmeadow'])
add('petgrove.ai', ['A building with play rooms, suites and a yard.', 'Cleaning and safety gear.', 'Cameras for families.', 'Part-time pay and bonuses.', 'Licenses and insurance.'],
    [('Find a building', 'Room to play inside and a safe yard.'), ('Start with daycare', 'Then add grooming and overnight stays.'), ('Put cameras on', 'Families can watch any time.'), ('Get licensed', 'Follow local animal care rules.')])
add('homegrove.ai', ['Trucks, tools and materials.', 'Licenses for each trade.', 'Insurance.', 'Part-time pay and bonuses.'],
    [('Start with a few trades', 'Painting, plumbing and electrical, for example.'), ('License each trade', 'Every trade has its own rules.'), ('Schedule well', 'Show up when you say you will.'), ('Add maintenance plans', 'Keep homes in good shape all year.')])
add('pureloo.ai', ['Toilets and parts.', 'Installer training.', 'Service visits.', 'Part-time pay and bonuses.'],
    [('Pick a reliable design', 'Easy to clean and repair.'), ('Train installers', 'Water and power done safely.'), ('Install and service', 'Visits over the life of each toilet.'), ('Stock parts', 'So repairs are quick.')])
add('everbuilt.ai', ['A factory and tooling.', 'Recycled synthetic materials.', 'Testing and code approval.', 'Transport and site crews.', 'Part-time pay and bonuses.'],
    [('Start with one home design', 'Every part pre-cut and pre-assembled.'), ('Build a small factory', 'Panels, framing and systems made indoors.'), ('Get it approved', 'Test against local building codes first.'), ('Assemble on site', 'Nothing is cut on site.')])
add('platewell.ai', ['Restaurant space and kitchen.', 'Our own farms.', 'Delivery vehicles.', 'Part-time pay and bonuses.', 'Food permits.'],
    [('Grow your own food', 'Farm your own land and cook from scratch with what you grow.'), ('Open one restaurant', 'Dining room, pickup drive-through and delivery.'), ('Order ahead online', 'No cash, no waiting.'), ('Do everything in-house', 'Your own cooks and drivers.')])
add('swapwell.ai', ['Parts and prototypes.', 'Testing and certification.', 'Repair parts stock.', 'Part-time pay and bonuses.'],
    [('Start with one product', 'The lock or the pool system.'), ('Design for repair', 'Every module swaps out.'), ('Test and certify', 'Safety marks before sale.'), ('Publish the specs', 'Anyone can build or fix them.')],
    STAFFED + ['biolock'])
add('rollwell.ai', ['Engineering and prototypes.', 'Crash testing and certification.', 'A factory.', 'Charging sites.', 'Part-time pay and bonuses.'],
    [('Design a simple car', 'Few parts, built to be repaired.'), ('Prove it is safe', 'Crash tests and certification before any sale.'), ('Build a small factory', 'Grow carefully.'), ('Publish everything', 'Designs, specs and test results.')])
add('roofwell.ai', ['Trucks, ladders, fall protection gear and tools.', 'Solar shingles, roof system and battery arrays.', 'State roofing and electrical licenses, permits and inspections.', 'Insurance and workers\' compensation.', 'Part-time pay and bonuses.'],
    [('Get licensed', 'State-certified roofing and electrical contractors qualify the company.'), ('Plan two seasons', 'Install in the cooler months; in the hottest months keep the same crew on full pay doing sales, planning and training.'), ('Train for safety', 'Fall protection and heat safety come first. Take the hottest months off the roof and use them for sales, planning and training.'), ('Build every roof the strong way', 'Sealed deck, ring-shank nails, strong edges, then the solar shingles.')])
add('stormwell.ai', ['Trucks, ladders, fall protection gear and tools.', 'Shutters, impact windows and doors.', 'A state contractor license, permits and inspections.', 'Insurance and workers\' compensation.', 'Part-time pay and bonuses.'],
    [('Get licensed', 'A Florida-licensed contractor qualifies the company.'), ('Use approved products', 'Only shutters, windows and doors with Florida Product Approval.'), ('Install as tested', 'Anchors and spacing exactly as the approval lists.'), ('Document every opening', 'Photos for the inspector and the wind mitigation form.')])
add('stridewell.ai', ['Engineering and prototypes.', 'Clinical testing and clearance.', 'Fitting clinics.', 'Part-time pay and bonuses.'],
    [('Work with clinicians', 'Every leg is fitted by a professional.'), ('Prototype and test', 'With real users, safely.'), ('Get clearance', 'Medical devices need approval before use.'), ('Make it repairable', 'Parts that can be tuned and replaced.')])
add('fieldofwhy.ai', ['A learning space.', 'Teacher pay and bonuses.', 'Computers and project materials.', 'Insurance.'],
    [('Find a space', 'A library room or storefront works.'), ('Hire good teachers', 'Teachers lead; AI helps.'), ('Learn by building', 'Real projects, real questions.'), ('Keep it free', 'Open to all ages.')])
add('lumengesso.com', ['Artist pay.', 'Printing and framing.', 'Shipping.'],
    [('Pick your styles', 'A few painterly looks you can do well.'), ('Work from photos', 'Clear photos make good portraits.'), ('Review before shipping', 'Every portrait checked.'), ('Pay artists for every piece', 'Fairly and promptly.')], [])
add('moontrace.ai', ['Hardware engineering and prototypes.', 'Software for the agent.', 'Testing and certification.', 'Part-time pay and bonuses.'],
    [('Build a prototype', 'One button, a small screen.'), ('Make the agent careful', 'It asks before acting.'), ('Test privately', 'With people who rely on calls every day.'), ('Certify before sale', 'Radio and safety rules first.')])
add('projectatom.ai', ['Web hosting.', 'Volunteer time.', 'Materials for open designs.'],
    [('Pick a problem', 'One thing people need.'), ('Build it in the open', 'Publish as you go.'), ('Invite help', 'Anyone can join.'), ('Share everything', 'Public domain.')], [])
add('becomeapro.ai', ['Our own time to research, write and check every lesson.', 'Web hosting.', 'Drawings and diagrams.'],
    [('Pick a field you know', 'Start with one trade or profession you can teach well.'), ('Read the research', 'Read public research and put it in your own words.'),
     ('Write it plainly', 'One useful skill per lesson, in plain words, with something to practice.'), ('Publish and keep it current', 'Fix mistakes in public and date every update.')], [])
add('protomota.com', ['Our own time.', 'Web hosting.', 'Computers and software.'],
    [('Start small', 'One useful app or site.'), ('Use safe tools', 'Memory-safe languages where possible.'), ('Publish what you learn', 'Help the next person.'), ('Keep it simple', 'Fewer parts, fewer bugs.')], [])

for d in ['bucksley.ai', 'textley.ai', 'voxley.si', 'pulsecanvas.ai', 'jotley.ai', 'inkspring.ai', 'glimmertoday.ai', 'opentalon.ai',
          'clearwake.ai', 'cyclical.systems', 'groundroom.ai', 'calendarley.ai', 'quillflow.ai', 'makeaclip.ai', 'plainsearch.ai',
          'skillfarm.ai', 'jobley.ai']:
    M.setdefault(d, dict(costs=APP_COSTS, setup=APP_SETUP, services=[]))
for d in ['brightiris.ai', 'chewandrinse.com', 'watchencyclopedia.org', 'brightpatchstories.com', 'neverwastv.com']:
    M.setdefault(d, dict(costs=MEDIA_COSTS, setup=MEDIA_SETUP, services=[]))

# BioLock (biolock.dev, built by its own thread): sign-in with a fingerprint or face, no passwords.
from plans import PLANS as _P, N as _N
_P.setdefault('biolock.dev', dict(status='In use for sign-in on our sites, and open for anyone to adopt.',
    about=['BioLock lets people sign in with a fingerprint or their face. There are no passwords, codes or keys to lose.',
           'It uses the secure chip already in phones and computers, so the fingerprint or face never leaves the device. Sites only ever see a public key.'],
    how=[('Register', 'Your device makes a key pair; the site keeps only the public half.'), ('Sign in', 'Touch or look at your device to unlock the private key.'),
         ('Verify', 'The site checks a signed challenge.'), ('Add a device', 'A one-time 10-minute link, opened on the new device, adds it.')],
    org=None, decided=['Fingerprint or face only: no passwords, no QR codes, no USB keys.', 'Built on the open web standard for sign-in.'],
    next=['More sites adopting it.']))
M['biolock.dev'] = dict(costs=['Our own time to build and test.', 'Web hosting.', 'Security reviews.'],
    setup=[('Use the open standard', 'Every modern browser and phone already supports it.'), ('Store only public keys', 'Nothing secret ever sits on your server.'),
           ('Offer a one-time add-a-device link', 'A 10-minute link, opened on the new device, adds it. Losing one device never locks anyone out.'), ('Publish your code', 'So anyone can check it.')],
    services=['paywell', 'freeshift', 'clearmeadow'])
from plans import EARN as _E
_E.setdefault('biolock.dev', 'BioLock is free and open. It is kept going by the sites and services that sign people in with it.')

add('glintwell.ai', ['Compute: graphics cards or rented accelerator time for training and testing.', 'Storage for data and checkpoints.', 'Our own time to research, write and check every page and model.', 'Web hosting.'],
    [('Start tiny', 'Train a small model on one graphics card to learn every step.'), ('Use public data', 'Start from open, already-filtered datasets and check their terms.'), ('Test on small models', 'Fit scaling curves before any big run.'), ('Publish everything', 'Weights, recipes and scores, so others can build on them.')], [])

add('reformwell.ai', ['A secure campus of small houses with private rooms, kitchens, classrooms, workshops and clinics.', 'Social workers, clinicians, teachers, peer mentors and a small safety team.', 'Food, clothing, essentials, calls and care, all free to residents.', 'Transition homes near where residents will live.', 'Part-time pay and bonuses.'],
    [('Start with the law', 'Prisons run only under a public contract: work with the public agency and its oversight bodies first.'), ('Hire care first', 'Social workers and clinicians before guards; train everyone in de-escalation.'), ('Plan release from day one', 'Line up housing, work and care before anyone leaves.'), ('Publish everything', 'Results, use of separation, use of force and complaints, counted the public way.')])

add('brewwell.ai', ['A small shop with a counter, a few tables and its own kitchen.', 'Ovens, a fryer, an espresso bar and a small roaster.', 'Green coffee, flour, butter, milk, eggs and fruit.', 'Food permits and inspections.', 'Part-time pay and bonuses.'],
    [('Find a corner', 'A spot where people walk by in the morning, with room for a small kitchen and venting for an oven, fryer and roaster.'), ('Get permits', 'A food permit from the local health department, and a food worker card for everyone.'), ('Write your recipes', 'Every recipe in grams, with its allergens.'), ('Start small', 'A short menu, made well. Add more once the team has it down.')])

add('lenswell.ai', ['Lens design and test benches.', 'An optics shop: grinding, polishing, molding and coating machines.', 'A clean room for sensors and lens alignment.', 'Sensor design and chip fabrication.', 'Part-time pay and bonuses.'],
    [('Design first', 'Simulate every lens and sensor before cutting glass or silicon.'), ('Measure everything', 'Test benches for sharpness, color and noise come before production.'), ('Start small', 'Polish and test a few lenses by hand, then add machines.'), ('Publish everything', 'Designs, measurements and test reports.')])

add('vinewell.ai', ['Land for vines, or grapes bought from nearby growers.', 'A crush pad, press, small tanks, barrels and a bottling and canning line.', 'Federal and state winery permits and label approvals.', 'Part-time pay and bonuses.'],
    [('Plant the right grapes', 'Grapes that resist local diseases, like muscadines in the South.'), ('Get permits', 'A federal winery permit, a state license and approved labels.'), ('Start small', 'Two or three wines, made well.'), ('Sell legally', 'Check ages and ship only where the law allows.')])
add('popwell.ai', ['A small studio.', 'A printer, a cutting and scoring machine and folding tables.', 'Recycled card stock, plant-based inks and paper envelopes.', 'Part-time pay and bonuses.'],
    [('Learn the folds', 'V-folds and parallel folds make almost everything.'), ('Draw your own', 'Never copy another card maker\'s art.'), ('Test in plain paper', 'Make sure it closes flat.'), ('Mail it flat', 'Design so it fits a regular envelope.')])
add('teawell.ai', ['A small field for herbs, or herbs bought from local growers.', 'A drying room and a blending and packing room.', 'Tea bought direct from farms.', 'Part-time pay and bonuses.'],
    [('Grow what thrives', 'Herbs suited to your climate.'), ('Buy direct', 'From farms you know, tested for pesticides.'), ('Write recipes', 'Every blend in grams.'), ('Register', 'A food facility registration and a written food safety plan.')])
add('crumbwell.ai', ['A licensed kitchen.', 'Ovens, mixers, racks and a packing table.', 'Flour, butter, sugar, eggs and chocolate.', 'Food permits and inspections.', 'Part-time pay and bonuses.'],
    [('Get a licensed kitchen', 'Shipping baked goods needs a permitted, inspected kitchen.'), ('Pick bakes that travel', 'Nothing that needs a fridge.'), ('Bake to order', 'Little waste.'), ('Pack well', 'Sealed, cushioned in paper, shipped early in the week.')])
add('sipwell.ai', ['A small drink works.', 'A press, mixing tanks, a small bottling and canning line and a test bench.', 'Fruit, tea and filtered water.', 'Food safety plans and inspections.', 'Part-time pay and bonuses.'],
    [('Write a juice safety plan', 'Juice drinks need a written hazard plan and pasteurization.'), ('Keep sugar low', 'Measure it every batch.'), ('Use glass and cans', 'No plastic bottles.'), ('Sell close to home', 'Stores, shops and cafes nearby.')])
