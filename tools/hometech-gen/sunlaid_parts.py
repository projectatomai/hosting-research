"""Solar SHINGLE (Sunlaid never does panels, Brad 2026-12-02 20:00; carport kept) and home battery designs, moved from Swapwell to Sunlaid (sunlaid.com) on 2026-12-02 (Brad: Swapwell keeps pool and other home tech;
solar panels and whole-house batteries belong to our solar company, Sunlaid).
Sunlaid is served from the Mac mirror (/Volumes/Expand/Projects/Atom/site-mirrors/sunlaid), so this file only EXPORTS ready HTML fragments and images:
  python3 tools/hometech-gen/sunlaid_parts.py OUT_DIR
run `python3 sunlaid_parts.py gen` first to make missing images. Export writes OUT_DIR/solar.html (the solar shingle page, serve at /our-shingle/), OUT_DIR/battery.html (page bodies, own <style>), OUT_DIR/research.json and OUT_DIR/img/*.webp. Open designs (CC0)."""
import os, sys, json, shutil, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
_src = open(os.path.join(HERE, "build.py")).read().split("# ---------- diagrams")[0]
_ns = {}; exec(_src, _ns)
STATUS, table, TECH_CSS, gal, sources, OPEN_NOTE = (_ns[k] for k in ("STATUS", "table", "TECH_CSS", "gal", "sources", "OPEN_NOTE"))

SHINGLE_SVG = """<div class="diagram"><svg viewBox="0 0 960 430" role="img" aria-labelledby="shT"><title id="shT">Side view of our solar shingle roof: overlapping glass shingles on a vented batten, with the power unit off the roof</title>
<g fill="none" stroke="currentColor" stroke-width="2">
<path d="M60 360L560 110"/>
<path d="M90 330l150-75 10 14-150 75z" fill="var(--soft)"/><path d="M190 280l150-75 10 14-150 75z" fill="var(--soft)"/><path d="M290 230l150-75 10 14-150 75z" fill="var(--soft)"/><path d="M390 180l150-75 10 14-150 75z" fill="var(--soft)"/>
<path d="M75 372L575 122" stroke-dasharray="6 5"/>
<rect x="640" y="300" width="90" height="70" rx="10" fill="var(--a)" stroke="none"/>
<path d="M150 330 C 300 400, 500 380, 640 335" stroke="var(--a)" stroke-width="3"/></g>
<g stroke="currentColor" stroke-width="1.2"><path d="M470 150h130"/><path d="M330 247h270"/><path d="M200 340h0"/><path d="M560 128h40"/></g>
<text x="610" y="120">Ridge vent</text><text class="m" x="610" y="138">hot air leaves at the top</text>
<text x="610" y="156">Glass solar shingles</text><text class="m" x="610" y="174">overlap like tiles, clip to battens</text>
<text x="610" y="243">Vented batten gap</text><text class="m" x="610" y="261">air flows under every row to cool the cells</text>
<text x="745" y="325">Power unit</text><text class="m" x="745" y="343">in the garage, not on the roof</text><text class="m" x="745" y="361">swaps on the ground</text>
<text x="60" y="410" class="m">Waterproof underlayment and roof deck stay below, like any tile roof</text>
</svg></div>"""

BATTERY_SVG = """<div class="diagram"><svg viewBox="0 0 960 440" role="img" aria-labelledby="btT"><title id="btT">Front view of our home battery stack and what each part does</title>
<g fill="none" stroke="currentColor" stroke-width="2">
<rect x="160" y="30" width="240" height="70" rx="14" fill="var(--soft)"/>
<rect x="160" y="112" width="240" height="56" rx="12"/><rect x="160" y="176" width="240" height="56" rx="12"/><rect x="160" y="240" width="240" height="56" rx="12"/><rect x="160" y="304" width="240" height="56" rx="12"/>
<rect x="140" y="372" width="280" height="16" rx="6"/></g>
<g fill="var(--a)"><rect x="380" y="122" width="6" height="36" rx="3"/><rect x="380" y="186" width="6" height="36" rx="3"/><rect x="380" y="250" width="6" height="36" rx="3"/><rect x="380" y="314" width="6" height="36" rx="3"/></g>
<g stroke="currentColor" stroke-width="1.2" fill="none"><path d="M400 65h120"/><path d="M400 140h120"/><path d="M400 268h120"/><path d="M420 380h100"/><path d="M160 204H80v120"/></g>
<text x="530" y="60">Inverter and hub unit</text><text class="m" x="530" y="80">its own module, swaps separately</text>
<text x="530" y="135">Battery module</text><text class="m" x="530" y="155">LFP cells, own safety board and fuse</text><text class="m" x="530" y="173">two handles, one person can lift it</text>
<text x="530" y="263">Add or remove modules</text><text class="m" x="530" y="283">grow from a small stack to a large one</text>
<text x="530" y="377">Wall bracket</text><text class="m" x="530" y="397">mounts high, above flood level</text>
<text x="20" y="345">Fan cartridge</text><text class="m" x="20" y="363">slides out the side</text>
</svg></div>"""

SRC_SOLAR = [
 ("Observations and Lessons Learned From Installing Residential Roofing-Integrated Photovoltaics", "National Renewable Energy Laboratory", "https://research-hub.nrel.gov/en/publications/observations-and-lessons-learned-from-installing-residential-roof/",
  "Field notes from real solar roof installs: where crews lost time, where details went wrong and what designs made the job easier. It is why our shingle clips on with one motion and plugs in with one connector."),
 ("Summary: Challenges and Opportunities for Building-Integrated Photovoltaics", "U.S. Department of Energy, Solar Energy Technologies Office", "https://www.energy.gov/eere/solar/summary-challenges-and-opportunities-building-integrated-photovoltaics-rfi",
  "What builders, roofers and makers told the Energy Department holds solar roofs back: cost, installer training, repairs, codes and how roofers and electricians share the job."),
 ("Building-Integrated Photovoltaics market research", "U.S. Department of Energy (SBIR)", "https://sc.osti.gov/-/media/sbir/pdf/Market-Research/SETO---Building-Integrated-Photovoltaics-July-2021-Public.pdf",
  "A plain overview of solar roofing products, who makes them and why so few homes have them yet. It shows the gap a repairable, open solar shingle can fill."),
 ("UL 7103: the standard for building-integrated photovoltaic roof coverings", "UL Solutions", "https://www.ul.com/markets/solar-energy-services/solar-certification/ul-7103-the-new-standard-for-building-integrated-photovoltaics/",
  "The safety standard written for products that are both a roof and a solar generator. It tests them as roofing (fire, wind, water) and as electrical equipment. Our shingle is designed to pass it."),
 ("Equilibrium thermal characteristics of a building integrated photovoltaic tiled roof", "University of Strathclyde (Solar Energy journal)", "https://strathprints.strath.ac.uk/id/eprint/14751",
  "Measured how hot solar roof tiles get, and how much the air gap under them matters. Hotter cells make less power, which is why every row of our shingles sits on a vented batten."),
 ("Performance assessment of a BIPV roofing tile in outdoor testing", "IEEE Photovoltaic Specialists Conference", "https://ieeexplore.ieee.org/document/8521509",
  "An outdoor test of a solar roof tile over time, comparing its real output and temperature with a standard module. Useful for honest power targets."),
 ("Florida Building Code test protocols for High-Velocity Hurricane Zones", "Florida Building Commission", "https://www.floridabuilding.org/fbc/thecode/2026_Code_Development/Analysis_Code_Changes/Analysis_of_Changes_9th_Edition-2026-FBC-Test_Protocols_HVHZ.pdf",
  "The wind, rain and impact tests a roof covering must pass in Florida's strongest hurricane zones. Our shingle and its clips are designed to these tests from the start."),
 ("Photovoltaic Degradation Rates - An Analytical Review", "D. Jordan and S. Kurtz, National Renewable Energy Laboratory", "https://research-hub.nrel.gov/en/publications/photovoltaic-degradation-rates-an-analytical-review-2/",
  "Nearly 2,000 measured aging rates show silicon solar cells usually lose a little over half a percent of output a year. A glass roof should outlast its electronics, so we moved the electronics off the roof."),
]

SRC_BATTERY = [
 ("Residential energy storage system regulations", "National Fire Protection Association", "https://nfpa.org/news-blogs-and-articles/blogs/2021/10/01/residential-energy-storage-system-regulations",
  "NFPA explains the home battery rules in NFPA 855 and the residential codes: where a battery may go, how big it may be and what safety testing it needs."),
 ("Energy storage siting and battery safety", "Pacific Northwest National Laboratory", "https://www.pnnl.gov/sites/default/files/media/file/EED_4059_FLYER_EnergyStorageSiting_battery_safety_final_web.pdf",
  "A plain overview of how battery systems are tested and sited safely, including thermal runaway testing such as UL 9540A."),
 ("Residential solar plus storage in long power outages", "Lawrence Berkeley National Laboratory", "https://emp.lbl.gov/news/study-provides-first-its-kind-nationwide",
  "A nationwide study of how well home solar with a battery keeps essential loads running during real outages. Small batteries cover essentials; solar recharging stretches them for days."),
 ("A new paradigm for battery recycling (ReCell)", "Argonne National Laboratory", "https://www.anl.gov/article/a-new-paradigm-for-battery-recycling",
  "Argonne's ReCell center works on recovering battery materials directly, so old cells become new ones with less energy and waste. Our bolted, unglued modules are built to make that easier."),
 ("Removability and replaceability of batteries (guidance)", "European Commission, EUR-Lex", "https://eur-lex.europa.eu/eli/C/2025/214/oj/eng",
  "Europe now requires many batteries to be removable and replaceable with ordinary tools. We follow the same idea for every module in our home battery."),
 ("SunSpec Modbus", "SunSpec Alliance", "https://sunspec.org/sunspec-modbus/",
  "An open, free standard for how inverters and batteries share data. Our hub speaks it, so our hardware works with other brands and never needs our cloud."),
]

GROUPS = [('Solar roof shingles: building-integrated solar roofing',
  [(a, b, '', c, d) for a, b, c, d in SRC_SOLAR[:7]]),
 ('Solar cells: how long cells last and how fast they wear out',
  [('Photovoltaic Degradation Rates - An Analytical Review',
    'D. Jordan and S. Kurtz, National Renewable Energy Laboratory (Progress in Photovoltaics)',
    '2013',
    'https://research-hub.nrel.gov/en/publications/photovoltaic-degradation-rates-an-analytical-review-2/',
    'Pulls together nearly 2,000 measured degradation rates from around the world and finds silicon modules typically lose a little over half a percent of output per year, with hot climates often '
    'worse. It is the standard yardstick a long-life, repairable module will be judged against.'),
   ('PV Fleet Performance Data Initiative: Final Technical Report',
    'National Renewable Energy Laboratory',
    '',
    'https://research-hub.nrel.gov/en/publications/pv-fleet-performance-data-initiative-final-technical-report-ftr/',
    'Analyzes output data from a large number of real U.S. systems to measure how fast whole systems lose performance, not just modules. Shows that system-level losses (including electronics and '
    'outages) matter as much as slow module wear, which supports designing parts that can be swapped.'),
   ('PV Lifetime Project - 2025 NLR Annual Report',
    'National Renewable Energy Laboratory',
    '2025',
    'https://research-hub.nrel.gov/en/publications/pv-lifetime-project-2025-nlr-annual-report/',
    'A long-running study that installs current commercial modules at several U.S. sites and tracks them closely year after year. Useful as an independent check on how newer module types actually age '
    'in the field, including early losses that lab tests can miss.'),
   ('How Extreme Weather and System Aging Affect the US Photovoltaic Fleet',
    'National Renewable Energy Laboratory',
    '2024',
    'https://www.nrel.gov/news/program/2024/how-extreme-weather-and-system-aging-affect-the-us-photovoltaic-fleet',
    'Summarizes fleet data showing that storms, hail and simple aging of equipment cause measurable performance losses across many systems. Reinforces that designs which make damaged parts easy to '
    'find and replace can protect long-term output.'),
   ('Multi-Pronged Analysis of Degradation Rates of Photovoltaic Modules and Arrays Deployed in Florida',
    'Florida Solar Energy Center / University of Central Florida, with NREL',
    '',
    'https://research-hub.nrel.gov/en/publications/multi-pronged-analysis-of-degradation-rates-of-photovoltaic-modul-2/',
    'Measures how modules and arrays installed in Florida lost power over time using several methods side by side. Shows the hot, humid climate tends to speed up wear, so Florida-style conditions '
    'should be a design target, not an afterthought.')]),
 ('Solar cells and glass: failure modes in modules, including newer n-type cells',
  [('Review of Failures of Photovoltaic Modules',
    'IEA PVPS Task 13',
    '2014',
    'https://iea-pvps.org/key-topics/review-of-failures-of-photovoltaic-modules-final/',
    'A widely used catalog of how modules fail in the field: cell cracks, hot spots, browning, delamination, junction box and diode problems, and more. A good checklist for deciding which failures a '
    'repairable design can address by swapping a part.'),
   ('Degradation and Failure Modes in New Photovoltaic Cell and Module Technologies',
    'IEA PVPS Task 13',
    '2025',
    'https://iea-pvps.org/key-topics/degradation-failure-modes-new-cell-module-technologies/',
    "Reviews the new problems showing up with today's designs, such as TOPCon and back-contact cells, glass-glass builds, thinner glass and new encapsulants. Directly relevant because many of our "
    'chosen materials are new enough that their long-term weak points are still being learned.'),
   ('UV-Induced Degradation in N-Type TOPCon Modules: Exploring Metastability and Recovery Pathways',
    'National Renewable Energy Laboratory',
    '',
    'https://research-hub.nrel.gov/en/publications/uv-induced-degradation-in-n-type-topcon-modules-exploring-metasta/',
    "Studies how sunlight's ultraviolet part can reduce output in TOPCon modules and finds some of the loss can partly reverse under certain conditions, which makes it tricky to measure. A sunny "
    "climate like Florida's makes this an important test item for any TOPCon-based design."),
   ('Long-Term Impact of Light- and Elevated Temperature-Induced Degradation on Photovoltaic Arrays',
    'National Renewable Energy Laboratory',
    '',
    'https://research-hub.nrel.gov/en/publications/long-term-impact-of-light-and-elevated-temperature-induced-degrad-4/',
    'Looks at a slow power loss (LeTID) that shows up when cells run hot in sunlight, seen mainly in older p-type cell designs. Helps explain why n-type cells are attractive, while reminding us to '
    'verify that our cells are actually resistant.'),
   ('The Impact of Cracks on the Performance of Photovoltaic Modules',
    'University of Huddersfield (White Rose eprints)',
    '',
    'https://eprints.whiterose.ac.uk/id/document/2341477',
    'Tests modules with cracked cells and finds that many small cracks cause only modest power loss at first, but some crack types can grow and create hot spots. Supports careful handling and stiff '
    'framing, and suggests cracked-cell modules may still be useful in second-life markets.'),
   ('Comparison of the Modes and Mechanisms of Degradation of Experimental C-Si PV Modules with Various Encapsulants',
    'Florida Solar Energy Center / University of Central Florida',
    '',
    'https://stars.library.ucf.edu/fsec/131',
    'Compares test modules built with different encapsulant materials and the different ways each one ages. Relevant to choosing a thermoplastic encapsulant that must both protect cells for decades '
    'in heat and humidity and later release cleanly for recycling.')]),
 ('Solar cells and glass: glass-on-glass build and two-sided (bifacial) modules',
  [('Glass/Glass Photovoltaic Module Reliability and Degradation: A Review',
    'Sandia National Laboratories and partners (Journal of Physics D)',
    '2021',
    'https://www.osti.gov/pages/biblio/1810721',
    'Reviews field and lab evidence on modules with glass on both sides. Finds they often hold up well against moisture and backsheet cracking, but have their own risks such as glass breakage and '
    'trapped moisture at the edges, which a gasketed, serviceable frame needs to manage.'),
   ('Potential Induced Degradation in c-Si Glass-Glass Modules After Extended Damp Heat Stress',
    'U.S. DOE national laboratory researchers (OSTI)',
    '',
    'https://www.osti.gov/biblio/2007050',
    'Shows that glass-glass modules can still suffer voltage-driven power loss (PID), especially after long exposure to heat and humidity. Means the choice of encapsulant and system voltage still '
    'matters even with a glass back.'),
   ('Evaluation of Bifacial Module Technologies with Combined-Accelerated Stress Testing',
    'National Renewable Energy Laboratory',
    '',
    'https://research-hub.nrel.gov/en/publications/evaluation-of-bifacial-module-technologies-with-combined-accelera-2/',
    'Puts two-sided modules through a test that applies heat, humidity, light and mechanical stress at the same time, which can reveal failures that one-at-a-time tests miss. A useful model for how '
    'to test a new module design before it goes on homes.'),
   ('Analysis of the Impact of Installation Parameters and System Size on Bifacial Gain and Energy Yield of PV Systems',
    'National Renewable Energy Laboratory',
    '',
    'https://research-hub.nrel.gov/en/publications/analysis-of-the-impact-of-installation-parameters-and-system-size/',
    'Models how much extra energy a two-sided module gets from light hitting its back, depending on height, tilt, ground color and array size. Suggests the bonus is real but often small for modules '
    'mounted close to a roof, so we should not oversell it for residential use.')]),
 ('Solar cells and glass: junction boxes, bypass diodes, micro-inverters and rapid shutdown',
  [('Failure Analysis of Field-Failed Bypass Diodes',
    'U.S. DOE national laboratory researchers (OSTI)',
    '',
    'https://www.osti.gov/biblio/1660048',
    'Examines bypass diodes that failed in real systems and traces causes such as heat and electrical surges. Supports putting diodes in a junction box that can be opened and serviced instead of '
    'sealed in potting compound.'),
   ('Accelerated Testing of Module-Level Power Electronics for Long-Term Reliability',
    'Sandia National Laboratories and partners (IEEE Journal of Photovoltaics)',
    '',
    'https://www.osti.gov/biblio/1333376',
    'Puts micro-inverters and similar module-mounted electronics through heat, humidity and power cycling to see how they wear out. Shows that electronics on the back of a module face harsh conditions '
    'and are likely to fail before the module does, which favors a snap-in, replaceable unit.'),
   ('Impact of Distributed Power Electronics on the Lifetime and Reliability of PV Systems',
    'National Renewable Energy Laboratory',
    '',
    'https://research-hub.nrel.gov/en/publications/impact-of-distributed-power-electronics-on-the-lifetime-and-relia-2/',
    'Looks at how adding electronics to every module changes how often a system needs service. More parts can mean more failures, but each failure affects only one module; the balance depends on how '
    'easy replacement is.'),
   ('NEC Rapid Shutdown Requirements and UL 3741',
    'IAEI Magazine (International Association of Electrical Inspectors)',
    '',
    'https://iaeimagazine.org/electrical-fundamentals/nec-rapid-shutdown-requirements-and-ul-3741/',
    'Explains what the electrical code (NEC 690.12) requires for quickly lowering voltage on rooftop arrays to protect firefighters, and how the UL 3741 listing offers another way to comply. Any '
    'module-mounted power unit must meet these rules to be installed on U.S. homes.'),
   ('Rapid Shutdown of PV Systems',
    'IAEI Magazine',
    '2015',
    'https://iaeimagazine.org/2015/januaryfebruary-2015/rapid-shutdown-of-pv-systems/',
    "Background on why rapid shutdown was added to the electrical code and the safety problem it solves. Helpful context for explaining our design's built-in shutdown to inspectors and "
    'installers.')]),
 ('Solar cells and glass: storms, hail and safety standards',
  [('PV Survivability from Hurricanes: Lessons Learned',
    'National Renewable Energy Laboratory',
    '',
    'https://nrel.gov/state-local-tribal/blog/posts/pv-survivability-from-hurricanes-lessons-learned.html',
    'Draws lessons from systems hit by major Caribbean hurricanes: many failures started at clamps, bolts and racking rather than the modules themselves. Points to strong, well-fastened frames and '
    'hardware as key for Florida homes.'),
   ('Hail Damage Mitigation for PV Systems',
    'U.S. DOE Federal Energy Management Program',
    '',
    'https://www.energy.gov/cmei/femp/hail-damage-mitigation-pv-systems',
    'Gives practical guidance on reducing hail damage, such as stronger glass choices and tilting modules when hail is coming. Useful when deciding glass thickness, since thinner glass-glass modules '
    'may be more fragile.'),
   ('Terrestrial Photovoltaic (PV) Modules - Design Qualification and Type Approval - Part 1: Test Requirements (IEC 61215-1:2021)',
    'European Commission Joint Research Centre (standards summary)',
    '2021',
    'https://ses.jrc.ec.europa.eu/eirie/en/standard-regulations/terrestrial-photovoltaic-pv-modules-design-qualification-and-type-approval-3',
    'Describes the main international test series a module must pass, including heat and humidity, temperature cycling, mechanical load and hail impact. Passing it is a minimum bar, not proof of a '
    'long life, so extra testing beyond it is wise.'),
   ('Photovoltaic (PV) Module Safety Qualification',
    'European Commission Joint Research Centre (standards summary)',
    '',
    'https://ses.jrc.ec.europa.eu/eirie/en/standard-regulations/photovoltaic-pv-module-safety-qualification',
    'Summarizes IEC 61730, the safety standard covering electric shock, fire and mechanical hazards; UL 61730 is the matching U.S. version. A design with removable parts must show it stays safe '
    'after repeated opening and reassembly.'),
   ('The Dawn of New PV Safety Requirements',
    'UL (white paper)',
    '2017',
    'https://code-authorities.ul.com/wp-content/uploads/sites/40/2017/05/CS10111_IEC_Solar-WP-Web_5-30.pdf',
    'Explains the U.S. move from the older UL 1703 safety standard to UL 61730, which lines up with international rules. Useful for planning certification of a new module sold in the U.S.')]),
 ('Solar cells and glass: end of life: recycling, reuse, second life and design for repair',
  [('End-of-Life Management: Solar Photovoltaic Panels',
    'IRENA and IEA PVPS Task 12',
    '2016',
    'https://iea-pvps.org/key-topics/irena-iea-pvps-end-of-life-solar-pv-modules-2016/',
    'The first major global estimate of how much module waste will build up in coming decades and what materials could be recovered. Makes the case that planning for end of life early, at the design '
    'stage, matters.'),
   ('Research and Development Priorities for Silicon Photovoltaic Module Recycling to Support a Circular Economy',
    'G. Heath et al., NREL and partners (Nature Energy)',
    '2020',
    'https://link.springer.com/article/10.1038/s41560-020-0645-2',
    'Finds that most recycling today recovers mainly glass and aluminum, while the most valuable materials like silver and high-purity silicon are often lost. Recommends designing modules that come '
    'apart more easily, which is exactly the goal of a heat-releasable encapsulant.'),
   ('End-of-Life Solar Panels: Regulations and Management / Universal Waste Rulemaking',
    'U.S. Environmental Protection Agency',
    '',
    'https://epa.gov/hw/improving-recycling-and-management-renewable-energy-wastes-universal-waste-regulations-solar',
    "Describes how U.S. rules treat old modules and EPA's work toward handling them under simpler universal waste rules. Avoiding lead and other hazardous materials can make old modules easier and "
    'safer to collect and recycle.'),
   ('Solar Energy Technologies Office Photovoltaics End-of-Life Action Plan',
    'U.S. Department of Energy',
    '2022',
    'https://www.energy.gov/sites/default/files/2023-10/SETO-PV-End-of-Life-Action-Plan-1.pdf',
    "Lays out DOE's plan to make reuse and recycling of modules safe, low-impact and common in the U.S. Signals government support for the kind of repairable, recyclable design we are pursuing."),
   ('Performance of Second-Life PV Modules',
    'IEA PVPS Task 13',
    '2026',
    'https://iea-pvps.org/key-topics/t13-performance-2nd-life-modules-2026/',
    'Looks at how used modules perform when reinstalled and calls for clear test methods so buyers can trust second-life modules. Supports building in easy testing and repair so modules can move into '
    'reuse rather than straight to recycling.'),
   ('PV Design for Recycling Guidelines (Executive Summary)',
    'IEA PVPS Task 12',
    '2021',
    'https://iea-pvps.org/wp-content/uploads/2021/10/T12_2021_PV-Design-for-Recycling-Guidelines_Executive_summary.pdf',
    'Gives design rules that make modules easier to recycle, such as avoiding hazardous materials and using layers that separate cleanly. A useful checklist to compare our material choices against.'),
   ('A Circular Economy for Solar Photovoltaic System Materials: Drivers, Barriers, Enablers, and U.S. Policy Considerations',
    'National Renewable Energy Laboratory',
    '2021',
    'https://research-hub.nrel.gov/en/publications/a-circular-economy-for-solar-photovoltaic-system-materials-driver/',
    'Maps what helps and what blocks repair, reuse and recycling of solar equipment in the U.S., including lack of standards and markets for used modules. Helpful for understanding the business and '
    'policy hurdles a repairable module will face.'),
   ('Balancing Repairability and Technical Requirements',
    'Delft University of Technology (student thesis)',
    '',
    'https://repository.tudelft.nl/record/uuid:733d1f88-d99f-4fd2-89e0-14daa6c0fc47',
    'Explores how to make a module repairable while still meeting strength, sealing and safety needs. Shows the trade-offs are real: every opening for repair is also a possible path for moisture, so '
    'seals and gaskets must be designed carefully.'),
   ('An Application of Solvent and Thermal Treatment to Recover Materials from Photovoltaic Module Encapsulated with Polyolefin Elastomer',
    'Peer-reviewed article (PubMed Central)',
    '',
    'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12301525/',
    'Tests ways to separate glass, cells and metals from modules sealed with POE encapsulant using heat and solvents. Relevant because it shows POE-sealed modules can be taken apart, though the '
    'process still needs work to be clean and simple.'),
   ('PFAS and Solar',
    'Penn State Extension',
    '',
    'https://extension.psu.edu/pfas-and-solar',
    'Explains where fluorinated chemicals show up in solar modules, mainly in some backsheets, and what is known about risks. Supports the choice of a glass back with no fluoropolymer layer, while '
    'noting that evidence of leaching from intact modules is limited.')]),
 ('Solar cells and glass: silver, copper, lead-free solder, supply chain and U.S. manufacturing',
  [('Design Considerations for Multi-Terawatt Scale Manufacturing of Existing and Future Photovoltaic Technologies: Challenges and Opportunities Related to Silver, Indium and Bismuth Consumption',
    'Y. Zhang, M. Kim, B. Hallam et al., UNSW (Energy & Environmental Science)',
    '2021',
    'https://pubs.rsc.org/en/content/articlelanding/2021/ee/d1ee01814k',
    "Calculates that if solar grows as hoped, cells using today's amounts of silver could use a large share of world silver supply. Argues strongly for cutting silver or switching to copper, which "
    'backs our reduced-silver design choice.'),
   ('Copper Replaces Silver: TOPCon Solar Cells with Electroplated Metallization Achieve Peak Efficiency of 24 Percent',
    'Fraunhofer ISE',
    '2022',
    'https://www.ise.fraunhofer.de/en/press-media/news/2022/topcon-solar-cells-with-electroplated-metallization-achieve-peak-efficiency-24-percent.html',
    'Reports TOPCon cells made with plated copper contacts instead of silver that reached efficiency close to standard cells. Shows copper is technically workable, though long-term field reliability '
    'of copper contacts still needs proof.'),
   ('Silver Consumption in TOPCon Solar Cells Reduced by Factor Ten',
    'Fraunhofer ISE',
    '2026',
    'https://www.ise.fraunhofer.de/en/press-media/news/2026/silver-consumption-in-topcon-solar-cells-reduced-by-factor-ten.html',
    'Announces a lab method that cuts silver use in TOPCon cells to about a tenth of usual levels. Promising for supply risk, but it is a research result, not yet proven in mass production.'),
   ('Durability of Pb-Free Solder Between Copper Interconnect and Silicon in Photovoltaic Cells',
    'CALCE, University of Maryland (Progress in Photovoltaics)',
    '2010',
    'https://web.calce.umd.edu/articles/abstracts/2010/Durability_Pb-free_Solder_Copper_Silicon_Photovoltaic_abstract.html',
    'Studies how lead-free solder joints in modules hold up under repeated heating and cooling. Finds lead-free joints can be durable but behave differently than leaded ones, so they must be tested '
    'for the specific design and climate.'),
   ('Solar Photovoltaics: Supply Chain Deep Dive Assessment',
    'U.S. Department of Energy',
    '2022',
    'https://www.energy.gov/sites/default/files/2022-02/Solar Energy Supply Chain Report - Final.pdf',
    'Reviews each step of making modules, from polysilicon to finished modules, and finds the U.S. relies heavily on overseas supply for most steps. Important context for any plan to build modules in '
    'the U.S.'),
   ('Annual Supply Chain for Photovoltaics (ASC-PV) in the United States: 2024 in Review',
    'National Renewable Energy Laboratory (OSTI)',
    '2025',
    'https://www.osti.gov/biblio/3022260',
    'Tracks how U.S. solar manufacturing grew in 2024, showing module assembly expanded much faster than domestic cell and wafer making. Means a U.S.-built module may still depend on imported cells '
    'for some time.')]),
 ('Home battery: battery chemistry, aging and heat',
  [('Degradation of Commercial Lithium-Ion Cells as a Function of Chemistry and Cycling Conditions',
    'Preger et al., Sandia National Laboratories, Journal of The Electrochemical Society',
    '2020',
    'https://www.osti.gov/pages/biblio/1650174',
    'A multi-year test of LFP, NMC and NCA cells under different temperatures, depths of discharge and charge rates. LFP cells lasted the longest, and all chemistries wore out faster in heat and '
    'with deep cycling. This backs LFP as the right choice for a long-life home battery and shows why cooling and gentle cycling limits matter.'),
   ('Thermal runaway experiments on consumer Li-ion batteries with metal-oxide and olivin-type cathodes',
    'Golubkov et al., RSC Advances',
    '2014',
    'https://pubs.rsc.org/en/content/articlelanding/2014/ra/c3ra45748f',
    'Cells were heated until they failed. The LFP cells reached runaway at higher temperatures, peaked at much lower temperatures and gave off less gas than the nickel-based cells. This is a key '
    'reason LFP is the safer chemistry for a battery that sits inside or on the wall of a home.'),
   ('Analysis and modeling of calendar aging of a commercial LiFePO4/graphite cell',
    'Naumann et al., Technical University of Munich, Journal of Energy Storage',
    '2018',
    'https://portal.fis.tum.de/en/publications/analysis-and-modeling-of-calendar-aging-of-a-commercial-lifeposub/',
    'LFP cells were stored for long periods at different temperatures and charge levels. Capacity loss while sitting idle rose clearly with temperature and with a high state of charge. For a battery '
    'in a hot Florida garage, keeping cells cool and not parking them at 100 percent for weeks helps them last longer.'),
   ('U.S. DOE Energy Storage Handbook',
    'Sandia National Laboratories for the DOE Office of Electricity',
    '2020',
    'https://www.sandia.gov/ess/publications/eshb',
    'A free reference book covering battery chemistries, battery and energy management systems, safety, codes and grid uses. It is a solid base for design choices such as per-module monitoring and '
    'protection.')]),
 ('Home battery: fire safety, testing and home installation rules',
  [('UL 9540A Test Method',
    'UL Solutions',
    '',
    'https://www.ul.com/services/ul-9540a-test-method',
    'UL 9540A is the test that shows whether a fire in one cell spreads to the next cell, the next module and the whole unit, and what gases come out. Fire codes lean on its results to decide '
    'spacing and installation limits, so a modular design should be tested at cell, module and unit level early.'),
   ('UL 9540A: Test Method for Evaluating Thermal Runaway Fire Propagation in BESS',
    'Barowy, UL, presentation at Sandia',
    '2019',
    'https://www.sandia.gov/app/uploads/sites/163/2022/02/3c_Barowy_UL9540A_Sandia_Mar2019.pdf',
    'Walks through how the UL 9540A test works and what each level of the test measures. Useful for planning how a stack of small modules, each with its own fuse and BMS, could show that a single '
    'failing module does not take down its neighbors.'),
   ('Passive mitigation of cascading propagation in multi-cell lithium ion batteries',
    'Sandia National Laboratories',
    '',
    'https://sandia.gov/research/publications/details/passive-mitigation-of-cascading-propagation-in-multi-cell-lithium-ion-batte-2020-01-07',
    'Sandia tested how spacing and heat barriers between cells affect whether a failure spreads through a pack. Simple passive design choices can slow or stop the chain reaction. This supports '
    'building gaps and barriers into the bolted cell carriers from the start.'),
   ('Residential Energy Storage System Regulations',
    'National Fire Protection Association (NFPA)',
    '2021',
    'https://nfpa.org/news-blogs-and-articles/blogs/2021/10/01/residential-energy-storage-system-regulations',
    'Explains how NFPA 855 and the model codes treat batteries in homes, including where they may go, how much energy is allowed and the need for listed equipment. It is a plain starting point for '
    'knowing what installers and inspectors will check.'),
   ('ESS Separation and Maximum Quantities: 2021 Residential Requirements',
    'UL Code Authorities',
    '2021',
    'https://code-authorities.ul.com/wp-content/uploads/sites/46/2021/08/ESS-Separation-Max-Quantities-2021-Residential-Requirements-002_TLrev_08272021-002.pdf',
    'Summarizes the energy limits per unit and per location (garage, utility room, outdoors) and spacing rules for home batteries in the 2021 codes. A stack of small modules has to be sized and '
    'grouped to stay inside these limits.'),
   ('Design and Installation of Electrical Energy Storage Systems Code Compliance Brief',
    'Pacific Northwest National Laboratory, Building America Solution Center',
    '',
    'https://basc.pnnl.gov/code-compliance/design-and-installation-electrical-energy-storage-systems-code-compliance-brief',
    'A short guide to the residential code sections (IRC R328 and related) for home batteries: allowed locations, listing to UL 9540, protection from vehicle impact, and smoke or heat alarms. Good '
    'checklist for installation instructions.'),
   ('DOE OE Energy Storage Safety Strategic Plan Released',
    'Sandia National Laboratories / DOE Office of Electricity',
    '2021',
    'https://www.sandia.gov/ess/2021/08/24/doe-oe-energy-storage-safety-strategic-plan-released',
    "DOE's plan for making stationary storage safer through research, codes and standards, and first responder training. It shows where national safety work is headed and where a safety-first home "
    'product can line up with it.'),
   ('Battery energy storage systems are here. Is your community ready?',
    'Pacific Northwest National Laboratory',
    '2023',
    'https://www.pnnl.gov/news-media/battery-energy-storage-systems-are-here-your-community-ready',
    'PNNL explains how local officials and fire services can prepare for growing numbers of batteries. Clear labels, shutdown steps and documentation for first responders are part of a good home '
    'product.')]),
 ('Home battery: floods, hurricanes and backup during outages',
  [('Protecting Building Utilities from Flood Damage (FEMA P-348)',
    'Federal Emergency Management Agency',
    '',
    'https://pw.lacounty.gov/wmd/nfip/documents/Protecting Building Utilities from Flood Damage (FEMA P-348).pdf',
    "FEMA's guide to keeping electrical and mechanical equipment above expected flood levels. It supports the choice to wall-mount the battery and inverter above the design flood elevation rather "
    'than on a garage floor.'),
   ('FEMA P-2181 Fact Sheet 3.4.2: Building Systems - Electrical',
    'Federal Emergency Management Agency',
    '',
    'https://www.fema.gov/sites/default/files/documents/fema_p-2181-fact-sheet-3-4-2-building-systems-electrical.pdf',
    'Practical advice for elevating and protecting electrical systems so homes can recover after a flood. Matches a mounting design that keeps all live parts high and lets wiring be inspected after '
    'water recedes.'),
   ('The Conversation: Flooding and the fire threat of EV lithium-ion batteries',
    'University of South Carolina',
    '2024',
    'https://www.sc.edu/uofsc/posts/2024/11/conversation-flooding-fire-threat-ev-lithium-ion-batteries.php',
    'Explains how saltwater can get into battery packs and cause short circuits and fires, sometimes days after a storm. This is a strong reason to keep a home battery above flood level and to have '
    'a clear post-flood check and shutdown process.'),
   ("Hurricane Irma cut power to nearly two-thirds of Florida's electricity customers",
    'U.S. Energy Information Administration, Today in Energy',
    '2017',
    'https://www.eia.gov/todayinenergy/detail.php?id=32992',
    'EIA describes how widely and how long Florida lost power after Hurricane Irma. Shows the real scale of hurricane outages that a home backup battery needs to plan for.'),
   ('Utility Resilience Planning Practices for Hazards: Hurricanes and Non-Winter Storms',
    'U.S. Department of Energy',
    '2024',
    'https://www.energy.gov/sites/default/files/2024-10/UtilityResiliencePlanningPracticesforHazards-HurricanesAndNonWinterStorms.pdf',
    'DOE reviews how utilities plan for and recover from hurricanes. It helps explain why outages can still last days even with grid hardening, so homes benefit from their own storm preparation such '
    'as charging fully before landfall.'),
   ('Exceedance probabilities and recurrence intervals for extended power outages in the United States',
    'Pacific Northwest National Laboratory',
    '2026',
    'https://www.pnnl.gov/publications/exceedance-probabilities-and-recurrence-intervals-extended-power-outages-united-states',
    'PNNL looks at how often long power outages happen in different parts of the country. This kind of data can guide how much backup energy a household in a storm-prone area should aim for.'),
   ('Study provides first-of-its-kind nationwide look at solar+storage household backup power',
    'Lawrence Berkeley National Laboratory',
    '2023',
    'https://emp.lbl.gov/news/study-provides-first-its-kind-nationwide',
    'Berkeley Lab modeled how well rooftop solar plus a home battery keeps homes powered in long outages across the U.S. Critical loads are usually well covered, but whole-home backup with heating '
    'or cooling is much harder, and results vary by climate and season. This argues for stackable capacity and smart load priorities.'),
   ('Study shows in most circumstances customers should maintain low reserves',
    'Lawrence Berkeley National Laboratory',
    '',
    'https://emp.lbl.gov/news/study-shows-most-circumstances-customers-should-maintain-low-reserves-prioritizing',
    'Berkeley Lab studied how much battery charge homeowners should hold back for outages versus using it every day. Keeping a low reserve is usually best, which supports a storm mode that raises '
    'the reserve only when a real outage risk is forecast.')]),
 ('Home battery: grid-forming inverters and grid connection',
  [('Research Roadmap on Grid-Forming Inverters',
    'Lin et al., National Renewable Energy Laboratory',
    '2020',
    'https://research-hub.nrel.gov/en/publications/research-roadmap-on-grid-forming-inverters/',
    'NREL explains what grid-forming inverters are and why they matter: they can set voltage and frequency on their own instead of following the grid. This is the core ability a home inverter needs '
    'to run the house as a small island during an outage.'),
   ('UNIFI Consortium',
    'U.S. Department of Energy',
    '',
    'https://www.energy.gov/cmei/systems/unifi-consortium',
    'A DOE-backed group of labs, utilities and makers working on shared specs for grid-forming inverters. Following its work helps a separately swappable inverter stay compatible with future grid '
    'rules.'),
   ('Revised IEEE 1547 Standard Will Aid Solar Integration',
    'U.S. Department of Energy',
    '2018',
    'https://www.energy.gov/node/3987903',
    'Describes the 2018 update to IEEE 1547, the main U.S. rule for connecting inverters to the grid, including ride-through and standard communications. Any home inverter must meet it, and its '
    'required interfaces line up with SunSpec and IEEE 2030.5.')]),
 ('Home battery: open communication, cybersecurity and virtual power plants',
  [('SunSpec DER Information Model Specification V1.2',
    'SunSpec Alliance',
    '2025',
    'https://sunspec.org/wp-content/uploads/2025/01/SunSpec-DER-Information-Model-Specification-V1-2.pdf',
    'Defines the standard data points for inverters and batteries that tools read over Modbus. Using it lets a local energy hub talk to many brands of equipment without custom code or a cloud '
    'service.'),
   ('IEEE 2030.5 Smart Energy Profile Application Protocol',
    'IEEE Standards Association',
    '',
    'https://standards.ieee.org/ieee/2030.5/11216/',
    'IEEE 2030.5 is the protocol many utilities use to send signals to home solar and batteries, and California requires it. Supporting it locally keeps the door open to utility programs without '
    'locking owners into a vendor cloud.'),
   ('Cyber Security Primer for DER Vendors, Aggregators and Grid Operators',
    'Sandia National Laboratories',
    '2017',
    'https://www.osti.gov/biblio/1761987',
    'Sandia lays out common security risks for inverters and batteries that connect to networks and the basic protections makers should build in. Useful guidance for a local hub that stays off the '
    'cloud but still needs strong security.'),
   ('Cybersecurity Certification Recommendations for Interconnected Grid Edge Devices and Inverter Based Resources',
    'National Renewable Energy Laboratory',
    '2021',
    'https://www.osti.gov/biblio/1832209',
    'NREL proposes how home and grid-edge devices could be certified for cybersecurity. Planning for this early avoids redesign if certification becomes required.'),
   ('Pathways to Commercial Liftoff: Virtual Power Plants',
    'U.S. Department of Energy',
    '2023',
    'https://liftoff.energy.gov/wp-content/uploads/2023/10/LIFTOFF_DOE_VVP_10062023_v4.pdf',
    'DOE explains how many home batteries, thermostats and EV chargers can be grouped to act like a power plant, and what is holding this back, including interoperability and customer trust. Open, '
    'standards-based communication helps a home battery join such programs.')]),
 ('Home battery: battery health, second life and recycling',
  [('State of Health Estimation and Battery Management: A Review of Health Indicators, Models and Machine Learning',
    'Review article, open access via PubMed Central',
    '2025',
    'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12068027/',
    'Reviews ways to estimate how worn a battery is from voltage, current and temperature data. Per-module health tracking lets owners replace only the weak module and gives a trusted record for '
    'reuse.'),
   ('Battery Second Use for Plug-In Electric Vehicles Analysis',
    'National Renewable Energy Laboratory',
    '',
    'https://nrel.gov/transportation/battery-second-use-analysis.html',
    "NREL studied reusing batteries in stationary storage after their first life. Reuse can work, but testing, sorting and knowing each battery's history are the main hurdles, which good per-module "
    'health data helps solve.'),
   ('Identifying and Overcoming Critical Barriers to Widespread Second Use of PEV Batteries',
    'Neubauer et al., National Renewable Energy Laboratory',
    '2015',
    'https://www.nrel.gov:443/docs/fy15osti/63332.pdf',
    'Looks at what blocks battery second use, such as the effort to test and repackage used packs and unclear aging. Small, standard, easy-to-remove modules with their own records are well suited to '
    'reuse.'),
   ('Recycling lithium-ion batteries from electric vehicles',
    'Harper et al., Nature',
    '2019',
    'https://ideas.repec.org/a/nat/nature/v575y2019i7781d10.1038_s41586-019-1682-5.html',
    'A widely cited review of how lithium-ion batteries can be reused and recycled. It stresses that design for disassembly, such as avoiding glue and using standard fasteners, makes recovery safer '
    'and easier.'),
   ('ReCell Center Focus Areas: Direct Cathode Recycling and Other Materials',
    'U.S. Department of Energy, Argonne-led ReCell Center',
    '',
    'https://www.energy.gov/cmei/vehicles/articles/recell-center-focus-areas-direct-cathode-recycling-and-other-materials',
    'ReCell works on direct recycling, which recovers cathode material and restores it instead of breaking it down to raw metals. Cells that can be removed cleanly from bolted carriers fit this '
    'approach better than glued packs.'),
   ('Direct Regeneration of Degraded LiFePO4 Cathode via Reductive Solution Relithiation Regeneration Process',
    'Peer-reviewed article, open access via PubMed Central',
    '2024',
    'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11279840/',
    'Shows that worn LFP cathode material can be restored by putting lithium back in, rather than fully dissolving it. Since LFP contains less valuable metal, direct methods like this matter for '
    'making LFP recycling worthwhile.'),
   ('Used Lithium-Ion Batteries',
    'U.S. Environmental Protection Agency',
    '',
    'https://epa.gov/recycle/used-lithium-ion-batteries',
    'EPA explains why lithium-ion batteries should not go in the trash and how to recycle them. A take-back plan and clear labels belong in the product from day one.')]),
 ('Home battery: repair rules, battery passports and future chemistries',
  [('Regulation (EU) 2023/1542 concerning batteries and waste batteries',
    'European Union, EUR-Lex',
    '2023',
    'https://eur-lex.europa.eu/eli/reg/2023/1542',
    'The EU battery law covers safety, carbon footprint, recycled content, removability and replaceability, and a digital battery passport for larger batteries, including home storage. It is the '
    'clearest legal model for designing batteries to be repairable and traceable.'),
   ('Implementing the EU digital battery passport',
    'Centre for European Policy Studies (CEPS)',
    '2024',
    'https://www.ceps.eu/ceps-publications/implementing-the-eu-digital-battery-passport/',
    'Looks at how the battery passport will work in practice and how it can support reuse and recycling. Per-module records of origin, health and repairs match its goals.'),
   ('Nixing the Fix: An FTC Report to Congress on Repair Restrictions',
    'U.S. Federal Trade Commission',
    '2021',
    'https://www.ftc.gov/system/files/documents/reports/nixing-fix-ftc-report-congress-repair-restrictions/nixing_the_fix_report_final_5521_630pm-508_002.pdf?%23page=53',
    'The FTC found little evidence to support many maker limits on repair, such as glued parts, locked software and withheld manuals. It supports offering open repair guides, spare modules and '
    'unlocked diagnostics.'),
   ('Roadmap for a sustainable circular economy in lithium-ion and future battery technologies',
    'Harper et al., Journal of Physics: Energy',
    '2023',
    'https://knowledge.uchicago.edu/record/13932/files/Harper_2023_J._Phys._Energy_5_021501.pdf',
    'A multi-author roadmap on reuse, repair and recycling for current and future batteries. It calls for design for disassembly and better data on battery health, which match a modular, bolted '
    'design.'),
   ('Exploring competitive features of stationary sodium ion batteries for electrochemical energy storage',
    'Energy & Environmental Science, Royal Society of Chemistry',
    '2019',
    'https://pubs.rsc.org/en/content/articlehtml/2019/ee/c8ee03727b',
    'Weighs sodium-ion against lithium-ion for stationary storage. Sodium-ion uses common materials and may be safe and good in the cold, but stores less energy per kilo. A module design with a '
    'standard interface could accept sodium-ion modules later.'),
   ('LENS: Low-cost Earth-abundant Na-ion Storage consortium',
    'Argonne National Laboratory',
    '',
    'https://www.anl.gov/lens',
    'A DOE consortium led by Argonne working to improve sodium-ion batteries using abundant materials. Worth watching as a future chemistry option for home storage modules.'),
   ('PNNL-led grid-focused alliance drives sodium-ion battery innovation',
    'Pacific Northwest National Laboratory',
    '2024',
    'https://www.pnnl.gov/publications/pnnl-led-grid-focused-alliance-drives-sodium-ion-battery-innovation',
    'PNNL leads a group focused on sodium-ion batteries for grid storage. Shows sodium-ion is being taken seriously for stationary use, which supports keeping the module format chemistry-neutral.')])]

IMGS = ["tech-shingle-hero", "tech-shingle", "tech-shingle-swap", "c-shingle-exploded", "c-shingle-connector", "c-shingle-batten",
        "c-shingle-match", "c-shingle-lab", "c-shingle-eave", "c-shingle-recycle", "c-carport",
        "tech-battery", "tech-battery-swap", "tech-bench", "c-battery-exploded", "c-battery-module", "c-battery-stack", "c-colorways", "c-battery-flood", "c-install"]

COMMON = "Photorealistic architectural and product photograph, natural light, warm and calm, true-to-life detail, real people with natural diverse appearances where people appear. The solar shingles look like smooth dark slate-black glass roof tiles: frameless, with the solar cells nearly invisible under the glass and no visible cell grid, so the roof reads as a sleek tile roof. No solar panels, no aluminum frames, no racks, no rails, no mounting hardware visible. No text, no words, no letters, no logos, no watermarks."
PROMPTS = {
 "tech-shingle-hero": "A modern single-story Florida home at golden hour whose entire roof is made of sleek black glass solar roof shingles laid in neat overlapping rows like a tile roof, integrated flush into the roof, palms and a green lawn",
 "tech-shingle": "Close-up product shot of one frameless dark tempered-glass solar roof tile shaped like a large slate roof tile, looking like a sleek glass roof tile rather than a panel, cells hidden under the glass, a small stainless clip and a short weatherproof connector lead at its top edge, on a light studio surface",
 "tech-shingle-swap": "A roofer in gloves kneeling on a black glass solar shingle roof, lifting out a single slate-sized glass roof tile after releasing its stainless clip, the neighboring glass tiles in place in overlapping rows like a tile roof, bright sky",
 "c-shingle-exploded": "Exploded product view of a glass solar roof shingle floating apart in layers: tempered front glass, black solar cells, clear sealing layer, back glass and a stainless steel clip, studio light",
 "c-shingle-connector": "Macro photo of two black glass solar roof shingles overlapping, with a small keyed weatherproof connector plugged between them under the overlap",
 "c-shingle-batten": "Cutaway of a roof edge showing overlapping black glass solar shingles resting on low flat roof battens with an open air gap underneath above a waterproof underlayment, daylight",
 "c-shingle-match": "A roof where black glass solar shingles and identical-looking plain glass shingles cover the whole roof seamlessly, including around a vent and the edges, seen from a low angle",
 "c-shingle-lab": "A testing lab where a section of black glass solar roof shingles is mounted in a wind and hail test rig, an engineer watching, bright clean lab",
 "c-shingle-eave": "A slim matte gray power unit box mounted on a clean garage wall beside a wall-mounted home battery, a technician opening its front cover with a screwdriver",
 "c-shingle-recycle": "A worker at a recycling bench sorting old black glass solar roof shingles into neat bins of glass and metal clips in a bright workshop",
}

# Battery array (Brad 2026-12-02): always our array, never a single wall battery. Each bay holds exactly 4 modules; homes add bays side by side.
# These prompts already include the product description and style; images live in sunlaid-img/.
ARRAY_PROMPTS = {
 "tech-battery": "A clean, bright modern garage wall in a Florida home with a row of exactly four matching battery bays side by side, each bay clearly showing four stacked identical modules, sixteen modules in total. To the left of the row sits one slim shared control and inverter unit, warm white with a small dark glass status strip, the same height as the bays and narrower than a bay. Polished concrete floor, warm late-afternoon light from an open garage door, a plant on a shelf, straight-on three-quarter view showing the whole array. The product is a modular home battery array. Each bay is a tall, slim, open-front vertical frame in brushed dark graphite aluminum that holds exactly four identical battery modules stacked one above another, four per bay, never three or five. Each module is a wide, shallow, warm-white box with softly rounded corners, a thin horizontal amber light line across its front and recessed grip handles on its sides. All bays are the same size and finish and stand side by side with small even gaps, hung on one long wall rail so their bottoms sit well above the floor.  Photorealistic premium product photograph, true-to-life materials, soft warm natural light, calm and clean. No text, no words, no letters, no numbers, no logos, no brand marks, no labels, no watermarks, no faces.",
 "tech-battery-swap": "Close three-quarter angle on the end of a home battery array on a garage wall: one complete bay holding four stacked identical modules, and right beside it a fifth bay frame newly hung on the same wall rail, with three modules already in it and a fourth module being slid into the top slot by gloved hands, only hands and forearms in frame. Shows the array growing one bay at a time. The product is a modular home battery array. Each bay is a tall, slim, open-front vertical frame in brushed dark graphite aluminum that holds exactly four identical battery modules stacked one above another, four per bay, never three or five. Each module is a wide, shallow, warm-white box with softly rounded corners, a thin horizontal amber light line across its front and recessed grip handles on its sides. All bays are the same size and finish and stand side by side with small even gaps, hung on one long wall rail so their bottoms sit well above the floor.  Photorealistic premium product photograph, true-to-life materials, soft warm natural light, calm and clean. No text, no words, no letters, no numbers, no logos, no brand marks, no labels, no watermarks, no faces.",
 "c-battery-stack": "Straight-on studio product shot on a light warm-gray seamless backdrop: one slim shared control and inverter unit, warm white with a small dark glass status strip, and two battery bays beside it, each bay showing four stacked identical modules. Even soft studio light, subtle floor reflection. The product is a modular home battery array. Each bay is a tall, slim, open-front vertical frame in brushed dark graphite aluminum that holds exactly four identical battery modules stacked one above another, four per bay, never three or five. Each module is a wide, shallow, warm-white box with softly rounded corners, a thin horizontal amber light line across its front and recessed grip handles on its sides. All bays are the same size and finish and stand side by side with small even gaps, hung on one long wall rail so their bottoms sit well above the floor.  Photorealistic premium product photograph, true-to-life materials, soft warm natural light, calm and clean. No text, no words, no letters, no numbers, no logos, no brand marks, no labels, no watermarks, no faces.",
 "c-colorways": "Studio product shot on a light warm-gray seamless backdrop: three battery bays side by side, each bay showing four stacked identical modules. The first bay's modules are warm white, the second bay's are deep graphite, the third bay's are soft sage green, all with the same amber light line and graphite frame. The product is a modular home battery array. Each bay is a tall, slim, open-front vertical frame in brushed dark graphite aluminum that holds exactly four identical battery modules stacked one above another, four per bay, never three or five. Each module is a wide, shallow, warm-white box with softly rounded corners, a thin horizontal amber light line across its front and recessed grip handles on its sides. All bays are the same size and finish and stand side by side with small even gaps, hung on one long wall rail so their bottoms sit well above the floor.  Photorealistic premium product photograph, true-to-life materials, soft warm natural light, calm and clean. No text, no words, no letters, no numbers, no logos, no brand marks, no labels, no watermarks, no faces.",
 "c-battery-flood": "A tidy Florida garage seen from a low side angle: a home battery array of three bays, each bay with four stacked identical modules, plus a slim warm-white control unit at its left, all hung on a wall rail high on the wall with a clear open space of about half a meter between the bottom of the bays and the dry concrete floor. Garage door open to a sunny palm-lined street. The product is a modular home battery array. Each bay is a tall, slim, open-front vertical frame in brushed dark graphite aluminum that holds exactly four identical battery modules stacked one above another, four per bay, never three or five. Each module is a wide, shallow, warm-white box with softly rounded corners, a thin horizontal amber light line across its front and recessed grip handles on its sides. All bays are the same size and finish and stand side by side with small even gaps, hung on one long wall rail so their bottoms sit well above the floor.  Photorealistic premium product photograph, true-to-life materials, soft warm natural light, calm and clean. No text, no words, no letters, no numbers, no logos, no brand marks, no labels, no watermarks, no faces.",
}


def gen_images(out):
    """Run on the Mac with OPENAI_API_KEY: makes any missing PROMPTS images into sunlaid-img/ (gpt-image-2.6)."""
    import base64, io, urllib.request
    from PIL import Image
    key = os.environ["OPENAI_API_KEY"]; model = os.environ.get("IMG_MODEL", "gpt-image-2.6-sunburst")
    for name, prompt in PROMPTS.items():
        dst = os.path.join(out, name + ".webp")
        if os.path.exists(dst):
            continue
        body = json.dumps({"model": model, "prompt": prompt + ". " + COMMON, "n": 1, "size": "1536x1024", "quality": "high"}).encode()
        req = urllib.request.Request("https://api.openai.com/v1/images/generations", data=body, headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
        r = json.load(urllib.request.urlopen(req, timeout=900))
        im = Image.open(io.BytesIO(base64.b64decode(r["data"][0]["b64_json"]))).convert("RGB"); im.thumbnail((1600, 1600)); im.save(dst, quality=82)
        print("ok", dst, flush=True)


def bodies(N, img):
    solar = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">{N} solar shingle</span><h1 class="sm">A solar roof you can fix one shingle at a time</h1>
<p class="lede">Our own open design for a glass solar shingle. The roof itself makes the power: rows of tough glass shingles that look like a sleek tile roof, with no racks and no rails. If one shingle is ever damaged, it unclips and a new one clips in, and the electronics live safely off the roof.</p>
{STATUS}<div class="btns"><a class="btn ghost" href="/">Back to home</a></div></div>{img("tech-shingle-hero", f"A Florida home with a sleek black {N} glass solar shingle roof", True)}</section>
<section class="sec"><h2>How the roof works</h2><p class="sub">Glass shingles overlap like tiles and clip onto battens. Air flows under every row to keep the cells cool. Each shingle plugs into the one beside it, and the power runs down to one unit you can reach from the ground.</p>{SHINGLE_SVG}</section>
<section class="sec split"><div><h2>One shingle, one clip, one plug</h2><p>Each solar shingle is a piece of tempered glass with solar cells sealed inside, about the size of a large roof tile. It hooks over the batten, locks with a stainless clip, and plugs into its neighbor with a keyed, weatherproof connector.</p>
<p>A cracked shingle comes out from above in minutes: release the clip, unplug it, lift it out and clip a new one in. Nothing else on the roof moves.</p></div>{img("tech-shingle-swap", "A roofer unclipping a single glass solar shingle from a roof")}</section>
<section class="sec split flip"><div>{img("c-shingle-eave", "The power unit mounted on a garage wall")}</div><div><h2>The electronics stay on the ground</h2><p>Electronics fail before glass does. On most solar roofs the small converters sit up on the roof, under the shingles, where a repair means a roof crew.</p>
<p>We moved them to a power unit in the garage or on a side wall, with rapid shut-off for firefighters built in. Swapping it takes a technician and a screwdriver, not a ladder.</p></div></section>
<section class="sec"><h2>What the research tells us</h2><div class="facts">
<div class="fact"><b>Heat steals power</b><p>Solar roof tiles run hotter than open-air solar, and hotter cells make less power. A vented air gap under every row helps a lot, so we built one in.</p></div>
<div class="fact"><b>Electronics fail first</b><p>Connectors, diodes and converters cause many real-world failures. So our roof holds only glass, cells and plugs.</p></div>
<div class="fact"><b>Install time is the real cost</b><p>Field studies of solar roof installs found that slow, fiddly details drive the price up. One clip and one plug per shingle keeps it simple.</p></div>
<div class="fact"><b>Florida asks the most</b><p>Roof coverings in Florida's hurricane zones must pass hard wind, rain and impact tests. We design to them from day one.</p></div></div>
<p style="margin-top:18px"><a class="btn ghost" href="/research/">All solar research</a></p></section>
<section class="sec"><h2>Concept drawings</h2><p class="sub">Concept images of the solar shingle we are designing. Final parts will change as we test them.</p>{gal(img, [
 ("tech-shingle", "The shingle", "Tempered glass with the cells sealed inside, all black."),
 ("c-shingle-exploded", "Every layer, apart", "Glass, cells, a sealed back and the stainless clip, pulled apart."),
 ("c-shingle-connector", "The plug", "A keyed, weatherproof connector links each shingle to the next."),
 ("c-shingle-batten", "The vented batten", "Air flows under every row to keep the cells cool."),
 ("c-shingle-match", "Matching glass shingles", "Plain glass shingles that look the same fill the edges and shady spots."),
 ("c-shingle-lab", "Storm testing", "Every design will be hit with ice balls and hurricane-force wind before sale."),
 ("c-carport", "Solar carport", "A carport roofed in glass solar, letting soft light through to the car."),
 ("c-shingle-recycle", "Back to the shop", "Old shingles come back. Glass, cells and metal are separated for recycling."),
])}</section>
<section class="sec split"><div><h2>Solar carport</h2><p>The same glass solar design also roofs a carport or a patio. Light glows through the glass between the cells, so the space below stays bright, while the roof charges the house battery or the car.</p></div>{img("c-carport", "A carport roofed with glass solar, with soft light coming through")}</section>
<section class="sec"><h2>Design targets</h2>{table([
 ("Cells", "N-type monocrystalline silicon, half-cut, all black"),
 ("Construction", "Tempered glass front, sealed glass back, no plastic backsheet, lead-free solder"),
 ("Size", "About the size of a large roof tile, laid in overlapping rows"),
 ("Power", "About 70 to 80 watts per solar shingle"),
 ("Looks", "All black or dark slate. Matching non-solar glass shingles for edges, vents and shade"),
 ("Fastening", "Hooks over a batten and locks with one stainless clip. No glue"),
 ("Wiring", "One keyed, weatherproof plug between neighbors. No electronics on the roof"),
 ("Cooling", "Vented batten gap under every row, with a ridge vent"),
 ("Power unit", "Wall-mounted converter with rapid shut-off, swappable from the ground"),
 ("Storm rating", "Designed for Florida High-Velocity Hurricane Zone wind and impact tests, and a Class A fire rating"),
 ("Standards", "Built to pass UL 7103 for solar roofing and Florida Product Approval"),
])}</section>
<section class="sec"><h2>What can be replaced</h2>{table([
 ("One solar shingle", "Release the clip, unplug, lift out, clip a new one in. Minutes, from above."),
 ("Plain glass shingle", "Same clip, no plug."),
 ("Connector lead", "Plugs in and out. Standard part."),
 ("Power unit", "On a garage or side wall. A technician swaps it from the ground."),
 ("Battens and clips", "Stainless and aluminum, reused when a roof is redone."),
], ("Part", "How it is replaced"))}</section>
<section class="sec split flip"><div>{img("c-shingle-lab", "A solar shingle in a storm test rig")}</div><div><h2>Made for Florida roofs</h2><p>Our shingle goes on over a standard waterproof underlayment, just like a tile roof. Licensed roofers set the battens and shingles, and a licensed electrician connects the power unit.</p><p>A solar roof works best on a sunny roof face. On shady faces we use the matching plain glass shingles, so the whole roof looks the same.</p></div></section>
<section class="sec split"><div><h2>At the end of its life</h2><p>Old shingles come back to us. Because the cells are sealed between two sheets of glass with a layer that releases with heat, the glass, cells and metal can be separated cleanly and sent for recycling. Clips and battens are reused.</p></div>{img("c-shingle-recycle", "A worker sorting old glass solar shingles for recycling")}</section>
<section class="sec"><h2>Research behind this design</h2>{sources(SRC_SOLAR)}</section>
<section class="sec">{OPEN_NOTE}</section>"""
    batt = f"""{TECH_CSS}<section class="hero"><div><span class="eyebrow">{N} home battery</span><h1 class="sm">A home battery that grows and gets fixed</h1>
    <p class="lede">Slim modules stack on a wall bracket. Start small and add more later. If one module ever has a problem, it slides out on its own, and the rest keep your lights on.</p>
    {STATUS}<div class="btns"><a class="btn ghost" href="/">All products</a></div></div>{img("tech-battery", f"The {N} modular home battery on a garage wall", True)}</section>
    <section class="sec"><h2>How the stack works</h2><p class="sub">The inverter, the battery modules and the cooling are separate parts. Each one can be replaced without touching the others.</p>{BATTERY_SVG}</section>
    <section class="sec split"><div><h2>Safe chemistry, safe place</h2><p>We use lithium iron phosphate (LFP) cells. They store a little less energy for their size than the cells in most phones and cars, but they are far more stable when hot, they last for thousands of cycles, and they contain no cobalt or nickel.</p>
    <p>In Florida, the bracket mounts the stack high on the wall, above the level that flood water usually reaches in a garage, and the whole system is designed to meet the home battery rules in NFPA 855.</p></div>{img("tech-battery-swap", "A technician sliding one module out of the battery stack")}</section>
    <section class="sec"><h2>What the research tells us</h2><div class="facts">
    <div class="fact"><b>LFP is the calmer chemistry</b><p>Lab tests show iron phosphate cells release far less heat and gas in a failure than nickel-rich cells. That is why we chose them.</p></div>
    <div class="fact"><b>Heat ages batteries</b><p>Batteries kept hot wear out faster. Our modules keep air moving with a fan you can swap, and the hub avoids sitting at full charge in summer heat.</p></div>
    <div class="fact"><b>Flood water and batteries don't mix</b><p>Salt water can short battery packs. Codes and storm guides say to mount equipment above expected flood levels, so our bracket sits high.</p></div>
    <div class="fact"><b>A little goes a long way</b><p>National outage studies find a modest battery with solar keeps essential loads running for days, if the home uses power wisely.</p></div></div>
    <p style="margin-top:18px"><a class="btn ghost" href="/research/">All battery research</a></p></section>
    <section class="sec"><h2>Concept drawings</h2><p class="sub">Concept images of the battery we are designing. Final parts will change as we test them.</p>{gal(img, [
     ("c-battery-exploded", "Inside a module", "Cells in a bolted carrier, a safety board, a fuse and two handles."),
     ("c-battery-module", "One module", "Light enough for one person, with one sturdy connector."),
     ("c-battery-stack", "One bay, or many", "A shared control unit and two bays, four modules in each."),
     ("c-colorways", "Three finishes", "Warm white, graphite and sage modules, four to a bay."),
     ("c-battery-flood", "Mounted high", "Every bay hangs on the wall rail, well above flood water."),
     ("c-install", "Simple to mount", "One wall bracket, level and secure, then modules click in."),
    ])}</section>
    <section class="sec"><h2>Design targets</h2>{table([
     ("Chemistry", "Lithium iron phosphate (LFP). No cobalt, no nickel"),
     ("Module", "About 2.5 kWh each, light enough for one person with two handles"),
     ("Stack", "From 4 to 12 modules on one bracket, about 10 to 30 kWh"),
     ("Inverter", "Hybrid, about 11.5 kW continuous, in its own swappable unit"),
     ("Solar input", "Direct solar input plus AC coupling to any existing solar system"),
     ("Backup", "Switches to backup automatically and can restart a home without the grid"),
     ("Cooling", "Quiet fan cartridge that slides out the side for cleaning or replacement"),
     ("Cell life", "Designed for at least 6,000 full cycles"),
     ("Connectivity", "Local open API and SunSpec Modbus. Works fully offline"),
     ("Standards", "Built to pass UL 9540, UL 9540A, UL 1973 and UL 1741 SB"),
    ])}</section>
    <section class="sec"><h2>What can be replaced</h2>{table([
     ("Battery module", "Slides out of the stack after its breaker is switched off. Minutes."),
     ("Module safety board", "Each module has its own board and fuse, replaced at our workshop."),
     ("Cell groups", "Cells sit in bolted carriers, not glued blocks, so worn cell groups can be swapped."),
     ("Inverter unit", "Lifts off the top of the stack as one unit. No battery work needed."),
     ("Fan cartridge", "Slides out the side. No tools."),
     ("Display and buttons", "A small front cover that unclips."),
    ], ("Part", "How it is replaced"))}</section>
    <section class="sec"><h2>Smart, but only for you</h2><div class="cards">
    <div class="card"><h3>Storm ready</h3><p>Before a storm, the battery fills to the top so it is ready if the power goes out.</p></div>
    <div class="card"><h3>Sun first</h3><p>Extra solar power fills the battery before it goes to the grid.</p></div>
    <div class="card"><h3>Essentials first</h3><p>In a long outage, you choose which circuits stay on, like the fridge and the fans.</p></div>
    <div class="card"><h3>Your data stays home</h3><p>The battery runs with no account and no cloud. You can connect it to any app that speaks open standards.</p></div></div></section>
    <section class="sec split flip"><div>{img("tech-bench", "A repair workshop with battery modules on the bench")}</div><div><h2>Second life, then recycling</h2><p>Modules that come back are tested cell by cell. Healthy ones are rebuilt and reused. Worn cells go to recyclers who recover the lithium, iron, phosphate, copper and aluminum to make new cells.</p></div></section>
    <section class="sec"><h2>Research behind this design</h2>{sources(SRC_BATTERY)}</section>
    <section class="sec">{OPEN_NOTE}</section>"""

    return solar, batt


def main(out):
    def img(name, alt, eager=False):
        return f'<img class="ph" src="/img/{name}.webp" alt="{html.escape(alt)}" loading="{"eager" if eager else "lazy"}">'
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    solar, batt = bodies("Sunlaid", img)
    open(os.path.join(out, "solar.html"), "w").write(solar)
    open(os.path.join(out, "battery.html"), "w").write(batt)
    json.dump([dict(group=g, items=[dict(title=a, source=b, year=c, url=d, summary=e) for a, b, c, d, e in items]) for g, items in GROUPS],
              open(os.path.join(out, "research.json"), "w"), indent=1)
    src = os.path.join(HERE, "..", "..", "domain-sites", "swapwell.ai", "img")
    keep = os.path.join(HERE, "sunlaid-img")
    for n in IMGS:
        for d in (keep, src):
            f = os.path.join(d, n + ".webp")
            if os.path.exists(f):
                shutil.copy(f, os.path.join(out, "img", n + ".webp")); break
    print("exported to", out)


if __name__ == "__main__":
    if sys.argv[1:2] == ["gen"]:
        gen_images(os.path.join(HERE, "sunlaid-img"))
    else:
        main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/sunlaid-export")
