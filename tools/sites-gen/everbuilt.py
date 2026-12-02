"""Builds everbuilt.ai (multi-page). Run `python3 tools/sites-gen/everbuilt.py`, then
`python3 tools/research-gen/build.py everbuilt.ai`, `python3 tools/site-shell/apply.py`, `python3 tools/careers-template/apply.py`, push main.
Images: domain-sites/everbuilt.ai/img/*.webp from tools/sites-gen/gen.py everbuilt.ai (prompts.json).
Until an image exists, img() draws a clean module panel so the page never shows a broken image.
Shell, CSS, fair pay and careers come from grove.py (the shared multi-page template)."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "grove.py")).read()
exec(_src[:_src.index("# ---------- Homegrove ----------")])  # esc, CSS, img, page, rel, write, fair_pay, careers, CAREERS_JS

ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#2f5d62"/>'
        '<path d="M10 23 24 11l14 12" fill="none" stroke="#f6f3ec" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<rect x="14" y="23" width="9" height="13" rx="1.5" fill="none" stroke="#f6f3ec" stroke-width="2.6"/>'
        '<rect x="25" y="23" width="9" height="13" rx="1.5" fill="#e9b45a"/></svg>')

_img = img
def img(name, alt, prio=False):
    """Real image when it exists; until then a clean drawn module panel (never a broken image)."""
    if os.path.exists(os.path.join(ROOT, "everbuilt.ai", "img", name + ".webp")):
        return _img(name, alt, prio)
    return ('<div class="ph" role="img" aria-label="' + esc(alt) + '"><svg viewBox="0 0 840 560" style="display:block;width:100%;height:auto">'
            '<rect width="840" height="560" fill="var(--soft)"/>'
            '<path d="M200 300 420 150l220 150" fill="none" stroke="var(--a)" stroke-width="14" stroke-linejoin="round"/>'
            '<rect x="250" y="300" width="160" height="150" rx="8" fill="var(--card)" stroke="var(--a)" stroke-width="8"/>'
            '<rect x="430" y="300" width="160" height="150" rx="8" fill="var(--a)" opacity=".35"/></svg></div>')

S = dict(domain="everbuilt.ai", name="Everbuilt", icon=ICON,
    c=dict(bg="#f6f4ef", fg="#1b2223", mut="#56605f", card="#ffffff", line="#e2ded4", a="#2f5d62", aT="#ffffff", soft="#e9ece6",
           dbg="#0f1414", dfg="#ecefec", dmut="#a3adab", dcard="#171e1e", dline="#273131", da="#8cc7c9", daT="#0f1414", dsoft="#1d2626"),
    nav=[("/homes/", "Homes"), ("/factory/", "Factory"), ("/materials/", "Materials"), ("/systems/", "Systems"), ("/designs/", "Open designs")],
    desc="Everbuilt designs whole homes made in our own factory from recycled and renewed synthetic materials. Framing, panels, roof, plumbing, electrical, heating and cooling: every part pre-cut, pre-assembled and joined on site. Nothing is cut on site.",
    careers="We're opening our first warehouse and factory in Bradenton, Florida, and we're looking for people to join our team there: warehouse and receiving crew, forklift drivers, material sorters, machine and CNC operators, composite and plastics technicians, framers and assemblers, plumbers, electricians, heating and cooling technicians, quality testers, crane and site crews, drafters and engineers. Every one of them works for Everbuilt. No experience with our materials needed; we train on the job.",
    llms="Everbuilt is a modular home company in design. It plans to make whole homes end to end in its own factory from recycled and renewed synthetic materials: glass-fiber reinforced recycled-polymer framing and rafters, sandwich wall panels with mineral-wool cores, smooth composite interior panels instead of drywall, composite roofs and window frames. It makes every system itself, including plumbing, electrical, heat pumps, ventilation and fire sprinklers. Every part is machine cut and pre-assembled; on site a crane sets modules and crews plug them together, with nothing cut on site. No home has been built, tested or approved by a building authority yet. Its first warehouse and factory is opening in Bradenton, Florida. Designs, drawings, test plans and research are public domain (CC0).")

PRE = '<p class="notice"><b>In design.</b> No Everbuilt home has been built yet, and none of our materials or systems has been tested to code or approved by a building authority. We are designing in the open and publishing everything as we go.</p>'
OWN = '<p class="notice"><b>We make the whole house.</b> Framing, rafters, walls, interior panels, roof, windows, plumbing, electrical, heating, cooling, fresh air and fire sprinklers are all made by Everbuilt in our own factory. What comes in our door is raw material, mostly recovered plastic, glass and metal.</p>'

EXTRA_CSS = """<style>
.dz{border-top:1px solid var(--line);padding:56px 0}.dz:first-of-type{border-top:0}
.dz .split{align-items:start}.dz h2{margin-bottom:8px}.tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.dz ul.ticks{grid-template-columns:1fr}.src{font-size:15px;color:var(--mut)}.src a{color:var(--a)}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}.jump a{padding:8px 16px;border-radius:999px;background:var(--soft);text-decoration:none;font-weight:600;font-size:15px}
.diagram{margin:0}.diagram svg{display:block;width:100%;height:auto}.diagram svg text{font:600 15px system-ui,sans-serif;fill:var(--fg)}.diagram svg .m{fill:var(--mut);font-weight:500;font-size:13px}
.diagram svg .z{fill:var(--soft);stroke:var(--line);stroke-width:2}.diagram svg .k{fill:var(--a);opacity:.16;stroke:var(--a);stroke-width:2}.diagram svg .kk{fill:var(--a);opacity:.3}
.diagram svg .ln{fill:none;stroke:var(--a);stroke-width:4;stroke-linecap:round;stroke-dasharray:2 10}.diagram svg .ar{fill:none;stroke:var(--a);stroke-width:3;marker-end:url(#arw)}
.diagram figcaption{color:var(--mut);font-size:15px;padding:10px 4px 0}
.plans{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px;margin-top:20px}.plans .card b{display:block;color:var(--a);font-size:14px;letter-spacing:.04em;margin:6px 0 8px}
table.spec{border-collapse:collapse;width:100%;background:var(--card);border-radius:16px;overflow:hidden;margin:12px 0 8px}table.spec th,table.spec td{text-align:left;padding:12px 16px;border-bottom:1px solid var(--line);vertical-align:top;font-size:16px}table.spec th{color:var(--a);font-size:14px;letter-spacing:.04em;text-transform:uppercase}table.spec td:first-child{font-weight:700;width:30%}
.limits .card{border-left:4px solid var(--a)}
@media (max-width:820px){.hero,.split,.band{grid-template-columns:1fr}.tiles{grid-template-columns:1fr}.split.flip>div:first-child{order:0}table.spec td:first-child{width:auto}}
</style>"""


def pg(title, desc, body, path, ld=None):
    out = page(S, title, desc, body, path, ld)
    out = out.replace("</head>", EXTRA_CSS + "</head>", 1)
    foot = ('<footer><span>Everbuilt</span><a href="/designs/">Open designs</a><a href="/fair-pay/">Fair pay</a>'
            '<a href="/research/">Research</a><a href="/careers/">Careers</a><a href="/privacy/">Privacy</a></footer>')
    out = re.sub(r"<footer>.*?</footer>", lambda _: rel(foot, path), out, count=1, flags=re.S)
    return out


def src(*links):
    return '<p class="src">Sources: ' + " · ".join(f'<a href="{u}" rel="noopener">{esc(t)}</a>' for t, u in links) + "</p>"


OUT = os.path.join(ROOT, S["domain"])

# ---------------------------------------------------------------- sources used inline (all verified, also on /research/)
S_NASEM = ("National Academies: recycled plastics in infrastructure, 2023", "https://nap.nationalacademies.org/read/27172")
S_ERDC = ("U.S. Army ERDC: full-scale thermoplastic composite I-beams", "https://apps.dtic.mil/sti/html/tr/AD1049228/index.html")
S_ARMY = ("U.S. Army: Fort Bragg plastic bridge", "https://www.army.mil/article/27922/fort-bragg-plastic-bridge/")
S_RUT = ("Rutgers: Army tank rides on recycled plastic", "https://www.rutgers.edu/news/army-tank-rides-rutgers-recycled-plastic")
S_D7568 = ("ASTM D7568 structural plastic lumber", "https://store.astm.org/d7568-17.html")
S_D6341 = ("ASTM D6341 thermal expansion of plastic lumber", "https://store.astm.org/d6341-26.html")
S_CREEP = ("Creep of virgin and recycled HDPE (preprint), 2024", "https://arxiv.org/html/2404.10336v1")
S_GFRP = ("Recycled HDPE with glass-fiber filler, 2024", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11642715/")
S_ASCE74 = ("ASCE/SEI 74-23 pultruded FRP design", "https://webstore.ansi.org/standards/asce/ascesei742023")
S_HOT = ("Composites at elevated temperatures, 2022", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9104345/")
S_MGO = ("RICS: concerns with magnesium oxide boards", "https://ww3.rics.org/uk/en/journals/built-environment-journal/addressing-concerns-with-magnesium-oxide-boards.html")
S_SIPS = ("DOE Building America: structural insulated panels", "https://basc.pnnl.gov/building-science-measures/structural-insulated-panels-sips")
S_R316 = ("Penn State PHRC: IRC foam plastic and thermal barriers", "https://www.phrc.psu.edu/assets/docs/Webinars/2009IRCSprayFoamThermalBarriersIgnitionBarriers.pdf")
S_E84 = ("ASTM E84 surface burning", "https://webstore.ansi.org/standards/astm/astme8424")
S_285 = ("NFPA 285 exterior wall fire test", "https://webstore.ansi.org/standards/nfpa/nfpa2852023")
S_UL = ("UL FSRI: natural vs synthetic furnishings", "https://fsri.org/research/new-comparison-natural-and-synthetic-home-furnishings")
S_NIST = ("NIST: smoke toxicity", "https://www.nist.gov/fire/history/1990s/quantified-smoke-toxicity-1990s")
S_SPRK = ("NFPA: home fire sprinkler facts, 2024", "https://homefiresprinkler.org/wp-content/uploads/2024/06/NFPA-Sprinkler-Myths-and-Facts-Updated-6-2024.pdf")
S_USFA = ("U.S. Fire Administration: residential sprinklers", "https://www.usfa.fema.gov/downloads/pdf/publications/fa_43.pdf")
S_ICC = ("ICC/MBI 1200 and 1205 off-site standards, 2021", "https://www.iccsafe.org/building-safety-journal/press-releases/international-code-council-and-modular-building-institute-release-new-standards-for-off-site-construction")
S_ALT = ("ICC: alternate materials and methods", "https://www.iccsafe.org/wp-content/uploads/Assessment-of-Alternate-Materials-and-Methods-of-Construction.pdf")
S_NY = ("New York modular program", "https://dos.ny.gov/code/factory-manufactured-buildings-modular")
S_MCK = ("McKinsey: modular construction, 2019", "https://www.mckinsey.com/industries/engineering-construction-and-building-materials/our-insights/modular-construction-from-projects-to-products")
S_NIBS = ("NIBS: offsite housing research roadmap, 2025", "https://nibs.org/reports/offsite-construction-for-housing-research-roadmap/")
S_MBI = ("MBI: modular wood waste study, 2023", "https://www.modular.org/2023/12/27/study-quantifies-modulars-wood-waste-savings/")
S_KAT = ("Construction Dive: Katerra's demise, 2021", "https://www.constructiondive.com/news/what-does-katerras-demise-mean-for-the-contech-and-modular-industries/608037/")
S_POD = ("NIBS: bathroom pods, 2017", "https://www.nibs.org/files/pdfs/MI_OSCC_BathroomPods_2017.pdf")
S_PEX = ("VOCs from PEX-a pipe over five years, 2021", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7915131/")
S_PURDUE = ("Purdue: chemicals from new plastic plumbing, 2014", "https://www.purdue.edu/newsroom/releases/2014/Q4/drinking-water-odors,-chemicals-above-health-standards-caused-by-green-building-plumbing.html")
S_PEXG = ("HUD/PATH: PEX design guide", "https://www.huduser.gov/Publications/PDF/pex_design_guide.pdf")
S_CORE = ("DOE Building America: core and manifold plumbing", "https://basc.pnnl.gov/resource-guides/core-and-manifold-plumbing")
S_IPC = ("ICC: International Plumbing Code", "https://www.iccsafe.org/codes-tech-support/topics/plumbing-mechanical-and-fuel-gas/international-plumbing-code-ipc-home-page")
S_TANKLESS = ("DOE Building America: tankless water heater guide", "https://www1.eere.energy.gov/buildings/publications/pdfs/building_america/measure_guide_tanklesswh.pdf")
S_LEGION = ("Virginia Tech: water heater type and Legionella, 2024", "https://vtechworks.lib.vt.edu/items/056fd49d-ec02-474e-a4e6-fcae4cec8cb9")
S_HARD = ("USGS: hardness of water", "https://www.usgs.gov/special-topics/water-science-school/science/hardness-water")
S_LEAK = ("EPA WaterSense: household leaks", "https://www.epa.gov/watersense/fix-leak-week")
S_III = ("Triple-I: homeowners insurance claims", "https://www.iii.org/fact-statistic/facts-statistics-homeowners-and-renters-insurance")
S_NEC130 = ("UL: NEC Article 130 energy management", "https://www.ul.com/thecodeauthority/knowledge/article-130-energy-management-systems")
S_BACKUP = ("LBNL and NREL: solar-plus-storage backup, 2024", "https://docs.nlr.gov/docs/fy24osti/90641.pdf")
S_THERMO = ("ENERGY STAR: smart thermostats", "https://www.energystar.gov/products/smart_thermostats")
S_ALARM = ("NIST: new smoke alarms, 2024", "https://www.nist.gov/news-events/news/2024/09/new-smoke-alarms-are-better-detecting-fires-still-beep-bacon")
S_T24 = ("California 2025 residential lighting rules", "https://www.energy.ca.gov/programs-and-topics/programs/building-energy-efficiency-standards/energy-code-support-center-5/2025")
S_IAEI = ("IAEI: electric tankless and the electrical service", "https://iaeimagazine.org/features/go-tanklessand-stay-in-hot-water/")
S_UEF = ("ENERGY STAR: uniform energy factor", "https://energystar.gov/products/ask-the-experts/what-uniform-energy-factor-and-why-does-it-matter")
S_SIZE = ("PNNL: instantaneous water heater sizing", "https://basc.pnnl.gov/redcalc/tool/dhw-instantaneous-sizing")
S_PQ = ("Power Monitors: tankless heaters and power quality, 2025", "https://library.powermonitors.com/electric-tankless-water-heaters-and-power-quality")
S_UL499 = ("Intertek: UL 499 for instantaneous heaters", "https://www.intertek.com/standards-updates/ul499-electric-heating-appliances/")
S_CLTC = ("UC Davis CLTC: smart panel lab tests", "https://cltc.ucdavis.edu/project/laboratory-evaluation-of-residential-smart-panels")
S_PECAN = ("Pecan Street: home load control, 2023", "https://www.pecanstreet.org/wp-content/uploads/2023/11/PSI-Panel-Paper-2023-Final.pdf")
S_UL3141 = ("UL: power control systems and NEC 750.30", "https://ul.com/thecodeauthority/knowledge/power-control-systems-advancing-electrification-new-and-existing-infrastructure")
S_MATTER = ("Connectivity Standards Alliance: Matter", "https://csa-iot.org/all-solutions/matter/")
S_THREAD = ("Thread Group: Thread for homes, 2024", "https://www.threadgroup.org/Portals/0/documents/Thread%20for%20Pro%20Home%20and%20Buildings%20White%20Paper%202024__02.pdf")
S_REVOLV = ("FTC: Revolv hub shutdown, 2016", "https://www.ftc.gov/system/files/documents/closing_letters/nid/160707nestrevolvletter.pdf")
S_FTCUPD = ("FTC: smart products and update periods, 2024", "https://www.ftc.gov/news-events/news/press-releases/2024/11/smart-products-surveyed-fail-provide-consumers-information-how-long-companies-will-provide-software")
S_NIST8425 = ("NIST IR 8425 consumer IoT baseline", "https://csrc.nist.gov/pubs/ir/8425/final")
S_LED = ("DOE: solid-state lighting", "https://www.energy.gov/eere/ssl/solid-state-lighting")
S_CTRL = ("LBNL: savings from lighting controls", "https://eta-publications.lbl.gov/publications/meta-analysis-energy-savings-lighting-controls-commercial-buildings")
S_STBY = ("IEA 4E: standby of smart lamps", "https://www.iea-4e.org/ssl/our-work/standby-of-smart-lamps-first-report/")
S_TUNE = ("DOE: tunable lighting studies", "https://www.energy.gov/cmei/ssl/tunable-lighting-healthcare-studies")
S_SMARTPANEL = [S_CLTC, S_PECAN, S_UL3141, S_NEC130]
S_LIGHT = [S_LED, S_CTRL, S_STBY, S_TUNE, S_T24, S_MATTER]
S_HOME = [S_MATTER, S_THREAD, S_REVOLV, S_FTCUPD, S_NIST8425]
S_PANEL = ("ACEEE: electric panels for the 21st century, 2026", "https://www.aceee.org/wp-content/uploads/2026/10/electric-panels-for-the-21-st-century.pdf")
S_NEC = ("NFPA 70 National Electrical Code", "https://nfpa.org/NEC/About-the-NEC/Explore-the-2020-NEC")
S_AFCI = ("CPSC: arc-fault circuit interrupters", "https://www.cpsc.gov/s3fs-public/AFCIFireTechnology_0.pdf")
S_ZERH = ("DOE Zero Energy Ready Home v2, 2024", "https://www.energy.gov/sites/default/files/2024-09/DOE%20ZERH%20V2%20%28Rev.%202%29%20National%20Program%20Requirements.pdf")
S_SOLAR = ("NREL: solar ready buildings", "https://docs.nlr.gov/docs/fy12osti/51296.pdf")
S_ASHP = ("ENERGY STAR: air-source heat pumps", "https://www.energystar.gov/products/air_source_heat_pumps")
S_COLD = ("NREL: cold-climate heat pump field test, 2023", "https://research-hub.nlr.gov/en/publications/field-validation-of-air-source-heat-pumps-for-cold-climates/")
S_VENT = ("DOE: guide to home ventilation", "https://www.energy.gov/sites/default/files/2021-08/ES-HomeVentilation_081021.pdf")
S_BLOW = ("DOE Building America: blower door test", "https://basc.pnnl.gov/resource-guides/enclosure-leakage-test")
S_PHIUS = ("Phius CORE standard", "https://www.phius.org/phius-core-standard-specifications")
S_VAPOR = ("Building Science Corp: vapor barriers", "https://buildingscience.com/sites/default/files/migrate/pdf/BSD-106_Understanding Vapor Barriers_2013.pdf")
S_AIR = ("Building Science Corp: air barriers", "https://buildingscience.com/sites/default/files/migrate/pdf/BSD-104_Understanding Air Barriers.pdf")
S_FEMA490 = ("FEMA 490: 2004 hurricane building performance", "https://www.fema.gov/sites/default/files/2020-08/fema490.txt")
S_IRMA = ("FEMA: Hurricane Irma assessment, 2018", "https://fema.gov/sites/default/files/2020-07/mat-report_hurricane-irma_florida.pdf")
S_TB2 = ("FEMA Technical Bulletin 2: flood-resistant materials", "https://www.fema.gov/sites/default/files/documents/fema_tb_2_flood_damage-resistant_materials_requirements_01-22-2025.pdf")
S_DUR = ("HUD: durability by design", "https://www.huduser.gov/publications/pdf/durability_by_design.pdf")
S_DFD = ("EPA: designing for disassembly", "https://www.epa.gov/smm/fact-sheets-designing-disassembly-and-deconstruction-buildings")
S_EMF = ("Ellen MacArthur Foundation: built environment", "https://ellenmacarthurfoundation.org/topics/built-environment/overview")
S_EPA = ("EPA: plastics data", "https://www.epa.gov/facts-and-figures-about-materials-waste-and-recycling/plastics-material-specific-data")
S_OECD = ("OECD: plastic recycling falls short, 2022", "https://www.oecd.org/en/about/news/press-releases/2022/02/plastic-pollution-is-growing-relentlessly-as-waste-management-and-recycling-fall-short.html")
S_MICRO = ("Marfella et al., NEJM 2024: microplastics in plaque", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11009876/")
S_UNEP = ("UNEP: chemicals in plastics, 2023", "https://wedocs.unep.org/bitstream/handle/20.500.11822/42505/Chemicals-in-plastics_Summary.pdf")
S_FRONT = ("Frontiers: benefits and risks of plastic waste in construction, 2023", "https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2023.1206474/full")


# ---------------------------------------------------------------- diagrams
ARW = '<defs><marker id="arw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 10 5 0 10z" fill="var(--a)"/></marker></defs>'


def modules_svg():
    return f"""<figure class="diagram" aria-label="How Everbuilt modules combine into homes"><svg viewBox="0 0 1000 470" role="img">{ARW}
<rect class="z" x="10" y="10" width="980" height="450" rx="22"/>
<text x="40" y="52">One module</text><text class="m" x="40" y="74">up to about 14 ft wide, 56 ft long</text>
<rect class="k" x="40" y="96" width="200" height="70" rx="8"/><text x="140" y="137" text-anchor="middle">Studio</text>
<text x="290" y="52">Core plus rooms</text><text class="m" x="290" y="74">the core holds kitchen, bath and every system</text>
<rect class="kk" x="290" y="96" width="120" height="70" rx="8"/><text x="350" y="137" text-anchor="middle">Core</text>
<rect class="k" x="414" y="96" width="150" height="70" rx="8"/><text x="489" y="137" text-anchor="middle">Room</text>
<text class="m" x="290" y="190">One bedroom: core + one room module</text>
<text x="620" y="52">Bigger homes</text><text class="m" x="620" y="74">add room modules side by side</text>
<rect class="kk" x="620" y="96" width="110" height="70" rx="8"/><text x="675" y="137" text-anchor="middle">Core</text>
<rect class="k" x="734" y="96" width="110" height="70" rx="8"/><text x="789" y="137" text-anchor="middle">Room</text>
<rect class="k" x="848" y="96" width="110" height="70" rx="8"/><text x="903" y="137" text-anchor="middle">Room</text>
<text class="m" x="620" y="190">Three bedrooms: core + two room modules</text>
<text x="40" y="250">Two stories</text><text class="m" x="40" y="272">modules stack; stairs live in a room module</text>
<rect class="k" x="40" y="290" width="150" height="62" rx="8"/><text x="115" y="327" text-anchor="middle">Room</text>
<rect class="k" x="194" y="290" width="150" height="62" rx="8"/><text x="269" y="327" text-anchor="middle">Room + stairs</text>
<rect class="kk" x="40" y="356" width="150" height="62" rx="8"/><text x="115" y="393" text-anchor="middle">Core</text>
<rect class="k" x="194" y="356" width="150" height="62" rx="8"/><text x="269" y="393" text-anchor="middle">Room + stairs</text>
<text x="420" y="250">Joining</text><text class="m" x="420" y="272">every seam has the same service hatch</text>
<rect class="kk" x="420" y="300" width="200" height="110" rx="8"/><rect class="k" x="640" y="300" width="200" height="110" rx="8"/>
<rect x="612" y="330" width="36" height="50" rx="6" fill="var(--card)" stroke="var(--a)" stroke-width="3"/>
<text x="520" y="360" text-anchor="middle">Core</text><text x="740" y="360" text-anchor="middle">Room</text>
<path class="ar" d="M630 440 V390"/><text class="m" x="660" y="446">water, drain, power, data and air couple here</text>
<text x="880" y="300" class="m">Roof cassettes</text><text x="880" y="320" class="m">and porches</text><text x="880" y="340" class="m">set on top</text><text x="880" y="360" class="m">and at the ends</text>
</svg><figcaption>Everbuilt homes are made from a small family of standard modules. A core module carries the kitchen, the bathroom and every mechanical system; room modules add living space and bedrooms. Sizes are planning targets set by road transport limits, not final. Not to scale.</figcaption></figure>"""


def factory_svg():
    steps = [("Recover", "sort, wash, dry"), ("Make", "compound, extrude, pultrude, press"), ("Cut", "CNC cut and drill"), ("Frame", "floors, walls, roof in jigs"),
             ("Systems", "pipes, wiring, ducts, sprinklers"), ("Close in", "panels, windows, interiors"), ("Test", "water, air, power, inspection"), ("Ship and set", "truck, crane, plug together")]
    w = 112
    parts = []
    for i, (a, b) in enumerate(steps):
        x = 24 + i * (w + 9)
        cls = "kk" if i in (0, 6) else "k"
        parts.append(f'<rect class="{cls}" x="{x}" y="70" width="{w}" height="120" rx="12"/><text x="{x + w // 2}" y="122" text-anchor="middle">{a}</text>')
        words = b.split(", ")
        for j, ln in enumerate(words[:3]):
            parts.append(f'<text class="m" x="{x + w // 2}" y="{148 + j * 17}" text-anchor="middle">{esc(ln)}</text>')
        if i < len(steps) - 1:
            parts.append(f'<path class="ar" d="M{x + w + 1} 130 h7"/>')
    return f"""<figure class="diagram" aria-label="The Everbuilt factory line"><svg viewBox="0 0 1000 250" role="img">{ARW}
<rect class="z" x="6" y="20" width="988" height="215" rx="22"/><text x="30" y="52">From recovered material to a finished home</text>
{''.join(parts)}<text class="m" x="30" y="222">Raw material comes in the back door. A finished, tested module leaves the front.</text>
</svg><figcaption>Every part is made, cut and assembled under one roof. Nothing is cut on the building site. Not to scale.</figcaption></figure>"""


def wall_svg():
    layers = [("Outer skin", "matte composite rainscreen cladding, UV-stable, recycled content", 60),
              ("Air gap", "lets the wall dry; drains any water out the bottom", 26),
              ("Weather barrier", "taped, vapor-open membrane", 14),
              ("Structural sheet", "glass-fiber composite sheathing, braces the wall", 22),
              ("Frame and core", "composite studs at 24 in. with mineral-wool insulation between", 120),
              ("Service gap", "channels for wires and pipes, so the core is never cut", 34),
              ("Interior panel", "smooth mineral-filled composite panel; replaces drywall", 26)]
    y = 40
    parts = []
    for i, (a, b, h) in enumerate(layers):
        cls = "kk" if i in (0, 4, 6) else "k"
        parts.append(f'<rect class="{cls}" x="40" y="{y}" width="220" height="{h}" rx="4"/><text x="290" y="{y + h // 2 + 2}">{a}</text><text class="m" x="460" y="{y + h // 2 + 2}">{esc(b)}</text>')
        y += h + 4
    return f"""<figure class="diagram" aria-label="Section through the Everbuilt wall panel"><svg viewBox="0 0 1000 380" role="img">
<rect class="z" x="10" y="10" width="980" height="360" rx="22"/><text class="m" x="40" y="32">Outside</text>{''.join(parts)}<text class="m" x="40" y="{y + 16}">Inside</text>
</svg><figcaption>Our wall panel from outside to inside. Thicknesses are drawing targets, not tested values. The mineral-wool core does not burn, and the air gap lets the wall dry even though the skins are plastic.</figcaption></figure>"""


def systems_svg():
    return f"""<figure class="diagram" aria-label="The Everbuilt service core"><svg viewBox="0 0 1000 420" role="img">{ARW}
<rect class="z" x="10" y="10" width="980" height="400" rx="22"/>
<rect class="kk" x="40" y="40" width="300" height="340" rx="14"/><text x="190" y="72" text-anchor="middle">Service wall in the core</text>
<text class="m" x="190" y="104" text-anchor="middle">water manifold, one line per fixture</text>
<text class="m" x="190" y="130" text-anchor="middle">our electric tankless water heater</text>
<text class="m" x="190" y="156" text-anchor="middle">smart panel and home hub</text>
<text class="m" x="190" y="182" text-anchor="middle">heat pump air handler and fresh-air unit</text>
<text class="m" x="190" y="208" text-anchor="middle">sprinkler riser and alarm panel</text>
<text class="m" x="190" y="234" text-anchor="middle">drain stack with cleanouts</text>
<text class="m" x="190" y="260" text-anchor="middle">access door on every part</text>
<rect class="k" x="420" y="40" width="250" height="100" rx="12"/><text x="545" y="84" text-anchor="middle">Kitchen</text><text class="m" x="545" y="108" text-anchor="middle">back to back with the core</text>
<rect class="k" x="420" y="160" width="250" height="100" rx="12"/><text x="545" y="204" text-anchor="middle">Bathroom</text><text class="m" x="545" y="228" text-anchor="middle">molded one-piece wet room</text>
<rect class="k" x="420" y="280" width="250" height="100" rx="12"/><text x="545" y="324" text-anchor="middle">Laundry</text><text class="m" x="545" y="348" text-anchor="middle">on the same wall</text>
<rect class="k" x="740" y="40" width="220" height="340" rx="12"/><text x="850" y="72" text-anchor="middle">Room modules</text>
<text class="m" x="850" y="110" text-anchor="middle">power, data, air and</text><text class="m" x="850" y="130" text-anchor="middle">sprinkler lines arrive</text><text class="m" x="850" y="150" text-anchor="middle">through the seam hatch</text>
<text class="m" x="850" y="200" text-anchor="middle">plug-together harness</text><text class="m" x="850" y="220" text-anchor="middle">push-fit water couplings</text><text class="m" x="850" y="240" text-anchor="middle">duct sleeve with gasket</text>
<path class="ar" d="M340 90 H415"/><path class="ar" d="M340 210 H415"/><path class="ar" d="M340 330 H415"/><path class="ar" d="M670 210 H735"/>
</svg><figcaption>Every pipe, wire and duct starts in one service wall in the core module. Wet rooms sit back to back with it, so runs are short and every part can be reached. Not to scale.</figcaption></figure>"""


# ---------------------------------------------------------------- home
FEATS = [
    ("Every part, made by us", "Framing, panels, roof, windows, plumbing, electrical, heating, cooling and sprinklers. We make the whole house and buy nothing in finished."),
    ("Nothing cut on site", "Every piece is cut by machine, drilled and fitted in the factory. On site, the crew sets modules and plugs them together."),
    ("Recycled and renewed", "Our framing and panels are made from recovered plastic and glass fiber. No wood, no drywall, no reclaimed old parts."),
    ("Built for a very long life", "Nothing to rot, nothing for termites, and every part can be reached, swapped and remade."),
    ("Fire safety first", "Non-burning mineral-wool cores, fire-tested panels, sprinklers and linked alarms in every home."),
    ("Smart from the start", "Our own smart panel, smart lights in every fixture and one home system on open standards. It works locally, with no cloud required and no lock-in."),
    ("All-electric", "A heat pump for heating and cooling, our own electric tankless water heater, induction cooking and fresh-air ventilation. No gas, no tanks."),
    ("Open, all of it", "Our drawings, specs, test plans and research are public domain. Anyone can build on them."),
]


def home():
    fc = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in FEATS)
    body = f"""<section class="hero"><div><span class="eyebrow">Everbuilt</span><h1>Homes made whole, made to last.</h1>
<p class="lede">We are designing homes made entirely in our own factory from recycled and renewed synthetic materials. Every part is pre-cut and pre-assembled, every system is built in, and nothing is cut on site.</p>
{PRE}<div class="btns"><a class="btn" href="/homes/">See the homes</a><a class="btn ghost" href="/factory/">How we build</a></div></div>
{img("hero", "Concept of a single-story Everbuilt modular home with a gable roof and deep porch at golden hour", True)}</section>
<section class="sec"><h2>One house, made end to end</h2><p class="sub">Most homes are put together on site from thousands of parts bought from hundreds of suppliers. We make every part ourselves, in one place, and fit it together before it ever leaves.</p>
<div class="tiles">
<a class="d" href="/homes/">{img("village", "Concept of a small street of Everbuilt homes of different sizes with porches")}<div class="t"><h3>Homes and modules</h3><p>A small family of standard modules that make a studio, a family home or two stories.</p></div></a>
<a class="d" href="/factory/">{img("factory", "Concept of house modules moving down a bright factory line")}<div class="t"><h3>Factory</h3><p>From recovered material to a tested, finished module under one roof.</p></div></a>
<a class="d" href="/systems/">{img("spine", "Concept of a service wall with color-coded water lines and an electrical panel inside a module")}<div class="t"><h3>Systems built in</h3><p>Plumbing, electrical, heating, cooling, fresh air and sprinklers, made and tested by us.</p></div></a>
</div></section>
<section class="sec split"><div>{img("profiles", "Concept of stacked charcoal glass-fiber composite beams, studs and rafters")}</div><div><h2>Synthetic, from the frame to the walls</h2>
<p>Our studs, joists and rafters are glass-fiber reinforced profiles made from recycled plastic. Our walls are sandwich panels with a non-burning mineral-wool core. Inside, smooth composite panels take the place of drywall.</p>
<p>Recycled plastic has already carried tanks on Army bridges. A house is a different job, with fire, creep, heat and decades of weather, so every member we make will be tested at full size before it goes in a home.</p>
{src(S_ARMY, S_ERDC, S_NASEM)}<a class="btn" href="/materials/">The materials</a></div></section>
<section class="sec"><h2>Why Everbuilt</h2><p class="sub">We want homes that are faster to build, kinder to the people who build them, and good for generations.</p>
<div class="cards">{fc}</div></section>
<section class="sec split flip"><div>{img("crane", "Concept of a crane lowering a finished Everbuilt module onto a foundation")}</div><div><h2>Set in a day, finished in days</h2><p>Each module leaves the factory closed in, with windows, finishes and every system already inside and tested. A crane sets it on a foundation we make ourselves, and our crew joins the seams with plug-together water, power, data and air connections.</p><p>Research on factory building finds it can cut build times sharply, but only with standard designs and a steady, well-run factory. That is why we keep to one small family of modules.</p>{src(S_MCK, S_NIBS)}<a class="btn ghost" href="/homes/">The module system</a></div></section>
<section class="sec"><div class="band"><div><span class="eyebrow" style="color:var(--aT);opacity:.85">Bradenton, Florida</span><h2>Our first warehouse and factory</h2><p>We're opening our first warehouse and factory in Bradenton, Florida, and we're looking for people to join our team there: warehouse crew, machine operators, technicians, builders, plumbers, electricians and more. Part-time, a guaranteed wage, a bonus paid out automatically every day, and training on the job.</p><a class="btn" href="/careers/">Join our team in Bradenton</a></div>{img("team", "Concept of the Everbuilt factory team beside a finished module")}</div></section>
<section class="sec limits"><h2>What we don't know yet</h2><p class="sub">We would rather tell you the hard parts now.</p><div class="cards">
<div class="card"><h3>Fire</h3><p>Plastics burn and composites soften with heat. Our panels must pass the same fire tests as drywall-covered walls, and we add sprinklers to every home.</p></div>
<div class="card"><h3>Creep and heat</h3><p>Plastic slowly sags under steady load and moves more with temperature than wood. We design with glass fiber, short spans and moving joints, and test for years.</p></div>
<div class="card"><h3>Approval</h3><p>Recycled-plastic framing is not a material named in home building codes. We have to prove it is at least as safe, state by state.</p></div>
<div class="card"><h3>Recycling limits</h3><p>Only a small share of plastic is recycled today, and recycled plastic can carry unknown additives. We test what we use and do not overstate the waste we remove.</p></div></div>
{src(S_UL, S_CREEP, S_ALT, S_EPA)}<p><a class="btn ghost" href="/research/">Read the research</a></p></section>
<section class="sec split"><div>{img("electrical", "Concept of a technician plugging a wiring harness into a composite wall panel")}</div><div><h2>Open plans, for anyone</h2><p>Our module drawings, wall and roof details, plumbing and wiring layouts, factory line and test plans are published in full and free to use. A builder anywhere can make homes from them without asking us.</p><a class="btn" href="/designs/">See the open designs</a></div></section>"""
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Everbuilt", "url": "https://everbuilt.ai/",
          "slogan": "Homes made whole, made to last.", "logo": "https://everbuilt.ai/img/og.jpg", "description": S["desc"]}
    write(os.path.join(OUT, "index.html"), pg("Everbuilt | Whole homes made in our factory from recycled synthetic materials", S["desc"], body, "/", ld))


# ---------------------------------------------------------------- homes
PLANS = [
    ("Studio", "1 module", "About 14 by 48 ft. One open room with a kitchen wall, a bathroom and a sleeping alcove. Fits a backyard or a small lot.", "studio"),
    ("One bedroom", "Core + 1 room", "A core module with kitchen, bath, laundry and systems, and a room module with living space and a bedroom.", "interior"),
    ("Two bedroom", "Core + 2 rooms", "A family home on one level with a living room, two bedrooms and a porch at one end.", "hero"),
    ("Three bedroom", "Core + 3 rooms", "Room modules side by side under one long roof; a second bathroom fits in a room module.", "night"),
    ("Two story", "4 to 6 modules", "Modules stacked two high for a narrow lot. Stairs and a second bath live in the upper modules.", "twostory"),
    ("Grow later", "Add a module", "Every home is drawn so a room module can be added later, joined at the same kind of seam.", "modules"),
]


def homes():
    cards = "".join(f'<div class="card">{img(im, t + " concept")}<h3 style="margin-top:14px">{esc(t)}</h3><b>{esc(m)}</b><p>{esc(d)}</p></div>' for t, m, d, im in PLANS)
    body = f"""<section class="hero"><div><span class="eyebrow">Homes</span><h1 class="sm">A small family of modules, many homes</h1>
<p class="lede">Every Everbuilt home is made from the same few standard modules: a core that carries the kitchen, bathroom and every system, room modules for living and sleeping, roof cassettes and porches. Combine them into a studio, a family home or two stories.</p>{PRE}</div>
{img("village", "Concept of a small street of Everbuilt homes of different sizes", True)}</section>
<section class="sec">{modules_svg()}</section>
<section class="sec"><h2>Homes we are drawing</h2><p class="sub">Starting layouts. They will change as we test. No prices yet.</p><div class="plans">{cards}</div></section>
<section class="sec"><h2>The modules</h2>
<table class="spec"><tr><th>Module</th><th>What it carries</th></tr>
<tr><td>Core</td><td>Kitchen wall, one-piece molded bathroom, laundry and the service wall: water manifold, our own electric tankless water heater, smart panel, home hub, heat pump air handler, fresh-air unit, sprinkler riser.</td></tr>
<tr><td>Room</td><td>Open living space, bedrooms or a stair. Power, data, air and sprinkler lines come in through the seam hatch from the core.</td></tr>
<tr><td>Roof cassette</td><td>A finished roof section with insulation, membrane and standing-seam composite surface, set by crane and bolted down. Solar-ready.</td></tr>
<tr><td>Porch</td><td>A covered porch or deck on its own frame, bolted to the end of the home.</td></tr>
<tr><td>Foundation</td><td>Steel screw piles and composite beams we make, set before the modules arrive. Little digging, no poured basement.</td></tr></table>
<p class="src">Module widths and lengths are planning targets set by road transport rules, which vary by state.</p></section>
<section class="sec split"><div>{img("kitchen", "Concept of a bright kitchen inside an Everbuilt home")}</div><div><h2>Inside, smooth and simple</h2>
<p>Walls and ceilings are smooth composite panels with fine, crisp joints. There is no drywall to crack, tape or patch, and a damaged panel unclips and is replaced.</p>
<ul class="ticks" style="grid-template-columns:1fr"><li>Panels come finished in soft colors; no painting on site</li><li>Hidden channels behind every panel for wires and pipes</li><li>Molded one-piece bathrooms with no grout lines</li><li>Large windows with composite frames and triple glazing</li><li>Composite floors that shrug off water</li></ul></div></section>
<section class="sec split flip"><div>{img("bath", "Concept of a molded one-piece composite bathroom")}</div><div><h2>Bathrooms made in one piece</h2><p>Each bathroom is molded as a single shell, fitted out and tested in the factory. Factory bathroom pods are already common in hotels and apartments; we make ours for homes and slide them into the core module.</p>{src(S_POD)}</div></section>
<section class="sec split"><div>{img("crane", "Concept of a module being set by crane")}</div><div><h2>From factory to keys</h2><div class="steps" style="grid-template-columns:1fr">
<div class="step"><h3>Site ready</h3><p>Our crew sets screw-pile foundations and utility hookups while the home is being built.</p></div>
<div class="step"><h3>Set</h3><p>Modules arrive on trucks and are craned into place, usually in one day.</p></div>
<div class="step"><h3>Join</h3><p>Seams are bolted, sealed and covered; water, power, data and air couple at each hatch.</p></div>
<div class="step"><h3>Test again</h3><p>Pressure, air-tightness and electrical tests on the joined home, then the local inspection.</p></div></div></div></section>"""
    write(os.path.join(OUT, "homes", "index.html"), pg("Homes and modules | Everbuilt", "Everbuilt homes are made from a small family of standard modules: a core with every system, room modules, roof cassettes and porches. Studio to two stories.", body, "/homes/"))


# ---------------------------------------------------------------- factory
def factory():
    body = f"""<section class="hero"><div><span class="eyebrow">Factory</span><h1 class="sm">Everything made under one roof</h1>
<p class="lede">Recovered plastic, glass fiber and metal come in the back door. Finished, tested modules leave the front. In between, we make every part, cut every hole and fit every system ourselves.</p>{PRE}</div>
{img("factory", "Concept of house modules moving down a factory line", True)}</section>
<section class="sec">{OWN}{factory_svg()}</section>
<section class="sec split"><div>{img("recycle", "Concept of bales of sorted recycled plastic in a factory receiving bay")}</div><div><span class="tag">Step 1</span><h2>Recover</h2><p>We take in sorted, recovered plastics and glass fiber and test every batch for what is in it, including additives from its past life. Batches that fail are sent back.</p><p>Recycled plastic can carry unknown chemicals, so knowing our feedstock is part of making a safe home.</p>{src(S_UNEP, S_EPA)}</div></section>
<section class="sec split flip"><div>{img("pellets", "Concept of recycled plastic pellets mixed with chopped glass fiber")}</div><div><span class="tag">Step 2</span><h2>Make</h2><p>We compound recycled polymer with glass fiber and mineral fillers, then pull it into structural profiles, press it into panels and mold it into bathroom shells, pipes and fittings. Glass fiber makes the plastic much stiffer and slows creep.</p>{src(S_GFRP, S_ASCE74)}</div></section>
<section class="sec split"><div>{img("cnc", "Concept of a CNC router cutting openings in a composite wall panel")}</div><div><span class="tag">Step 3</span><h2>Cut once, by machine</h2><p>Every part is cut, drilled and notched by machine straight from the drawing: window openings, pipe holes, wire channels and bolt holes. Offcuts are ground up and go back into the mix. No part is ever cut again on site.</p><p>Factory building already wastes far less material than site building, in studies of wood framing.</p>{src(S_MBI)}</div></section>
<section class="sec split flip"><div>{img("floor", "Concept of a pre-built floor cassette with routed service channels")}</div><div><span class="tag">Step 4</span><h2>Frame</h2><p>Floors, walls and roofs are built flat in steel jigs that hold every part square. Frames are bolted and bonded, never nailed, so they can come apart again later.</p>{src(S_DFD)}</div></section>
<section class="sec split"><div>{img("spine", "Concept of the service wall with water lines and electrical panel")}</div><div><span class="tag">Step 5</span><h2>Systems</h2><p>Our plumbers, electricians and heating technicians fit the service wall, water lines, wiring harnesses, ducts and sprinkler lines while the walls are still open. Everything runs in channels so nothing is cut into later.</p><a class="btn ghost" href="/systems/">The systems</a></div></section>
<section class="sec split flip"><div>{img("interior", "Concept of a finished interior with smooth wall panels")}</div><div><span class="tag">Step 6</span><h2>Close in</h2><p>Insulation, weather barrier, cladding, windows, interior panels, floors, cabinets and fixtures go on. The module leaves looking finished inside and out.</p></div></section>
<section class="sec split"><div>{img("test", "Concept of a blower door airtightness test on a finished module")}</div><div><span class="tag">Step 7</span><h2>Test every module</h2>
<ul class="ticks" style="grid-template-columns:1fr"><li>Water lines pressure tested and drains flow tested</li><li>Every circuit tested; arc-fault and ground-fault protection checked</li><li>Air-tightness tested with a blower door</li><li>Sprinkler lines pressure tested</li><li>Inspection by the state's third-party agency and a label on each module, where the state runs a modular program</li></ul>
{src(S_BLOW, S_NY, S_ICC)}</div></section>
<section class="sec split flip"><div>{img("team", "Concept of a factory team standing beside a finished module")}</div><div><h2>Better work, indoors</h2><p>Building indoors means no rain on open walls, no working at heights in the wind, steady hours and the same tools every day. Everyone on our line works for Everbuilt, part-time, for a guaranteed wage plus daily bonuses. Our first warehouse and factory is opening in Bradenton, Florida.</p><a class="btn ghost" href="/careers/">Join our team in Bradenton</a></div></section>
<section class="sec"><h2>An honest warning from history</h2><p class="sub">Others have tried to own every step of home building and failed. Katerra raised a fortune and closed in 2021 after growing too fast with too many products. We are doing the same thing on purpose, so we will grow slowly, keep one module family and get one factory right before a second.</p>{src(S_KAT, S_MCK)}</section>"""
    write(os.path.join(OUT, "factory", "index.html"), pg("Factory | Everbuilt", "How Everbuilt makes homes: recover, make, machine cut, frame, fit systems, close in and test every module under one roof. Nothing is cut on site.", body, "/factory/"))


# ---------------------------------------------------------------- materials
MATS = [
    ("Structural profiles", "profiles", "Studs, joists, beams and rafters", [
        "Pultruded glass-fiber reinforced recycled polymer, in a small set of standard shapes.",
        "Glass fiber for stiffness; mineral fillers for heat resistance and less creep.",
        "Shorter spans and closer spacing than wood, set by tests, not guesses.",
        "Bolted and bonded joints with slotted holes so parts can move with heat.",
        "Designed to ASCE/SEI 74 methods for pultruded composite structures."],
     "Full-size bending, creep (years, not weeks), heat, fatigue and connection tests on every shape, plus the structural-grade plastic lumber tests in ASTM D7568 and expansion tests in ASTM D6341.",
     [S_ASCE74, S_ERDC, S_D7568, S_D6341, S_CREEP]),
    ("Wall panel", "panel", "Exterior walls", [
        "Composite rainscreen cladding outside, then a drainage and drying gap.",
        "Vapor-open weather barrier and composite structural sheathing.",
        "Mineral-wool insulation core, which does not burn, in place of foam.",
        "A service gap for wires and pipes, then the interior panel."],
     "Racking, wind pressure, water penetration and full-scale fire tests, including an NFPA 285 style test even where the code does not demand it. A year of outdoor exposure on a test module.",
     [S_285, S_VAPOR, S_AIR, S_SIPS]),
    ("Interior panel", "interior", "Instead of drywall", [
        "A smooth, mineral-filled composite panel with fire-retardant chemistry free of halogens.",
        "Clips onto the frame with hidden fasteners; any panel can be removed and replaced.",
        "Finished in the factory; no tape, mud, sanding or paint on site.",
        "Must perform as a thermal barrier the way half-inch gypsum does."],
     "ASTM E84 flame spread and smoke, the thermal-barrier tests the code asks for over any plastic, smoke toxicity, moisture and impact tests. Some drywall replacements have failed by soaking up moisture, so we test for that too.",
     [S_E84, S_R316, S_NIST, S_MGO]),
    ("Roof", "roof", "Rafters, deck and surface", [
        "Composite rafters and deck built as finished cassettes.",
        "Standing-seam composite roof surface with a UV-stable cap layer.",
        "Mineral-wool insulation and a ventilated layer under the surface.",
        "Strapped to the walls with continuous tie-downs for high wind.",
        "Ready for solar panels."],
     "Uplift and impact tests, UV aging, fire exposure from above, and a full storm season on a test module.",
     [S_IRMA, S_SOLAR]),
    ("Windows and doors", "window", "Frames we make", [
        "Pultruded glass-fiber composite frames, which barely move with heat.",
        "Triple glazing; impact glass for storm areas.",
        "Fitted and sealed in the factory, never on site."],
     "Air, water and wind pressure tests on every frame type.",
     [S_PHIUS]),
    ("Floors and foundation", "foundation", "From the ground up", [
        "Composite floor cassettes with a water-resistant deck.",
        "Steel screw piles from recycled steel and composite beams we make.",
        "Raised above flood levels where needed, with materials that can get wet and be cleaned."],
     "Load and vibration tests on floors; pile load tests on each site.",
     [S_TB2, S_DUR]),
]


def materials():
    parts = []
    for n, (t, im, who, specs, test, links) in enumerate(MATS):
        flip = " flip" if n % 2 else ""
        lis = "".join(f"<li>{esc(x)}</li>" for x in specs)
        parts.append(f"""<section class="dz"><div class="split{flip}"><div>{img(im, t + " concept")}</div><div><span class="tag">{esc(who)}</span><h2>{esc(t)}</h2><ul class="ticks">{lis}</ul><p><b>How we test it:</b> {esc(test)}</p>{src(*links)}</div></div></section>""")
    body = f"""<section class="hero"><div><span class="eyebrow">Materials</span><h1 class="sm">Synthetic, recycled and renewed</h1>
<p class="lede">Every Everbuilt part is made from recovered plastic, glass fiber, mineral fillers and recycled metal, turned into new material in our own plant. No wood, no drywall and no reclaimed old parts.</p>{PRE}</div>
{img("pellets", "Concept of recycled pellets with glass fiber", True)}</section>
<section class="sec">{wall_svg()}</section>
{''.join(parts)}
<section class="sec"><h2>The science, plainly</h2><div class="cards">
<div class="card"><h3>Why glass fiber</h3><p>Plain recycled plastic is too bendy for a house frame. Glass fiber and mineral fillers raise stiffness and slow creep, as Army and university bridge work showed.</p></div>
<div class="card"><h3>Creep</h3><p>Plastic slowly stretches under a load that never goes away. We design members to carry a small share of their short-term strength and test them for years.</p></div>
<div class="card"><h3>Heat</h3><p>Plastic grows with heat several times more than wood, and its binder softens at fairly low temperatures. Joints slide, spans stay short and fire protection is built in.</p></div>
<div class="card"><h3>Moisture</h3><p>Plastic skins stop vapor, which can trap water in a wall. Our wall breathes outward through a ventilated gap and a vapor-open membrane.</p></div>
<div class="card"><h3>Sun</h3><p>Sunlight breaks plastic down. Every outside surface has a UV-stable cap and can be swapped.</p></div>
<div class="card"><h3>Shedding</h3><p>Plastic can shed tiny particles and leach additives. Indoors, our surfaces are hard, sealed and tested; we pick chemistry that sheds as little as possible.</p></div></div>
{src(S_RUT, S_GFRP, S_CREEP, S_HOT, S_VAPOR, S_MICRO, S_FRONT)}</section>
<section class="sec split"><div>{img("sprinkler", "Concept of a concealed fire sprinkler and alarm on a ceiling")}</div><div><h2>Fire, first</h2><p>Fire is the hardest question for a synthetic home. Rooms full of synthetic materials reach deadly conditions faster, and most fire deaths come from smoke. So we design in layers:</p>
<ul class="ticks" style="grid-template-columns:1fr"><li>Mineral-wool cores that do not burn</li><li>Interior panels that must pass the same thermal-barrier and flame-spread tests as drywall</li><li>Halogen-free fire-retardant chemistry, tested for smoke toxicity</li><li>Fire sprinklers in every home</li><li>Linked smoke and carbon monoxide alarms in every room</li></ul>
<p>Home sprinklers cut the risk of dying in a home fire sharply, according to national fire data.</p>{src(S_UL, S_NIST, S_SPRK, S_USFA)}</div></section>
<section class="sec"><h2>Is it really greener?</h2><p class="sub">Not automatically. Plastic made into a house is kept out of landfills for a long time, but making composites takes energy, and only a small share of plastic is recycled today. We will publish the full material and energy count for each home once we can measure it, and we design every part to be taken apart and remade, not thrown away.</p>{src(S_EPA, S_OECD, S_FRONT, S_EMF)}</section>"""
    write(os.path.join(OUT, "materials", "index.html"), pg("Materials | Everbuilt", "Everbuilt's materials: glass-fiber reinforced recycled-polymer framing, mineral-wool wall panels, composite interior panels instead of drywall, composite roofs and windows. Plus fire, creep, heat and moisture science.", body, "/materials/"))


# ---------------------------------------------------------------- systems
SYS = [
    ("plumbing", "Plumbing", "spine", [
        "One service wall in the core module; kitchen, bath and laundry are back to back with it.",
        "Home-run manifold: one supply line to each fixture, each with its own shutoff.",
        "Drinking-water lines made to the drinking-water safety standard, flushed and tested before shipping.",
        "Drain lines with recycled content, molded fittings and cleanouts behind access doors.",
        "Smart water meter on the main line; leak sensors at every fixture close a motorized main valve on their own.",
        "Our own electric tankless water heater in the service wall. No tank anywhere in the house.",
        "Push-fit couplings at every module seam; pressure tested in the factory and again on site."],
     "Some new plastic pipe has released odors and chemicals into water, and it varies by maker, so we test our own pipe and flush every home before move-in.",
     [S_CORE, S_PEXG, S_PEX, S_PURDUE, S_IPC, S_TANKLESS, S_LEAK, S_III]),
    ("hotwater", "Hot water, no tank", "tankless", [
        "An electric tankless water heater we design and build from scratch. No tank anywhere in the house.",
        "Heats water only as it flows, so nothing sits hot in a tank losing heat all day.",
        "Several heating chambers that switch on in stages to match the flow, with a flow sensor and fine temperature control.",
        "Heating elements in slide-out cartridges that can be swapped without tools after the water is shut off.",
        "Lives in the service wall, next to the manifold, so hot water reaches the kitchen and bath fast.",
        "Wired on its own breakers and tested in the factory with the rest of the core.",
        "Smart controls on the home hub: set temperature, see hot water use and get alerts for faults and scale.",
        "Water hardness tested at every site; a softener or scale filter where water is hard, and valves for easy flushing.",
        "Stores almost no water, so there is little warm standing water for Legionella to grow in; short pipe runs keep it that way."],
     "The honest part: a whole-house electric tankless heater needs a lot of power at once. Our draft design is about 27 to 36 kW, which is about 110 to 150 amps at 240 volts, more than many whole homes use at peak. So every Everbuilt home gets a large electrical service, often 200 amps or more, and smart load control. In cold places the water comes in colder, so the same heater gives less hot water per minute. A heat pump water heater uses less energy overall; we chose tankless for no tank, endless hot water and a small size, and we say so plainly.",
     [S_TANKLESS, S_IAEI, S_PANEL, S_SIZE, S_UEF, S_PQ, S_HARD, S_LEGION]),
    ("electrical", "Electrical", "electrical", [
        "Wiring harnesses made and tested on our bench, with keyed plug-together connectors at every module seam.",
        "Our own smart panel and data hub in the service wall, not a standard breaker box; arc-fault and ground-fault protection where the code asks.",
        "Large electrical service sized for the tankless water heater, with smart load control so the car charger pauses while hot water runs.",
        "Wires run in channels behind interior panels, never stapled into a wall you cannot open.",
        "Solar-ready roof and conduit, battery-ready and car-charger-ready panel space.",
        "LED lighting and low-voltage data to every room."],
     "Factory wiring must match the edition of the electrical code where each home goes, and plug-together systems need listing by a testing lab before they ship.",
     [S_NEC, S_AFCI, S_ZERH, S_SOLAR]),
    ("smart-panel", "Smart panel", "smartpanel", [
        "Our own smart electrical panel, not a standard breaker box. Every circuit is measured, and the big ones can be switched and scheduled.",
        "Built-in load control: when the tankless heater runs, the car charger and other big loads pause for those minutes, so the house stays inside its service size.",
        "Shows live and past power use per circuit on the home screen and any phone, with no account needed.",
        "Ready for solar, a home battery and two-way car charging; can keep chosen circuits running in an outage when a battery is added.",
        "Listed as a power control system, so its load control counts in the home's service size under the electrical code.",
        "Can join utility demand-response programs if the owner opts in.",
        "Arc-fault and ground-fault protection as the code requires; breakers still trip on their own even if the electronics fail.",
        "Must be tested and listed by a testing lab before it ships."],
     "Smart panels and load control are new, and codes now allow energy management systems to limit a home's peak load. Ours has to earn its listing like any other panel, and the safety parts never depend on software.",
     S_SMARTPANEL),
    ("lighting", "Smart lighting in every fixture", "lighting", [
        "Every light fixture we install is our own LED fixture with a smart driver built in. No bulbs to swap for smart bulbs later.",
        "Dimmable and tunable from warm to cool white; gentle warm light in the evening by default.",
        "Real wall switches that always work, even with the network down.",
        "Occupancy and daylight sensors in halls, baths and closets so lights turn off on their own.",
        "Every fixture speaks Matter over Thread, so it works with any compatible home system."],
     "LED lighting uses far less energy than old bulbs, and controls cut more. Research on color-tuned light and sleep is promising but mixed, so we make it a gentle default, not a health claim.",
     S_LIGHT),
    ("smart-home", "One smart home, local first", "hub", [
        "Everything we put in the house is smart: panel, lights, heat pump, fresh air, tankless heater, water shutoff, leak sensors, smoke and CO alarms, locks, shades and the door camera.",
        "One home hub in the service wall runs it all locally. The house keeps working with the internet off.",
        "Open standards only: Matter over Thread and Wi-Fi. Any Matter app or controller can join; nothing is locked to us.",
        "Leak sensors under every sink and fixture close the main water valve automatically.",
        "Passkeys only for sign-in, no passwords; no cameras inside the home; data stays in the house unless the owner chooses to share it.",
        "Security updates for the life of the home; if we ever stopped, everything keeps working locally."],
     "Smart devices have stopped working when a company shut its cloud down. Local control and open standards are how we avoid that, and we follow public security baselines for connected devices.",
     S_HOME),
    ("air", "Heating, cooling and fresh air", "heatpump", [
        "Ducted heat pump for heating and cooling, sized for a very tight house.",
        "Energy recovery ventilator for steady fresh air, filtered.",
        "Short, sealed ducts inside the insulated envelope.",
        "Smart thermostat in every zone on the home hub; filter and fault alerts from the heat pump and fresh-air unit.",
        "Air-tightness tested in the factory and after joining."],
     "Modern heat pumps work in cold climates, though output drops as it gets colder; a tight house needs planned fresh air to stay healthy.",
     [S_ASHP, S_COLD, S_VENT, S_BLOW, S_PHIUS, S_THERMO]),
    ("fire", "Fire protection", "sprinkler", [
        "A residential fire sprinkler system in every home, fed from the service wall.",
        "Hardwired, interconnected smart smoke and carbon monoxide alarms in every room, built to the newest UL 217 edition; they also alert phones and the home hub.",
        "Non-burning wall cores and fire-tested interior panels."],
     "We treat sprinklers as part of the house, not an add-on.",
     [S_SPRK, S_USFA, S_UL, S_ALARM]),
    ("envelope", "Roof, walls and water", "roof", [
        "Rainscreen walls that drain and dry.",
        "Roof cassettes with continuous tie-downs for high wind.",
        "Materials that can get wet in a flood and be cleaned.",
        "Every seam gasketed, taped and covered."],
     "Storm studies show roofs, openings and connections decide how well homes survive; modular homes have done well in some hurricanes, but it depends on design and installation.",
     [S_FEMA490, S_IRMA, S_TB2, S_AIR]),
]


def systems():
    parts = []
    for n, (k, t, im, specs, note, links) in enumerate(SYS):
        flip = " flip" if n % 2 else ""
        lis = "".join(f"<li>{esc(x)}</li>" for x in specs)
        parts.append(f"""<section class="dz" id="{k}"><div class="split{flip}"><div>{img(im, t + " concept")}</div><div><span class="tag">Built in</span><h2>{esc(t)}</h2><ul class="ticks">{lis}</ul><p>{esc(note)}</p>{src(*links)}</div></div></section>""")
    jump = "".join(f'<a href="#{k}">{esc(t)}</a>' for k, t, *_ in SYS)
    body = f"""<section class="hero"><div><span class="eyebrow">Systems</span><h1 class="sm">Plumbing, power and air, made by us</h1>
<p class="lede">We make and fit every system in the house ourselves: water and drains, our own tankless hot water, a smart panel, a smart light in every fixture, heating, cooling, fresh air, fire sprinklers, alarms and one local home hub. Everything in the house is smart. All of it is fitted while the walls are open and tested before the module leaves.</p>{PRE}
<div class="jump">{jump}</div></div>
{img("spine", "Concept of the service wall in an Everbuilt core module", True)}</section>
<section class="sec">{OWN}{systems_svg()}</section>
{''.join(parts)}
<section class="sec split"><div>{img("connector", "Concept of quick-connect water and electrical couplings at a module seam")}</div><div><h2>The seam hatch</h2><p>Every module seam has the same small hatch. Inside it, water lines push together, drains couple with a gasket, the wiring harness plugs in with a keyed connector and duct sleeves seal. Our crew joins a seam in under an hour, and it can be opened again later.</p>
<p>Because every pipe and wire is reachable, a part can be swapped without tearing open a wall.</p></div></section>"""
    write(os.path.join(OUT, "systems", "index.html"), pg("Systems | Everbuilt", "Everbuilt makes and fits every system in the house: plumbing, electric tankless hot water, a smart panel, smart lighting, heat pumps, fresh air, fire sprinklers, alarms and a local smart home hub, all tested in the factory and joined on site with plug-together connections.", body, "/systems/"))


# ---------------------------------------------------------------- open designs
DESIGNS = [
    ("modules", "modules", "Module family", "System", [
        "Core, room, roof cassette, porch and foundation modules.",
        "Planning sizes: up to about 14 ft wide and 56 ft long, under highway height limits on a low trailer.",
        "One seam detail for every joint, with a service hatch.",
        "Every home drawn so a module can be added later."],
     "Plan: build one core and one room module, join and unjoin them ten times, and measure leaks, alignment and time.",
     [S_MCK, S_NIBS]),
    ("profiles", "profiles", "Structural profile system", "Structure", [
        "Glass-fiber reinforced recycled-polymer studs, joists, beams and rafters in a few standard shapes.",
        "Pre-drilled slotted bolt holes; bonded and bolted joints.",
        "Spans and spacing set from full-scale tests."],
     "Plan: full-size bending, creep, heat and connection tests on every shape; seek an evaluation report through the code's alternative-materials route.",
     [S_ASCE74, S_ERDC, S_ALT, S_D7568]),
    ("wall", "panel", "Wall panel", "Envelope", [
        "Rainscreen cladding, drying gap, vapor-open membrane, composite sheathing, framed mineral-wool core, service gap, interior panel.",
        "Window and door openings cut by machine, frames fitted in the factory."],
     "Plan: racking, wind, water and full-scale fire tests; a year of outdoor exposure.",
     [S_285, S_VAPOR, S_AIR]),
    ("interior", "interior", "Interior panel system", "Interior", [
        "Mineral-filled composite panels that clip on with hidden fasteners.",
        "Factory finished; any panel removable.",
        "Must match the thermal-barrier performance of half-inch gypsum."],
     "Plan: flame spread, thermal barrier, smoke toxicity, moisture and impact tests.",
     [S_E84, S_R316, S_MGO]),
    ("roof", "roof", "Roof cassette", "Roof", [
        "Composite rafters and deck, mineral-wool insulation, vented layer, standing-seam composite surface.",
        "Continuous tie-downs to the walls; solar-ready."],
     "Plan: uplift, impact, UV aging and fire-from-above tests.",
     [S_IRMA, S_SOLAR]),
    ("core", "spine", "Service core", "Systems", [
        "Service wall with manifold, our electric tankless water heater, smart panel, home hub, air handler, fresh-air unit and sprinkler riser.",
        "Molded one-piece bathroom and kitchen wall back to back.",
        "Every part behind an access door."],
     "Plan: build the core first and run it for a year in our test bay, logging water, power and air quality.",
     [S_CORE, S_POD, S_TANKLESS]),
    ("tankless", "tankless", "Electric tankless water heater", "Hot water", [
        "Designed and built by us from scratch; no tank anywhere in the house.",
        "Draft size about 27 to 36 kW at 240 volts (about 110 to 150 amps), in three or four staged heating chambers.",
        "Rough flow at 36 kW: about 3 gallons a minute where incoming water is 40°F, about 5 where it is 70°F, heated to 120°F.",
        "Flow sensor, staged elements, fine temperature control, overheat and dry-fire cutoffs.",
        "Slide-out element cartridges and a scale filter; every part reachable in the service wall.",
        "Large electrical service with load control that pauses the car charger while hot water runs."],
     "Plan: bench-test flow, temperature steadiness, scale build-up and element life for a year, rate it with the federal efficiency test, and seek UL 499 listing by a testing lab before any heater ships.",
     [S_TANKLESS, S_IAEI, S_PANEL, S_SIZE, S_UL499]),
    ("smart-panel", "smartpanel", "Smart panel", "Electrical", [
        "Our own panel with per-circuit metering, switchable large circuits and built-in load control.",
        "Pauses car charging and other big loads while the tankless heater runs.",
        "Solar- and battery-ready; outage backup of chosen circuits with a battery.",
        "Breakers trip mechanically no matter what the software does."],
     "Plan: bench tests for metering accuracy, load-control response time and breaker trip curves; testing-lab listing before any panel ships.",
     S_SMARTPANEL),
    ("lighting", "lighting", "Smart light fixtures", "Lighting", [
        "Our own LED fixtures with built-in smart drivers; dimmable and tunable white.",
        "Matter over Thread; wall switches that always work locally.",
        "Occupancy and daylight sensing where it saves energy."],
     "Plan: flicker, color, dimming, lifetime and network-down tests on every fixture type.",
     S_LIGHT),
    ("hub", "hub", "Home hub and smart system", "Smart home", [
        "Local home hub and Thread border router in the service wall.",
        "Matter for every device; no account or cloud required.",
        "Automatic water shutoff on leaks; linked alarms; passkey sign-in.",
        "Security updates for the life of the home."],
     "Plan: run a full house of devices on the hub for a year with the internet unplugged half the time; outside security testing against public IoT baselines.",
     S_HOME),
    ("seam", "connector", "Seam hatch and connectors", "Systems", [
        "Push-fit water couplings, gasketed drain coupling, keyed harness connector, gasketed duct sleeve.",
        "Joined in under an hour, reopenable."],
     "Plan: pressure, pull-out, vibration and repeated join tests; listing by a testing lab for the electrical connector.",
     [S_PEXG, S_NEC]),
    ("electrical", "electrical", "Wiring harness", "Electrical", [
        "Bench-made harness for each module, tested before install.",
        "Arc-fault and ground-fault protection; solar, battery and car-charger ready."],
     "Plan: test every circuit at the bench and after joining.",
     [S_NEC, S_AFCI, S_ZERH]),
    ("air", "heatpump", "Heating, cooling and fresh air", "Air", [
        "Ducted heat pump, energy recovery ventilator, sealed ducts inside the envelope."],
     "Plan: blower-door and comfort tests in hot and cold seasons on the test module.",
     [S_ASHP, S_COLD, S_VENT]),
    ("fire", "sprinkler", "Fire protection", "Safety", [
        "Residential sprinklers in every home; linked smoke and carbon monoxide alarms."],
     "Plan: full-room burn test of a finished module at an outside fire lab before any home is sold.",
     [S_SPRK, S_UL, S_NIST]),
    ("foundation", "foundation", "Foundation", "Ground", [
        "Steel screw piles and composite beams; raised above flood level where needed."],
     "Plan: pile load tests on each site.",
     [S_TB2]),
    ("line", "factory", "Factory line", "Factory", [
        "Recover, make, cut, frame, systems, close in, test, ship.",
        "Steel jigs, CNC cutting, offcuts reground into new parts.",
        "Third-party inspection and labels where the state runs a modular program."],
     "Plan: publish the full equipment list and floor plan for the first plant.",
     [S_ICC, S_NY, S_MBI]),
]


def designs():
    jump = "".join(f'<a href="#{k}">{esc(t)}</a>' for k, _, t, *_ in DESIGNS)
    parts = []
    for n, (k, im, title, who, specs, test, links) in enumerate(DESIGNS):
        lis = "".join(f"<li>{esc(x)}</li>" for x in specs)
        flip = " flip" if n % 2 else ""
        extra = modules_svg() if k == "modules" else wall_svg() if k == "wall" else systems_svg() if k == "core" else factory_svg() if k == "line" else ""
        parts.append(f"""<section class="dz" id="{k}"><div class="split{flip}"><div>{img(im, title + " concept")}</div><div><span class="tag">{esc(who)}</span><h2>{esc(title)}</h2>
<ul class="ticks">{lis}</ul><p>{esc(test)}</p>{src(*links)}</div></div>{('<div style="margin-top:28px">' + extra + '</div>') if extra else ''}</section>""")
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Open designs</span><h1 class="sm">Every drawing, in the open</h1>
<p class="lede">The module family, structure, walls, interior panels, roof, service core, seam connectors, wiring, air, fire protection, foundation and factory line. Written so a builder anywhere can use them. Public domain: no license, no permission, no fee.</p>
<p class="notice"><b>Designs, not a finished home.</b> Nothing here has been built or tested to code yet. Anyone who builds from these designs must meet the building codes where they are and get every local approval.</p>
<div class="jump">{jump}</div></div></section>
{''.join(parts)}
<section class="sec"><h2>Build on it</h2><p class="sub">Drawings, test results and equipment lists will be posted here as each design matures. Use them, change them and share what you learn. Our designs and summaries are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>).</p><a class="btn" href="/research/">See the research</a></section>"""
    write(os.path.join(OUT, "designs", "index.html"), pg("Open designs | Everbuilt", "Everbuilt's open designs: module family, composite structure, wall and interior panels, roof cassettes, service core, seam connectors, wiring, heat pumps, fire sprinklers, foundation and factory line. Public domain.", body, "/designs/"))


# ---------------------------------------------------------------- shared pages
def shared():
    write(os.path.join(OUT, "fair-pay", "index.html"), pg("Fair pay and Bitcoin bonuses | Everbuilt", "How Everbuilt pays its team: part-time roles, a guaranteed wage, daily Bitcoin bonuses, no tipping, and plain-language Bitcoin education.", fair_pay(S), "/fair-pay/"))
    write(os.path.join(OUT, "careers", "index.html"), pg("Careers | Everbuilt", "Join our team at Everbuilt. Engineers, technicians, builders, plumbers, electricians and site crews all work for Everbuilt.", careers(S), "/careers/"))
    write(os.path.join(OUT, "careers", "careers.js"), CAREERS_JS)
    open(os.path.join(OUT, "careers", "index.html"), "a").write('<script src="careers.js" defer></script>\n')
    priv = """<section class="priv"><h1 class="sm">Privacy</h1><p>Everbuilt keeps this site simple. We use no cookies, no ads and no tracking scripts, and we never sell information.</p>
<h2>Visitor count</h2><p>The home page shows a simple visitor count. It stores a running total and a number in your own browser, nothing about who you are.</p>
<h2>What you send us</h2><p>If you send us a note on our careers page, we keep only what you write, and use it only to reply.</p>
<h2>Sign-in</h2><p>There is no sign-in on this site. If we ever add one, it will use passkeys only, with no passwords.</p>
<h2>Hosting</h2><p>This site is served by Cloudflare, which processes standard request data to deliver and protect it.</p></section>"""
    write(os.path.join(OUT, "privacy", "index.html"), pg("Privacy | Everbuilt", "How Everbuilt handles privacy.", priv, "/privacy/"))
    nf = '<section class="hero" style="grid-template-columns:1fr"><div><h1 class="sm">Page not found</h1><p class="lede">That page doesn’t exist.</p><a class="btn" href="/">Go home</a></div></section>'
    write(os.path.join(OUT, "404.html"), pg("Not found | Everbuilt", S["desc"], nf, "/404"))
    allp = ["/", "/homes/", "/factory/", "/materials/", "/systems/", "/designs/", "/fair-pay/", "/careers/", "/privacy/"]
    write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\nSitemap: https://everbuilt.ai/sitemap.xml\n")
    write(os.path.join(OUT, "sitemap.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://everbuilt.ai{p}</loc></url>" for p in allp + ["/research/"]) + "</urlset>\n")
    write(os.path.join(OUT, "llms.txt"), f"# Everbuilt\n\n> {S['llms']}\n\n" + "".join(f"- https://everbuilt.ai{p}\n" for p in allp + ["/research/"]))


if __name__ == "__main__":
    home(); homes(); factory(); materials(); systems(); designs(); shared()
    print("built everbuilt.ai")
    import subprocess as _sp, sys as _sys, pathlib as _pl
    _sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parents[2] / "tools/visitor-welcome/apply.py")], check=True)
