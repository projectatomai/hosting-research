"""Each brand's own plan, shown at the top of its /research/ page and mirrored into Glimmer.

PLANS[domain] = dict(
  status  = one honest line about where things stand,
  about   = paragraphs: what we are building and why,
  how     = [(step, text)]: how we work, drawn as a numbered flow,
  org     = (name, [circles]): how we organize ourselves. Self-organized, NO managers (Brad 2026-12-02): top-level children are
            equal circles of work drawn as a flat network, never a boss tree. Never name a role lead/manager/director/chief/boss.
            Roles that only exist because the law requires them go under a child named 'Roles ...' plus required='why'.
  decided = what we have decided so far,
  next    = what comes next.
)
Copy rules: plain words, "we" voice; never the word for commercial enterprise; no prices, fees or money
amounts; no other brand's name; no personal names. Every team grows through the same three levels
(Explorer, Builder, Guide), added under each org section by plan_render.py. Levels show experience, not rank.
"""

T = lambda *kids: list(kids)  # readability helper for org trees
N = lambda name, *kids: (name, list(kids))

PLANS = {}

# ---------------------------------------------------------------- health, care, everyday life
PLANS['brightiris.ai'] = dict(
    status='A research group. We have no locations and sell nothing.',
    about=['Bright Iris gathers what is known about everyday eye health and shares it plainly: daily habits, a healthy desk setup, what helps when you go without glasses, and how common medicines can affect the eyes.',
           'We keep claims honest. Eye exercises help a few specific conditions, but they do not reverse nearsightedness, farsightedness, astigmatism or age-related focus loss. When medicine is involved, we always say: talk to your doctor and never stop a medicine on your own.'],
    how=[('Read', 'We read reviews, trials and public guidelines first, not opinions.'),
         ('Check', 'Every claim is checked against at least one strong source, and we say plainly when evidence is weak.'),
         ('Write plainly', 'We turn it into short, clear guides anyone can follow.'),
         ('Publish openly', 'Everything goes on this site in the public domain, with every source linked.'),
         ('Update', 'When new research changes the picture, we change the guide.')],
    org=N('Research group', N('Research and review', N('Eye habits'), N('Desk setup'), N('Medicines and the eyes')),
          N('Writing and design'), N('Fact checking')),
    decided=['No glasses, contacts or surgery: we are a research group only.', 'No brand names in our desk advice.', 'Every page says when to see an eye doctor.'],
    next=['More guides for children and screen time.', 'A plain guide to reading eye exam results.'])

PLANS['chewandrinse.com'] = dict(
    status='A public guide to holistic tooth care. We are not a dental office.',
    about=['Chew & Rinse shares one simple habit backed by decades of trials: chew sugar-free gum for about 20 minutes after meals, snacks and sweet drinks. Chewing makes more saliva, and saliva washes away food, neutralizes acid and helps rebuild early weak spots in enamel.',
           'Gum is an add-on, not a replacement. We pair it with fluoride toothpaste, cleaning between teeth, less frequent sugar, sealants and drill-free repair, and we publish the cautions too: stomach upset from sugar alcohols, jaw pain, and xylitol being dangerous for dogs.'],
    how=[('Gather', 'We collect trials, reviews and dental guidelines on gum, saliva and decay.'),
         ('Weigh', 'Stronger evidence counts more. Cautions get the same space as benefits.'),
         ('Recommend', 'We turn the evidence into one clear daily routine.'),
         ('Show sources', 'Every claim on the site links to its source on this page.')],
    org=N('Chew & Rinse', N('Research'), N('Writing and design'), N('Review by dental professionals (planned)')),
    decided=['About 20 minutes of sugar-free gum after each meal, snack and sweet drink.', 'Never urge unlimited amounts.', 'Keep every caution on the page.'],
    next=['Plain guides for children, braces and dry mouth.', 'A short guide to choosing a sugar-free gum.'])

PLANS['clearmeadow.ai'] = dict(
    status='In planning. No clinic is open yet.',
    about=['Clearmeadow plans free, non-emergency neighborhood clinics open to everyone, built around prevention and a steady team who knows you. Holistic here means whole-person and evidence-based: body, mind, sleep, food, movement and the people around you.',
           'The research is clear that seeing the same team over time, and having enough primary care nearby, saves lives. Most of what keeps people well is simple and proven: screenings at the right age, vaccines, blood pressure control, activity, good food, sleep and connection.'],
    how=[('Know you', 'Each person has a steady care team that sees them over years.'),
         ('Prevent first', 'Screenings, vaccines and habit coaching come before problems do.'),
         ('Whole person', 'Visits cover sleep, mood, food, movement and social connection, not only symptoms.'),
         ('Share openly', 'Our prevention guides are public domain, free for anyone.'),
         ('Refer well', 'Emergencies and specialist care go to the right place quickly.')],
    required='Clinics need a licensed medical director to oversee clinical standards. That role signs off on medical safety; it does not manage the team.',
    org=N('Clearmeadow', N('Clinic circle', N('Licensed medical director (required by law)'), N('Clinic operations')),
          N('Care teams', N('Physicians and nurse practitioners'), N('Nurses'), N('Health coaches'), N('Behavioral health')),
          N('Prevention guides and research')),
    decided=['Free, non-emergency care open to all.', 'Prevention-first, whole-person care.', 'Public-domain prevention guides at /prevention/.'],
    next=['Choose the first neighborhood.', 'Find the licensed medical director the law requires, and the first care team.', 'Line up licensing for the first clinic.'])

PLANS['kindpaw.ai'] = dict(
    status='Products are concepts in design. Nothing is for sale yet.',
    about=['KindPaw designs everyday products for cats, dogs and backyard birds that are easy to clean, made to repair and built around how animals really live: clean water, calm meals, a tidy litter box, good walking gear, safe pool and lanai gear, and rain gear that fits.',
           'Every product starts with the animal who will use it. We design for washing, for spare parts and for safety first, and we say honestly where a product cannot replace supervision, such as a float vest near a pool.'],
    how=[('Watch', 'We start with how animals behave and what goes wrong for them.'),
         ('Design', 'Each product is easy to clean and built from parts that can be replaced.'),
         ('Test', 'Prototypes are tested with real pets before anything is made.'),
         ('Make to last', 'We choose durable materials and keep spare parts available.')],
    org=N('KindPaw', N('Product design', N('Cats'), N('Dogs'), N('Backyard birds'), N('Pool and lanai safety')), N('Testing'), N('Making and spare parts')),
    decided=['Products for cats, dogs and birds only.', 'Repairable and washable by design.', 'Honest safety notes on every water product.'],
    next=['First prototypes and pet testing.', 'Choose a maker for the first products.'])

PLANS['petgrove.ai'] = dict(
    status='In planning. No location is open yet.',
    about=['Petgrove plans a place for dogs and cats to play, be pampered and stay: daycare, grooming and overnight stays, with live cameras so families can check in.',
           'We are building around calm, clean spaces, enough staff for every group, and cameras that protect privacy. Our team earns steady pay with performance bonuses, and there is no tipping.'],
    how=[('Meet', 'Every pet starts with a meet-and-greet to learn its needs.'),
         ('Group well', 'Pets play in small groups matched by size and temperament.'),
         ('Care', 'Grooming and overnight care follow written routines and health checks.'),
         ('Show', 'Families can watch through our planned live cameras.'),
         ('Rate', 'Families rate each visit, and great care is rewarded.')],
    org=N('Petgrove', N('Location circle', N('Play and daycare'), N('Grooming'), N('Overnight care'), N('Front desk')), N('Animal health advisor'), N('Facilities and cameras')),
    decided=['Daycare, grooming and stays under one roof.', '14 planned live cameras with privacy protections.', 'No tipping.'],
    next=['Choose the first location.', 'Hire the first team for that location.'])

PLANS['homegrove.ai'] = dict(
    status='Opening soon. We are hiring, getting licensed and insured, and not booking jobs yet.',
    about=['Homegrove is one company for everything a home needs: electrical, plumbing, heating and cooling, carpentry, painting, landscaping, cleaning, Florida lanais and more. One call, one schedule and one project coordinator instead of a dozen contractors. Roofing is the one thing we do not do.',
           'Every job is done by our own trained, employed tradespeople. Lanais come in two finishes only, crisp white or straight black, always with panoramic panels.'],
    how=[('One call', 'You reach one team for every trade.'),
         ('One contact', 'A project coordinator plans the work with the trades, schedules them and stays with you.'),
         ('Our own team', 'Licensed tradespeople we employ do the work, never strangers.'),
         ('Check', 'Your project coordinator walks through the finished job with you.'),
         ('Keep up', 'Maintenance visits keep the home in good shape after the job.')],
    org=N('Homegrove', N('Trade circles', N('Electrical'), N('Plumbing'), N('Heating and cooling'), N('Carpentry and remodeling'), N('Painting'), N('Lanais and screens'), N('Landscaping'), N('Cleaning')), N('Project coordinators'), N('Scheduling'), N('Licensing and safety')),
    decided=['19 services, all by our own team.', 'No roofing.', 'Lanais in white or black only, panoramic panels.'],
    next=['Finish licensing and insurance in every trade.', 'Hire the first project coordinators.'])

PLANS['swapwell.ai'] = dict(
    status='In design. Our products are open designs being built and tested now, not for sale yet.',
    about=['Based in Taylor, Texas, we design and make home equipment. Our first products are the BioLock door lock, a front door lock that opens with Face Unlock, locks itself when you walk away, or with the BioLock key on your phone and lets owners share access by adding a guest\'s BioLock, and an all-in-one electric pool system: a variable-speed pump, a heat-pump heater, a filter, a sanitizer and one controller, each in a slide-out drawer, run by an open home hub.',
           'Every product is built from modules with standard parts, so a worn part is replaced, never the whole machine. Old modules come back to be rebuilt or recycled.'],
    how=[('Design in the open', 'Drawings, specs and research are public as soon as they exist.'),
         ('Prototype', 'Small batches are built and tested in real homes and real weather.'),
         ('Certify', 'Independent labs test every product for safety before any sale.'),
         ('Build', 'Final assembly and module rebuilds in our own U.S. workshop.'),
         ('Care', 'Spare modules for life, public repair guides, and take-back at the end.')],
    org=N('Our company', N('Product design', N('Pool system'), N('Door lock'), N('Home hub'), N('Water heater and next products')), N('Testing and certification'), N('Workshop and rebuilds'), N('Technicians and repair guides')),
    decided=['Modular everything, standard parts, no glue where a bolt works.', 'All-electric pool heating with a natural refrigerant.', 'Works fully offline on open standards.'],
    next=['Build first prototypes of the pump drawer, heater cassette and hub.', 'Prove the BioLock door lock on a bench, then add Aliro and Matter.', 'Start safety certification.', 'Publish full repair guides.'])

PLANS['pureloo.ai'] = dict(
    status='In design. Pureloo is not available yet, and every number is a design target.',
    about=['Pureloo turns almost any toilet into a bidet with no plumbing and no outlet. A bidet seat bolts on where the old seat was. A slim tank unit stands behind the toilet with its own refillable water bottle, a quiet pump, a small warm-water cell and a swappable battery pack. One braided line joins the two.',
           'Two 90 Wh lithium iron phosphate packs take turns, one running the bidet and one on a USB-C dock. Warm water is made one wash at a time and never stored. Every one of the sixteen parts can be removed and replaced at home, and every design is public domain.'],
    how=[('Design in the open', 'Specs, drawings and the numbers behind them are published as they are made.'),
         ('Prototype', 'Small batches tested on many kinds of toilets in real homes.'),
         ('Certify', 'Independent testing against bidet seat and battery standards before any sale.'),
         ('Build', 'Final assembly and pack building in our own U.S. workshop.'),
         ('Parts for life', 'Every part sold on its own; worn parts and packs come back to be rebuilt or recycled.')],
    org=N('Pureloo', N('Product design', N('Seat and nozzle'), N('Tank unit and water'), N('Battery packs and charging'), N('Open firmware')), N('Testing and certification'), N('Workshop and pack building'), N('Parts and take-back')),
    decided=['An attachment for any toilet, not a new toilet.', 'Its own water, never the home supply: no plumbing and no backflow risk.', 'Battery power only, low voltage at the seat.', 'Warm water one wash at a time; no heated seat or dryer.', 'Every part replaceable and every design public.'],
    next=['Build the first seats and tank units.', 'Test fit on as many toilets as we can find.', 'Start bidet seat and battery safety testing.'])

PLANS['everbuilt.ai'] = dict(
    status='In design. No Everbuilt home has been built, tested or approved by any building authority yet.',
    about=['Everbuilt designs and builds whole homes in our own factory. Every part is made from recycled and renewed synthetic materials: glass-fiber composite framing and rafters, sandwich wall panels, smooth interior panels instead of drywall, composite roofs and window frames. No wood, no drywall, no reclaimed old parts.',
           'We make the entire house end to end, including the plumbing, electrical, heating, cooling, fresh air and fire sprinklers. Every piece is cut by machine, pre-drilled and pre-assembled in the factory. On site, a crane sets the finished modules and our crew joins them with plug-together connectors. Nothing is cut on site.'],
    how=[('Recover', 'Sorted, cleaned recycled plastic, glass fiber and metal arrive at our plant.'),
         ('Make', 'We turn them into our own profiles, panels, pipes, harnesses and fittings.'),
         ('Cut', 'Machines cut and drill every part to the drawing. Nothing is cut later.'),
         ('Assemble', 'Modules are framed, closed in and fitted with every system on our line.'),
         ('Test', 'Every module is pressure, air and electrical tested and inspected before it leaves.'),
         ('Set', 'A crane sets the modules; our crew snaps the connections together in a day or two.'),
         ('Keep', 'Every part can be swapped, and every module can be taken apart and remade.')],
    org=N('Everbuilt', N('Materials plant', N('Recovery and sorting'), N('Profiles and panels')), N('Systems shop', N('Plumbing'), N('Electrical'), N('Heating, cooling and air')), N('Module line', N('Framing'), N('Envelope'), N('Interiors')), N('Quality and testing'), N('Site crews'), N('Design and engineering')),
    decided=['We make every part of the house ourselves, systems included. Nothing is bought in finished.', 'Recycled and renewed synthetic materials only; no wood, no drywall.', 'Every part pre-cut and pre-assembled; nothing cut on site.', 'Fire sprinklers and interconnected alarms in every home.', 'All-electric: heat pump heating and cooling, induction, no gas.', 'Hot water only from our own electric tankless heater; no tanks anywhere.', 'Our first warehouse and factory is in Bradenton, Florida.', 'Every design, test and drawing public domain.'],
    next=['Make and test the first structural profiles and wall panel.', 'Full-scale fire tests of the wall and interior panel.', 'Build one test module and run it through a year of weather.', 'Seek a code evaluation for the framing system.', 'Open our first warehouse and factory in Bradenton, Florida, and build the team there.'])

PLANS['platewell.ai'] = dict(
    status='In planning. The first Platewell restaurant is not open yet.',
    about=['Platewell is a restaurant chain with three ways to eat: a sit-down dining room, a pickup-only drive-through and our own delivery. One kitchen in the middle of each restaurant cooks for all three, from scratch.', 'Guests order and pay ahead on our website, from their own phone. We take no cash and no cards at the restaurant. Our team works only inside the restaurant: nobody takes orders or payments outside, and the drive-through is pickup only.',
           'Every cook, server, drive-through crew member and delivery driver works for Platewell. Nothing is outsourced and we never use delivery apps. All our food is made by Platewell, grown and raised on our own farms and sourced locally.'],
    how=[('Farms', 'Our own farms near each restaurant grow and raise our food, planned with our chefs before the season.'),
         ('Kitchen', 'We bake, butcher, cook and make every sauce in our own all-electric kitchens.'),
         ('Dining room', 'Servers take orders on our open Order Pads and bring food on real plates; guests pay on their phone; no tipping.'),
         ('Drive-through', 'Pickup only: order and pay ahead on our website, drive up, and our team hands it out the window from inside.'),
         ('Delivery', 'Our own employee drivers in our own electric vehicles, only as far as food stays hot.'),
         ('Back to the farm', 'Scraps go back to our farms as compost; good surplus goes to food banks.')],
    org=N('Platewell', N('Restaurants', N('Kitchen'), N('Dining room'), N('Pickup window'), N('Delivery drivers')), N('Website: ordering and payments'), N('Our farms'), N('Menu and recipes'), N('Food safety'), N('Building and equipment')),
    decided=['Every worker, including every driver, is a Platewell employee. Nothing outsourced.', 'No third-party delivery apps.', 'All food grown on our own farms, sourced locally.', 'Cooked from scratch on electric kitchens; no deep fryers.', 'No tipping.', 'Staff work only inside the restaurant. Nobody takes orders outside.', 'Guests order and pay ahead on our website. No cash and no cards at the restaurant.', 'The drive-through is pickup only.', 'All plans and recipes public domain.'],
    next=['Finish the menu in a test kitchen.', 'Start our first farms.', 'Choose the first location.', 'Publish the full building and kitchen plans.', 'Test delivery zones and food temperatures.'])

PLANS['freeshift.ai'] = dict(
    status='Starting in Gig Harbor, Washington, near Seattle. We are setting up and will open shifts as the companies we staff open.',
    about=['Freeshift is a staffing and consulting company. We hire each person once, and they can then work at any of the companies we staff, in any city where we operate, whenever they want.',
           'Every team member is an hourly employee: part-time, up to 39 hours a week across every company combined, paid $100 for every hour worked, taxes included, plus a Bitcoin bonus every day. Pay, shifts and ratings run on Paywell. Health care, eye care and the gym come through our holistic clinics.'],
    how=[('Join once', 'Sign up online: tax forms, a live video ID check and E-Verify, approved in minutes.'),
         ('Pick shifts', 'Every open shift at every company we staff shows up; tap to take one.'),
         ('Work anywhere', 'Move cities or switch companies from your phone; your ratings and tier come with you.'),
         ('Get paid', 'Hourly wage every week, Bitcoin bonus every day, all through Paywell.'),
         ('Companies pay us', 'Each company we staff pays an hourly rate for the hours worked there, covering wages, taxes, insurance and bonuses.'),
         ('Register everywhere', 'We register as the employer in each state and in each country we work in.')],
    org=N('Freeshift', N('Team members', N('Explorer'), N('Builder'), N('Guide')), N('Companies we staff'), N('Shift board on Paywell'), N('Payroll and taxes'), N('Workers\' compensation'), N('State and country registrations'), N('Consulting')),
    decided=['One employer for everyone; nobody is a contractor.', 'Part-time only, up to 39 hours a week across all companies.', 'Start and stop anytime, move anywhere, switch companies freely.', 'Hourly pay plus a Bitcoin bonus every day. No tipping.', 'Headquarters in Gig Harbor, Washington.', 'BioLock sign-in only.'],
    next=['Form the company in Washington.', 'Choose a multi-state payroll provider and enroll in E-Verify.', 'Buy workers\' compensation coverage.', 'Register in Texas and Florida.', 'Open the shift board on Paywell.'])

PLANS['stridewell.ai'] = dict(
    status='In design. No Stridewell leg is available or cleared by a regulator yet.',
    about=['Stridewell designs legs: prosthetic legs for people with below-knee and above-knee amputations, and robotic legs (powered exoskeletons) that help people who cannot walk stand up and walk. We do not make wheelchairs.',
           'Every leg is built from standard, serviceable modules: an adjustable socket, a microprocessor knee, a powered ankle or a simple field leg. Every design, spec and test plan is public domain so clinics and workshops anywhere can build on it.'],
    how=[('Design open', 'We publish every design and test plan as we go.'),
         ('Bench test', 'Each part passes strength and endurance tests before anyone wears it.'),
         ('Clinical trials', 'Supervised trials with prosthetists and physical therapists.'),
         ('Clearance', 'We seek the regulatory clearance each device needs.'),
         ('Fit and tune', 'Clinicians fit, tune and train each person.'),
         ('Service', 'Parts are swapped and sockets adjusted for life.')],
    org=N('Stridewell', N('Prosthetic legs', N('Sockets'), N('Knees'), N('Ankles and feet')), N('Robotic legs'), N('Clinical team', N('Prosthetists'), N('Physical therapists')), N('Testing and quality'), N('Field workshops')),
    decided=['Legs, not wheelchairs.', 'Standard connectors so our parts work with any maker.', 'Every powered joint fails safe without power.', 'All designs public domain.'],
    next=['Bench rigs for the socket and knee.', 'Structural tests to ISO 10328.', 'Supervised trials run by our own clinicians.', 'A crutch-assisted robotic-legs prototype.'])

PLANS['clothworks.ai'] = dict(
    status='Products are concepts in development. Nothing is for sale yet.',
    about=['Clothworks makes everyday clothes you can also sleep in: tailored pants, crew shirts, an Everyday stretch line and slip-on knit shoes, all without tags.',
           'Everything is made to be remade. Each piece is one material top to bottom: polyester fabric, thread, waistband and drawcord, dyed in the fiber, with no blends, spandex or metal. When it wears out, you scan the code printed inside, mail it back, and it is recycled into new yarn.'],
    how=[('One material', 'Every part of a garment is the same fiber so it can be recycled whole.'),
         ('Test', 'Fabrics go through wear, sleep and wash tests before anything is made.'),
         ('Make', 'We work with mills that dye color into the fiber.'),
         ('Take back', 'A code inside each piece starts a free mail-back.'),
         ('Remake', 'Recyclers turn returns into new yarn for the next batch.')],
    org=N('Clothworks', N('Design', N('Everyday wear'), N('Everyday stretch'), N('Custom prints')), N('Fabric research'), N('Making and mills'), N('Take-back and recycling')),
    decided=['100% polyester, top to bottom, no blends.', 'No tags: a code printed inside.', 'Tailored fit, never baggy.'],
    next=['Fabric swatch testing.', 'A take-back pilot with one recycler.', 'Skin-safety and recycled-content certifications.'])

PLANS['laceless.ai'] = dict(
    status='Shoes are in design. Nothing is for sale yet.',
    about=['Laceless makes comfortable everyday shoes with nothing to tie: Walk, a soft slip-on; Run, with a stretch-knit collar; and Trail, a side-zip ankle boot.',
           'Every shoe is made to be remade. The knit upper, the bouncy foam and the sole are all the same plastic, TPU, joined with heat instead of glue, with no metal. A worn-out shoe is ground up and melted into new soles and foam.'],
    how=[('One material', 'Upper, foam and sole are all TPU so the whole shoe recycles.'),
         ('Weld, not glue', 'Parts are joined with heat, so nothing has to be pulled apart.'),
         ('Test', 'Prototypes are tested for fit, grip and comfort.'),
         ('Take back', 'A code in each shoe starts a mail-back when it wears out.')],
    org=N('Laceless', N('Shoe design', N('Walk'), N('Run'), N('Trail')), N('Materials and testing'), N('Making'), N('Take-back and recycling')),
    decided=['All-TPU shoes with no glue and no laces.', 'Three first shoes: Walk, Run and Trail.'],
    next=['First all-TPU prototype.', 'A take-back pilot with a TPU recycler.'])

PLANS['sidestreetmakers.com'] = dict(
    status='In development. Furniture is not for sale yet.',
    about=['Side Street Makers builds low lounge furniture for the Florida lanai around one material: solid recycled-plastic lumber. White frames, deep gray cushions and a matching table.',
           'Built to last a lifetime. Every board and every bolt can be replaced with standard parts, cushions come off for washing, and the lumber never needs paint, sealing or rot repair.'],
    how=[('Design', 'Chairs are drawn around standard board sizes and bolts.'),
         ('Build', 'We cut and assemble recycled-plastic lumber in our own shop.'),
         ('Finish', 'Cushions are made to fit and come off for washing.'),
         ('Repair', 'Any board, bolt or cushion can be replaced, for as long as you own it.')],
    org=N('Side Street Makers', N('Design'), N('Shop and assembly'), N('Cushions'), N('Repairs and parts')),
    decided=['Solid recycled-plastic lumber only.', 'Replaceable boards, standard bolts.'],
    next=['Finish the Lowline chair prototype.', 'Set up the shop.'])

PLANS['commongrocer.ai'] = dict(
    status='Getting ready to open. Our first store is planned for the Seattle area, starting in Gig Harbor, Washington.',
    about=['Common Grocer is a grocery store that sells only its own products, grown and made on our own farms: produce, meats, dairy, bakery and pantry goods. High-quality food with no middle steps.',
           'We sell one choice of each food: one milk, one rice, one bread, one soda. Nothing is added: no pesticides, no growth hormones, no preservatives and no added chemicals, from the seed to the shelf. Our packs carry no branding. The plain black-on-white front says what the food is. Ingredients and recycling instructions go on the information panel. Every container is made with recycled material and can be recycled again.',
           'We are looking to buy farmland around Gig Harbor, the Key Peninsula, Pierce County and Kitsap County. Our own team farms it, so food is fresher and the people who grow it are on our team. Every animal on our farms is treated like family, even the ones we raise for food: ethically raised and ethically put down.'],
    how=[('Farm', 'We farm our own land and set clear quality standards.'),
         ('Harvest', 'Food goes straight from our fields to our store.'),
         ('Pack', 'One choice of each food in a plain pack. The front names the food; the back or side explains what is in it and how to recycle the pack.'),
         ('Stock', 'Small, fresh deliveries keep waste low.'),
         ('Return', 'Every container can come back to the store. Glass is washed and filled again.')],
    org=N('Common Grocer', N('Store circle', N('Produce'), N('Meat and dairy'), N('Bakery'), N('Pantry'), N('Front of store')), N('Our farms'), N('Quality and food safety')),
    decided=['Only our own products, never other brands.', 'Grown on our own farms.', 'One choice of each product.', 'No pesticides, no growth hormones, no preservatives, no added chemicals.', 'No branding: plain food names on the front and recycling directions on the information panel.', 'Every container is recycled and recyclable. No plastic containers.', 'Oats are our one grain.', 'Every animal is treated like family, ethically raised and ethically put down.', 'First store in Gig Harbor, Washington.'],
    next=['Buy our first farmland.', 'Choose the store site.', 'Have our farms certified organic.', 'Make the first run of plain packs.'])

PLANS['rootwardgardens.ai'] = dict(
    status='Getting ready to open. Our first garden center is planned for Bradenton, Florida. We are not open or booking work yet.',
    about=['Rootward Gardens is a one-stop garden company. A garden center sells plants, trees, palms, soil, mulch and pots. The same team draws full garden designs, plants and builds them, looks after them through the seasons, and handles pest and rodent control in the yard and around the home, inside and out.',
           'We lean on native plants, trees planted to live and careful watering, because the research shows they support wildlife, cool the ground and need less upkeep over time. Our pest care is natural first: find the cause, seal, clean and trap, bring in helpful insects, and use the gentlest product only when one is needed. We never use rodent poisons.',
           'We start in Bradenton and plan to grow nationwide. Every garden center gets a plant list made for its own region and holds its own local licenses. Pest control for hire needs a state license, and we will not offer it anywhere until we hold one there.'],
    how=[('Garden center', 'Plants come in from our own growing benches and from growers we know, checked for healthy roots.'),
         ('Walk the yard', 'We look at sun, shade, soil and water, and listen to what you want from the space.'),
         ('Design', 'A measured plan with every plant named and placed for its grown size.'),
         ('Plant and build', 'Our own crews plant, set drip irrigation and build paths and patios.'),
         ('Care', 'Watering through the first seasons, then seasonal visits.'),
         ('Pest watch', 'Inspect, fix the cause, seal and trap. Natural and low-risk products only when needed.')],
    org=N('Rootward Gardens', N('Garden center'), N('Growing'), N('Design'), N('Planting and build crews'), N('Water and irrigation'), N('Tree care'), N('Garden care'), N('Pest and rodent care'), N('Delivery'),
          N('Roles the law requires', N('Certified pest control operator'), N('Licensed irrigation and building trades'))),
    required='Pest control law requires a certified operator in charge at each location, and some trades need a licensed person to sign for the work. Those roles carry legal duties. They do not manage the team.',
    decided=['One team for garden center, design, installation, care and pest control.', 'Native plants first. Nothing listed as invasive is sold.', 'Trees planted to the university specifications.', 'Natural-first pest care built on integrated pest management.', 'No rodent poisons. Seal, trap and clean up.', 'No pest control anywhere until we hold that state\'s license.', 'First garden center in Bradenton, Florida, then nationwide.', 'All plant lists, specs and plans public domain.'],
    next=['Choose the site for the first garden center.', 'Register as a nursery and earn the pest control license.', 'Build the first team.', 'Plant the demo gardens and publish their plans.', 'Publish the Gulf coast plant list as a table.'])

PLANS['groundroom.ai'] = dict(
    status='An early design project. Nothing to download yet.',
    about=['Groundroom is a native app for planning rooms and gardens together in one editable 3D plan: block out your home, try different layouts, and move plants and furniture between inside and out.',
           'Research on daylight, houseplants and views of green guides what Groundroom suggests, so plans make spaces people feel better in.'],
    how=[('Block out', 'Start from a template or photos and check the measurements.'),
         ('Try layouts', 'Move furniture and plants around freely.'),
         ('Check light', 'See where daylight falls through the day.'),
         ('Share', 'Export the plan to build from or to share.')],
    org=N('Groundroom', N('App design'), N('3D and layout'), N('Plant and light research')),
    decided=['Native app, not a website.', 'Rooms and gardens in one plan.'],
    next=['First prototype for room layouts.'])

# ---------------------------------------------------------------- money-free institutions (no amounts)
PLANS['evenharbor.ai'] = dict(
    status='Being organized. Evenharbor is not a bank yet and takes no deposits.',
    about=['Evenharbor is a planned online-first community bank based in Seattle, Washington, with one neighborhood office. Our first neighborhood is Columbia City in the Rainier Valley: a busy main street of small shops, many families and newcomers, light rail at the door, and few local bank offices.',
           'We plan a Washington state charter with federal deposit insurance. Regulators approve people first and plans second, so the first step is a strong founding group, an experienced community-bank leader and a board with real banking experience.'],
    how=[('Organize', 'Organizers, a board and an experienced chief executive come first, as banking law requires.'),
         ('Write the plan', 'A three-year plan and a study of the neighborhoods we serve.'),
         ('Apply', 'A Washington state charter and federal deposit insurance, after meetings with both regulators.'),
         ('Get ready', 'Systems, office, staff and testing, then a pre-opening exam.'),
         ('Open', 'One neighborhood office plus online banking, with extra oversight in the first years.')],
    org=N('Evenharbor', N('Lending circle'), N('Accounts and customer circle'), N('Technology and operations circle'), N('Compliance circle'), N('Roles banking law requires', N('Board of directors'), N('Named bank officers'), N('Outside auditor'))),
    required='Banking law requires a board of directors and named officers who carry legal duties regulators can hold them to. They sign what the law says they must sign. Day-to-day work still runs in self-organized circles, with no managers.',
    decided=['A Washington state-chartered community bank.', 'Online-first with one neighborhood office.', 'First neighborhood: Columbia City; Beacon Hill and Georgetown next.'],
    next=['Recruit the chief executive and board.', 'Pre-filing meetings with Washington state and federal regulators.'])

PLANS['homeandroad.ai'] = dict(
    status='Coming soon to Florida. We are not offering policies yet.',
    about=['Home & Road is a planned insurance company for Florida, starting with auto and home coverage written in plain English.',
           'Auto coverage will include liability, personal injury protection, collision and comprehensive, uninsured motorist and roadside help. Home coverage will include the house, belongings, liability, living costs after a covered loss, and condo and renters policies.'],
    how=[('Plain policies', 'Every policy is written so anyone can understand it.'),
         ('Approval', 'Our name, rates and forms go to Florida regulators for review.'),
         ('Clear claims', 'One person follows each claim from start to finish.'),
         ('Prevent', 'We share research on keeping homes and drivers safe.')],
    org=N('Home & Road', N('Underwriting', N('Auto'), N('Home')), N('Claims'), N('Compliance'), N('Safety research')),
    decided=['Florida first, auto and home first.', 'Plain-English policies.'],
    next=['Florida approval of our name and forms.'])

PLANS['paywell.site'] = dict(
  status="Working today in test mode: BioLock keys, teams, daily check-ins, rating links, take payment, a test-network wallet and team chat. No real money moves yet.",
  about=[
    "Paywell is an open pay and ratings platform for teams, with no tipping. Every role is part-time and paid by the hour. Team members work as much or as little as they want, up to 39 hours a week, and take days off whenever they want. Team members report their hours each week and earn $100 for every hour, taxes included, on the same payday every time, plus a daily performance bonus paid out automatically in Bitcoin and handled as wages. Taxes come out of the pay itself and are paid for each person. Pay is mailed in cash, every payment is rounded up to the next $100 (in $100 bills or in Bitcoin), a pay record comes with each one, and anything lost or not received is resent automatically, no questions asked.",
    "The bonus comes from a score from 0 to 100: customer reviews count for 60% and the daily peer check-in for 40%. Three tiers, Explorer, Builder and Guide, set each person's bonus shares (1, 1 and a half, 2). Daily bonus = score × tier shares × the value of one share, set by the company and shown to the whole team.",
    "Ratings never touch wages, payday, earned pay, wallet balances or bonuses already paid. Low customer ratings are checked before they count, any rating can be disputed, and a missing check-in is never counted as a yes or a no.",
    "Each person picks where the bonus goes: a wallet we make for them, opened only by their BioLock key (we store a locked backup we cannot open), or a wallet they already have. Paywell is a no-banking system: hourly pay is mailed in cash and bonuses go to Bitcoin wallets, with no bank accounts needed.",
    "Organization model: Paywell is free to use, end to end, with no fees of any kind. Nobody owns it, it is not a company and it is not registered. Every organization that uses it pays its own team: $100 for every hour reported, taxes included, plus the daily bonus. Everything, code included, is public domain so anyone can run their own copy.",
  ],
  how=[
    ("Work", "Team members work part-time shifts and are paid $100 for every hour worked, taxes included, in cash."),
    ("Check in", "At the end of each shift, each person rates the teammates they worked with: 1 to 5 stars and an optional note. Private to the company."),
    ("Rate", "At the end of each visit, the customer taps a rating on the kiosk at the counter. Each rating is signed and tied to one visit. Nothing to do on their phone, and no app, no account, no tip."),
    ("Score", "Customer reviews 60% plus check-ins 40%, over the last four weeks, so one bad day doesn't matter."),
    ("Bonus", "Every day, score × tier shares × share value is paid automatically in Bitcoin, on the pay stub as wages, counted in overtime's regular rate."),
    ("Talk", "Team chat with channels, GIF stickers and shout-outs keeps it warm and fun."),
  ],
  org=["Paywell", [
    ["Team app (web)", [["Pay and daily bonus", []], ["Daily check-in", []], ["Customer rating links", []], ["Take payment", []], ["Wallet (BioLock-locked)", []], ["Team chat", []]]],
    ["Each company's team", [["Guides (2 shares)", []], ["Builders (1½ shares)", []], ["Explorers (1 share)", []]]],
    ["Fairness reviewers (disputes, outside the team)", []],
    ["Pay (no banks)", [["Cash in the mail", []], ["Bitcoin wallets", []]]],
  ]],
  decided=[
    "No tipping, ever. No tip screens, no tip jars.",
    "Part-time roles only, paid by the hour. Team members work as much or as little as they want, up to 39 hours a week, and take days off whenever they want.",
    "$100 for every hour reported, taxes included, no questions asked. Base pay and payday never depend on ratings.",
    "Free to use, no fees. No banks: cash and Bitcoin only. Nobody owns the model.",
    "Daily automatic Bitcoin bonuses, handled as wages.",
    "Customer reviews 60%, daily peer check-ins 40%.",
    "Three tiers: Explorer, Builder and Guide.",
    "BioLock sign-in only. No passwords.",
    "Non-custodial wallet: only the person's BioLock key opens it.",
    "Website only, on every device. No app store apps.",
    "All code, designs and the model are public domain.",
  ],
  next=[
    "Tax reporting for cash pay and state rules for cash and Bitcoin, before any real money moves.",
    "First real teams at our own brands' locations.",
    "Disputes screen and fairness reviewer tools in the app.",
  ],
)
PLANS['cypressinbloom.com'] = dict(
    status='A planned independent cannabis storefront in Seattle, Washington. Not open, no sales.',
    about=['Cypress in Bloom plans a calm neighborhood cannabis store built around medical patients, aiming for Washington\'s medical endorsement so registered patients get trained help.',
           'Our own battery, Cypress One, is a pocket-friendly 510 battery with one button, a small screen that shows battery and an estimate of what is left in the cartridge, and a fixed output with no settings to fiddle with. Washington does not allow cannabis stores to give away branded merchandise, so the only counter item will be our own matchbooks.'],
    how=[('License', 'Washington is not issuing new store licenses, so we plan to take over an existing license with state and city approval.'),
         ('Train', 'Staff learn the products and how to help medical patients.'),
         ('Track', 'Every product is tracked through the state system from farm to shelf.'),
         ('Keep it safe', 'Our battery is built by an established maker and safety tested before any sale.')],
    org=N('Cypress in Bloom', N('Store circle', N('Medical consultants'), N('Counter team'), N('Inventory and compliance')), N('Product design: Cypress One')),
    decided=['Seattle, Washington, built around medical patients.', 'Cypress One battery: one button, small screen, matte black.', 'Matchbooks are the only counter giveaway.'],
    next=['Find an existing Seattle store license to take over.', 'Paid battery samples and safety testing.'])

PLANS['sunlaid.com'] = dict(
    status='Designing our own solar roof, roof underlayment, home battery and solar carport in Bradenton, Florida. In design and not for sale yet.',
    about=['Sunlaid makes its own open designs: glass solar roof shingles, the waterproof underlayment they sit on, a modular home battery array and a solar carport. The designs are public domain, built to be repaired and recycled.',
           'We build the whole roof in two layers. Our own waterproof underlayment is the real roof, and our solar shingles go on top. Both layers are designed for 50 years. The battery array holds four modules in every bay, and a home adds as many bays as it needs.'],
    how=[('Design', 'We design each part in the open and publish the research behind it.'),
         ('Mock up', 'We build ground-level mockups before anything goes on a real roof or wall.'),
         ('Test', 'Independent labs test wind, water, heat, fire and electrical safety before any promise.'),
         ('Build', 'Parts are made to be repaired, swapped and recycled.'),
         ('Install', 'Our Bradenton crew installs, checks and services what we make.')],
    org=N('Sunlaid', N('Solar shingles and roof system'), N('Battery array'), N('Solar carport'), N('Testing'), N('Install crews and service')),
    decided=['Bradenton, Florida as home base.', 'Our own solar shingles, never panels.', 'A two-layer roof: our waterproof underlayment with shingles on top.', 'A battery array of bays with four modules each.'],
    next=['Ground-level roof mockup.', 'First battery bay prototype.'])

PLANS['hellolightwell.com'] = dict(
    status='A lighting concept in design.',
    about=['Lightwell designs warm, calm home lighting that follows the day: brighter and cooler in the morning, dim and warm at night.',
           'Research on light, sleep and alertness shapes the design, so evenings help people wind down instead of keeping them up.'],
    how=[('Study light', 'We read the research on light, sleep and mood.'),
         ('Design', 'Fixtures and settings follow the time of day by default.'),
         ('Test', 'Prototypes are lived with before anything is made.')],
    org=N('Lightwell', N('Lighting design'), N('Light and sleep research'), N('Prototypes')),
    decided=['Warm, dim light at night by default.'],
    next=['First prototype fixtures.'])

PLANS['carryspan.ai'] = dict(
    status='Starting in Bradenton, Florida: home moving and door-to-door delivery with our own movers and trucks.',
    about=['Carryspan is a moving, shipping and logistics company: full home and furniture moving with our own movers (packing, moving, unpacking and furnishing), door-to-door pickup and delivery, ocean freight, air cargo and travel logistics.',
           'We start in Bradenton, Florida, with our own movers and trucks. Ocean freight and air cargo come later, on ships and aircraft of our own. We never hand a shipment to another company.'],
    how=[('Move', 'Our movers pack, move, unpack and set up whole homes or single items.'),
         ('Pick up', 'We collect at your door.'),
         ('Consolidate', 'Shipments are grouped to move efficiently by sea or air.'),
         ('Clear', 'We handle customs paperwork.'),
         ('Deliver', 'Door-to-door delivery, tracked the whole way.')],
    org=N('Carryspan', N('Moving', N('Packing'), N('Moving crews'), N('Unpacking and furnishing')), N('Operations', N('Pickup and delivery'), N('Ocean freight'), N('Air cargo')), N('Customs'), N('Travel logistics')),
    decided=['Bradenton, Florida first.', 'Movers on our own staff, end to end: pack, move, unpack, furnish.', 'Do everything ourselves: no outside carriers or partners.'],
    next=['Register as a Florida household mover.', 'Buy our first moving trucks.'])

PLANS['commonwakemarine.org'] = dict(
    status='In design. Nothing is on the water and we offer no trips or rentals.',
    about=['Commonwake Marine is designing three things: a nuclear-powered cruise ship, quiet electric boats, and underwater robots for inspection and research.',
           'Each one aims at cleaner, quieter time on the water. The research on marine emissions, noise and ocean health is why.'],
    how=[('Research', 'We study ship power, marine noise and ocean science.'),
         ('Design', 'Each craft is designed on its own path with its own experts.'),
         ('Review', 'Safety and regulatory review come before any build.'),
         ('Build in steps', 'Small electric boats and robots come first; the ship is the long project.')],
    org=N('Commonwake Marine', N('Cruise ship program'), N('Electric boats'), N('Underwater robots'), N('Safety and regulation')),
    decided=['Three separate programs: ship, boats, robots.'],
    next=['First electric boat design.', 'First underwater robot prototype.'])

PLANS['tradenook.ai'] = dict(
    status='The website for trading is in development, first neighborhoods are being chosen, and no nook is open yet.',
    about=['Tradenook helps neighbors swap, consign and pass along good things. On tradenook.ai you snap a photo, it writes the listing, and neighbors make offers in Bitcoin from a wallet built into the site. Nothing is priced, there is no haggling, and the first offer that meets the seller\'s private minimum takes the item. Every trade needs an open honesty rating from both sides before it closes, and a happy buyer can slide to send extra back as thanks.',
           'Tradenook also plans real neighborhood spaces, called nooks, with swap shelves, pickup lockers, a tool wall, a repair bench, a plant table, a community table, and a packing station for shipping small items.'],
    how=[('Snap', 'Take a photo and the website writes the listing.'),
         ('Offer', 'Neighbors offer in Bitcoin from their BioLock-locked wallet; the first offer that meets the seller\'s private minimum takes it.'),
         ('Meet at a nook', 'Swap in person, use a pickup locker, or ship small items from the packing station.'),
         ('Consign', 'Leave items at a nook and they are passed along for you.'),
         ('Rate', 'Both sides rate each other before the trade closes, and can slide to send thanks.'),
         ('Repair and reuse', 'Fix things at the repair bench instead of throwing them out.')],
    org=N('Tradenook', N('Website team'), N('Nook circles', N('Swap shelves and lockers'), N('Consignment'), N('Packing and shipping'), N('Repair bench'), N('Tool wall'), N('Plant and community tables'))),
    decided=['No haggling: the first offer that fits takes the item.', 'A website (no phone app) plus real neighborhood nooks.', 'Offers in Bitcoin with a built-in wallet; every trade needs an open honesty rating before it closes.', 'Consignment starts at 50-50 and the seller share rises with trust tier: Explorer 50%, Builder 55%, Guide 60%.', 'Small items ship in three standard box sizes with a printed label.', 'Signet test coins until real funds are switched on.'],
    next=['Choose the first neighborhoods.', 'Open the first nook.'])

PLANS['fieldofwhy.ai'] = dict(
    status='Planned. No centers are open and enrollment has not started.',
    about=['Field of Why AI Learning Centers are planned free, teacher-led, AI-enhanced learning centers for all ages. People learn by asking questions and building real projects.',
           'Progress means finished work and skills you can show, not test scores. Teachers guide; AI helps each learner go at their own pace.'],
    how=[('Ask', 'Every project starts with a real question.'),
         ('Build', 'Learners make something real to answer it.'),
         ('Get help', 'Teachers guide, and AI tutors help between sessions.'),
         ('Show', 'Finished work goes in a portfolio anyone can see.')],
    org=N('Field of Why', N('Center circle', N('Teachers'), N('Mentors'), N('Learning coaches')), N('Curriculum and projects'), N('Learning research')),
    decided=['Free, teacher-led, for all ages.', 'Projects and portfolios, not test scores.'],
    next=['Choose the first center location.'])

# ---------------------------------------------------------------- media and stories
PLANS['brightpatchstories.com'] = dict(
    status='Coming soon.',
    about=['Bright Patch Stories makes warm, hopeful stories for readers of all ages, to read alone or together.',
           'Research on shared reading and reading for joy is why: it builds vocabulary, closeness and a lifelong love of books.'],
    how=[('Write', 'Short, warm stories with heart.'), ('Read aloud', 'Every story is tested by reading it out loud.'), ('Share freely', 'Stories are easy to read on any screen or print.')],
    org=N('Bright Patch Stories', N('Writers'), N('Illustration'), N('Reading research')),
    decided=['Hopeful stories for all ages.'], next=['The first story collection.'])

PLANS['neverwastv.com'] = dict(
    status='Coming soon.',
    about=['Neverwas TV makes original shows and stories about worlds that never were.',
           'Research on what stories do for people, from empathy to connection, guides what we make.'],
    how=[('Imagine', 'Original worlds and characters.'), ('Make', 'Short shows made with care.'), ('Share', 'Free to watch.')],
    org=N('Neverwas TV', N('Story'), N('Production'), N('Sound and music')),
    decided=['Original stories only.'], next=['The first short show.'])

PLANS['watchencyclopedia.org'] = dict(
    status='Live and growing.',
    about=['Watch Encyclopedia explains wristwatches plainly: how they work, movements, complications, styles, materials, history and care, with drawings and a 54-term glossary.',
           'We use no brand names or logos, so the focus stays on how watches work.'],
    how=[('Research', 'We read horology references and standards.'), ('Draw', 'Diagrams show the parts and how they move.'), ('Explain', 'Every page is written for beginners.'), ('Grow', 'New topics are added over time.')],
    org=N('Watch Encyclopedia', N('Writing'), N('Drawings'), N('Fact checking')),
    decided=['No brand names or logos.'], next=['More pages on repair and history.'])

PLANS['makeaclip.ai'] = dict(
    status='Coming soon.',
    about=['Make a Clip is a simple, free tool for turning a moment from your video into a clip you can share. No sign-up, nothing to buy, and your videos stay yours.'],
    how=[('Pick', 'Choose the moment.'), ('Trim', 'Trim it in seconds.'), ('Share', 'Save or share the clip.')],
    org=N('Make a Clip', N('App'), N('Video processing'), N('Privacy')),
    decided=['Free, no sign-up, private.'], next=['First version of the tool.'])

# ---------------------------------------------------------------- software and apps
def app(status, about, how, decided, next_, teams=('Design', 'Engineering', 'Privacy and security')):
    return dict(status=status, about=about, how=how, decided=decided, next=next_, org=None, teams=teams)

PLANS['calendarley.ai'] = dict(status='The first version works in your browser at calendarley.ai/app. Your data stays on your own device.', about=['Calendarley is a simple, private calendar with booking pages: plan your days, and let people pick an open time with one link.'],
    how=[('Plan', 'Add events on the month view or the agenda; repeat them daily, weekly, monthly or yearly.'), ('Share', 'Turn on a booking page with your open hours and what people can book.'), ('Confirm', 'Requests land in your Requests tab, sealed so only you can read them; accept one and it goes on your calendar.')],
    org=N('Calendarley', N('Design'), N('Engineering'), N('Privacy')), decided=['Private by default: data stays in your browser.', 'Its own private calendar: it never connects to or imports from outside calendars.', 'Free, no ads, no sign-up.'], next=['Sign in with BioLock and shared calendars for teams.', 'Calendar sync across your own devices.'])
PLANS['quillflow.ai'] = dict(status='Coming soon.', about=['Quillflow is a calm, private place to write: journals, letters and drafts, kept on your own device.'],
    how=[('Open', 'A clean page, nothing in the way.'), ('Write', 'Your words stay yours.'), ('Keep', 'Easy to save, search and export.')],
    org=N('Quillflow', N('Design'), N('Engineering'), N('Privacy')), decided=['Private and calm.'], next=['First version of the app.'])
PLANS['clearwake.ai'] = dict(status='Available for Mac, Windows, Linux, Android and the web.',
    about=['Clearwake is a quiet browser written entirely in Rust with ad blocking always on. It runs no JavaScript and shows pages in a clean, reader-style view.',
           'Rust rules out a whole class of memory bugs behind most serious browser security holes, and blocking ads cuts trackers and speeds up pages.'],
    how=[('Fetch', 'Clearwake loads the page and strips ads and trackers.'), ('Read', 'Pages show in a clean view with no scripts.'), ('Stay safe', 'Memory-safe Rust code throughout.')],
    org=N('Clearwake', N('Browser engine'), N('Apps for each platform'), N('Filters and privacy')), decided=['Rust only.', 'No iPhone version.'], next=['Tabs.'])
PLANS['cyclical.systems'] = dict(status='Free and open. Available for Mac, with Windows and Linux builds.',
    about=['Cyclical finds, requests, downloads, organizes and plays movies, TV and music in one fast desktop app written in Rust, instead of a stack of separate services.',
           'It always keeps the highest quality copy and streams to any device, stepping down smoothly on slow connections.'],
    how=[('Find', 'Search movies, shows and artists.'), ('Request', 'Add what you want to your library.'), ('Organize', 'Everything lands in one tidy library.'), ('Play', 'Watch or listen on any screen.')],
    org=N('Cyclical', N('Library and search'), N('Downloads'), N('Player and streaming')), decided=['One app, written in Rust.', 'Highest quality by default.'], next=['Windows and Linux installers.'])

APP = lambda name, status, about, how, org, decided, nxt: dict(status=status, about=about + ['We build it in the open, keep it free with no nag screens, and let the research on this page shape the design.'],
    how=how, org=N(name, *[N(x) for x in org]), decided=decided, next=nxt)
PLANS.update({
    'bucksley.ai': APP('Bucksley', 'Free for your computer.',
        ['Bucksley brings your bank accounts, cards and investments into one place to track spending, budgets, recurring bills and net worth.',
         'It is read-only and never moves money. Your data stays on your devices and in your own private cloud storage. There is no Bucksley server.'],
        [('Connect', 'Link accounts read-only through a bank data provider.'), ('Sort', 'Spending is grouped into categories you can change.'), ('Plan', 'Set budgets and see recurring bills before they hit.'), ('See', 'Track net worth over time, all on your own devices.')],
        ['The app', 'Bank connections', 'Privacy and security', 'Research'],
        ['Read-only: it never moves money.', 'No server of our own; data stays in your own private cloud storage.', 'Free and open source.'], ['More bank coverage.']),
    'textley.ai': APP('Textley', 'Free for your computer.',
        ['Textley is a native desktop editor for code, text and Markdown, with syntax coloring and the folders you work in.',
         'When you want help, you can connect an AI coding agent such as Claude Code or Codex to work in the same files, and you stay in charge.'],
        [('Open', 'Open any folder you work in.'), ('Write', 'Edit code, text and Markdown with coloring and preview.'), ('Ask', 'Optionally invite an AI agent into the same files.'), ('Review', 'You see and keep or undo every change.')],
        ['Editor', 'Agent connections', 'Desktop app', 'Research'],
        ['Native desktop app, not a web wrapper.', 'Agents are optional, never required.', 'Free and open source.'], ['More languages and themes.']),
    'jobley.ai': APP('Jobley', 'Open to people anywhere.',
        ['Jobley is a board for volunteer work, open to people anywhere in the world. Every role is unpaid and optional.',
         'Groups post what help they need, and people pick roles that fit their time and skills.'],
        [('Post', 'A group describes a volunteer role and the time it takes.'), ('Find', 'People browse roles by skill, place or remote.'), ('Join', 'Pick a role and reach the group directly.'), ('Help', 'Give as much or as little time as you like.')],
        ['Role board', 'Group onboarding', 'Safety and trust', 'Research'],
        ['Every role is unpaid and optional.', 'Open worldwide.'], ['More groups and roles.']),
    'voxley.si': APP('Voxley', 'Free for your computer.',
        ['Voxley is private dictation for your computer. Press a shortcut, speak, and your words are pasted wherever you type.',
         'Your computer’s built-in speech recognition transcribes it, and its built-in AI can optionally clean up the text. Nothing is sent to our servers.'],
        [('Press', 'Hit your shortcut in any app.'), ('Speak', 'Talk naturally.'), ('Transcribe', 'Speech turns into text on your computer.'), ('Paste', 'Clean text lands where your cursor is.')],
        ['Desktop app', 'Speech and cleanup', 'Privacy', 'Research'],
        ['On-device only.', 'Free and open source.'], ['More cleanup styles.']),
    'pulsecanvas.ai': APP('PulseCanvas', 'Free for your computer.',
        ['PulseCanvas turns your music into a visual world. Explore visualizers, arrange beat-aligned scenes, and export music videos up to 4K.'],
        [('Load', 'Bring in your own track.'), ('Detect', 'The app finds the beat and the big moments.'), ('Arrange', 'Place scenes that move with the music.'), ('Export', 'Render a music video up to 4K.')],
        ['Visual engine', 'Beat detection', 'Desktop app', 'Research'],
        ['Your music stays yours.', 'Free, with no watermark.'], ['More scenes and visualizers.']),
    'jotley.ai': APP('Jotley', 'Free to use.',
        ['Jotley is an AI note-taking app that records what you say and turns it into a full transcript plus a short, clear summary.'],
        [('Record', 'Capture a meeting, class or idea.'), ('Transcribe', 'Every word becomes text.'), ('Summarize', 'A short summary and action items appear.'), ('Revisit', 'Search and review your notes later.')],
        ['Apps', 'Transcription and summaries', 'Privacy', 'Research'],
        ['Full transcript plus summary.', 'Your notes stay yours.'], ['Better search across notes.']),
    'inkspring.ai': APP('Inkspring', 'Free for your computer.',
        ['Inkspring is for drafting, reviewing and scheduling social posts on your computer. Shape each idea for the network it is going to, place it on your week, and let your computer send it on time.',
         'There is no account to make and no ads.'],
        [('Draft', 'Write a post in your own voice.'), ('Shape', 'Adjust it for each network.'), ('Schedule', 'Place it on your week.'), ('Send', 'Your computer posts it on time while it is awake.')],
        ['Desktop app', 'Network connections', 'Research'],
        ['No account and no ads.', 'Posts send from your own computer.', 'Free and open source.'], ['More networks.']),
    'skillfarm.ai': APP('Skillfarm', 'Free to use.',
        ['Skillfarm is an open catalog of skills for AI agents: find, share and convert skills so your agent can do more.'],
        [('Find', 'Search skills by what you want done.'), ('Read', 'Every skill shows its full instructions.'), ('Convert', 'Turn a skill into the format your agent uses.'), ('Share', 'Publish your own for anyone to use.')],
        ['Catalog', 'Converters', 'Review and safety', 'Research'],
        ['Every skill is readable in full.', 'Free to use and share.'], ['More agent formats.']),
    'becomeapro.ai': APP('Become a Pro', 'Free to use.',
        ['Become a Pro is a free learning organization that teaches the useful skills of every trade and profession: the trades, knowledge work, English, math and teaching.',
         'Every lesson is plain text you can read on any device, written to be practiced, not just read.'],
        [('Pick a field', 'Choose the trade or profession you want to learn.'), ('Read the lesson', 'Short, plain-text lessons that explain one useful skill at a time.'), ('Practice', 'Try the skill yourself with the exercise at the end.'), ('Save lessons', 'Keep the lessons you want to come back to.')],
        ['Lessons', 'Fields', 'Site', 'Research'],
        ['Free, with no ads.', 'We never sell anyone\'s data.', 'Plain-text lessons anyone can read.'], ['More fields and lessons.']),
    'lumengesso.com': APP('Lumen & Gesso', 'Taking commissions.',
        ['Lumen & Gesso makes custom pet portraits in a choice of painterly styles, from a photo you send.'],
        [('Send a photo', 'Share a clear picture of your pet.'), ('Choose a style', 'Pick from eight painterly looks.'), ('Review', 'See a proof and ask for changes.'), ('Receive', 'Get the finished portrait.')],
        ['Studio', 'Artists', 'Printing and shipping', 'Quality review'],
        ['Same pose, many styles to choose from.', 'Every portrait is reviewed before it ships.'], ['More styles.']),
    'plainsearch.ai': APP('PlainSearch', 'Free to use.',
        ['PlainSearch is a simple search engine: one box, real websites ranked by fit and relevance, with sources right beside every answer.'],
        [('Ask', 'Type a question in one box.'), ('Search', 'Real websites are found and ranked by fit.'), ('Answer', 'A short answer appears.'), ('Check', 'Every source sits right beside it.')],
        ['Search', 'Ranking', 'Answers', 'Research'],
        ['Sources beside every answer.', 'No ads in results.'], ['Better ranking.']),
    'moontrace.ai': APP('Moontrace', 'In design.',
        ['Moontrace designs the Communicator: a thick, square puck with a small screen and one button, that makes and answers calls and handles messages for you.'],
        [('Press', 'One button to talk.'), ('Ask', 'Say what you need.'), ('Act', 'It makes calls and handles messages.'), ('Report', 'A short summary shows on the screen.')],
        ['Hardware', 'Software', 'Apps', 'Research'],
        ['One button, small screen.', 'No inbox to manage.'], ['First working prototype.']),
    'glimmertoday.ai': APP('Glimmer', 'Free for your computer.',
        ['Glimmer is a gentle, private coaching app for minds too busy thinking, with a short daily lesson and practice, research you can explore, and a community.'],
        [('Read', 'A short lesson each day.'), ('Practice', 'Try one small practice.'), ('Reflect', 'Check in quietly with yourself.'), ('Share', 'Learn with others in the community.')],
        ['Apps', 'Lessons and research', 'Community and safety', 'Privacy'],
        ['Private by default.', 'Free, with no nag screens.'], ['More lessons.']),
    'opentalon.ai': APP('OpenTalon', 'Free for your computer.',
        ['OpenTalon is a free desktop task board for organizing projects, notes and deadlines. Start with one task; no agent setup is required.',
         'When you want help, AI agents can pick up tasks on the same board.'],
        [('Add', 'Write down one task.'), ('Organize', 'Group tasks into projects with notes and dates.'), ('Hand off', 'Optionally let an agent take a task.'), ('Finish', 'Review and close the work.')],
        ['Desktop app', 'Agent connections', 'Board and sync', 'Research'],
        ['No setup needed to start.', 'Agents are optional.', 'Free and open source.'], ['More agent connections.']),
    'projectatom.ai': dict(status='Open to everyone, anywhere.', volunteers=True,
        about=['Project ATOM is an independent movement that builds useful, free tools, shares what it learns, and works with the people who use them.',
               'Everything we make is open: apps, designs, plans and research. Anyone can use it, copy it or start their own.'],
        how=[('Use', 'Start with the free apps.'), ('Tell us', 'Share what helps and what is missing.'), ('Build', 'Volunteers and part-time teams improve the tools.'), ('Share', 'Every design and plan is published.')],
        org=N('Project ATOM', N('Apps and software'), N('Open designs and hardware'), N('Research'), N('Volunteers and community')),
        decided=['Everything we make is open.', 'A movement, not a party.', 'Publicly owned services where it helps people.'], next=['More apps and open designs.']),
    'protomota.com': dict(status='Building now.',
        about=['Protomota is a small studio that builds apps, websites and AI tools, and shares how they are made.'],
        how=[('Listen', 'Start from a real need.'), ('Design', 'Plan the simplest thing that works.'), ('Build', 'Make it with safe, modern tools.'), ('Share', 'Publish what we learned.')],
        org=N('Protomota', N('Apps'), N('Websites'), N('AI tools'), N('Research')),
        decided=['Memory-safe tools where we can.', 'Share what we learn.'], next=['More open tools.']),
})

PLANS['rollwell.ai'] = dict(
    status='In design. No Rollwell car is built, crash-tested, certified or for sale yet.',
    about=['Rollwell designs affordable, repairable electric cars in Taylor, Texas: Rollwell One (compact hatchback), Rollwell Roam (family crossover wagon) and Rollwell Haul (compact pickup), all on one shared platform.',
           'Every car uses the same LFP battery modules, drive units, electronics, screens and seats. Service manuals, wiring diagrams, parts and diagnostics are open to everyone, fast charging is planned to be free, and every design and spec is public domain.'],
    how=[('Simulate', 'Every car is designed, crashed and driven in software first.'),
         ('Bench test', 'The battery pack and drive unit are proven on the bench.'),
         ('Prototype', 'A rolling chassis, then full prototype cars.'),
         ('Certify', 'Federal safety and EPA certification, then independent crash ratings.'),
         ('Build', 'A small line in Taylor, Texas, growing body by body on one platform.'),
         ('Serve', 'Open repair information, parts for years and free fast charging.')],
    org=N('Rollwell', N('Vehicle engineering', N('Platform and body'), N('Battery'), N('Drive unit'), N('Electronics and software')), N('Safety and testing'), N('Design and interiors'), N('Factory', N('Assembly'), N('Quality')), N('Charging'), N('Service and parts')),
    decided=['One platform, three bodies, shared parts.', 'LFP battery with replaceable modules.', 'SAE J3400 charging plug.', 'No paid feature unlocks or required subscriptions.', 'Open repair information for everyone.', 'Based in Taylor, Texas.', 'All designs public domain.'],
    next=['Form the company in Texas.', 'Bench-test a first battery module and pack design.', 'Build the drive unit prototype.', 'A full vehicle simulation of Rollwell One.', 'A first rolling chassis.'])

# ---------------------------------------------------------------- how each one sustains itself (no prices)
EARN = {
    'vinewell.ai': 'Vinewell plans to earn from the wine and wine coolers it makes and sells, online where the law allows and through licensed shops and restaurants. Growing our own grapes and making everything under one roof keep costs down.',
    'popwell.ai': 'Popwell plans to earn from each pop-up card it makes and mails, from our designs or ones people make in our designer. Cards that fold flat keep mailing cheap. The template to print your own stays free.',
    'teawell.ai': 'Teawell plans to earn from the tea it blends, packs and sells online and in stores. Growing our own herbs and buying tea direct keep costs down and pay farms fairly.',
    'crumbwell.ai': 'Crumbwell plans to earn from the baked goods people order online. Baking only what is ordered keeps waste and cost low.',
    'sipwell.ai': 'Sipwell plans to earn from the drinks it makes and sells through grocery stores, shops and cafes.',
    'stockley.ai': "Stockley plans to earn from the space people rent and the packing work we do for them. Storing our own organizations' products keeps the building full from day one.",
    'storewell.ai': 'Storewell plans to earn from the units people rent. Owning every building, instead of leasing, keeps costs steady for the long run.',
    'crewwell.ai': 'Crewwell plans to earn from the work its crews do for the organizations and towns that call on them.',
    'mailley.ai': 'Mailley plans to earn from each package and urgent document it carries.',
    'bookley.ai': 'Bookley sells nothing and runs no ads. Every book is free for anyone to read, copy and share.',
    'tillwell.ai': 'Tillwell sells nothing and runs no ads. Every tool is free for anyone to use.',
    'brewwell.ai': 'Brewwell earns from the coffee, breakfast, donuts and pastries guests buy at the counter. Making everything in the shop, roasting our own coffee and baking only what we expect to sell keep costs and waste down. No tips are asked for, ever.',
    'reformwell.ai': 'Reformwell would be funded only through contracts with public agencies, and would ask to be paid for results after release, such as fewer returns to prison and stable housing and jobs, never for keeping beds full. Nothing is ever charged to residents or their families.',
    'lenswell.ai': 'Lenswell plans to earn from each camera, lens and camera module it makes and sells, and from parts and repairs over the long life of each one. One shared sensor, one lens system and shared parts across every camera keep them affordable.',
    'glintwell.ai': 'Glintwell sells nothing and runs no ads. Every model we finish, and everything we learn making it, is free for anyone to use.',
    'rollwell.ai': 'Rollwell plans to earn from each car it builds and sells, and from parts and service over the long life of each car. Sharing one platform and its parts across every car keeps costs down; charging is planned to stay free.',
    'lumengesso.com': 'Lumen & Gesso earns from each portrait commission. Artists are paid for every portrait they finish.',
    'projectatom.ai': 'Project ATOM is run as a nonprofit and kept going by volunteers and supporters. Everything it makes is free.',
    'protomota.com': 'Protomota is kept going by building apps, websites and AI tools for the people and groups who ask us to.',
    'moontrace.ai': 'The Communicator is still in design. We will publish how it is made and sold here once that is decided.',
    'brightiris.ai': 'Bright Iris sells nothing and runs no ads. Everything it makes is free and belongs to everyone.',
    'chewandrinse.com': 'Chew & Rinse sells nothing and runs no ads. It is a free public guide.',
    'clearmeadow.ai': 'Care is free to patients. The clinics are planned to be funded by community support, with prevention keeping long-term costs low. The exact funding plan is still being decided, and we will publish it here when it is.',
    'kindpaw.ai': 'KindPaw will sell its own products directly, and sell spare parts so products last instead of being replaced.',
    'petgrove.ai': 'Families pay for daycare, grooming and overnight stays. Team members earn steady pay plus daily performance bonuses, paid out automatically from customer and teammate ratings, with no tipping.',
    'swapwell.ai': 'Homeowners, pool builders and technicians buy our products and spare modules, and we rebuild returned modules. Because parts last and come back, each product keeps earning through service instead of being replaced.',
    'homegrove.ai': 'Homeowners pay for each job and for ongoing maintenance plans. Because every trade is in-house, one company earns from the whole home instead of many contractors each taking a cut.',
    'pureloo.ai': 'Pureloo plans to earn from each bidet it sells, and from replacement parts and battery packs over the life of the product. Every part is sold on its own, and worn packs come back to be rebuilt or recycled.',
    'everbuilt.ai': 'Families buy an Everbuilt home the way they would any house. Because we make every part ourselves in one factory, with no middle layers and almost no waste, more of what they pay goes into the house. Parts and modules can be swapped or remade later, so a home keeps its value for a very long time.',
    'platewell.ai': 'Guests pay on our website, from their own phone, for meals in the dining room, drive-through pickups and delivery. No cash or cards change hands at the restaurant. Because one kitchen cooks for all three, and we grow our own food instead of buying through layers of distributors and apps, more of what guests pay goes to the food and to the people who make it.',
    'freeshift.ai': 'Each company we staff pays Freeshift an hourly rate for the hours our team works there. That rate covers wages, payroll taxes, workers\' compensation, the daily bonuses and health care, with a small margin to run the company. Team members never pay anything to join.',
    'roofwell.ai': 'Homeowners pay for each solar roof we install. Every roof we install brings care work for the life of the home: checks and repairs on that roof. The summer months pay for themselves: the crew spends them booking and planning the installs for October through May, so the install season starts full and nobody sits idle or gets laid off.',
    'stormwell.ai': 'Homeowners pay for each shutter, window, door or garage door job. Protected openings bring repeat work: storm-season checks, shutter service and more openings over time.',
    'stridewell.ai': 'Stridewell plans to earn from each leg it builds and fits, and from service and parts over the life of the leg. Public and private health plans usually pay for prosthetic legs when a clinician shows they are needed.',
    'clothworks.ai': 'Clothworks sells its own clothes directly. Take-back returns become yarn for new clothes, which lowers what new material costs over time.',
    'laceless.ai': 'Laceless sells its own shoes directly. Returned shoes are ground into material for new soles and foam.',
    'sidestreetmakers.com': 'Side Street Makers sells its furniture directly and sells replacement boards, bolts and cushions so each piece lasts a lifetime.',
    'commongrocer.ai': 'Common Grocer earns the difference between what it costs to grow and make our food and what shoppers pay at the register. Growing our own food and selling only our own label removes the middle steps, so quality stays high while prices stay low.',
    'rootwardgardens.ai': 'Customers buy plants, trees, soil, mulch and pots at the garden center, and pay for garden designs, planting and building work, delivery, seasonal care plans, and pest and rodent care. Every job gets a written quote first. Because one team does all of it, a plant that struggles is our problem to fix, which is every reason to choose well and plant well.',
    'groundroom.ai': 'Groundroom is free while it is a design project. How it will sustain itself is still being decided.',
    'evenharbor.ai': 'Like any community bank, Evenharbor will earn mainly from the difference between the interest it earns on loans to neighbors and local shops and the interest it pays on deposits, plus ordinary account services. Starting capital comes from investors who buy shares, and new banks usually take a few years to break even.',
    'homeandroad.ai': 'Like any insurer, Home & Road collects premiums from policyholders, pays claims, and invests reserves held for future claims. Helping customers prevent losses keeps claims and premiums down.',
    'paywell.site': 'Companies that use Paywell would pay a small service fee for running pay, check-ins, ratings and team chat. Bonuses are always funded by the company, never by customers, and anyone may run their own free copy of the open code.',
    'cypressinbloom.com': 'The store earns from selling licensed cannabis products and our own Cypress One battery, under Washington rules. Team members earn steady pay plus performance bonuses.',
    'sunlaid.com': 'Sunlaid is in design and earns nothing yet. Homeowners will pay for each roof, battery array or carport we install, and for service afterward.',
    'hellolightwell.com': 'Lightwell plans to sell its own fixtures directly. It is still a concept.',
    'carryspan.ai': 'Customers pay for each move or shipment. We start with our own movers and trucks, and each new lane, then our own ships and aircraft, is added only when the work already running pays for it.',
    'commonwakemarine.org': 'Commonwake Marine is in design and earns nothing yet. Electric boats and underwater robots are planned to be sold or chartered first; the cruise ship is the long-term project.',
    'tradenook.ai': 'Trades between neighbors are free. Items left at a nook on consignment are split between the person who brought them and the nook: 50-50 to start, rising to 55% and then 60% for the seller as their trust tier grows. The nook share keeps the nooks open.',
    'fieldofwhy.ai': 'Learning is free for every learner. The centers are planned to be funded by community support. The exact plan is still being decided.',
}
DEFAULT_EARN = 'It is free, with no ads and no selling of anyone\'s data. It belongs to everyone, and anyone can help build it.'


def copy_steps(name, plan):
    """Step-by-step: how anyone could start their own version. Everything here is public domain."""
    steps = [('Read this page', f'Everything about how {name} works is here and in the research below. Our designs, specs and plans are public domain.'),
             ('Pick your name and place', f'Choose your own name and where you will start. You do not need to ask us, and you do not need to call it {name}.')]
    org = plan.get('org')
    if org:
        steps.append(('Build the team', 'Start with the circles above. One person can work in several circles at first. Skip the managers: let the people doing the work decide, and rate each other openly.'))
    steps.append(('Follow the steps', 'Run it the way the "How it works" steps describe, then improve on it.'))
    steps.append(('Share back', 'Publish what you learn, so the next person can start further ahead.'))
    return steps


# Brad 2026-12-02: app, tool, media and reference sites have no jobs, so their pages never show a team or
# "how we organize ourselves" section. Hiring brands only (same idea as tools/careers-template/no_careers.txt).
_NO_CAREERS = {l.strip() for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'careers-template', 'no_careers.txt')) if l.strip() and not l.startswith('#')}
NO_TEAM = _NO_CAREERS | {'bucksley.ai', 'textley.ai', 'jobley.ai', 'voxley.si', 'pulsecanvas.ai', 'jotley.ai', 'inkspring.ai',
                         'skillfarm.ai', 'becomeapro.ai', 'plainsearch.ai', 'glimmertoday.ai', 'opentalon.ai'}
# Brad 2026-12-02 (later, HARD): NO research page ever shows teams, org charts or who is behind it.
# "There's nobody behind this. This is all everybody's work. This doesn't belong to anybody."
# The `org` data stays here for reference only; it is never rendered. No-managers wording lives on Careers.
for _d in PLANS:
    PLANS[_d]['org'] = None

PLANS['roofwell.ai'] = dict(
    status='Getting ready. Roofwell is forming in Bradenton, Florida, and is not booking jobs yet.',
    about=['Roofwell installs Sunlaid solar roofs in and around Bradenton, Florida: the whole roof system, solar shingles and battery array. That is the only thing we install. We don\'t do other roofing, and we only repair roofs we installed.',
           'Under every solar roof is a deck built to the FORTIFIED Roof method: sealed, ring-shank nailed, with stronger edges. We post every step toward opening in the open.',
           'Our year has two seasons. From October through May we install. In June, July, August and September, the four hottest months, nobody goes on a roof. Why: roof surfaces in a Florida summer get far hotter than the air, heat illness is one of the biggest dangers roofers face, afternoon storms stop work almost daily, and hot shingles scuff and tear under boots. Rushed, overheated work makes worse roofs.',
           'In those four months the same people work indoors on everything else that keeps Roofwell going: meeting homeowners, site surveys and estimates, sales, permits and scheduling for next season, training (including FORTIFIED and safety courses), fixing up trucks and tools, and improving our open methods. Pay and daily bonuses do not change. That is why we hire sharp roofers and electricians who want to do more than one job: everyone sells, plans and learns, not just installs.'],
    how=[('Survey', 'Walk the roof and the attic, check shade and the electrical panel, and photograph everything.'),
         ('Plan', 'Design the solar roof and battery array, explained plainly with the photos.'),
         ('Permit', 'Pull the building and electrical permits, and apply to the utility to connect.'),
         ('Install', 'Tear off, seal the deck, then lay the solar shingles and set the battery array.'),
         ('Inspect', 'Building and electrical inspections, our own photo checklist, then the utility turns it on.'),
         ('Care', 'Checks and repairs for the life of every roof we installed, October through May.'),
         ('Summer', 'June to September: off the roof; the crew sells, plans and trains for the next season.')],
    org=N('Roofwell', N('Solar roof install crews'), N('Electrical and battery'), N('Care for our roofs'), N('Site surveys and estimates'), N('Trucks, tools and materials')),
    decided=['Sunlaid solar roofs only: we install the whole roof system and battery array, and nothing else.', 'Repairs only on roofs we installed.', 'Every deck under our roofs built to the FORTIFIED Roof method.', 'Fall protection on every roof, every day.', 'No roofing in the four hottest months (June to September); the crew works indoors on sales, planning and training, with the same pay.', 'Recycle torn-off shingles and metal where a recycler is in reach.', 'Based in Bradenton, Florida.', 'All methods public domain.'],
    next=['Form the company in Florida.', 'Bring a Florida Certified Roofing Contractor and a Florida Certified Electrical Contractor onto the team as qualifiers.', 'Insurance and workers\' compensation.', 'Train the crew: OSHA 10 and 30, fall protection, FORTIFIED Roof, and our solar roof and battery methods.', 'First solar roofs in Bradenton.'])

PLANS['stormwell.ai'] = dict(
    status='Getting ready. Stormwell is forming in Bradenton, Florida, and is not booking jobs yet.',
    about=['Stormwell protects homes in and around Bradenton, Florida from hurricanes: hurricane shutters, impact windows and doors, and wind-rated garage doors.',
           'Every product we install has passed the large-missile impact test and carries Florida Product Approval, and we install it exactly the way it was tested. We document every opening so homeowners can claim wind mitigation discounts.'],
    how=[('Survey', 'Measure every opening and check the walls.'),
         ('Plan', 'One plan for the whole house, explained plainly.'),
         ('Permit', 'Pull the permit and order approved products.'),
         ('Install', 'Anchored exactly as each product approval lists.'),
         ('Inspect', 'Building inspection, plus our own photo checklist.'),
         ('Care', 'Storm-season checks and shutter service for the life of the home.')],
    org=N('Stormwell', N('Install crews'), N('Survey and estimates'), N('Service and storm response'), N('Trucks, tools and materials')),
    decided=['Protect every opening, including the garage door.', 'Only impact-tested products with Florida Product Approval.', 'Install exactly as the product was tested.', 'Fall protection and two-person lifts on every job.', 'Based in Bradenton, Florida.', 'All methods public domain.'],
    next=['Form the company in Florida.', 'Bring a Florida-licensed contractor onto the team as qualifier.', 'Insurance and workers\' compensation.', 'Finish our own shutter, window and door designs.', 'First homes in Bradenton.'])

PLANS['reformwell.ai'] = dict(
    status='An organization model. Reformwell runs no facility and holds no contracts or licenses; it could only operate under a public contract and public oversight.',
    about=['Reformwell is a model for running prisons around release: care for the mind, learning that leads to work, restorative justice, humane conditions and a real path home.',
           'Staff are mostly social workers and mental health and addiction clinicians, with a small unarmed safety team. Every resident has a private room with no bars, everything they need is free, and AI handles the paperwork while people make every decision about people.'],
    how=[('Arrive', 'A welcome, a full health check and a private room.'),
         ('Plan', 'A release plan written with each resident in the first weeks.'),
         ('Heal', 'Free mental health and addiction care at any time.'),
         ('Learn and work', 'School, college, trades and paid work.'),
         ('Repair', 'Voluntary restorative justice with people who were harmed.'),
         ('Go home', 'Housing, a job, health care and a mentor on the day of release.')],
    decided=['The goal is release, not life-long confinement.', 'Mostly social workers and clinicians; a small safety team; no weapons inside.', 'Private rooms with real doors, no bars, no cameras inside rooms.', 'Free care, food, essentials and family calls; no commissary.', 'Open faith practice for every faith and for none.', 'Separation within international limits: never more than 15 days in a row.', 'AI for operations; people decide about people.', 'Only under public contract and oversight, paid for results, not beds.', 'All designs and research public domain.'],
    next=['Publish the full model and research.', 'Write the standards for staffing, rooms, separation and AI.', 'Design a first small campus and a transition home.', 'Talk with public agencies about a pilot under their oversight.'])

PLANS['brewwell.ai'] = dict(
    status='Getting ready. Our first Brewwell is coming to the Seattle area; no shop is open yet.',
    about=['Brewwell is a chain of small coffee shops run by baristas: coffee, a real breakfast, donuts and fresh pastries.',
           'Everything is made in each shop\'s own kitchen and nothing is shipped in. We roast our own coffee in the shop and publish every recipe and method.'],
    how=[('Bake', 'Bakers start before sunrise: bread, croissants and donuts from scratch.'),
         ('Roast', 'Green coffee roasted in small batches in the shop.'),
         ('Brew', 'Every drink made to a written recipe, tasted and adjusted daily.'),
         ('Serve', 'Order and pay at the counter kiosk; breakfast cooked to order.'),
         ('Rate', 'No tips: guests rate their visit and good ratings raise bonuses.'),
         ('Give', 'What is left at close is given away, never sold as fresh tomorrow.')],
    decided=['Everything made in the shop; nothing shipped in.', 'Coffee roasted in the shop.', 'Run by baristas; part-time, hourly, daily bonuses, no tipping.', 'Pay at a counter kiosk: no app, no account, no paper receipt.', 'No foam; real cups for here; compost and give away leftovers.', 'Starting in the Seattle area.', 'All recipes, methods and research public domain.'],
    next=['Form the company in Washington.', 'Find the first shop in the Seattle area.', 'Food permit and food worker cards.', 'Write and test every recipe.', 'Open the first shop.'])

PLANS['lenswell.ai'] = dict(
    status='Just starting. No Lenswell camera, lens or sensor is built yet.',
    about=['Lenswell designs and builds cameras, lenses and image sensors in Taylor, Texas: a home camera that keeps video at home, custom camera modules built into other products, and a 4K camera for film-makers.',
           'Every camera records 4K at exactly two frame rates, 24 and 60 frames a second. We design our own lenses and sensors, use open file formats and an open lens mount, and publish every design and measurement.'],
    how=[('Design', 'Lenses and sensors are designed and simulated on the computer first.'),
         ('Prototype', 'Sample glass and sample sensors prove each design on our test benches.'),
         ('Make glass', 'Grind, polish, mold, coat and center lenses in our own optics shop.'),
         ('Build', 'Bond sensors and align lenses in a clean room, then assemble cameras.'),
         ('Test', 'Every lens and camera is measured and calibrated before it ships.'),
         ('Serve', 'Open repair guides, parts and calibration tools for years.')],
    decided=['4K at exactly 24 and 60 frames a second.', 'Our own lenses and our own image sensor.', 'Home video stays on the camera; no account or cloud needed.', 'A physical lens cover and a hard-wired recording light.', 'Open formats, open lens mount, open repair.', 'Based in Taylor, Texas.', 'All designs public domain.'],
    next=['Form the organization in Texas.', 'Design and test the first prime lens.', 'Set up the first polishing and measuring cell.', 'Characterize sample sensors and design our own.', 'Build the first home camera prototypes.'])

PLANS['glintwell.ai'] = dict(
    status='Just starting. Glintwell has not released a model yet; this site holds the public research we build on.',
    volunteers=True,
    about=['Glintwell makes open language models from scratch: we gather and clean data, pretrain, post-train and distill models, and measure them honestly.',
           'Everything we learn is published as we go: data recipes, training settings, code and evaluation configs, and the weights of every model we finish.'],
    how=[('Data', 'Gather public text, clean it, remove copies and private details, and mix it.'),
         ('Pretrain', 'Train small models first to test every choice, then scale up the winners.'),
         ('Post-train', 'Instruction tuning, preference learning and reinforcement learning with checkable answers.'),
         ('Distill', 'Teach small, fast models from larger ones whose terms allow it.'),
         ('Measure', 'Held-out tests, published settings, and reading real outputs.'),
         ('Release', 'Open weights, open recipes, open scores.')],
    decided=['Open weights for every model we finish.', 'Open recipes: data filters, mixtures, settings and evaluation configs.', 'Small models first, made strong with distillation.', 'Only public data whose terms allow training, with private details removed.', 'Only learn from models whose terms allow it.', 'Publish every score, including the bad ones.', 'All of our writing is public domain.'],
    next=['Train a series of tiny models to test our data and training pipeline end to end.', 'Publish our first cleaned data recipe.', 'Train and release our first small open model.', 'Distill reasoning into it and publish the results.'])

PLANS['vinewell.ai'] = dict(
    status='Getting ready. Our winery is coming to Bradenton, Florida; nothing is for sale yet.',
    about=['Vinewell makes wine and wine coolers, never beer, from heat-loving grapes and Florida fruit.', 'Everything is grown, made, aged and bottled in our own winery, and our methods are public.'],
    how=[('Grow', 'Disease-resistant grapes and Florida fruit.'), ('Make', 'Crush the day of picking, ferment cool in small tanks.'), ('Age', 'Tanks and barrels, tasted weekly.'), ('Can', 'Wine coolers from our own wine, sparkling water and real fruit.'), ('Sell', 'Online where legal with an adult signature, and through licensed shops.')],
    decided=['Wine and wine coolers only; never beer.', 'Made in Bradenton, Florida.', 'Every label shows standard drinks, calories and sugar.', 'Ship only where the law allows; 21+ signature.', 'Part-time, hourly, daily bonuses, no tipping.', 'Methods and research public domain.'],
    next=['Form the company in Florida.', 'Federal winery permit and state license.', 'Find land and plant vines.', 'Make first small batches.', 'Label approvals.'])
PLANS['popwell.ai'] = dict(
    status='Getting ready. The card designer works today; our studio in Bradenton, Florida and ordering come next.',
    about=['Popwell makes pop-up greeting cards. Every design is our own, never copied.', 'Cards fold flat and mail in a regular envelope; anyone can design one in the browser and print a free template.'],
    how=[('Draw', 'Our artists draw every card.'), ('Engineer', 'Paper engineers make it pop and close flat.'), ('Cut', 'Machine cut and scored.'), ('Fold', 'Folded and glued by hand.'), ('Mail', 'Flat, in a paper envelope.')],
    decided=['Only our own designs.', 'Ships flat in a regular envelope.', 'Recycled card stock, plant-based inks, no glitter or plastic.', 'Free designer and print template.', 'Made in Bradenton, Florida.', 'Part-time, hourly, daily bonuses, no tipping.'],
    next=['Form the company in Florida.', 'Set up the studio.', 'Finish the first designs.', 'Open ordering.'])
PLANS['teawell.ai'] = dict(
    status='Getting ready. Our tea house and herb fields are coming to Bradenton, Florida; nothing is for sale yet.',
    about=['Teawell blends and packs green, black, white, oolong and herbal teas.', 'Herbs come from our own fields; true tea is bought direct from small farms.'],
    how=[('Grow', 'Hibiscus, lemongrass, mint and more.'), ('Buy', 'True tea direct from farms, tested.'), ('Blend', 'Written recipes in grams, tasted.'), ('Pack', 'Small batches, dated, sealed.'), ('Sell', 'Online and in stores.')],
    decided=['Herbs grown ourselves where we can.', 'No artificial flavors.', 'Plastic-free tea bags.', 'Made in Bradenton, Florida.', 'Open brewing guide and methods.', 'Part-time, hourly, daily bonuses, no tipping.'],
    next=['Form the company in Florida.', 'Find land for herb fields.', 'Food facility registration.', 'Test first blends.'])
PLANS['crumbwell.ai'] = dict(
    status='Getting ready. Our bakery is coming to Bradenton, Florida; no orders yet.',
    about=['Crumbwell is an online bakery: cookies, brownies, breads, cakes and granola.', 'Baked to order and shipped the same day, with open recipes.'],
    how=[('Order', 'Online.'), ('Bake', 'The morning it ships.'), ('Cool', 'Completely, before packing.'), ('Pack', 'Sealed and cushioned in paper.'), ('Ship', 'Out the same day.')],
    decided=['Bake to order; ship the same day.', 'Only bakes that travel well; nothing needing a fridge.', 'No preservatives.', 'Open recipes.', 'Made in Bradenton, Florida.', 'Part-time, hourly, daily bonuses, no tipping.'],
    next=['Form the company in Florida.', 'Find a licensed kitchen.', 'Food permit.', 'Test packing and shipping.', 'Open ordering.'])
PLANS['sipwell.ai'] = dict(
    status='Getting ready. Our drink works is coming to Bradenton, Florida; nothing is for sale yet.',
    about=['Sipwell makes healthy drinks: sparkling waters with real fruit, unsweetened teas and low-sugar drinks.', 'Sold in grocery stores, shops and cafes.'],
    how=[('Press', 'Florida fruit, pressed fresh.'), ('Brew', 'Tea and ginger.'), ('Mix', 'Written recipes by weight.'), ('Bottle', 'Glass and cans.'), ('Test', 'Every batch.')],
    decided=['Little or no added sugar; no artificial sweeteners.', 'Glass and aluminum only.', 'No health claims we cannot prove.', 'Made in Bradenton, Florida.', 'Part-time, hourly, daily bonuses, no tipping.'],
    next=['Form the company in Florida.', 'Juice safety plan.', 'Set up the drink works.', 'First drinks on shelves.'])

# ---------------------------------------------------------------- 2026-12-03 (Brad bought these domains)
PLANS['stockley.ai'] = dict(
    status='In design. Stockley has no building and stores nothing yet.',
    about=['Stockley is a smart robotic warehouse in Austin, Texas. It stores the products our organizations make and sell, and anyone can rent a bin, a shelf or a pallet spot.',
           'Small floor robots carry whole shelves to packing stations, so people never walk the aisles. Everything is counted at every step, and every design and rule is public.'],
    how=[('Arrive', 'Booked deliveries at the dock.'), ('Check', 'Every item counted, weighed and photographed.'), ('Store', 'Robots slot shelves where they fit best.'),
         ('Bring', 'The shelf comes to a person at a station.'), ('Pack', 'People pack by hand with paper and reused boxes.'), ('Out', 'Picked up, or handed to a carrier.')],
    org=None,
    decided=['Robots carry shelves; people pack.', 'Robots and people work in separate zones.', 'Anyone can rent space.', 'Software in Rust, published as public domain.', 'Based in Austin, Texas.'],
    next=['Form the organization in Texas.', 'Design the first floor robot and station.', 'Write the safety rules for the robot field.', 'Find the first building near Austin.'])
PLANS['storewell.ai'] = dict(
    status='Getting ready. Our first Storewell is planned for the Seattle area; we own no facility yet.',
    about=['Storewell runs private self-storage facilities that we own, starting in the Seattle area.',
           'Units come in every size, people get in with BioLock instead of keys or codes, and our team is on site every day.'],
    how=[('Choose', 'Pick a unit size.'), ('Sign in', 'BioLock at our kiosk, once.'), ('Move in', 'Free carts and a loading dock.'),
         ('Come back', 'Your fingerprint or face opens the gate and your door.'), ('Care', 'We keep halls clean, dry, lit and watched.'), ('Leave', 'Take everything back any time.')],
    org=None,
    decided=['We own every facility.', 'BioLock entry; no keys or codes.', 'Cameras outside units only, never inside.', 'Pay at the counter kiosk, no paper receipts.', 'Starting in the Seattle area.'],
    next=['Form the organization in Washington.', 'Find the first site in the Seattle area.', 'Design units, halls and the kiosk.', 'Write our rental agreement in plain words.'])
PLANS['crewwell.ai'] = dict(
    status='Just starting. Crewwell has no crews in the field yet.',
    about=['Crewwell builds and sends out trained field crews: crews for ships and boats, road and site crews, and storm-response crews.',
           'Crews are small teams that train and work together, based in Bradenton, Florida, with their own gear.'],
    how=[('Ask', 'A job comes in.'), ('Plan', 'Crew, safety plan and equipment.'), ('Gear up', 'Checked tools, trucks and boats.'),
         ('Work', 'One crew, one job.'), ('Wrap up', 'Photos, notes and lessons learned.'), ('Rest', 'Real rest before the next job.')],
    org=None,
    decided=['Three kinds of crews: marine, road and site, storm.', 'We pay for every course and credential.', 'Anyone can stop work if it looks unsafe.', 'Based in Bradenton, Florida.'],
    next=['Form the organization in Florida.', 'Write the training paths.', 'Build the first road and site crew.', 'Train the first marine crew.'])
PLANS['mailley.ai'] = dict(
    status='Just starting. Mailley does not deliver anything yet.',
    about=['Mailley delivers packages and urgent documents, starting in Austin, Texas, then across the country, then the world.',
           'Carriers use electric vans, cargo bikes and their own feet. We never use mailboxes, because in the U.S. only the public postal service may.'],
    how=[('Drop off', 'At a counter kiosk.'), ('Sort', 'Scanned and sorted by street at the hub.'), ('Route', 'Planned for the fewest miles.'),
         ('Carry', 'Electric van, bike or on foot.'), ('Deliver', 'Handed over or left in your safe spot, with a photo.'), ('Grow', 'One city at a time.')],
    org=None,
    decided=['Packages and urgent documents only; no ordinary letters, no mailboxes.', 'Electric vehicles and bikes.', 'Send at a counter kiosk; no app needed.', 'Starting in Austin, Texas.'],
    next=['Form the organization in Texas.', 'Open the first sorting hub in Austin.', 'Plan the first routes.', 'Link a second Texas city.'])
PLANS['bookley.ai'] = dict(
    status='Open and growing. The library copies public domain books into its own storage every minute.',
    about=['Bookley is a free online library of public domain books. Read any book in your browser or download it.',
           'We check every book\'s rights before we copy it, and keep only books that are public domain in the USA.'],
    how=[('Find', 'Search by title, author or subject.'), ('Read', 'Our reader works in any modern browser.'), ('Keep', 'Download a standard e-book file.'),
         ('Share', 'Public domain books are free to share.'), ('Grow', 'A few more books copied every minute.'), ('Check', 'New books picked up every week.')],
    org=None,
    decided=['Public domain books only.', 'No account, no ads, no tracking.', 'Every book stored in our own storage.', 'A reader with no add-ons.'],
    next=['Finish copying the whole catalog.', 'Add more collections of free books.', 'Better covers and reading lists.', 'Offline reading.'])
PLANS['tillwell.ai'] = dict(
    status='Open. Five free tools work in your browser today.',
    about=['Tillwell is our tools website: checkout, stock, books, work orders and a store builder, all free.',
           'Every tool runs in your browser with no account, and your data stays on your own device.'],
    how=[('Open', 'Pick a tool; nothing to install.'), ('Use', 'Everything saves in your browser.'), ('Keep', 'Save a file any time.'),
         ('Move', 'Open the file on another computer.'), ('Share', 'All the code is public domain.'), ('Next', 'BioLock sign-in and shared team data.')],
    org=None,
    decided=['Free, no ads, no tracking.', 'Data stays in your browser for now.', 'One shared look and kit for every tool.'],
    next=['BioLock sign-in.', 'Shared team data.', 'Payments through Paywell in Checkout and Store builder.'])
