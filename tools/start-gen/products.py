"""Build-it-from-scratch guides for every physical product (Brad 2026-12-03: "I want to know how to build one
end-to-end from scratch, and I want all the research and documentation on the website... including images and
diagrams anywhere they make sense"). Rendered at <domain>/build/ by build.py and linked from the /start/ guide.

PRODUCTS[domain] = [dict(
  id, name, img (site image path, already on the site), alt,
  what   = one paragraph: what you are building,
  parts  = [(part, what it is / material)]  -> drawn as the numbered parts diagram,
  tools  = [tool],
  steps  = [(stage, how)]                   -> drawn as the build-flow diagram,
  tests  = [test before anyone uses it],
  rules  = one line on the standards and approvals it needs,
  more   = [(label, href)] pages on the site with the full spec,
)]
Copy rules: plain words, no prices or amounts of money, honest status (designs, not tested products), no
partners or suppliers, no other brand names. Sunlaid (Mac site) is handled by its own thread.
"""

PRODUCTS = {}

PRODUCTS['clothworks.ai'] = [
 dict(id='fabric', name='Our one-fiber stretch fabric', img='/img/ev-knitting.webp', alt='Fabric being knit on a circular knitting machine',
      what='A fine, silky knit that stretches in every direction and springs back, made from a single fiber family with no spandex, so every garment can be remade into new yarn.',
      parts=[('Fiber', 'One fiber family, chosen for softness, low pilling and strength'), ('Springy yarn', 'Same fiber family, for stretch and recovery'),
             ('Main yarn', 'Fine twist for a smooth, silky face'), ('Knit structure', 'Circular-knit jersey that stretches four ways'),
             ('Dye', 'Color dyed into the fiber so it never cracks or peels'), ('Finish', 'Heat-set so it holds its size wash after wash')],
      tools=['Yarn spinning or twisting frame', 'Circular knitting machine', 'Dye vat or jet dyer', 'Heat-setting frame', 'Wash and dry test machines'],
      steps=[('Pick the fiber', 'Choose one fiber family for everything, so the finished cloth can be remade.'), ('Spin the yarns', 'Spin a fine main yarn and a springy stretch yarn from the same family.'),
             ('Knit', 'Knit both yarns together on a circular machine into a jersey tube.'), ('Dye', 'Dye the fiber deep black or even gray.'),
             ('Heat-set', 'Set the width and stretch with heat so the fabric keeps its size.'), ('Wear-test', 'Wear it all day, sleep in it, wash it, repeat.')],
      tests=['Wear all day, sleep all night, wash, repeat for many rounds', 'Stretch and recovery at knees and waistbands', 'Pilling and color loss after repeated washing', 'Comfort from a warm afternoon to a cool bedroom'],
      rules='Fiber content and care labels must follow the labeling rules where you sell.',
      more=[('Fabric', '/fabric/'), ('Everyday stretch', '/everyday/')]),
 dict(id='tee', name='Stretch Tee', img='/img/ev-tee.webp', alt='A gray stretch crew neck tee laid flat',
      what='A silky, breathable crew neck with real drape, tagless and flat-seamed, cut from our own stretch fabric.',
      parts=[('Body', 'Front and back panels in our stretch knit'), ('Sleeves', 'Short or long, same fabric'), ('Neck band', 'Narrow rib in the same fiber'),
             ('Seams', 'Flat, bonded or cover-stitched so nothing rubs'), ('Inside print', 'Size and care printed inside, no tag'), ('Hem', 'Clean folded or sealed edge')],
      tools=['Pattern software or paper patterns in every size', 'Cutting table and rotary or straight knife cutter', 'Overlock and cover-stitch machines', 'Heat press for the inside print', 'Steam press'],
      steps=[('Pattern', 'Grade the pattern from XS to 4XL.'), ('Cut', 'Lay the fabric flat, let it relax, then cut every piece.'), ('Join', 'Join shoulders and sides with flat seams.'),
             ('Neck and sleeves', 'Set the neck band and sleeves.'), ('Hem and print', 'Hem the edges and heat-print size and care inside.'), ('Check', 'Measure every size against the pattern and wear-test.')],
      tests=['Measure each size against the pattern', 'Seam strength and stretch at the neck and shoulders', 'Shrinkage after five washes', 'Wear tests across body types'],
      rules='Care labels and fiber content must be shown, printed inside instead of a tag.',
      more=[('Everyday stretch', '/everyday/'), ('Tagless', '/tagless/')]),
]

PRODUCTS['laceless.ai'] = [
 dict(id='walk', name='Laceless Walk', img='/img/walker.webp', alt='A person walking in Laceless Walk slip-on shoes',
      what='A soft slip-on with a padded heel. Knit upper, cushion and sole are all one tough, flexible material, joined with heat instead of glue and with no metal, so the whole shoe can be ground up and made into a new one.',
      parts=[('Knit upper', 'One-piece knit in our single material'), ('Heel counter', 'Shaped, padded heel that holds the foot'), ('Collar', 'Soft stretch opening, step in without bending'),
             ('Insole', 'Removable cushion, same material'), ('Midsole', 'Springy foam of the same material'), ('Outsole', 'Tough tread of the same material, heat-joined')],
      tools=['Lasts in every size', 'Flat or 3D knitting machine for uppers', 'Midsole and outsole molds and a press', 'Heat-welding station (no glue)', 'Grinder for take-back shoes'],
      steps=[('Last', 'Make lasts (foot forms) for every size.'), ('Knit', 'Knit the upper in one piece.'), ('Mold', 'Mold the midsole and outsole from the same material.'),
             ('Heat-join', 'Pull the upper over the last and heat-join it to the sole.'), ('Finish', 'Fit the insole and check the fit.'), ('Take back', 'Grind worn shoes into material for new soles.')],
      tests=['Wear tests on many feet, all day', 'Heel slip and fit on stairs and slopes', 'Sole wear and grip on wet ground', 'Bond strength between upper and sole after flexing'],
      rules='Footwear labeling rules apply where you sell.',
      more=[('Home page: why laceless', '/#why')]),
]

PRODUCTS['kindpaw.ai'] = [
 dict(id='fountain', name='Filter-free water fountain', img='/assets/products/cat-fountain.webp', alt='A cat drinking from a wide, shallow water fountain',
      what='A wide, shallow, quiet drinking surface. Fresh water comes from one tank and used water drains to another, so nothing is recirculated and there is no filter to replace.',
      parts=[('Fresh tank', 'Removable, food-safe, lifts out to fill'), ('Drinking bowl', 'Broad and shallow for whiskers, stainless or ceramic'),
             ('Pump', 'Small, quiet, low-voltage'), ('Used-water tank', 'Catches water once it has passed the bowl'), ('Base', 'Wide and stable, no tipping'), ('Power', 'Low-voltage plug and cord guard')],
      tools=['3D printer for prototypes', 'Food-safe molds for production', 'Small electronics bench', 'Sink for wash tests'],
      steps=[('Shape the bowl', 'Draw a broad, shallow bowl and print it.'), ('Two tanks', 'Make the fresh and used tanks, each lifting out by hand.'), ('Pump and path', 'Fit a low-voltage pump so water flows one way only.'),
             ('Base', 'Build a wide base that hides the cord.'), ('Wash test', 'Take it fully apart and wash every part.'), ('Real cats', 'Test it at home with real cats.')],
      tests=['Water never flows back into the fresh tank', 'Every water-touching part comes apart and washes', 'Noise level next to a sleeping cat', 'Tip and spill tests'],
      rules='Food-contact materials and electrical safety rules apply where you sell.',
      more=[('All products', '/products/'), ('How we design', '/how-we-design/')]),
]

PRODUCTS['pureloo.ai'] = [
 dict(id='bidet', name='Pureloo bidet', img='/img/exploded.webp', alt='Exploded drawing of the Pureloo seat and tank unit',
      what='A seat that bolts on where your old seat was, plus a slim tank unit with its own water and swappable battery. No plumbing. Every part comes out on its own.',
      parts=[('Seat ring', 'Polypropylene, warm-touch finish'), ('Nozzle cartridge', '316 stainless, rinses itself, snaps out'), ('Braided line', 'Water plus low-voltage power, quick-connect'),
             ('Water bottle', 'Removable, opaque, with mesh filter'), ('Warm-water cell', 'Small on-demand heater, capped at body-safe temperature'), ('Pump', '12 V diaphragm pump with check valve'),
             ('Battery pack', 'Lithium iron phosphate, lifts out, USB-C dock'), ('Controller', 'One dial, open firmware, no app')],
      tools=['3D printer and small molds', 'Battery pack building bench with spot welder and protection boards', 'Soldering station and multimeter', 'Water test station', 'Hand tools for the seat mount'],
      steps=[('Get the spec', 'Download the open spec file and the parts list.'), ('Seat', 'Mold the seat ring, lid and mount plate; fit the nozzle cartridge.'), ('Tank unit', 'Build the case and fit the bottle, warm cell and pump.'),
             ('Battery', 'Build the pack with its protection board and test it.'), ('Controller', 'Make the board and flash the open firmware.'), ('Connect', 'Join seat and tank with the braided line.'),
             ('Test', 'Run every test below before anyone uses it.')],
      tests=['Water temperature never passes the safe cap', 'Leak tests on every joint', 'Battery charge, discharge and fault tests', 'Seat strength and bolt-fit on round and elongated toilets'],
      rules='Electrical, battery and water-resistance standards apply where you sell. Every number is a design target until tested.',
      more=[('Open specs', '/open-specs/'), ('How it works', '/how-it-works/'), ('Care and parts', '/care/')]),
]

PRODUCTS['rollwell.ai'] = [
 dict(id='car', name='A Rollwell car on the shared platform', img='/img/platform.webp', alt='The bare Rollwell platform with battery floor and subframes',
      what='Three cars share one platform: a flat battery floor between the axles, bolt-on front and rear subframes, one drive unit design and open wiring. Build the platform first; the body goes on top.',
      parts=[('Rollwell Base', 'Steel crash rails, aluminum subframes, side sills around the pack'), ('Rollwell Pack', 'LFP cell modules, each removable, with a cooling plate'),
             ('Rollwell Drive', 'Electric motor, inverter and gearbox in one unit'), ('Charging', 'Onboard charger and fast-charge port'), ('Brakes and steering', 'Steer-by-wire ready, with the steering wheel kept'),
             ('Computers and wiring', 'Few computers, open and labeled wiring'), ('Sensors', 'Cameras, radar and more for self-driving'), ('Body and cabin', 'Bolted panels and seats on top of the platform')],
      tools=['Welding and riveting cells for the body structure', 'Battery module assembly and test benches', 'Motor and inverter test bench (dynamometer)', 'Paint and body shop', 'Wheel alignment and brake test rig', 'Closed test track'],
      steps=[('Design in software', 'Simulate crashes and driving first, using the open specs.'), ('Base', 'Build the floor, rails and subframes.'), ('Pack', 'Assemble cell modules and test each one.'),
             ('Drive', 'Build and test the drive unit on a bench.'), ('Wire it', 'Fit the open wiring, computers and sensors.'), ('Body', 'Bolt on the body and cabin.'), ('Track test', 'Test on a closed track before any public road.')],
      tests=['Crash simulation, then physical crash tests to vehicle safety standards', 'Battery abuse, thermal and charging tests', 'Brake, steering and stability tests', 'Rough-road durability'],
      rules='Every vehicle must meet the safety and emissions rules where it will be driven. Nothing here is built, crash-tested or certified yet.',
      more=[('Open specs', '/open-specs/'), ('Designs', '/designs/'), ('Platform', '/platform/'), ('Repair', '/repair/')]),
]

PRODUCTS['swapwell.ai'] = [
 dict(id='lock', name='The Swapwell Lock', img='/img/c-lock-exploded.webp', alt='Exploded drawing of the Swapwell Lock',
      what='A front door lock that unlocks for your face or your BioLock key and locks itself when you leave. Face matching happens on a chip inside the lock; nothing goes to the internet.',
      parts=[('Outside unit', 'Depth camera, infrared light and motion sensor'), ('Secure chip', 'Stores faces only as protected math patterns'),
             ('Deadbolt', 'Motorized bolt with a sensor in its tip'), ('Strike plate', 'Small magnet the bolt sensor reads'), ('Inside unit', 'Thumb turn and auto-lock switch'),
             ('Battery pack', 'Swappable, rechargeable'), ('Radio', 'Talks to the home hub and BioLock keys')],
      tools=['Electronics bench and soldering station', '3D printer and small machining tools for the housing', 'Door test rig (a real door in a frame)', 'Camera test targets: photos, screens, masks'],
      steps=[('Board', 'Make the board and fit the secure chip and radio.'), ('Camera', 'Fit the depth camera and infrared light.'), ('Bolt', 'Build the motorized bolt with its tip sensor.'),
             ('Housing', 'Make inside and outside housings.'), ('Firmware', 'Flash the open firmware.'), ('Door test', 'Mount on a test door and run every test.')],
      tests=['Photos, screens and masks never unlock it', 'Bolt never throws unless the door is shut and lined up', 'Inside thumb turn always works, even with no power', 'Thousands of lock cycles'],
      rules='Lock security and electrical safety standards apply where you sell.',
      more=[('The lock', '/lock/'), ('Open specs', '/open-specs/')]),
 dict(id='pool', name='All-in-one pool system', img='/img/c-pool-exploded.webp', alt='Exploded drawing of the pool system and its drawers',
      what='The whole pool pad in one quiet cabinet: variable-speed pump, heat-pump heater, filter, sanitizer and one controller, each in its own slide-out drawer. Two pipes, one power feed.',
      parts=[('Cabinet', 'Weatherproof frame with drawer rails'), ('Pump drawer', 'Variable-speed permanent-magnet motor'), ('Heater drawer', 'Heat pump, sealed R-290 circuit, titanium exchanger'),
             ('Filter drawer', 'Cartridge, slides out the front'), ('Sanitizer drawer', 'Salt cell plus UV'), ('Controller drawer', 'Sensors, schedule, talks to the home hub'), ('Unions', 'Hand-tightened pipe joints for every drawer')],
      tools=['Sheet-metal and frame shop', 'Refrigeration tools and leak detector (licensed technician)', 'Water test rig with a pool-sized loop', 'Electrical test bench'],
      steps=[('Cabinet', 'Build the frame and rails.'), ('Drawers', 'Build each drawer as its own module.'), ('Plumb', 'Join drawers with hand-tightened unions.'),
             ('Wire', 'Wire the controller and sensors.'), ('Charge', 'A licensed technician charges the sealed heat-pump circuit.'), ('Water test', 'Run it on a test loop before any pool.')],
      tests=['Flow, pressure and leak tests', 'Heat-pump safety and refrigerant leak checks', 'Drawer swap time', 'Electrical safety and ground fault tests'],
      rules='Pool equipment and electrical safety standards apply, and refrigerant work needs a licensed technician.',
      more=[('Pool system', '/pool/'), ('Open specs', '/open-specs/')]),
]

PRODUCTS['stridewell.ai'] = [
 dict(id='leg', name='Below-knee leg with Snap Shoe', img='/img/step.webp', alt='A below-knee prosthetic leg with its adjustable socket and shoe foot',
      what='An adjustable socket that follows small daily volume changes, a pylon, and the Snap Shoe: the foot and shoe are one part that clicks onto the leg.',
      parts=[('Liner', 'Pin lock or suction, chosen by the prosthetist'), ('Adjustable socket', 'Carbon or glass frame, flexible panels, dial and cable'),
             ('Pyramid adapter', 'Standard four-hole fitting at the bottom'), ('Pylon', 'Tube that sets the leg length'), ('Snap connector', 'Tapered cone with spring latch and green lock band'),
             ('Snap Shoe', 'Composite keel in a foam midsole, knit upper, swappable outsole')],
      tools=['3D scanner', 'Socket design software', '3D printer for clear check sockets', 'Fiber layup or thermoforming station', 'Alignment jig', 'Parallel bars for fitting'],
      steps=[('Scan', 'A prosthetist scans the residual limb.'), ('Shape', 'The prosthetist rectifies the shape in software.'), ('Check socket', 'Print a clear check socket and try it on.'),
             ('Final socket', 'Build the frame and fit the panels and dial.'), ('Assemble', 'Add the pyramid, pylon and Snap connector.'), ('Align', 'Set the height and angle with the person walking.'), ('Follow up', 'Check skin and fit over the first weeks.')],
      tests=['Structural tests on the full assembly to ISO 10328', 'Pressure mapping and skin checks in fitting', 'Latch never lets go by accident', 'Wear tests on the outsole and knit'],
      rules='Medical device rules apply, and every leg must be fitted by qualified, licensed clinicians. Nothing here is cleared by a regulator yet.',
      more=[('Designs', '/designs/'), ('Fitting', '/fitting/'), ('Legs', '/legs/')]),
]

PRODUCTS['everbuilt.ai'] = [
 dict(id='panel', name='Wall panel', img='/img/panel.webp', alt='A factory-made Everbuilt wall panel',
      what='A complete wall made by machine in the factory from recycled synthetic material: structure, insulation, air seal and finished faces in one panel, with channels for wiring and pipes.',
      parts=[('Structural profiles', 'Recycled synthetic studs and tracks'), ('Insulation core', 'Fills the cavity between profiles'), ('Outer skin', 'Weather face that sheds water'),
             ('Air and water seal', 'Continuous layer, no gaps'), ('Inner face', 'Smooth finished panel, ready to live with'), ('Service channels', 'Pre-made paths for wires and pipes'), ('Seam edges', 'One connector detail for every joint')],
      tools=['Recycling, sorting and pelletizing line', 'Profile and sheet forming machines', 'CNC cutter', 'Panel assembly table with clamps', 'Water spray and air leak test bay'],
      steps=[('Recover', 'Sort and clean used plastics into pellets.'), ('Make', 'Form profiles and sheets.'), ('Cut', 'Cut every piece once, by machine.'),
             ('Frame', 'Join profiles into the panel frame.'), ('Fill and close', 'Add insulation, seal and both faces.'), ('Test', 'Spray, pressure and leak test the panel.')],
      tests=['Water spray and air leak tests', 'Fire tests to building rules', 'Wind and load tests', 'Seam fit after joining and unjoining'],
      rules='Factory-built homes need approval from the building authority where they are set. Nothing here is built or tested to code yet.',
      more=[('Designs', '/designs/'), ('Materials', '/materials/'), ('Factory', '/factory/')]),
 dict(id='module', name='Home module', img='/img/modules.webp', alt='Everbuilt home modules being joined',
      what='A room-sized box built on the factory line, up to highway width, with every system inside. A core module holds the kitchen, bath and systems; room modules join on.',
      parts=[('Floor cassette', 'Structural floor with service space'), ('Wall panels', 'Factory-made, finished both sides'), ('Roof cassette', 'Insulated, sealed roof section'),
             ('Service core', 'Plumbing, electrical, hot water, air'), ('Windows and doors', 'Fitted and sealed in the factory'), ('Seam hatch', 'Access to every joint between modules')],
      tools=['Module line with stations for framing, envelope and interiors', 'Overhead cranes', 'Plumbing and electrical test gear', 'Low trailer and site crane'],
      steps=[('Floor', 'Build the floor cassette.'), ('Walls', 'Set the wall panels.'), ('Roof', 'Add the roof cassette.'), ('Systems', 'Fit plumbing, wiring and air.'),
             ('Finish', 'Finish the inside and close every seam.'), ('Test', 'Test every system in the factory.'), ('Set', 'Truck it to site and join it to the next module.')],
      tests=['Join and unjoin modules ten times: leaks, alignment, time', 'Plumbing pressure and electrical tests', 'Air tightness', 'Transport shake test'],
      rules='Local building permits for each site and licensed trades for plumbing and electrical work.',
      more=[('Homes', '/homes/'), ('Systems', '/systems/'), ('Designs', '/designs/')]),
]

PRODUCTS['sidestreetmakers.com'] = [
 dict(id='chair', name='Lounge chair', img='/img/parts.webp', alt='The lounge chair laid out as separate boards, bolts and cushions',
      what='A low, angled lounge chair built from solid recycled-plastic lumber, bolted together instead of glued, with a thick removable cushion. Repair one board or cushion without replacing the chair.',
      parts=[('Side frames', 'Solid recycled-plastic lumber'), ('Seat slats', 'Replaceable boards'), ('Back boards', 'Low, angled, replaceable'), ('Arms', 'Wide boards, bolted on'),
             ('Hardware', '316 stainless steel bolts and nuts'), ('Cushions', 'Deep seat and back, removable outdoor covers')],
      tools=['Table saw or track saw', 'Router with a round-over bit', 'Drill and drilling jig', 'Wrenches for the stainless hardware', 'Sewing machine for covers'],
      steps=[('Cut', 'Cut every board from flat stock.'), ('Shape', 'Round the edges with a router.'), ('Drill', 'Drill bolt holes with a jig so parts swap.'),
             ('Assemble', 'Bolt the frame, slats and arms together.'), ('Sew', 'Sew the cushion covers.'), ('Test', 'Load, wobble and tip test.')],
      tests=['Static and repeated seat loads', 'Side wobble and tip on uneven floors', 'Edges and exposed hardware', 'Swap one board in minutes'],
      rules='Furniture safety and flammability rules apply where you sell. No load rating until tested.',
      more=[('Designs', '/designs/')]),
 dict(id='bed', name='Low platform bed', img='/img/bed-layers.webp', alt='The layers of the platform bed and mattress',
      what='A low, fixed-height platform bed that goes together with ordinary tools and gets repaired one slat or connector at a time.',
      parts=[('Side rails', 'Solid boards'), ('Head and foot', 'Low panels'), ('Slats', 'Replaceable, held in place'), ('Center rail and legs', 'Support down the middle'),
             ('Connectors', 'Ordinary fasteners, published sizes'), ('Mattress', 'Separate layers, nothing glued')],
      tools=['Saw, drill and router', 'Wrenches and drivers', 'Weights and fixtures for testing'],
      steps=[('Cut', 'Cut rails, panels and slats.'), ('Drill', 'Drill connector holes with a jig.'), ('Assemble', 'Bolt the frame and lay the slats.'),
             ('Load test', 'Test with weights, not sleepers.'), ('Reassemble', 'Take apart and rebuild, then check it still fits tight.')],
      tests=['Repeated edge and center loads', 'Diagonal wobble and slat retention', 'Loosening after reassembly', 'Pinch points and gaps'],
      rules='Bed safety guidance applies; any mattress work is its own safety project.',
      more=[('The bed', '/bed/'), ('Designs', '/designs/')]),
]

PRODUCTS['commonwakemarine.org'] = [
 dict(id='boat', name='Electric day cruiser', img='/img/boat-build.webp', alt='The electric day cruiser hull being built in the workshop',
      what='A low, shaded electric boat with open bench seating under a wide canopy. The motor and water jet sit inside the hull, so the stern stays open for a swim platform.',
      parts=[('Hull', 'Our own design, built for calm water'), ('Deck and benches', 'Open seating for friends and family'), ('Canopy', 'Wide shade over every seat'),
             ('Battery', 'Marine battery in a sealed, vented compartment'), ('Motor and water jet', 'Inside the hull, no outboard'), ('Helm', 'One wheel, one lever'), ('Shore charger', 'Plug in at the dock overnight')],
      tools=['Hull mold or frame jig', 'Composite or aluminum boat-building tools', 'Battery and motor test bench', 'Boat lift or ramp', 'Life jackets and safety gear'],
      steps=[('Design', 'Draw the hull and layout for the water you will use.'), ('Hull', 'Build the hull and deck.'), ('Power', 'Fit the battery, motor and water jet.'),
             ('Helm', 'Wire the helm and charger.'), ('Canopy', 'Add benches, canopy and swim platform.'), ('Water test', 'Test in calm, shallow water before anyone rides.')],
      tests=['Stability and flotation', 'Low-speed handling and docking', 'Battery safety, venting and charging', 'Rain shedding and bilge checks'],
      rules='Boat building and safety standards, vessel registration and inspection apply where you build and sail.',
      more=[('Electric boats', '/electric-boats/')]),
 dict(id='robot', name='Underwater robot', img='/img/hi/rov-workshop.webp', alt='An underwater robot on the workshop bench',
      what='A remote-controlled robot with cameras and bright lights. A thin tether carries power, control and live video to a pilot on the boat above. No one goes down with it.',
      parts=[('Frame', 'Open frame that holds everything'), ('Pressure housing', 'Sealed tube for the electronics'), ('Thrusters', 'Electric, for every direction'),
             ('Cameras and lights', 'Sharp video and bright lights'), ('Tether and reel', 'Power, control and video in one cable'), ('Topside console', 'Pilot screen and controls'), ('Launch crane', 'Small crane on the boat')],
      tools=['Small machine shop', 'Pressure test chamber', 'Electronics bench', 'Test tank or protected water'],
      steps=[('Housing', 'Machine and seal the pressure housing.'), ('Electronics', 'Fit the boards, cameras and lights.'), ('Thrusters', 'Mount and wire the thrusters.'),
             ('Tether', 'Build the tether and reel.'), ('Pressure test', 'Test the housing past its working depth.'), ('Shallow first', 'Dive in shallow water, then go deeper step by step.')],
      tests=['Pressure tests past working depth', 'Leak checks before every dive', 'Control and video over the full tether', 'Safe recovery every time'],
      rules='Marine and electrical safety rules apply; go deeper only after independent experts check each step.',
      more=[('Underwater robots', '/underwater-robots/'), ('Submersible safety', '/submersible-safety/')]),
]

# Roofwell installs solar roofs only (2026-12-03); its build guide belongs with the solar roof work, not here.

PRODUCTS['platewell.ai'] = [
 dict(id='pad', name='The Order Pad', img='/img/orderpad-parts.webp', alt='The parts of the Order Pad laid out',
      what='A rugged handheld the team uses to take orders and talk to the kitchen. It takes no payments. Guests pay on the website.',
      parts=[('Brain', 'Small computer module on our own carrier board'), ('Screen', 'Sunlight-readable touch screen behind toughened glass'), ('Battery', 'Swappable pack plus a small backup cell'),
             ('Radios', 'Wi-Fi and Bluetooth'), ('Camera', 'Reads codes'), ('Sound and touch', 'Speaker, microphone, vibration'), ('Case', 'Two parts, rubber edges, screwed shut'), ('Cradle', 'Charges pads and spare batteries')],
      tools=['Circuit board maker (send the files)', 'Soldering station', '3D printer or molds for the case', 'A computer to flash the software'],
      steps=[('Get the files', 'Board, case and software files.'), ('Make the board', 'Have it made, then add the listed parts.'), ('Make the case', 'Print or mold it and fit the gaskets.'),
             ('Assemble', 'Fit module, screen, battery, camera, speaker.'), ('Load software', 'Flash the open system; it joins your hub.'), ('Test', 'Run the test plan before real orders.')],
      tests=['Drop and splash tests', 'Battery swap without losing the order', 'Orders reach the kitchen every time', 'All-day battery life'],
      rules='Radio and electrical safety rules apply where you use it.',
      more=[('Order Pad', '/order-pad/'), ('Designs', '/designs/')]),
]

PRODUCTS['homegrove.ai'] = [
 dict(id='water', name='Whole-home water filtration', img='/img/designs/water-filtration.webp', alt='Concept of a serviceable whole-home water filter',
      what='A serviceable filter system designed around what local water tests show. It starts as a bench rig that never connects to home plumbing until professionals and an independent lab sign off.',
      parts=[('Water test', 'Utility report or lab test for a private well'), ('Sediment stage', 'Catches grit first'), ('Treatment stage', 'Media matched to the one target you picked'),
             ('Housings', 'Commercially rated wetted parts, easy to open'), ('Valves and bypass', 'Shut off and bypass for service'), ('Gauges', 'Pressure before and after')],
      tools=['Bench frame and test tank', 'Pressure gauges and flow meter', 'Plumbing hand tools', 'Lab testing'],
      steps=[('Test the water', 'Get a current report and pick one measurable target.'), ('Pick the stages', 'Match media to that target only.'), ('Build the rig', 'Assemble a non-potable bench rig.'),
             ('Measure', 'Flow, pressure drop, leaks, filter life.'), ('Review', 'Licensed plumbers and water professionals review it.'), ('Validate', 'An independent lab confirms every claim.')],
      tests=['Flow and pressure drop with clean and loaded media', 'Leaks and shutdown behavior', 'Microbial growth where disinfectant is removed', 'Independent lab checks of every reduction claim'],
      rules='Water treatment claims need independent certification, and installs need a licensed plumber.',
      more=[('Designs', '/designs/')]),
]
