#!/usr/bin/env python3
"""Design pages for brand sites (our product designs, specs and plans).

Run from domain-sites/ AFTER each site's own generator (those rewrite pages):
    python3 ../tools/designs-gen/build.py

Each page reuses the site's own careers page as its template (head, header,
footer, styles), swaps in new <main> content, copies its images to
<site>/img/designs/, adds a footer link on every page of the site and a
teaser on the home page. Safe to re-run.
"""
import html, os, re, shutil, glob

HERE = os.path.dirname(os.path.abspath(__file__))

def md(t):
    """Tiny markdown: [text](url) and **bold**."""
    t = html.escape(t, quote=False)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2" rel="noopener">\1</a>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', t)
    return t

# ---------------------------------------------------------------- content
HOME = {
  'site': 'homegrove.ai', 'slug': 'designs', 'label': 'Designs',
  'title': 'Our home designs', 'brand': 'Homegrove',
  'lede': 'Beyond fixing and building, we are designing our own repairable home products: water treatment, appliances, cooling and fixtures. Every one starts with measurement, bench tests and independent review before it goes near a home.',
  'status': 'In design. Nothing here is for sale or ready to install yet.',
  'items': [
   ('water-filtration', 'Whole-home water filtration', 'A serviceable system designed around what local water tests show.', [
     '**Start with the water.** Collect a current utility water report, or lab testing for a private well, and pick one measurable target based on the results. Compare point-of-entry filtration with a smaller point-of-use system and a no-treatment baseline. Sediment, taste and odor, specific chemicals and microbes are different problems, and no single filter solves them all. [CDC home water treatment guide](https://www.cdc.gov/drinking-water/about/about-home-water-treatment-systems.html) · [EPA utility water reports](https://www.epa.gov/ccr/ccr-information-consumers) · [CDC private well testing](https://www.cdc.gov/drinking-water/safety/guidelines-for-testing-well-water.html)',
     '**First prototype.** An isolated, non-potable bench rig built from commercially rated wetted parts. We test flow and pressure drop with clean and loaded media, service access, leaks and shutdown behavior, and compare filter life as well as day-one performance. We review stagnation and microbial growth, especially where a whole-home design removes disinfectant residual. A prototype never connects to home plumbing.',
     '**Before any home pilot.** Licensed plumbers and water-treatment professionals review the design, and an independent lab validates every reduction claim across the rated service life. NSF/ANSI 42 covers taste and odor claims; NSF/ANSI 53 covers health-related reduction claims. A certified cartridge does not certify a whole assembled system. [NSF treatment standards](https://www.nsf.org/consumer-resources/articles/standards-water-treatment-systems)']),
   ('water-softening', 'Whole-home water softening', 'Less scale, with serviceable parts and measured salt and water use.', [
     '**Define what needs softening.** Measure inlet hardness and decide which fixtures actually need treated water. Compare no treatment, selective softening and demand-metered ion exchange. Ion exchange swaps calcium and magnesium for sodium or potassium; a scale conditioner may reduce deposits without removing hardness. Softening is not disinfection. [NSF/ANSI 44 scope](https://www.nsf.org/knowledge-library/nsf-ansi-44-technical-requirements) · [EPA WaterSense treatment guide](https://www.epa.gov/system/files/documents/2025-01/ws-products-home-water-treatment-guide_v2_508.pdf)',
     '**First prototype.** On a non-potable bench rig we measure inlet and outlet hardness, how long the resin holds its target, flow and pressure drop, and salt and rinse water per regeneration. We measure chloride discharge per cycle and compare demand-based regeneration against a timed baseline. Softened water should not feed every tap. [Minnesota Department of Health softening guide](https://www.health.mn.gov/communities/environment/water/docs/factsheet/softening.pdf)',
     '**Before any home pilot.** Plumbing and wastewater professionals review backflow protection, drain air gaps, brine disposal and local rules. The complete assembly is validated independently before we make any performance claim. [Minnesota Pollution Control Agency on chloride](https://www.pca.state.mn.us/business-with-us/water-permit-holders-and-chloride)']),
   ('home-appliances', 'Repairable home appliances', 'Starting with a compact washer that is easy to service.', [
     '**The principle:** replace the part that failed, not the machine. Everyday controls work offline. A replaceable drain-pump module, an accessible filter, and serviceable door seals and hinges come first, with standard parts wherever possible and a clear line between owner maintenance and technician-only repairs.',
     '**What we do first.** Compare existing washers on water and energy per wash, cleaning, repair access, parts availability, noise and vibration. Build a non-powered service mockup and time a filter clean and a pump swap with common tools, guided by repair technicians. [ENERGY STAR washer metrics](https://www.energystar.gov/products/clothes_washers/key_product_criteria) · [EU washer repairability rules](https://energy-efficient-products.ec.europa.eu/product-list/washing-machines_en) · [JRC study of appliance failures](https://publications.jrc.ec.europa.eu/repository/handle/JRC111697)',
     '**Safety.** Qualified engineers and an accredited lab map electrical, mechanical and plumbing hazards and test leaks, overflow, spin imbalance, door interlocks and power-loss recovery. No home use until independent safety testing and certification are complete. [IEC household washer safety](https://webstore.iec.ch/en/publication/80076)']),
   ('passive-home-cooling', 'Passive home cooling', 'Window shading that cuts heat without using power.', [
     '**The kit.** A repairable window-shading kit, starting with reversible indoor-mounted shades so renters and homeowners can both use it. Exterior shading comes later with qualified installers and building approval.',
     '**How we test.** Two matched mock windows in the same sun, one shaded and one not. We log indoor temperature, humidity, daylight and outdoor conditions over several similar afternoons, swap instrument positions, and publish the raw readings. Bench results are a comparison, not a promise of savings.',
     '**Everyday details.** Easy to adjust and clean, keeps windows and escape routes working, no looped cords, no permanent fasteners, no load on the glass. Shading supplements safe indoor cooling; never rely on it in dangerous heat. [DOE home cooling](https://www.energy.gov/home-cooling) · [DOE natural ventilation](https://bsesc.energy.gov/energy-basics/natural-ventilation-and-cooling) · [EPA extreme heat and indoor air](https://www.epa.gov/emergencies-iaq/extreme-heat-and-indoor-air-quality)']),
   ('accessible-home-fixtures', 'Accessible home fixtures', 'Handles, labels and organizers designed with the people who use them.', [
     '**Where we start.** Non-load-bearing cabinet pulls, high-contrast tactile labels and removable organizers that keep everyday things within reach.',
     '**Designed alongside users.** People with different reach, grip, dexterity and vision needs choose the first tasks. We compare loop pulls and other easy-grip shapes on a mock cabinet, seated and standing, with either hand, and record reach, opening force, one-hand use, mistakes and comfort. Labels never depend on color alone.',
     '**Clear scope.** Existing mounting points where practical. No electrical changes, fire or exit hardware, grab bars, load-bearing supports or medical claims. [U.S. Access Board: reach and operable parts](https://www.access-board.gov/aba/guides/chapter-3-operable-parts/) · [CDC easy-reach storage](https://www.cdc.gov/older-adult-drivers/media/pdfs/cdc-mymobilitytool.pdf)']),
  ],
}

FURN = {
  'site': 'sidestreetmakers.com', 'slug': 'designs', 'label': 'More designs',
  'title': 'More designs', 'brand': 'Side Street Makers',
  'lede': 'The same idea as our outdoor chairs, carried indoors: furniture that comes apart, moves easily and gets repaired one part at a time.',
  'status': 'In design. Not for sale yet.',
  'items': [
   ('repairable-furniture', 'Flat-pack side table', 'Top, legs and hardware all replaceable with ordinary tools.', [
     '**Serviceable first.** We compare two ways of joining legs to top and measure part cost, assembly time, time to replace one damaged part, and whether joints still fit after many assemblies. Ordinary fasteners, parts labeled without an app, and published fastener specs, tool sizes and tolerances so any local shop can make a replacement. [Why spare parts matter](https://green-forum.ec.europa.eu/green-business/green-public-procurement/good-practice-library/circular-and-fair-procurement-office-and-public-furniture_en)',
     '**Tested before use.** Static loads, side-to-side wobble, repeated loading and stability on uneven floors, plus edges, exposed hardware and assembly mistakes. No load rating until tested. Tall storage gets its own tip-over assessment. [CPSC tip-over rule](https://www.cpsc.gov/Newsroom/News-Releases/2023/CPSC-Adopts-Final-Consumer-Product-Safety-Standard-to-Prevent-Tip-overs-of-Dressers-and-Other-Clothing-Storage-Units) · [EPA composite wood emissions](https://www.epa.gov/formaldehyde/formaldehyde-emission-standards-composite-wood-products)']),
   ('better-beds', 'Low platform bed', 'Quiet and repairable, one slat or connector at a time.', [
     '**The frame.** A low, fixed-height adult platform bed that goes together with ordinary tools. We design for one common mattress size first and publish the real dimensions, support requirements and every replaceable part. No bunks, lofts, powered parts or sleep claims.',
     '**First prototype.** Weights and fixtures, not sleepers, test repeated edge and center loads, diagonal wobble, slat retention and loosening after reassembly. We compare squeaks, assembly effort and time to swap one slat, and check pinch points and gaps. [EN 1725 bed safety scope](https://app.nbn.be/data/r/platform/frontend/detail?p40_id=2439519&p_lang=en) guides the test plan.',
     '**Mattresses stay separate.** Any mattress work is its own compliance project. [CPSC mattress guidance](https://www.cpsc.gov/FAQ/Mattresses-Mattress-Pads-Mattress-Sets)']),
  ],
}

CLOTH = {
  'site': 'clothworks.ai', 'slug': 'easy-clean', 'label': 'Easy-clean fabric',
  'title': 'Easy-clean fabric', 'brand': 'Clothworks',
  'lede': 'A washable cover fabric that picks up less visible pet hair and lets go of it faster, made from the fabric structure alone: fiber, weave or knit, texture and stretch.',
  'status': 'In research. No coatings, no antimicrobial treatments, no additives, and still one fiber so it stays recyclable.',
  'items': [
   ('pet-friendly-fabrics', 'How we test it', 'Swatches, measured hair pickup and repeated washing.', [
     '**Compare fabric structures.** Tightly woven, brushed and knit swatches against two common controls, upholstery twill and fleece. We record thickness and weight, apply equal amounts of inert fibers that mimic hair with the same pressure, and measure pickup and what stays after a fixed number of brush or vacuum passes. Humidity is logged so static is separated from fibers that snag.',
     '**Cleaning and wear.** Samples go through repeated standard wash-and-dry cycles, and we record shrinkage, pilling and any change in how hair releases. [ISO 6330 wash testing](https://www.iso.org/standard/75934.html) · [ASTM D4970 pilling](https://store.astm.org/d4970_d4970m-22.html)',
     '**Honest claims only.** Visible hair is not dander or allergen. A fabric that sheds hair more easily cannot be called hypoallergenic from these tests, and we will not call it that. [NIEHS on pet allergens](https://www.niehs.nih.gov/health/topics/agents/allergens/pets)']),
  ],
}

CARRY = {
  'site': 'carryspan.ai', 'slug': 'how-we-plan', 'label': 'How we plan',
  'title': 'How we plan every route', 'brand': 'Carryspan',
  'lede': 'Our working plan for moving goods across borders and door to door: a country-by-country map of the rules, and our own open tracking system for every pickup, handoff and delivery.',
  'status': 'In planning. No routes, bookings or driver sign-ups are open yet.',
  'items': [
   ('global-product-distribution', 'The country and region map', 'One row per country and product type, every rule linked to its official source.', [
     '**Market entry.** For each product category: the approval and registration authority, the responsible importer, and any permits needed to distribute or service it. For vehicles, which UN approvals the destination recognizes. Approval in one country never carries over to another on its own. [UNECE vehicle rules](https://unece.org/wp29-introduction) · [UNECE status by regulation](https://unece.org/transport/road-transport/status-1958-agreement-and-annexed-regulations) · [U.S. vehicle import example](https://www.nhtsa.gov/importing-vehicle)',
     '**Local supply and freight.** Local materials and fabrication compared with import options, plus customs classification, origin, valuation and importer duties checked against each customs authority. Qualified dangerous-goods handling for batteries and EVs, including damaged returns. [WCO customs valuation](https://www.wcoomd.org/en/topics/valuation/overview/faq-valuation.aspx) · [IATA lithium battery guidance](https://www.iata.org/contentassets/05e6d8742b0047259bf3a700bc9d42b9/lithium-battery-guidance-document.pdf) · [IMO dangerous goods code](https://www.imo.org/en/ourwork/safety/pages/dangerousgoods-default.aspx)',
     '**Support and safety.** Serial or batch traceability, service coverage, spare parts, instructions in local languages, returns, local consumer guarantees, and a way to reach every owner if there is a recall. [EU after-sales example](https://europa.eu/youreurope/business/selling-in-eu/consumer-contracts-guarantees/consumer-guarantees/index_en.htm)']),
   (None, 'Door-to-door tracking system', 'Open software for pickup, custody handoffs, delivery and returns.', [
     '**Shipment and tracking.** Every parcel gets its own opaque tracking ID. A versioned API publishes events for booked, picked up, handed off, out for delivery, delivered, failed and returned. Carrier IDs are kept as references, updates are authenticated and safe to retry, and a scan is never confused with a confirmed handoff. Events follow GS1 EPCIS concepts.',
     '**Local dispatch.** A dispatcher assigns a shipment, a driver accepts it, records pickup and confirms the next handoff. Dispatcher, carrier, driver and customer each see only what they need. Addresses and phone numbers never appear on tracking pages. Delivery proof is minimal: no photos of people or home interiors, short retention, and a time-and-status option with no photo at all.',
     '**Exceptions and returns.** We simulate duplicate or missed scans, lost signal, failed deliveries, lost or damaged parcels and reverse custody for returns, with a named owner for each case. Everything starts on synthetic data with no real addresses.',
     '**Then one route.** After simulation, a single local route with low-risk parcels only, measuring on-time delivery, scan completeness and how fast exceptions get resolved. No hazardous goods or EV batteries in the pilot; cross-border work waits for qualified carriers and customs partners. [GS1 EPCIS](https://support.gs1.org/support/solutions/articles/43000755325-what-is-electronic-product-code-information-services-epcis-) · [UPU postal standards](https://www.upu.int/en/Postal-Solutions/Programmes-Services/Standards) · [WCO e-commerce standards](https://www.wcoomd.org/en/media/newsroom/2018/july/wco-publishes-global-standards-on-ecommerce.aspx)']),
  ],
}

MARINE = {
  'site': 'commonwakemarine.org', 'slug': 'submersible-safety', 'label': 'Safety',
  'title': 'Submersible safety', 'brand': 'Commonwake Marine',
  'lede': 'Before anyone goes underwater, we ask whether a remotely operated robot can do the job instead. This is our safety plan, built on what past accidents teach.',
  'status': 'Research and an uncrewed test plan. No validated vessel, dive site or passenger program.',
  'items': [
   ('submersible-safety', 'What went wrong, and what we do differently', 'Lessons from Titan (2023) and Pisces III (1973).', [
     '**Titan.** The 2023 implosion killed five people. The NTSB found the pressure vessel\'s real strength and durability had never been demonstrated, that existing damage led to a structural failure, and that monitoring data was misread while dives continued. The Coast Guard Marine Board also found failures in testing, maintenance, safety culture and oversight. Past successful dives and sensor readings are not a substitute for independent qualification. On our team, anyone can call a halt for an unresolved safety concern, and we log who independently clears it.',
     '**Pisces III.** In 1973 a towing mishap flooded the sub and it lost buoyancy; the crew survived a rescue that took about 76 hours. Launch, tow, storage and recovery all belong in the safety case. Before any mission we verify responders, equipment, rated depth, attachment compatibility and realistic recovery time.']),
   (None, 'Our risk and evidence register', 'Every hazard has an owner, a fix, proof, a reviewer and a stop condition.', [
     'Structural failure and cumulative damage; failed ascent, flooding, entanglement and loss of buoyancy; power, tracking and communications loss; fire, smoke and life-support failure; weather and support-vessel failure; late rescue and pressure to proceed. We track the exact inspected configuration, service and incident records, open anomalies, and every decision before and after each test.',
     '**Staged testing.** Simulation and a rescue tabletop first, then an uncrewed mockup in a controlled facility. Any later uncrewed water test needs reviewed procedures, recovery coverage and site permission, and we pause after any surprise until the cause is understood and fixed.',
     '**Crewed is a separate decision.** Only after independent design and test review, certification, a recognized classification society, qualified operations staff and a demonstrated recovery plan. There is no crewed testing in this phase.',
     'Sources: [NTSB Titan report](https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2536.pdf) · [Coast Guard Marine Board report](https://www.dco.uscg.mil/Portals/9/DCO%20Documents/5p/CG-5PC/INV/MBOIs/TITAN_7724663_MBIR_Redacted.pdf) · [U.S. Navy SALVOPS 73](https://www.navsea.navy.mil/Portals/103/Documents/SUPSALV/SalvageReports/SALVOPS%2073.pdf) · [IMO passenger submersibles](https://www.imo.org/en/mediacentre/hottopics/pages/passengership-default.aspx) · [USCG NVIC 05-93](https://www.dco.uscg.mil/Portals/9/DCO%20Documents/5p/5ps/NVIC/1993/n5-93.pdf) · [ABS underwater vehicle rules](https://ww2.eagle.org/en/rules-and-resources/rules-and-guides/Notice-of-Rule-Changes.html)']),
  ],
}


BANK = {
  'site': 'evenharbor.ai', 'slug': 'our-plan', 'label': 'Our plan',
  'title': 'Our plan to open', 'brand': 'Evenharbor',
  'lede': 'How a brand-new community bank gets from an idea to open doors in Seattle: the approvals, the people, the place, the systems and the timeline.',
  'status': 'Being organized. Not a bank yet, and not taking deposits or applications.',
  'items': [
   ('@branch', 'A Washington State community bank', 'Chartered in Washington, insured by the FDIC, decisions made in Seattle.', [
     'We chose a state-chartered community bank so decisions stay local and our regulator is close by in Olympia. Most everyday banking will happen online, with one neighborhood office that is also our headquarters.',
     '**Two approvals to open.** A state bank charter from the [Washington DFI Division of Banks](https://dfi.wa.gov/banks), which starts with a [Notice of Intention to Organize](https://dfi.wa.gov/sites/default/files/forms/notice-of-intention-to-organize_0.pdf) and a charter application under [WAC 208-528](https://lawfilesext.leg.wa.gov/law/WACPDF/WAC%20208%20%20TITLE/WAC%20208%20-528%20%20CHAPTER/WAC%20208%20-528%20%20COMBINEDCHAPTER.pdf). And FDIC deposit insurance, so every customer deposit is insured from day one ([FDIC organizer handbook](https://www.fdic.gov/regulations/applications/depositinsurance/handbook.pdf)).',
     '**How review works.** Both regulators meet with us before anything is filed. Every director and officer goes through background checks. Approval comes first as conditional, then we finish raising our starting capital and pass a pre-opening exam before the doors open.']),
   ('@community', 'People first', 'Regulators approve people before plans.', [
     '**Who we need before filing:** 5 to 15 organizers from Seattle\'s community and banking world; a board of 7 to 9 with at least two seasoned bank directors and others from real estate, law, accounting and local trades; a CEO with ten-plus years leading a community bank; a chief credit officer for lending; a CFO for accounting and regulatory reports; a compliance and anti-money-laundering officer; a technology and operations lead; a bank-charter law firm; and an independent bank auditor.',
     '**By opening day:** about 15 to 25 people, including bankers, loan officers, operations and customer care, hired after conditional approval.']),
   ('@street', 'Starting in Columbia City', 'Our first neighborhood, in the Rainier Valley.', [
     'A busy main street of small shops and restaurants, many families and newcomers, light rail at the door, and few local bank offices. Beacon Hill and Georgetown come next.',
     '**The office:** about 3,000 to 5,000 square feet at street level, with a few desks and a meeting room, back-office space and a secure records room. An accessible entrance, alarms and cameras, a small vault or safe room and a secure network closet. The lease only takes effect once the charter is approved.']),
   ('@everyday', 'Systems we will run on', 'Chosen before filing, because the plan has to name them.', [
     'A core banking system (the main ledger for accounts, loans and interest), online and mobile banking, debit cards with ATM network access, ACH and wire transfers through a Federal Reserve account, loan software, managed security and fraud monitoring, and bank-grade physical security.',
     '**Written programs before opening:** anti-money-laundering, consumer compliance, information security, a Community Reinvestment Act plan, vendor management and disaster recovery.']),
   (None, 'The road to opening day', 'About two years if things go well; we plan for up to thirty months.', [
     '**Months 1 to 3: Build the team.** Charter lawyer and consultant, CEO and board, organizers, and the bank-in-organization company.',
     '**Months 3 to 6: Write the plan.** A three-year plan, a market study of our Seattle neighborhoods, vendors and the office site chosen, and pre-filing meetings with Washington DFI and the FDIC.',
     '**Months 6 to 7: File.** The state charter application and the FDIC deposit insurance application, with background forms for every director and officer.',
     '**Months 7 to 13: Regulator review.** Questions, interviews and background checks, ending in conditional approval.',
     '**Months 12 to 20: Raise our starting capital** from investors, held in escrow until final approval.',
     '**Months 16 to 22: Get ready.** Contracts signed, office built out, staff hired, systems tested.',
     '**Months 20 to 24: Pre-opening exam, then open.** Regulators inspect, the charter is issued, the doors open.',
     '**Years 1 to 3:** extra oversight and more frequent exams while we grow.']),
  ],
}

PAGES = [HOME, FURN, CLOTH, CARRY, MARINE, BANK]

CSS = '''<style>.dz{max-width:1240px;margin:0 auto;padding:40px 24px 80px;box-sizing:border-box}.dz h1{margin:.2em 0 .3em}.dz .dz-lede{font-size:1.25rem;opacity:.85;max-width:780px}.dz-item:nth-of-type(even)>div:first-child{order:2}.dz-item img{aspect-ratio:3/2;object-fit:cover}
.dz .dz-status{display:inline-block;margin:10px 0 28px;padding:10px 18px;border-radius:14px;border:1px solid currentColor;font-size:.95rem;opacity:.85}
.dz-item{display:grid;grid-template-columns:1.15fr 1fr;gap:56px;align-items:start;padding:56px 0;border-top:1px solid rgba(127,127,127,.25)}
.dz-item.noimg{grid-template-columns:1fr}.dz-item img{width:100%;height:auto;border-radius:20px;display:block}
.dz-item figure{margin:0}.dz-item figcaption{font-size:.85rem;opacity:.7;margin-top:8px}.dz-item h2{margin:0 0 6px}.dz-item .dz-sum{font-size:1.1rem;opacity:.8;margin:0 0 16px}
.dz-item p{line-height:1.6}.dz-item a{text-decoration:underline}@media(max-width:860px){.dz{padding:28px 20px 56px}.dz-item{grid-template-columns:1fr;gap:20px;padding:36px 0}.dz-item:nth-of-type(even)>div:first-child{order:0}}</style>'''

def main_html(p):
    out = [CSS, '<div class="dz">', f'<h1>{html.escape(p["title"])}</h1>',
           f'<p class="dz-lede">{html.escape(p["lede"])}</p>', f'<p class="dz-status">{html.escape(p["status"])}</p>']
    for img, name, summ, paras in p['items']:
        body = ''.join(f'<p>{md(x)}</p>' for x in paras)
        head = f'<h2>{html.escape(name)}</h2><p class="dz-sum">{html.escape(summ)}</p>'
        if img:
            src = f'../img/{img[1:]}.webp' if img.startswith('@') else f'../img/designs/{img}.webp'
            fig = (f'<figure><img src="{src}" width="1200" height="800" loading="lazy" '
                   f'alt="{html.escape(name)} concept">{"" if img.startswith("@") else "<figcaption>Concept image.</figcaption>"}</figure>')
            out.append(f'<section class="dz-item"><div>{fig}</div><div>{head}{body}</div></section>')
        else:
            out.append(f'<section class="dz-item noimg"><div>{head}{body}</div></section>')
    out.append('</div>')
    return '\n'.join(out)

def build(p):
    site, slug = p['site'], p['slug']
    home = open(f'{site}/index.html', encoding='utf-8').read()
    if re.search(r'<header.*?class="brand" href="/"', home, re.S) and '<footer' in home:
        # Home page as template (full-width layout + site header); its links are root-absolute.
        a = home.index('</header>') + len('</header>')
        b = home.index('<footer')
        page = home[:a] + '<main class="dzm">' + main_html(p) + '</main>' + home[b:]
        page = page.replace('<header class="top">', '<header class="top solid">', 1)  # overlay headers need a solid bar without a hero
        page = re.sub(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="https://{site}/{slug}/"', page)
        page = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + f'https://{site}/{slug}/', page)
    else:
        tpl = open(f'{site}/careers/index.html', encoding='utf-8').read()
        page = re.sub(r'(<main[^>]*>).*?(</main>)', lambda m: m.group(1) + main_html(p) + m.group(2), tpl, count=1, flags=re.S)
    t = f'{p["title"]} · {p["brand"]}'
    page = re.sub(r'<title>[^<]*</title>', f'<title>{html.escape(t)}</title>', page, count=1)
    page = re.sub(r'(<meta (?:name|property)="(?:og:|twitter:)?description" content=")[^"]*', lambda m: m.group(1) + html.escape(p['lede']), page)
    page = re.sub(r'(<meta (?:property|name)="(?:og|twitter):title" content=")[^"]*', lambda m: m.group(1) + html.escape(t), page)
    page = page.replace(f'https://{site}/careers/', f'https://{site}/{slug}/')
    page = re.sub(r'<script src="[^"]*careers\.js"[^>]*></script>', '', page)
    page = re.sub(r'aria-current="page"', '', page)
    os.makedirs(f'{site}/{slug}', exist_ok=True)
    open(f'{site}/{slug}/index.html', 'w', encoding='utf-8').write(page)
    os.makedirs(f'{site}/img/designs', exist_ok=True)
    for img, *_ in p['items']:
        if img and not img.startswith('@'): shutil.copy(os.path.join(HERE, img + '.webp'), f'{site}/img/designs/{img}.webp')
    # footer link on every page
    for f in glob.glob(f'{site}/**/index.html', recursive=True) + [f'{site}/404.html']:
        if not os.path.exists(f): continue
        s = open(f, encoding='utf-8').read()
        m = re.search(r'<footer.*?</footer>', s, re.S)
        if not m or f'{slug}/"' in m.group(0): continue
        foot = m.group(0)
        sep = ' <span aria-hidden="true">·</span> ' if 'aria-hidden="true">·' in foot else ''
        new = re.sub(r'<a href="([^"]*)careers/">Careers</a>',
                     lambda c: f'<a href="{c.group(1)}{slug}/">{p["label"]}</a>{sep}{c.group(0)}', foot, count=1)
        if new != foot:
            open(f, 'w', encoding='utf-8').write(s.replace(foot, new))
    # home page teaser
    hf = f'{site}/index.html'
    s = open(hf, encoding='utf-8').read()
    if 'id="our-designs"' not in s and '</main>' in s:
        names = ', '.join(n for _, n, _, _ in p['items'])
        teaser = (f'<section id="our-designs" style="max-width:1100px;margin:0 auto;padding:48px 20px;text-align:center">'
                  f'<h2>{html.escape(p["title"])}</h2><p style="opacity:.8;max-width:640px;margin:0 auto 20px">{html.escape(names)}.</p>'
                  f'<a href="{slug}/" style="display:inline-block;padding:12px 26px;border-radius:999px;border:1.5px solid currentColor;text-decoration:none;font-weight:700">See the designs</a></section>')
        s = s.replace('</main>', teaser + '</main>', 1)
        open(hf, 'w', encoding='utf-8').write(s)
    print('built', site, slug)

if __name__ == '__main__':
    for p in PAGES: build(p)
