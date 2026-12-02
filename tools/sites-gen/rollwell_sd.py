"""Rollwell extra pages, run inside rollwell.py (exec'd; shares its globals).
Brad 2026-12-02: every Rollwell is built to drive itself: full sensors (cameras, radar, lidar), steering wheel kept.
Adds /self-driving/, /self-driving/library/ (open-source projects, each keeps its own license), /future/,
and diagrams drawn in HTML/SVG (theme-aware, no images needed). Research lives in tools/research-gen/more/rollwell_ai.py."""
import math, runpy

_RG = runpy.run_path(os.path.join(HERE, "..", "research-gen", "more", "rollwell_ai.py"))
SD_GROUPS = _RG["SD_GROUPS"]

DG_CSS = """<style>
.dg{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:18px;margin:8px 0 12px}
.dg svg{width:100%;height:auto;display:block}.dg figcaption{font-size:15px;color:var(--mut);padding:10px 6px 0}
.dg .t{fill:var(--fg);font:600 15px system-ui,-apple-system,sans-serif}.dg .s{fill:var(--mut);font:13px system-ui,-apple-system,sans-serif}
.dg .h{fill:var(--fg);font:700 17px system-ui,-apple-system,sans-serif}
.dg .box{fill:var(--soft);stroke:var(--line);stroke-width:1.5}.dg .boxa{fill:var(--a);stroke:none}.dg .ta{fill:var(--aT);font:700 15px system-ui,-apple-system,sans-serif}
.dg .ln{stroke:var(--mut);stroke-width:2;fill:none}.dg .la{stroke:var(--a);stroke-width:2.5;fill:none}.dg .car{fill:var(--fg);opacity:.9}
.dg .c1{fill:#2f8fd8;fill-opacity:.16;stroke:#2f8fd8;stroke-width:1.5}.dg .c2{fill:#e0782f;fill-opacity:.16;stroke:#e0782f;stroke-width:1.5}
.dg .c3{fill:#16a37f;fill-opacity:.18;stroke:#16a37f;stroke-width:1.5}.dg .c4{fill:#8a5cd6;fill-opacity:.12;stroke:#8a5cd6;stroke-width:1.5;stroke-dasharray:6 5}
.dg .k1{fill:#2f8fd8}.dg .k2{fill:#e0782f}.dg .k3{fill:#16a37f}.dg .k4{fill:#8a5cd6}
.lib{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px}.lib .card h3{font-size:17px;word-break:break-word}.lib .card h3 a{color:var(--a)}
.lic{display:inline-block;font-size:13px;font-weight:700;background:var(--soft);border-radius:999px;padding:3px 10px;margin:0 0 8px}
</style>"""

_pg0 = pg
def pg(title, desc, body, path, ld=None):
    out = _pg0(title, desc, body, path, ld)
    return out.replace("</head>", DG_CSS + "</head>", 1)


def fig(svg, cap):
    return f'<figure class="dg">{svg}<figcaption>{esc(cap)}</figcaption></figure>'


def wedge(cx, cy, r, a0, a1, cls):
    """Sector from angle a0 to a1 (degrees, 0 = up/forward, clockwise)."""
    def pt(a):
        t = math.radians(a - 90)
        return cx + r * math.cos(t), cy + r * math.sin(t)
    x0, y0 = pt(a0); x1, y1 = pt(a1)
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f'<path class="{cls}" d="M{cx} {cy} L{x0:.1f} {y0:.1f} A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f} Z"/>'


def car_top(cx, cy, w=46, h=96):
    return (f'<rect class="car" x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="16"/>'
            f'<rect x="{cx-w/2+6}" y="{cy-h/2+18}" width="{w-12}" height="20" rx="6" fill="var(--card)" opacity=".55"/>')


# ---------------------------------------------------------------- diagrams
def d_sensors():
    cx, cy = 640, 340
    g = [f'<circle class="c4" cx="{cx}" cy="{cy}" r="150"/>']
    g.append(wedge(cx, cy, 300, -60, 60, "c3"))                       # forward lidar
    g.append(wedge(cx, cy, 310, -14, 14, "c1"))                       # tele camera
    g += [wedge(cx, cy, 220, -40, 40, "c1"), wedge(cx, cy, 170, 40, 140, "c1"), wedge(cx, cy, 170, 220, 320, "c1"), wedge(cx, cy, 190, 150, 210, "c1")]
    g.append(wedge(cx, cy, 290, -9, 9, "c2"))                         # imaging radar
    g += [wedge(cx, cy, 120, a, a + 80, "c2") for a in (10, 100, 190, 280)]  # corner radars
    g.append(car_top(cx, cy))
    leg = [("k3", "Lidar, forward, about 250 m"), ("k1", "Cameras, all around, out to about 250 m ahead"), ("k2", "Radar, long-range front plus four corners"), ("k4", "Close-range surround cameras for parking")]
    LH = ('<div style="display:flex;flex-wrap:wrap;gap:8px 20px;padding:4px 6px 0;font-size:15px">'
          + "".join(f'<span><svg width="14" height="14" style="width:14px;height:14px;display:inline-block;vertical-align:-2px;margin-right:6px"><rect class="{k}" width="14" height="14" rx="4"/></svg>{esc(t)}</span>' for k, t in leg) + '</div>')
    return fig(f'<svg viewBox="320 0 640 560" role="img" aria-label="Top-down view of a Rollwell and the areas its lidar, cameras and radars cover">{"".join(g)}'
               f'<text class="s" x="{cx}" y="22" text-anchor="middle">forward</text></svg>',
               "Sensor coverage, top-down, not to scale. Every direction is seen by at least two kinds of sensor, so one blinded sensor never leaves a blind spot.").replace("<figcaption>", LH + "<figcaption>", 1)


def flow(steps, y=60, w=150, gap=26, x0=20, accent=()):
    out = []
    for i, (a, b) in enumerate(steps):
        x = x0 + i * (w + gap)
        acc = i in accent
        out.append(f'<rect class="{"boxa" if acc else "box"}" x="{x}" y="{y}" width="{w}" height="86" rx="16"/>'
                   f'<text class="{"ta" if acc else "t"}" x="{x+w/2}" y="{y+36}" text-anchor="middle">{esc(a)}</text>'
                   f'<text class="{"ta" if acc else "s"}" x="{x+w/2}" y="{y+60}" text-anchor="middle" style="font-weight:400">{esc(b)}</text>')
        if i < len(steps) - 1:
            ax = x + w + 3
            out.append(f'<path class="la" d="M{ax} {y+43} h{gap-8}"/><path d="M{ax+gap-8} {y+37} l8 6 -8 6z" fill="var(--a)"/>')
    return "".join(out)


def d_stack():
    top = flow([("Sensors", "see all around"), ("Perception", "one 3D map"), ("Prediction", "where things go"), ("Planning", "the safest path"), ("Control", "steer, brake, go"), ("Car", "two of each part")], y=40, w=112, gap=20)
    mon = ('<rect class="box" x="20" y="190" width="772" height="74" rx="16" style="stroke:var(--a);stroke-dasharray:6 5"/>'
           '<text class="t" x="406" y="222" text-anchor="middle">Safety monitor: separate computer, simple rules (safe distance, right of way)</text>'
           '<text class="s" x="406" y="246" text-anchor="middle">checks every plan; if a plan breaks a rule or a part fails, it brings the car to a safe stop</text>'
           '<path class="ln" d="M406 126 V190" style="stroke-dasharray:4 4"/><path class="ln" d="M698 190 V126" style="stroke-dasharray:4 4"/>')
    return fig(f'<svg viewBox="0 0 812 284" role="img" aria-label="Self-driving software stack">{top}{mon}</svg>',
               "How a Rollwell drives: sense, understand, predict, plan, act. A separate safety monitor can overrule the plan.")


def d_loop():
    nodes = [("Drive", "fleet and test cars"), ("Catch", "rare or hard moments"), ("Label", "people and tools"), ("Train", "new models"), ("Simulate", "millions of scenes"), ("Shadow", "runs silently first"), ("Release", "if proven safer")]
    cx, cy, r = 400, 260, 185
    out = [f'<circle cx="{cx}" cy="{cy}" r="{r}" class="ln" style="stroke-dasharray:5 6"/>',
           f'<text class="h" x="{cx}" y="{cy-6}" text-anchor="middle">The data loop</text><text class="s" x="{cx}" y="{cy+18}" text-anchor="middle">every mile makes the next one safer</text>']
    for i, (a, b) in enumerate(nodes):
        t = math.radians(i * 360 / len(nodes) - 90)
        x, y = cx + r * math.cos(t), cy + r * math.sin(t)
        out.append(f'<rect class="{"boxa" if i == 6 else "box"}" x="{x-68:.0f}" y="{y-30:.0f}" width="136" height="60" rx="14"/>'
                   f'<text class="{"ta" if i == 6 else "t"}" x="{x:.0f}" y="{y-4:.0f}" text-anchor="middle">{esc(a)}</text>'
                   f'<text class="{"ta" if i == 6 else "s"}" x="{x:.0f}" y="{y+16:.0f}" text-anchor="middle" style="font-weight:400">{esc(b)}</text>')
    return fig(f'<svg viewBox="0 0 800 520" role="img" aria-label="Data loop for improving self-driving">{"".join(out)}</svg>',
               "Owners choose whether their car shares driving clips. Shared data is stripped of faces and plates before anyone sees it.")


def d_levels():
    lv = [("0", "No automation", "warnings only"), ("1", "One assist", "cruise or lane help"), ("2", "Hands on", "steers and brakes, you watch"),
          ("3", "Eyes off", "drives in set conditions, you take over when asked"), ("4", "No driver needed", "in its mapped area and conditions"), ("5", "Anywhere", "no limits (research)")]
    ours = {2: "First cars", 3: "Highway goal", 4: "City goal"}
    out = []
    for i, (n, a, b) in enumerate(lv):
        x = 20 + i * 128; acc = i in ours
        out.append(f'<rect class="{"boxa" if acc else "box"}" x="{x}" y="40" width="116" height="150" rx="16"/>'
                   f'<text class="{"ta" if acc else "h"}" x="{x+58}" y="80" text-anchor="middle" style="font-size:30px">{n}</text>'
                   f'<text class="{"ta" if acc else "t"}" x="{x+58}" y="112" text-anchor="middle" style="font-size:13px">{esc(a)}</text>')
        words, line, lines = b.split(), "", []
        for w in words:
            if len(line + " " + w) > 17: lines.append(line); line = w
            else: line = (line + " " + w).strip()
        lines.append(line)
        for j, l in enumerate(lines):
            out.append(f'<text class="{"ta" if acc else "s"}" x="{x+58}" y="{136+j*16}" text-anchor="middle" style="font-weight:400;font-size:12px">{esc(l)}</text>')
        if acc:
            out.append(f'<text class="t" x="{x+58}" y="216" text-anchor="middle" style="fill:var(--a)">{ours[i]}</text>')
    return fig(f'<svg viewBox="0 0 800 236" role="img" aria-label="SAE levels of driving automation and Rollwell\'s path">{"".join(out)}</svg>',
               "The SAE levels of driving automation (SAE J3016), and our path through them. The steering wheel and pedals stay at every level.")


def d_redundancy():
    rows = ["Computer", "Power supply", "Brakes", "Steering motor", "Sensors (overlap)", "Network"]
    out = ['<text class="h" x="210" y="34" text-anchor="middle">Path A</text><text class="h" x="590" y="34" text-anchor="middle">Path B</text>']
    for i, r in enumerate(rows):
        y = 52 + i * 52
        out.append(f'<rect class="box" x="110" y="{y}" width="200" height="40" rx="12"/><text class="t" x="210" y="{y+26}" text-anchor="middle">{esc(r)}</text>'
                   f'<rect class="box" x="490" y="{y}" width="200" height="40" rx="12"/><text class="t" x="590" y="{y+26}" text-anchor="middle">{esc(r)}</text>'
                   f'<path class="la" d="M314 {y+20} H486" style="stroke-dasharray:5 5"/>')
    out.append('<text class="s" x="400" y="380" text-anchor="middle">If anything on one path fails, the other can still steer, brake and stop the car safely.</text>')
    return fig(f'<svg viewBox="0 0 800 400" role="img" aria-label="Two independent paths for computing, power, braking and steering">{"".join(out)}</svg>',
               "Fail-operational design: two of everything that matters, so a single failure never leaves the car without brakes or steering.")


def d_safety():
    layers = [("Field data and crash reporting", "learn from every mile, report every covered crash", 260), ("Independent safety case (UL 4600)", "an argument, with evidence, that it is safe enough", 215),
              ("Limits of the system (ISO 21448)", "find and shrink the situations it can't handle", 170), ("Parts that fail safely (ISO 26262)", "every fault detected and handled", 125), ("Driving rules (safe distance, right of way)", "checked every moment", 80)]
    out = []
    for i, (a, b, r) in enumerate(layers):
        out.append(f'<circle cx="300" cy="290" r="{r}" class="{"boxa" if i == 4 else "box"}" style="fill-opacity:{1 if i == 4 else .55 + i*.1}"/>')
    for i, (a, b, r) in enumerate(layers):
        y = 60 + i * 64
        out.append(f'<path class="ln" d="M{300 + (r if i < 4 else 60)} {290 - (r - 25 if i < 4 else 0)} L560 {y}" style="stroke-dasharray:3 4"/>'
                   f'<text class="t" x="570" y="{y}">{esc(a)}</text><text class="s" x="570" y="{y+20}">{esc(b)}</text>')
    out.append('<text class="ta" x="300" y="296" text-anchor="middle">The car</text>')
    return fig(f'<svg viewBox="0 0 900 560" role="img" aria-label="Layers of safety around the self-driving system">{"".join(out)}</svg>',
               "Layers of safety, from the rules the car checks every moment to the public data we publish about every mile.")


def d_crash():
    bars = [("Driver", 94), ("Vehicle", 2), ("Environment", 2), ("Unknown", 2)]
    out = []
    for i, (a, v) in enumerate(bars):
        y = 30 + i * 52; w = v * 5.4
        out.append(f'<text class="t" x="140" y="{y+24}" text-anchor="end">{a}</text><rect class="{"boxa" if i == 0 else "box"}" x="152" y="{y}" width="{max(w,6)}" height="34" rx="8"/>'
                   f'<text class="t" x="{160+max(w,6)}" y="{y+24}">about {v}%</text>')
    return fig(f'<svg viewBox="0 0 800 250" role="img" aria-label="Critical reason before crashes, NHTSA 2015">{"".join(out)}</svg>',
               "The critical reason before U.S. crashes, from NHTSA's 2015 crash causation survey (rounded). NHTSA notes the critical reason is not always the cause or the person at fault.")


def d_platform():
    out = ['<path class="car" d="M60 230 C70 170 120 150 200 145 L300 100 H520 L640 150 C720 158 760 185 765 230 Z" style="opacity:.12"/>',
           '<path class="ln" d="M60 230 C70 170 120 150 200 145 L300 100 H520 L640 150 C720 158 760 185 765 230 Z"/>']
    for i in range(10):
        out.append(f'<rect class="boxa" x="{200+i*42}" y="236" width="36" height="22" rx="4" style="opacity:{.75 + (i%2)*.2}"/>')
    out += ['<circle cx="185" cy="262" r="46" class="box"/><circle cx="185" cy="262" r="18" class="boxa"/>',
            '<circle cx="640" cy="262" r="46" class="box"/><circle cx="640" cy="262" r="18" class="boxa"/>',
            '<rect class="c2" x="590" y="196" width="100" height="34" rx="8"/><rect class="c2" x="135" y="196" width="100" height="34" rx="8"/>',
            '<rect class="c3" x="378" y="88" width="64" height="14" rx="6"/>', '<rect class="c1" x="440" y="150" width="60" height="30" rx="6"/>']
    lab = [(410, 384, "Battery: identical LFP modules in a flat floor"), (640, 340, "Rear drive unit"), (185, 340, "Front drive unit (AWD)"),
           (410, 70, "Sensor bar: lidar and cameras"), (470, 140, "Computers (two)")]
    out += [f'<text class="t" x="{x}" y="{y}" text-anchor="middle">{esc(t)}</text>' for x, y, t in lab]
    return fig(f'<svg viewBox="0 0 820 400" role="img" aria-label="Side view of the Rollwell platform">{"".join(out)}</svg>',
               "The shared platform, side view: battery modules low between the axles, a drive unit at each end, sensors at the top of the windshield.")


def d_charge():
    pts = [(0, 10), (5, 28), (10, 44), (15, 57), (20, 67), (25, 75), (30, 80), (35, 85), (40, 89)]
    X = lambda m: 70 + m * 16; Y = lambda s: 300 - s * 2.6
    path = "M" + " L".join(f"{X(m):.0f} {Y(s):.0f}" for m, s in pts)
    grid = "".join(f'<path class="ln" d="M70 {Y(s):.0f} H720" style="opacity:.25"/><text class="s" x="60" y="{Y(s)+4:.0f}" text-anchor="end">{s}%</text>' for s in (0, 20, 40, 60, 80, 100))
    xt = "".join(f'<text class="s" x="{X(m):.0f}" y="324" text-anchor="middle">{m}</text>' for m in (0, 10, 20, 30, 40))
    return fig(f'<svg viewBox="0 0 760 350" role="img" aria-label="Target fast-charging curve">{grid}{xt}<path class="la" d="{path}" style="stroke-width:4"/>'
               f'<circle cx="{X(30)}" cy="{Y(80):.0f}" r="7" fill="var(--a)"/><text class="t" x="{X(30)+12}" y="{Y(80)-10:.0f}">10 to 80% in about 30 min (target)</text>'
               f'<text class="s" x="395" y="346" text-anchor="middle">minutes on a fast charger</text></svg>',
               "Target fast-charging curve. Charging slows as the battery fills to protect it; real times depend on the charger and temperature.")


def d_roadmap():
    st = [("Now", "Open designs, research, simulation"), ("Next", "Battery and drive unit on the bench"), ("Then", "Rolling chassis and sensor test car"),
          ("Then", "Prototypes, crash and closed-course tests"), ("Then", "Certify and build Rollwell One"), ("Later", "Highway and city self-driving, area by area")]
    out = ['<path class="la" d="M40 70 H780"/>']
    for i, (a, b) in enumerate(st):
        x = 60 + i * 140
        out.append(f'<circle cx="{x}" cy="70" r="12" class="{"boxa" if i == 0 else "box"}"/><text class="t" x="{x}" y="44" text-anchor="middle">{a}</text>')
        words, line, lines = b.split(), "", []
        for w in words:
            if len(line + " " + w) > 18: lines.append(line); line = w
            else: line = (line + " " + w).strip()
        lines.append(line)
        out += [f'<text class="s" x="{x}" y="{108+j*18}" text-anchor="middle">{esc(l)}</text>' for j, l in enumerate(lines)]
    return fig(f'<svg viewBox="0 0 820 170" role="img" aria-label="Rollwell roadmap">{"".join(out)}</svg>',
               "Our path, in order. We publish each step as it happens.")


def d_factory():
    return fig(f'<svg viewBox="0 0 812 170" role="img" aria-label="Factory flow">{flow([("Cells in", "tested on arrival"), ("Modules", "built and checked"), ("Pack", "sealed, tested"), ("Body", "one platform"), ("Marriage", "pack meets body"), ("Calibrate", "every sensor")], y=40, w=112, gap=20, accent=(5,))}</svg>',
               "Planned factory flow in Taylor, Texas. Every car's sensors are calibrated and tested before it leaves.")


SD_SENSORS = [
    ("Cameras", "12", "Eight driving cameras (forward wide, forward long-range, four side, two rear) and four close-range cameras for parking. Heated, washed and self-cleaning."),
    ("Lidar", "1 to 3", "A long-range lidar in the sensor bar at the top of the windshield on every car. Roam and Haul add two short-range side lidars for tight streets and trailers."),
    ("Radar", "5", "A long-range imaging radar in front and four corner radars. Radar sees through rain, fog and dust and measures speed directly."),
    ("Driver camera", "1", "An infrared camera watches whether the driver is paying attention when they need to be. Its images never leave the car."),
    ("Position", "GNSS + IMU", "Dual-band satellite positioning with an inertial sensor and wheel speeds, so the car knows where it is in tunnels and downtown."),
    ("Computers", "2", "Two independent driving computers with separate power. Either one alone can bring the car to a safe stop."),
]


def selfdriving():
    sens = "".join(f'<div class="card"><span class="lic">{esc(n)}</span><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, n, b in SD_SENSORS)
    body = f"""<section class="hero"><div><span class="eyebrow">Self-driving</span><h1 class="sm">Built to drive itself. You keep the wheel.</h1>
<p class="lede">Every Rollwell carries the full self-driving hardware from day one: cameras, radar, lidar and two computers. A steering wheel and pedals stay in every car, so you can always drive yourself or take over.</p>
<p class="notice"><b>In development.</b> No Rollwell drives itself today. Self-driving features turn on one at a time, only after they are proven safe and allowed by law where you are. We will never call a feature self-driving if you need to watch the road.</p>
<div class="jump"><a href="#sensors">Sensors</a><a href="#stack">How it drives</a><a href="#levels">Levels</a><a href="#safety">Safety</a><a href="#data">Data</a><a href="#open">Open source</a></div></div>
{img("sd-hero", "A sage-green Rollwell One on a highway at dusk with a slim sensor bar at the top of its windshield", True)}</section>
<section class="sec" id="sensors"><h2>Every sensor, on every car</h2><p class="sub">Cameras see color, signs and lights. Radar sees speed and works in bad weather. Lidar measures exact distance in the dark. Using all three means one blinded sensor never leaves the car blind.</p>
{d_sensors()}<div class="cards">{sens}</div></section>
<section class="sec split"><div>{img("sensor-bar", "Close-up of a slim black sensor bar at the top of an electric car windshield holding a lidar window and camera lenses")}</div><div><h2>Designed in, not bolted on</h2><p>The lidar and forward cameras sit in a slim bar at the top of the windshield, where the wipers keep them clear. Corner radars hide behind the bumpers. Side cameras sit in the mirror housings and fenders.</p>
<ul class="ticks"><li>Heaters and washers for every forward sensor</li><li>Each sensor replaceable on its own, with an open calibration procedure</li><li>Sensor health shown on the screen and in the diagnostic tool</li></ul></div></section>
<section class="sec" id="stack"><h2>How a Rollwell drives</h2><p class="sub">One learned system turns sensor data into a 3D picture of the world, predicts what everyone will do and plans a smooth, safe path. A separate safety computer checks every plan against simple driving rules.</p>
{d_stack()}{d_redundancy()}</section>
<section class="sec split flip"><div>{img("sd-cabin", "A relaxed driver sitting behind the steering wheel of a calm electric car cabin on the highway, hands resting near the wheel, a large center screen showing a simple 3D view of nearby cars")}</div><div><h2>The steering wheel stays</h2>
<p>Self-driving should make driving optional, not impossible. Every Rollwell keeps a steering wheel and pedals, and a firm touch on either always hands control back to you.</p>
<ul class="ticks"><li>The screen shows what the car sees and what it plans to do</li><li>Clear chimes and lights when the car hands control back, with time to take over</li><li>Driver attention checks whenever you need to watch the road</li><li>You choose which features are on</li></ul></div></section>
<section class="sec" id="levels"><h2>Levels, honestly</h2><p class="sub">Engineers describe self-driving in six levels. Our first cars will drive at level 2: the car steers, brakes and accelerates, and you watch the road. We are working toward level 3 on highways and level 4 in mapped areas, step by step.</p>{d_levels()}</section>
<section class="sec" id="safety"><h2>Safety first, and proven</h2><p class="sub">Self-driving has to be safer than a good human driver before we let it drive. We follow the international safety standards, publish our safety case, and report every crash the law covers.</p>
{d_safety()}{d_crash()}
<div class="cards"><div class="card"><h3>Simulation first</h3><p>Billions of simulated miles across Texas roads, weather and rare events, including sensors failing, before anything moves.</p></div>
<div class="card"><h3>Closed course next</h3><p>Then a private test track, with trained safety drivers and a reviewed safety plan.</p></div>
<div class="card"><h3>Public roads with safety drivers</h3><p>Then public roads, starting in Taylor and Austin, with a trained safety driver ready to take over.</p></div>
<div class="card"><h3>Open results</h3><p>Every crash, takeover and mile published openly, so anyone can check our work.</p></div></div></section>
<section class="sec" id="data"><h2>Learning from every mile</h2><p class="sub">The hardest moments on the road are rare. A fleet finds them, and each one teaches the next version of the software.</p>{d_loop()}
<div class="split"><div>{img("sd-sim", "Engineers watching a virtual electric car drive through a rainy simulated city on large screens, with colored outlines around pedestrians and cars")}</div><div><h3>Your car, your data</h3><p>Sharing driving clips is your choice, off unless you turn it on. Faces and license plates are blurred before anyone sees a clip, and you can see and delete what your car has shared.</p></div></div></section>
<section class="sec" id="open"><h2>Open source, all the way down</h2><p class="sub">Our driving software, safety case, test scenarios and results will be public. We build on the open-source work of thousands of researchers, and we give back the same way.</p>
<div class="btns"><a class="btn" href="/self-driving/library/">Open-source self-driving library</a><a class="btn ghost" href="/research/">All research</a></div></section>
<section class="sec"><h2>Questions</h2>
<details><summary>Will my Rollwell drive itself on day one?</summary><p>No. It will have the hardware and strong driver assistance on day one. Self-driving features come later, one at a time, as they are proven and approved where you live.</p></details>
<details><summary>Why lidar if cameras can drive?</summary><p>Lidar measures distance directly, day or night. Using cameras, radar and lidar together gives every direction a second opinion. Lidar costs have fallen a long way, and we think the extra safety is worth it.</p></details>
<details><summary>Can I always drive myself?</summary><p>Yes. Every Rollwell has a steering wheel and pedals, and you can switch self-driving features off.</p></details>
<details><summary>Who is responsible in a crash?</summary><p>When you are driving or supervising, you are. When a future Rollwell feature drives on its own in its approved conditions, we will say clearly that the car is responsible, as the law requires.</p></details></section>"""
    write(os.path.join(OUT, "self-driving", "index.html"), pg("Self-driving | Rollwell", "Every Rollwell is built to drive itself: 12 cameras, 5 radars, lidar and two computers, with a steering wheel kept in every car. How it works, how it stays safe, and the open-source research behind it.", body, "/self-driving/"))


def library():
    jump = "".join(f'<a href="#g{i}">{esc(t)}</a>' for i, (t, _) in enumerate(SD_GROUPS))
    secs = []
    for i, (t, items) in enumerate(SD_GROUPS):
        cards = "".join(f'<div class="card"><span class="lic">{esc(p.split(" · ")[1] if " · License: " in p else (y or "Paper"))}</span><h3><a href="{u}" rel="noopener">{esc(n)}</a></h3>'
                        f'<p style="font-size:14px;margin:0 0 6px">{esc(p.split(" · ")[0])}{(" · " + esc(y)) if y and " · License: " not in p else ""}</p><p>{esc(s)}</p></div>' for n, p, y, u, s in items)
        secs.append(f'<section class="sec" id="g{i}"><h2>{esc(t)}</h2><div class="lib">{cards}</div></section>')
    n = sum(len(x[1]) for x in SD_GROUPS)
    body = f"""<section class="hero" style="grid-template-columns:1fr"><div><span class="eyebrow">Self-driving library</span><h1 class="sm">Everything open about self-driving, in one place</h1>
<p class="lede">{n} papers, standards, laws, datasets and open-source projects on self-driving cars, each with a plain summary and a link to the original. Start anywhere.</p>
<p class="notice"><b>Whose is what.</b> Our summaries are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>). Every paper, dataset and project belongs to its authors and keeps its own license, shown on each card. Use each one under its own terms.</p>
<div class="jump">{jump}</div></div></section>
{''.join(secs)}"""
    write(os.path.join(OUT, "self-driving", "library", "index.html"), pg("Self-driving library | Rollwell", f"{n} self-driving papers, standards, laws, datasets and open-source projects, each summarized in plain words with its original license and link.", body, "/self-driving/library/"))


FUTURE = [
    ("pod", "Rollwell Pod", "A two-seat city car that parks itself", "Small enough for any street, with a steering wheel for when you want it. In its approved area it drops you at the door and parks itself, or comes when you call it from the website."),
    ("shuttle", "Rollwell Shuttle", "An eight-seat neighborhood shuttle", "A low-floor shuttle on the Roam platform for fixed routes around towns, campuses and senior communities, with a ramp for wheelchairs and an attendant seat with a wheel."),
    ("camp", "Roam Camp", "A camper that charges itself at camp", "A pop-top roof tent, a slide-out kitchen and the big battery to run lights, fridge and fans all weekend. It powers the campsite, not the other way around."),
    ("ranch", "Haul Ranch", "Self-driving on private land first", "On a farm or ranch the rules are simpler: Haul can follow fence lines, carry feed and check gates on its own on private roads, with a person watching from the website."),
    ("robot-charge", "Plug-in robot", "A charger that plugs itself in", "At Rollwell Charge stations a small robot arm finds the port and plugs in, so the car can park itself, charge and come back to you."),
    ("wireless", "Charge without a cable", "Pads in the garage floor", "Park over a pad and the car charges, using the SAE J2954 wireless charging standard. No cable to forget."),
    ("grid", "Neighborhood power", "Cars that keep the lights on", "Hundreds of parked Rollwells can share power with the grid on hot afternoons and storm nights, paid back to their owners in free charging."),
    ("sketch", "Next bodies", "More shapes on one platform", "A small van for trades and deliveries, a longer pickup, a wheelchair-accessible van. Same battery, motors, sensors and parts, more ways to use them."),
]


def future():
    parts = []
    for n, (k, title, line, txt) in enumerate(FUTURE):
        flip = " flip" if n % 2 else ""
        parts.append(f'<section class="sec split{flip}" id="{k}"><div>{img("f-" + k, title + ": " + line)}</div><div><span class="tag">Future concept</span><h2>{esc(title)}</h2><p><b>{esc(line)}</b></p><p>{esc(txt)}</p></div></section>')
    body = f"""<section class="hero"><div><span class="eyebrow">Future concepts</span><h1 class="sm">Where the platform could go next</h1>
<p class="lede">One battery floor, one set of motors, one sensor suite. Here are the ideas we are sketching for what comes after One, Roam and Haul.</p>
<p class="notice"><b>Concepts only.</b> These are ideas, not products. We share them early so anyone can build on them, and so we can learn what people actually need.</p></div>
{img("future-hero", "A row of future electric vehicle concepts on one platform in a bright design studio: a tiny two-seat city car, a shuttle and a camper", True)}</section>
{d_roadmap()}
{''.join(parts)}
<section class="sec"><h2>Got an idea?</h2><p class="sub">Every concept here is public domain. Build it, change it, or tell us what we missed.</p><a class="btn" href="/careers/">Join our team</a></section>"""
    write(os.path.join(OUT, "future", "index.html"), pg("Future concepts | Rollwell", "Rollwell future concepts on the same open platform: a self-parking city car, a neighborhood shuttle, a camper, ranch self-driving, robot and wireless charging, and neighborhood power.", body, "/future/"))
