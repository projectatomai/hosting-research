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

E("moon-phases", "Phases of the Moon", "space", "Drag the Moon around the Earth and watch its shape change in the sky.",
  "The Moon doesn't change shape. We just see different amounts of its sunlit half. Drag it around and see why.",
  ["On the left you are looking down on the Earth and Moon from above, with sunlight coming from the left. Half of the Moon is always lit.",
   "On the right is what that looks like from the ground. Sizes and distances are not to scale: the real Moon is 30 Earth widths away."],
  ["Drag the Moon between the Earth and the Sun. That is a New Moon, and it is up during the day.", "Find the two spots where exactly half the face is lit. They are called quarters because the Moon is a quarter of the way around.", "Notice the lit edge always points toward the Sun."],
  [("One cycle of phases", "29.5 days"), ("Distance", "384,400 km on average"), ("Width", "3,475 km")])
E("seasons", "Why We Have Seasons", "space", "Tilt, not distance. Move through the year and watch the daylight change where you live.",
  "Seasons come from the Earth's tilt, not from how close it is to the Sun. Slide through the year and set your own latitude.",
  ["The Earth's axis leans 23.4° and keeps pointing the same way all year. In June the north leans toward the Sun, so it gets longer days and steeper sunlight. In December it leans away.",
   "The gold line marks your latitude. As the Earth spins, you ride along that line through day and night."],
  ["Set the latitude to 0°. The equator gets about 12 hours of daylight all year.", "Go above 67° north in June. The Sun never sets.", "Compare the same day at 45° north and 45° south.", "Earth is actually closest to the Sun in early January."],
  [("Tilt", "23.4°"), ("Longest day in the north", "Around June 21"), ("Shortest day in the north", "Around December 21")])
E("orbits", "How Orbits Work", "space", "Fire a cannonball sideways from a tall mountain. Go fast enough and it never lands.",
  "An orbit is just falling and missing. Fire a cannonball faster and faster until the ground curves away beneath it.",
  ["This is Newton's cannon, a thought experiment from the 1600s. A ball fired sideways falls toward the Earth. Fire it faster and it lands farther away.",
   "At the right speed the ground curves away as fast as the ball falls, and it circles forever. The mountain here is drawn 800 km tall so the ball clears the air."],
  ["Try 4 km/s, then 7 km/s.", "Find the speed that makes a perfect circle.", "Go a bit faster than a circle. The orbit stretches into an oval.", "Push past 10.5 km/s and the ball escapes."],
  [("Space station speed", "7.7 km/s"), ("One lap of the space station", "About 92 minutes"), ("Escape speed at the ground", "11.2 km/s")])
E("scale", "The Scale of Everything", "space", "Zoom from a proton to the whole visible universe, ten times wider at every step.",
  "Slide from the inside of an atom to the edge of the universe we can see. Every step is ten times bigger than the last.",
  ["Each ring is a real thing drawn at its true size compared with the others. The number in the corner is the width of the view as a power of ten, in meters.",
   "From a proton to the observable universe is a jump of about 42 powers of ten. People sit close to the middle."],
  ["Turn on Zoom out by itself and watch the whole trip.", "Find the huge empty gap between an atom and its nucleus.", "Stop at the Sun and look for the Earth."],
  [("Smallest thing shown", "A proton"), ("Largest thing shown", "The observable universe"), ("Powers of ten between them", "About 42")])
E("earth-layers", "Inside the Earth", "earth", "Sink from your feet to the center of the planet through rock, liquid iron and a solid core.",
  "Nobody has ever been deeper than a few kilometers. Slide a probe 6,371 km down to the center and see what it passes through.",
  ["A slice of the Earth from the surface to the center. Temperature and pressure rise all the way down. The figures are best estimates, since nobody can measure them directly.",
   "We know the layers from earthquake waves, which bend and bounce where the rock changes."],
  ["Tap anywhere on the slice to send the probe there.", "Find where solid rock gives way to liquid metal.", "The crust is so thin it barely shows. That is the part we live on."],
  [("Radius", "6,371 km"), ("Center", "About 5,400 °C"), ("Deepest hole drilled", "12.3 km")])
E("tides", "Tides", "earth", "Watch the Moon and Sun pull the oceans into two bulges as the Earth turns beneath them.",
  "The sea rises and falls twice a day because the Moon stretches the oceans. Watch the bulges and the Earth turning through them.",
  ["The Moon's pull is stronger on the near side of the Earth than the far side. That difference stretches the water into two bulges.",
   "The Sun does the same with a little under half the strength. When the two line up the tides are biggest. Real coasts add their own twists, so local tide times differ."],
  ["Watch the graph. Count the high tides in one turn of the Earth.", "Wait for the Moon to line up with the Sun, then for a right angle.", "Switch the Sun off to see the Moon's share alone."],
  [("High tides a day", "Usually 2"), ("Time between them", "About 12 hours 25 minutes"), ("The Sun's pull on the tides", "About 46% of the Moon's")])

E("pendulum", "The Pendulum", "physics", "Swing a weight on a string and find out what sets its rhythm.",
  "Pull the weight back and let go. Then change the string and the planet, and see what changes the beat.",
  ["A weight on a string swings with a steady rhythm. That rhythm kept clocks accurate for three hundred years.",
   "The big number is the swing time from the classic formula, which is exact for small swings. Pull the weight far to the side and the measured time runs a little longer."],
  ["Make the string four times longer. The swing takes twice as long.", "Take it to the Moon.", "Find the length that swings once every two seconds on Earth. Clock makers call it a seconds pendulum."],
  [("Seconds pendulum on Earth", "0.994 m"), ("First pendulum clock", "1656")])
E("waves", "Waves and Interference", "physics", "Two ripples cross and build a pattern of bright bands and calm lines.",
  "Drop two stones in a pond. Where the ripples cross they add up in some places and cancel in others.",
  ["Gold is water pushed up and blue is water pushed down. With two sources, crests and troughs overlap into a fixed pattern.",
   "Sound, light and radio do exactly the same thing. This pattern is how we first learned that light is a wave."],
  ["Drag the sources closer together and count the calm lines.", "Make the wavelength longer.", "Turn off the second source and see plain rings."])
E("doppler", "The Doppler Effect", "physics", "See why a siren drops in pitch as it passes, and what happens faster than sound.",
  "A moving source squashes its waves in front and stretches them behind. Speed it up until it breaks the sound barrier.",
  ["Each ring is a sound wave spreading out from where the source was when it made it. Because the source keeps moving, the rings are not centered on each other.",
   "The same effect on light tells us that distant galaxies are moving away."],
  ["Press Hear it pass.", "Set the speed to exactly 100%. Every wave piles up at the nose.", "Go faster and watch the cone form."],
  [("Speed of sound in air", "About 343 m/s at 20 °C")])
E("projectile", "Throwing Things", "physics", "Launch a ball at any angle and speed, with or without air, on three worlds.",
  "What angle throws farthest? Launch, compare and find out, then add air or go to the Moon.",
  ["Once a ball leaves your hand, gravity is the only thing steering it, and the path is a curve called a parabola.",
   "Air changes that. Drag slows the ball most when it is moving fastest, so real throws fall short and come down steeper than they went up."],
  ["Launch at 30° and 60° with the same speed.", "Turn on Air and look for the best angle again.", "Throw the same ball on the Moon."])
E("gas", "Gas in a Box", "physics", "Heat, squeeze and fill a box of bouncing particles and watch the pressure answer.",
  "Pressure is just particles hitting walls. Change the heat, the space and the number, and watch it respond.",
  ["Every dot is a gas particle flying in a straight line until it hits a wall. The pressure reading is measured from the real hits in this box, so it jitters a little.",
   "The green number is what the gas law predicts. They match."],
  ["Halve the volume.", "Double the temperature in kelvins.", "Cool it right down and watch the particles slow."],
  [("Air particles in a thimble", "About 50 billion billion"), ("Their speed at room temperature", "About 500 m/s")])
E("spectrum", "The Spectrum of Light", "physics", "Slide from gamma rays to radio and see the tiny slice our eyes can use.",
  "Radio, microwaves, heat, color and X-rays are all light. Slide across the whole range.",
  ["One slider covers wavelengths from a trillionth of a meter to a kilometer. The wave on screen stretches as you go, though the real change is far bigger.",
   "Visible light is the thin rainbow strip in the middle."],
  ["Find green light, around 530 nm.", "Find the band your microwave oven and Wi-Fi share.", "See how small the visible strip is."],
  [("Visible light", "About 380 to 750 nm"), ("Speed of light", "299,792 km/s")])
E("refraction", "Bending Light", "physics", "Aim a beam at water, glass or diamond and watch it bend, split and get trapped.",
  "Light changes speed when it enters water or glass, and that makes it bend. Drag the beam and see.",
  ["A beam hits a flat surface. Part of it bounces off and part goes through at a new angle. The brighter line carries more of the light.",
   "Shine from inside and, past a certain angle, nothing gets out at all."],
  ["Compare water with diamond at the same angle.", "Turn on Shine from inside and tilt until the beam is trapped.", "Notice the beam going straight down doesn't bend."],
  [("Light in water", "25% slower"), ("Light in diamond", "59% slower")])
E("color-mixing", "Mixing Color", "physics", "Slide red, green and blue light together, then switch to ink and get the opposite.",
  "Screens mix light. Printers mix ink. They work in opposite ways, and you can try both.",
  ["Three overlapping circles. With light, each one adds brightness, and all three make white. With ink, each one soaks up part of the light, and all three make black.",
   "Your eyes have three kinds of color sensor, which is why three colors are enough."],
  ["Overlap red and green light. Most people are surprised by yellow.", "Switch to ink and make red from magenta and yellow.", "Move the ring over each overlap."])
E("circuit", "A Simple Circuit", "physics", "Turn up the battery or the resistance and watch the current and the bulb respond.",
  "A battery pushes, a resistor holds back, and the current is what gets through. Change both and watch.",
  ["A loop of wire with a battery, a bulb and a resistor. The moving dots stand for the flow of charge.",
   "Real electrons drift far slower than this, about a millimeter a second, but the push travels around the loop almost at once."],
  ["Double the voltage.", "Double the resistance.", "Find two settings that give the same current."],
  [("Law", "Current = voltage ÷ resistance"), ("Power", "Voltage × current")])
E("strings", "Strings and Harmonics", "physics", "Switch on the hidden notes inside one plucked string, and hear them add up.",
  "One string plays many notes at once. Switch them on one by one and watch the shape, and the sound, change.",
  ["A string fixed at both ends can only wobble in whole loops. One loop is the base note. Two loops is twice as fast, three is three times as fast, and so on.",
   "The gold line on top is all the switched-on patterns added together. Real strings also fade over time, which this picture leaves out."],
  ["Turn on Sound, then add the harmonics one at a time.", "Play only the odd ones: 1, 3 and 5. The tone turns hollow, like a clarinet.", "Find the still points on each pattern. A guitarist touches the string there to ring a harmonic."],
  [("Base note here", "110 Hz, the note A"), ("Twice the speed", "One octave higher")])
E("double-pendulum", "The Double Pendulum", "physics", "Two swinging arms, simple rules, wild motion. Start two almost alike and watch them part.",
  "Hang one pendulum from another and the tidy swing turns into chaos. The rules are simple. The motion is not.",
  ["The second set of arms starts a tiny fraction of a degree away from the first. For a while they move together. Then they split and never agree again.",
   "This is what chaos means in physics: not random, but so sensitive to the start that long forecasts fail. Weather works the same way."],
  ["Drag the arms up high and let go.", "Start from a small angle. The motion stays calm and the twins stay together.", "Watch how long the two take to split apart."])

# ---------------------------------------------------------------- machines
E("engine", "The Four-Stroke Engine", "machines", "Suck, squeeze, bang, blow. Watch one cylinder run through all four strokes.",
  "Most car engines make power the same way: four strokes of a piston, over and over. Slow one down and watch each step.",
  ["One cylinder, cut open. The piston rides up and down, two valves open and shut, and a spark sets off the fuel at just the right moment.",
   "A real engine idles at about 800 turns a minute and has several cylinders taking turns. The timing here is simplified: real valves open a little early and close a little late."],
  ["Set the speed to paused and press Next stroke to step through.", "Watch the valves. Only one is ever open, and during two strokes both are shut.", "Count the crank turns for one full cycle. It is two."],
  [("Strokes in a cycle", "4"), ("Crank turns in a cycle", "2"), ("Strokes that make power", "1")])
E("gears", "Gears", "machines", "Change the tooth counts on two gears and trade speed for strength.",
  "Two gears, locked tooth to tooth. Change how many teeth each one has and see what you gain and what you give up.",
  ["Meshed gears must pass the same number of teeth each second. So a gear with twice the teeth turns at half the speed, with twice the twisting force.",
   "A bicycle, a clock and a car gearbox all use this trade. The dot on each gear helps you count the turns."],
  ["Make both gears the same size.", "Set 10 teeth driving 40. That is a strong, slow gear, like first gear in a car.", "Swap them so the big one drives the small one."],
  [("Meshed gears turn", "Opposite ways"), ("Speed ratio", "Teeth of one divided by teeth of the other")])
E("lock", "The Pin Tumbler Lock", "machines", "Lift five pins to the shear line by hand, then see how a key does it at once.",
  "The lock on most front doors is a row of spring-loaded pins. See why only one key shape lets it turn.",
  ["Each pin is cut in two pieces. The lock turns only when every cut lines up with the edge of the plug, called the shear line.",
   "A key is a row of ramps that lifts each pin to its own height. The idea goes back to ancient Egypt, and the modern form dates from the 1860s."],
  ["Tap each pin until its red dot turns green.", "Press Use the right key and look at the shape of its cuts.", "Try a wrong key and find which pins are blocking.", "Press New lock for a fresh set of pin heights."],
  [("Pins in this lock", "5"), ("Heights per pin here", "5"), ("Possible keys here", "3,125")])

# ---------------------------------------------------------------- math
E("unit-circle", "Sine, Cosine and the Circle", "math", "Drag a point around a circle and watch two waves draw themselves.",
  "Sine and cosine are not just buttons on a calculator. They are the height and width of a point going around a circle.",
  ["The circle has a radius of one. The red line is the sine of the angle and the blue line is the cosine.",
   "Every wave in nature, from sound to light to tides, is described with these two curves."],
  ["Find where sine and cosine are equal.", "Stop at 90 degrees. Sine is 1 and cosine is 0.", "Drag along the graph instead of the circle.", "Turn on Spin and watch the two dots chase each other."],
  [("Full turn", "360 degrees, or 2π radians"), ("sin² + cos²", "Always 1")])
E("fourier", "Waves from Circles", "math", "Stack spinning circles and build a square wave out of smooth ones.",
  "Any repeating shape, however sharp, can be made by adding up plain smooth waves. Add circles and watch it happen.",
  ["Each circle is one smooth wave. Stacking them tip to tail adds the waves together.",
   "This is the idea behind the Fourier series. Music files, phone calls and photos are all stored by breaking signals into waves like this.",
   "Look at the corners of the square wave. A small overshoot stays there no matter how many circles you add."],
  ["Start with one circle, then add them one at a time.", "Switch to Triangle. It needs far fewer circles to look right.", "Turn the circles up to 40 on the square wave and look at the corners."],
  [("Idea published by", "Joseph Fourier, 1822")])
E("mandelbrot", "The Mandelbrot Set", "math", "Tap to dive into a shape with endless detail, drawn by one short rule.",
  "One line of arithmetic, repeated, makes the most detailed shape in mathematics. Tap anywhere and fall in.",
  ["For every point on the screen, the page squares a number and adds the point, again and again. If the result stays small forever, the point is painted black.",
   "The colored bands show how quickly the other points escape. Tiny copies of the whole shape hide all along the edge.",
   "The zoom stops at about a trillion times, where ordinary computer arithmetic runs out of digits."],
  ["Tap the edge of the black shape, again and again.", "Jump to Seahorse valley.", "Hunt for a tiny copy of the whole set.", "Press Zoom out to climb back."],
  [("The rule", "z → z² + c"), ("Named after", "Benoit Mandelbrot"), ("First pictures", "1978 to 1980")])
E("pythagoras", "The Pythagorean Theorem", "math", "Stretch a right triangle and watch the squares on its sides always add up.",
  "In every right triangle, the squares on the two short sides add up to the square on the long side. See it, then see why.",
  ["Change the two short sides. The areas of the blue and green squares always add up to the gold one.",
   "The second view is one of the oldest proofs. Four copies of the triangle slide inside a box, and the empty space left over tells the story."],
  ["Set the sides to 3 and 4. The long side comes out as exactly 5.", "Try 5 and 12, or 6 and 8.", "Switch to Proof by sliding and press Slide the triangles."],
  [("Known in Babylon by", "About 1800 BCE"), ("Whole-number example", "3, 4, 5")])
E("galton", "The Bell Curve Machine", "math", "Drop thousands of balls through pegs and watch chance pile up into a bell.",
  "Each ball takes a random path. Together they build the same smooth hill every time.",
  ["At every peg a ball goes left or right. Ending up far to one side needs a long run of the same luck, so it is rare.",
   "This shape shows up in heights, test scores and measurement errors, wherever many small chance effects add together."],
  ["Turn the balls up to 200 a second.", "Tilt the odds to 70% and watch the hill slide over.", "Use just 2 rows, then 16."],
  [("Invented by", "Francis Galton, 1870s"), ("Paths to the middle bin, 10 rows", "252"), ("Paths to an end bin", "1")])
E("sieve", "Finding Prime Numbers", "math", "Run a 2,200-year-old method that sifts the primes out of any list of numbers.",
  "A prime is a number that only 1 and itself divide. Here is the oldest way to find them all.",
  ["Start from 2. Keep it, then cross out all its multiples. Move to the next number left standing and do it again.",
   "Each color shows which prime crossed a number out first. Point at any number to see its prime factors."],
  ["Press One step and follow along by hand.", "Run it on 1 to 900.", "Look for twin primes: pairs just two apart, such as 41 and 43."],
  [("Primes up to 100", "25"), ("Primes up to 900", "154"), ("Method credited to", "Eratosthenes, about 240 BCE")])

# ---------------------------------------------------------------- computing
E("life", "The Game of Life", "computing", "Draw a few cells, press run, and watch a tiny rule grow into moving machines.",
  "Not a game you play. A grid of cells follows one small rule, and things that look alive appear by themselves.",
  ["The grid starts with a glider gun: a machine that fires a new little glider every 30 steps.",
   "Nobody designs what happens next. It all follows from the rule. The edges of this grid wrap around, so shapes leaving one side come back on the other."],
  ["Draw a few cells in the path of the gliders.", "Load Five cells. That small shape churns for more than a thousand steps on an open grid.", "Pick Empty and draw your own shape, then press Run."],
  [("Invented by", "John Conway, 1970"), ("Glider gun found by", "Bill Gosper, 1970")])
E("sorting", "How Computers Sort", "computing", "Race five classic ways to put a shuffled row of bars in order.",
  "Putting things in order is one of the most common jobs a computer does. Some methods are far smarter than others.",
  ["Each bar is a number. Red shows two bars being moved, and white shows two being compared.",
   "Watch the counters. With 200 bars, the simple methods need many thousands of comparisons. The clever ones need a small fraction of that."],
  ["Run Bubble, then Quick, on 100 bars each.", "Push the bars to 200 and compare Insertion with Merge.", "Slow it right down and follow one bar."],
  [("Merge sort invented", "1945"), ("Quick sort invented", "1959")])
E("binary", "Binary Numbers", "computing", "Flip eight switches and see how ones and zeros become numbers, letters and shades.",
  "Computers store everything as ones and zeros. Flip eight switches and see how that can mean anything at all.",
  ["Each switch is worth double the one to its right: 1, 2, 4, 8 and so on. Add up the ones that are on.",
   "The same eight bits can be read as a number, a letter or a brightness. A photo, a song and this page are all long rows of switches like these."],
  ["Make the number 100.", "Turn on Count up and watch the pattern ripple.", "Press Double it and see every bit slide one place left.", "Find the capital letter A. It is 65."],
  [("Values in one byte", "256"), ("Largest value", "255"), ("Capital A", "65, or 01000001")])
E("pathfinding", "Finding the Shortest Route", "computing", "Draw walls between two points and watch a computer hunt for the way through.",
  "How does a map app find your route? Build a maze and watch two classic methods search it.",
  ["Blue squares are places the search has looked at. The gold line is the shortest route it found.",
   "The first method is called breadth-first search. The second is called A-star, and it uses a guess of the distance left to steer the search toward the goal."],
  ["Draw a wall with one small gap.", "Box B in completely and see what happens.", "Switch methods and compare how many squares get checked.", "Press Random walls a few times."],
  [("A-star published", "1968"), ("Moves allowed here", "Up, down, left, right")])
E("enigma", "The Enigma Machine", "computing", "Type a message and trace the current through the wheels of a wartime cipher machine.",
  "The Enigma scrambled German military messages in the Second World War. Type a letter and follow the wire.",
  ["This is a working model of the three-wheel Enigma I, using the real wiring of wheels I, II and III and reflector B. The plugboard on the front of the real machine is left out.",
   "A letter can never come out as itself. That small flaw helped the codebreakers in Poland and at Bletchley Park to break it."],
  ["Type the same letter five times and look at the output.", "Press Feed the output back in. Your message returns.", "Change one starting wheel by one click and see the whole output change.", "Try to make any letter come out as itself."],
  [("Wheel orders and positions here", "17,576 starts"), ("With the real plugboard", "About 159 million million million settings")])
E("morse", "Morse Code", "computing", "Type a message, see it turn into dots and dashes, and hear it sent.",
  "Before phones, messages crossed the world as short and long beeps. Type something and hear how it sounded.",
  ["Every letter is a pattern of dots and dashes. Gaps matter too: a short gap between letters and a longer one between words.",
   "This is International Morse code. SOS was chosen as the distress call because its pattern is easy to send and hard to mistake."],
  ["Play SOS and learn its rhythm.", "Type your name.", "Slow it to 5 words a minute and try to read it by ear."],
  [("First telegraph message in Morse", "1844"), ("Most common letter, E", "One dot")])

# ---------------------------------------------------------------- life
E("heart", "How the Heart Pumps", "life", "Follow blood around the body's double loop and set the pace of the beat.",
  "Your heart is two pumps in one. Follow the blood out to the lungs, back, and around the whole body.",
  ["Blue dots are blood that has given up its oxygen. Red dots have just picked up more in the lungs.",
   "The sides are labeled the way doctors do it, as if you were facing the person. The green line is the kind of trace a heart monitor draws."],
  ["Set a resting pace, about 60 to 70.", "Push it to 180, a hard sprint.", "Turn on Sound and listen for the two-part beat.", "Follow one dot all the way around."],
  [("Chambers", "4"), ("Beats in a day at 70 a minute", "About 100,000"), ("Blood in an adult", "About 5 liters")])
E("dna", "Reading DNA", "life", "Change one letter of a real human gene and see what it does to the protein.",
  "DNA is a message written in four letters. Change one and watch the meaning change.",
  ["The letters are the first 30 of a real human gene, HBB. The cell reads them three at a time, and each triplet names an amino acid, a building block of a protein.",
   "The short names are standard: Glu is glutamic acid, Val is valine, and so on. The helix is a simple drawing and not to scale."],
  ["Press Make the sickle cell change and find the one letter that moved.", "Change the last letter of a triplet. Often nothing happens.", "Try to make a Stop signal."],
  [("Letters in the DNA alphabet", "4"), ("Letters in human DNA", "About 3 billion"), ("Triplets that mean Stop", "3")])
