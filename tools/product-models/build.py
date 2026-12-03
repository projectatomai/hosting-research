#!/usr/bin/env python3
"""Our own product lines as open 3D models and CAD drawings.

    python3 tools/product-models/build.py

Every product below is a parametric design in inches. For each one this writes:
  <id>.glb   3D model (glTF 2.0 binary, meters, Y up)
  <id>.dxf   CAD drawing: top, front and side views with overall dimensions (inches)
  <id>.svg   the same drawing for the web
and one models.json per line. Two lines, two homes:
  garden line    -> domain-sites/rootwardgardens.ai/models/   (pots, planters, beds, garden goods)
  furniture line -> domain-sites/sidestreetmakers.com/models/ (chairs, tables, bed)
The Home and Garden Designer app reads both models.json files (and keeps a copy in
apps/home-and-garden-designer/assets/ so it also works offline).
Public domain (Unlicense). Change a number, re-run, and every file follows.
"""
import json, math, os, shutil, struct

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
SITES = os.path.join(REPO, "domain-sites")
APP_ASSETS = os.path.join(REPO, "apps", "home-and-garden-designer", "assets", "models")
IN = 0.0254  # meters per inch

MATS = {
    "white": ("Chalk white recycled-plastic lumber", (0.93, 0.925, 0.90), 0.0, 0.75),
    "charcoal": ("Charcoal outdoor cushion cover", (0.24, 0.26, 0.27), 0.0, 0.95),
    "gray": ("Stone gray recycled-plastic lumber", (0.55, 0.57, 0.58), 0.0, 0.8),
    "steel": ("316 stainless steel", (0.74, 0.76, 0.78), 0.85, 0.35),
    "oak": ("Solid oak", (0.72, 0.54, 0.35), 0.0, 0.7),
    "foam": ("Mattress cover", (0.95, 0.94, 0.91), 0.0, 0.95),
    "clay": ("Terracotta-color recycled composite", (0.72, 0.40, 0.25), 0.0, 0.85),
    "sand": ("Sand-color recycled composite", (0.85, 0.79, 0.66), 0.0, 0.85),
    "slate": ("Slate-color recycled composite", (0.30, 0.33, 0.35), 0.0, 0.8),
    "cedar": ("Cedar-tone recycled-plastic lumber", (0.62, 0.42, 0.28), 0.0, 0.8),
    "soil": ("Soil", (0.30, 0.21, 0.14), 0.0, 1.0),
    "water": ("Water", (0.45, 0.68, 0.80), 0.1, 0.2),
    "green": ("Moss green recycled composite", (0.36, 0.48, 0.32), 0.0, 0.85),
}
LUMBER = {"white", "gray", "cedar", "oak"}


# ------------------------------------------------------------------ geometry
def rot_x(p, a, c):
    s, co = math.sin(math.radians(a)), math.cos(math.radians(a))
    y, z = p[1] - c[1], p[2] - c[2]
    return (p[0], c[1] + y * co - z * s, c[2] + y * s + z * co)

def rot_z(p, a, c):
    s, co = math.sin(math.radians(a)), math.cos(math.radians(a))
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * co - y * s, c[1] + x * s + y * co, p[2])


class Part:
    """name, material, triangles [(p0,p1,p2)], points for drawings, optional profile for lathe."""
    def __init__(self, name, mat, tris, pts, kind, size=None, prof=None, center=None, axis="z"):
        self.name, self.mat, self.tris, self.pts, self.kind = name, mat, tris, pts, kind
        self.size, self.prof, self.center, self.axis = size, prof, center, axis


def box(name, mat, c, s, rx=0.0, rz=0.0):
    w, d, h = s
    corners = [(c[0] + sx * w / 2, c[1] + sy * d / 2, c[2] + sz * h / 2) for sz in (-1, 1) for sy in (-1, 1) for sx in (-1, 1)]
    if rx:
        corners = [rot_x(p, rx, c) for p in corners]
    if rz:
        corners = [rot_z(p, rz, c) for p in corners]
    # corner index = sx + 2*sy + 4*sz with -1->0, 1->1
    faces = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]
    tris = []
    for a, b, cc, d in faces:
        tris += [(corners[a], corners[b], corners[cc]), (corners[a], corners[cc], corners[d])]
    return Part(name, mat, tris, corners, "box", size=tuple(sorted((w, d, h), reverse=True)))


def lathe(name, mat, base, prof, seg=48, axis="z"):
    """Surface of revolution. Walking along prof [(r,z)], the visible side is on the right."""
    def P(r, z, t):
        x, y = r * math.cos(t), r * math.sin(t)
        if axis == "z":
            return (base[0] + x, base[1] + y, base[2] + z)
        return (base[0] + z, base[1] + x, base[2] + y)  # axis along x
    tris = []
    for i in range(len(prof) - 1):
        (r0, z0), (r1, z1) = prof[i], prof[i + 1]
        dr, dz = r1 - r0, z1 - z0
        n2 = (dz, -dr)
        for j in range(seg):
            t0, t1 = 2 * math.pi * j / seg, 2 * math.pi * (j + 1) / seg
            a, b, c, d = P(r0, z0, t0), P(r1, z1, t0), P(r1, z1, t1), P(r0, z0, t1)
            tm = (t0 + t1) / 2
            want = (n2[0] * math.cos(tm), n2[0] * math.sin(tm), n2[1]) if axis == "z" else (n2[1], n2[0] * math.cos(tm), n2[0] * math.sin(tm))
            for tri in ((a, b, c), (a, c, d)):
                n = normal(*tri)
                if n == (0.0, 0.0, 0.0):
                    continue
                if n[0] * want[0] + n[1] * want[1] + n[2] * want[2] < 0:
                    tri = (tri[0], tri[2], tri[1])
                tris.append(tri)
    pts = [P(r, z, 2 * math.pi * j / 24) for r, z in prof for j in range(24)]
    return Part(name, mat, tris, pts, "lathe", prof=prof, center=base, axis=axis)


def cyl(name, mat, base, r, h, axis="z", seg=32):
    return lathe(name, mat, base, [(0, 0), (r, 0), (r, h), (0, h)], seg, axis)


def normal(a, b, c):
    u = (b[0] - a[0], b[1] - a[1], b[2] - a[2]); v = (c[0] - a[0], c[1] - a[1], c[2] - a[2])
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    l = math.sqrt(n[0] ** 2 + n[1] ** 2 + n[2] ** 2)
    return (0.0, 0.0, 0.0) if l < 1e-12 else (n[0] / l, n[1] / l, n[2] / l)


# ------------------------------------------------------------------ glb
def to_gltf(p):  # inches, Z up, -Y front  ->  meters, Y up, +Z front
    return (p[0] * IN, p[2] * IN, -p[1] * IN)

def write_glb(path, name, parts):
    bymat = {}
    for p in parts:
        bymat.setdefault(p.mat, []).extend(p.tris)
    bin_ = bytearray(); views, accs, prims, mats = [], [], [], []
    for mi, (m, tris) in enumerate(sorted(bymat.items())):
        pos, nor = [], []
        lo, hi = [1e9] * 3, [-1e9] * 3
        for t in tris:
            g = [to_gltf(v) for v in t]
            n = normal(*g)
            for v in g:
                pos.extend(v); nor.extend(n)
                lo = [min(lo[k], v[k]) for k in range(3)]; hi = [max(hi[k], v[k]) for k in range(3)]
        for arr, extra in ((pos, {"min": lo, "max": hi}), (nor, {})):
            off = len(bin_)
            bin_ += struct.pack("<%df" % len(arr), *arr)
            views.append({"buffer": 0, "byteOffset": off, "byteLength": len(arr) * 4, "target": 34962})
            accs.append(dict({"bufferView": len(views) - 1, "componentType": 5126, "count": len(arr) // 3, "type": "VEC3"}, **extra))
        label, col, metal, rough = MATS[m]
        mats.append({"name": label, "pbrMetallicRoughness": {"baseColorFactor": [*col, 1.0], "metallicFactor": metal, "roughnessFactor": rough}})
        prims.append({"attributes": {"POSITION": len(accs) - 2, "NORMAL": len(accs) - 1}, "material": mi, "mode": 4})
    doc = {"asset": {"version": "2.0", "generator": "product-models/build.py", "copyright": "Public domain (Unlicense)"},
           "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"mesh": 0, "name": name}],
           "meshes": [{"name": name, "primitives": prims}], "materials": mats,
           "buffers": [{"byteLength": len(bin_)}], "bufferViews": views, "accessors": accs}
    js = json.dumps(doc, separators=(",", ":")).encode()
    js += b" " * (-len(js) % 4); bin_ += b"\0" * (-len(bin_) % 4)
    out = struct.pack("<III", 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(bin_))
    out += struct.pack("<II", len(js), 0x4E4F534A) + js + struct.pack("<II", len(bin_), 0x004E4942) + bytes(bin_)
    open(path, "wb").write(out)


# ------------------------------------------------------------------ drawings
def hull(pts):
    pts = sorted(set((round(x, 4), round(y, 4)) for x, y in pts))
    if len(pts) < 3:
        return pts
    def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

VIEWS = {"top": lambda p: (p[0], p[1]), "front": lambda p: (p[0], p[2]), "side": lambda p: (p[1], p[2])}

def view_lines(parts, view):
    """Closed polylines for one view (third-angle: top seen from above, front from the front, side from the right)."""
    f = VIEWS[view]; out = []
    for p in parts:
        if p.kind == "lathe" and p.axis == "z":
            cx, cy, cz = p.center
            if view == "top":
                for r in sorted(set(r for r, _ in p.prof if r > 0)):
                    out.append([(cx + r * math.cos(t * math.pi / 24), cy + r * math.sin(t * math.pi / 24)) for t in range(48)])
            else:
                h0 = cx if view == "front" else cy
                prof = [(r, z) for r, z in p.prof]
                out.append([(h0 + r, cz + z) for r, z in prof] + [(h0 - r, cz + z) for r, z in reversed(prof)])
        else:
            out.append(hull([f(q) for q in p.pts]))
    return out

def bounds(parts):
    xs = [q[0] for p in parts for q in p.pts]; ys = [q[1] for p in parts for q in p.pts]; zs = [q[2] for p in parts for q in p.pts]
    return min(xs), max(xs), min(ys), max(ys), min(zs), max(zs)

def fmt(v):
    v = round(v * 4) / 4
    return (str(int(v)) if v == int(v) else ("%g" % v)) + " in"

def drawing(item, parts):
    """Lays out the three views and returns (polylines, dims, texts) in drawing inches, y up."""
    x0, x1, y0, y1, z0, z1 = bounds(parts)
    W, D, H = x1 - x0, y1 - y0, z1 - z0
    gap = max(W, D, H) * 0.35 + 6
    # front view at origin, top view above it, side view to its right
    place = {"front": (-x0, -z0), "top": (-x0, H + gap - y0), "side": (W + gap - y0, -z0)}
    polys = []
    for v, (dx, dy) in place.items():
        for line in view_lines(parts, v):
            polys.append(("OUTLINE", [(a + dx, b + dy) for a, b in line]))
    o = gap * 0.28
    dims = [((0, -o), (W, -o), fmt(W)),                      # width under front view
            ((-o, 0), (-o, H), fmt(H)),                      # height left of front view
            ((W + gap, -o), (W + gap + D, -o), fmt(D))]      # depth under side view
    texts = [((0, H + gap + D + o * 0.9), "TOP"), ((0, H + o * 0.5), "FRONT"), ((W + gap, H + o * 0.5), "SIDE (RIGHT)")]
    title = [((0, -o * 2.6), item["name"].upper()), ((0, -o * 3.4), "Units: inches.  Public domain (Unlicense).  Overall " + fmt(W) + " W x " + fmt(D) + " D x " + fmt(H) + " H")]
    return polys, dims, texts, title, (W + gap + D, H + gap + D), o

def write_dxf(path, item, parts):
    polys, dims, texts, title, _, o = drawing(item, parts)
    th = max(o * 0.32, 0.6)
    L = ["0", "SECTION", "2", "HEADER", "9", "$ACADVER", "1", "AC1009", "9", "$INSUNITS", "70", "1", "0", "ENDSEC",
         "0", "SECTION", "2", "TABLES", "0", "TABLE", "2", "LAYER", "70", "3"]
    for name, col in (("OUTLINE", 7), ("DIM", 1), ("TEXT", 3)):
        L += ["0", "LAYER", "2", name, "70", "0", "62", str(col), "6", "CONTINUOUS"]
    L += ["0", "ENDTAB", "0", "ENDSEC", "0", "SECTION", "2", "ENTITIES"]
    def line(layer, a, b):
        L.extend(["0", "LINE", "8", layer, "10", "%.4f" % a[0], "20", "%.4f" % a[1], "30", "0", "11", "%.4f" % b[0], "21", "%.4f" % b[1], "31", "0"])
    def text(layer, p, s, h):
        L.extend(["0", "TEXT", "8", layer, "10", "%.4f" % p[0], "20", "%.4f" % p[1], "30", "0", "40", "%.4f" % h, "1", s])
    for layer, pl in polys:
        for i in range(len(pl)):
            line(layer, pl[i], pl[(i + 1) % len(pl)])
    for a, b, s in dims:
        line("DIM", a, b)
        vert = abs(a[0] - b[0]) < 1e-9
        for p in (a, b):
            line("DIM", (p[0] - th / 2, p[1]) if vert else (p[0], p[1] - th / 2), (p[0] + th / 2, p[1]) if vert else (p[0], p[1] + th / 2))
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        text("DIM", (mid[0] - th * 1.5 if vert else mid[0] - th * 1.2, mid[1] + th * 0.3), s, th)
    for p, s in texts:
        text("TEXT", p, s, th)
    for p, s in title:
        text("TEXT", p, s, th)
    L += ["0", "ENDSEC", "0", "EOF"]
    open(path, "w").write("\n".join(L) + "\n")

def write_svg(path, item, parts):
    polys, dims, texts, title, (w, h), o = drawing(item, parts)
    pad = o * 4.2
    minx, miny, vw, vh = -pad, -pad, w + pad * 2, h + pad * 2
    sw = max(vw, vh) / 700
    th = max(o * 0.32, 0.6)
    def Y(y): return -y  # flip: drawing y up -> svg y down
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{minx:.2f} {Y(miny + vh):.2f} {vw:.2f} {vh:.2f}" font-family="ui-monospace,monospace">',
         f'<rect x="{minx:.2f}" y="{Y(miny + vh):.2f}" width="{vw:.2f}" height="{vh:.2f}" fill="#fbfaf6"/>',
         f'<g fill="none" stroke="#24302a" stroke-width="{sw:.3f}" stroke-linejoin="round">']
    for _, pl in polys:
        s.append('<polygon points="' + " ".join(f"{a:.2f},{Y(b):.2f}" for a, b in pl) + '"/>')
    s.append(f'</g><g stroke="#b5462f" stroke-width="{sw * 0.8:.3f}" fill="#b5462f" font-size="{th:.2f}">')
    for a, b, t in dims:
        vert = abs(a[0] - b[0]) < 1e-9
        s.append(f'<line x1="{a[0]:.2f}" y1="{Y(a[1]):.2f}" x2="{b[0]:.2f}" y2="{Y(b[1]):.2f}"/>')
        for p in (a, b):
            if vert:
                s.append(f'<line x1="{p[0] - th / 2:.2f}" y1="{Y(p[1]):.2f}" x2="{p[0] + th / 2:.2f}" y2="{Y(p[1]):.2f}"/>')
            else:
                s.append(f'<line x1="{p[0]:.2f}" y1="{Y(p[1] - th / 2):.2f}" x2="{p[0]:.2f}" y2="{Y(p[1] + th / 2):.2f}"/>')
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        if vert:
            s.append(f'<text stroke="none" x="{mx - th * 0.5:.2f}" y="{Y(my):.2f}" text-anchor="middle" transform="rotate(-90 {mx - th * 0.5:.2f} {Y(my):.2f})">{t}</text>')
        else:
            s.append(f'<text stroke="none" x="{mx:.2f}" y="{Y(my) - th * 0.4:.2f}" text-anchor="middle">{t}</text>')
    s.append(f'</g><g fill="#24302a" font-size="{th:.2f}">')
    for p, t in texts + title:
        s.append(f'<text x="{p[0]:.2f}" y="{Y(p[1]):.2f}">{t}</text>')
    s.append("</g></svg>")
    open(path, "w").write("\n".join(s))


def cut_list(parts):
    rows = {}
    for p in parts:
        if p.kind == "box" and p.mat in LUMBER:
            k = (p.mat, p.size)
            rows[k] = rows.get(k, 0) + 1
    return [{"qty": n, "material": MATS[m][0], "size_in": [round(v, 2) for v in s]} for (m, s), n in sorted(rows.items(), key=lambda kv: -kv[0][1][0])]


# ------------------------------------------------------------------ furniture line (Side Street Makers)
def lanai_seating(seats):
    seat_w = 26.5
    inner = seats * seat_w + (seats - 1) * 0.5
    W = inner + 2 * 1.5
    P = []
    for sx in (-1, 1):
        x = sx * (inner / 2 + 0.75)
        P.append(box("Side panel", "white", (x, 0, 10.5), (1.5, 32, 21)))
        P.append(box("Arm top", "white", (x + sx * 0.25, 0, 21.5), (3.5, 33, 1)))
        for by, bz in ((-12, 6), (-12, 16), (11, 6), (11, 16)):
            P.append(cyl("Bolt head", "steel", (x + sx * 0.75, by, bz), 0.4, 0.25 * sx, axis="x", seg=12))
    for by in (-14.5, 14.5):
        P.append(box("Stretcher rail", "white", (0, by, 3), (inner, 1.5, 3.5)))
    P.append(box("Seat deck", "white", (0, -2, 10.5), (inner, 25, 1), rx=-4))
    P.append(box("Back frame", "white", (0, 13.2, 18), (inner, 1.5, 15), rx=-14))
    for i in range(seats):
        cx = -inner / 2 + seat_w / 2 + i * (seat_w + 0.5)
        P.append(box("Seat cushion", "charcoal", (cx, -3, 13.5), (seat_w - 0.5, 24, 5), rx=-4))
        P.append(box("Back cushion", "charcoal", (cx, 10, 20), (seat_w - 1, 5, 16), rx=-14))
    return P

def coffee_table():
    P = [box("Base", "white", (0, 0, 6.75), (30, 14, 13.5))]
    for i in range(7):
        P.append(box("Top slat", "gray", (0, -9.55 + i * 3.15, 14.0), (40, 2.75, 1)))
    return P

def side_table():
    P = [box("Leg board", "white", (0, 0, 9.5), (16, 0.75, 19)), box("Leg board", "white", (0, 0, 9.5), (16, 0.75, 19), rz=90)]
    for i in range(5):
        P.append(box("Top slat", "white", (0, -7.2 + i * 3.6, 19.4), (18, 3.4, 0.75)))
    return P

def lowline_chair():
    P = []
    for sx in (-1, 1):
        x = sx * 13.25
        P.append(box("Front leg", "white", (x, -13, 10.5), (1.5, 3.5, 21)))
        P.append(box("Back leg", "white", (x, 9, 13.5), (1.5, 3.5, 27), rx=-18))
        P.append(box("Arm", "white", (x + sx * 0.75, -1.5, 21.5), (4.5, 29, 1)))
        P.append(box("Seat rail", "white", (x, -2, 10), (1.5, 25, 3.5), rx=-8))
        for by, bz in ((-13, 10), (-13, 18), (8, 9), (-2, 10)):
            P.append(cyl("Bolt head", "steel", (x + sx * 0.75, by, bz), 0.4, 0.25 * sx, axis="x", seg=12))
    for i in range(6):
        y = -12.5 + i * 3.6
        P.append(box("Seat slat", "white", (0, y, 12 - (y + 12.5) * math.tan(math.radians(8))), (25, 3, 0.75), rx=-8))
    s, c = math.sin(math.radians(18)), math.cos(math.radians(18))
    for t in (4, 9, 14):
        P.append(box("Back board", "white", (0, 6.5 + s * t, 12 + c * t), (25, 1, 4.5), rx=-18))
    P.append(box("Seat cushion", "charcoal", (0, -3.5, 14), (24, 20, 3.5), rx=-8))
    P.append(box("Lumbar pad", "charcoal", (0, 4.8 + s * 9, 12.5 + c * 9), (22, 3, 6), rx=-18))
    return P

def leg_rest():
    P = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            P.append(box("Leg", "white", (sx * 11.25, sy * 9.25, 6.25), (1.5, 1.5, 12.5)))
        P.append(box("Side apron", "white", (sx * 11.25, 0, 10.75), (1.5, 17, 3.5)))
    for sy in (-1, 1):
        P.append(box("End apron", "white", (0, sy * 9.25, 10.75), (21, 1.5, 3.5)))
    for i in range(5):
        P.append(box("Top slat", "white", (0, -8 + i * 4, 12.9), (24, 3.5, 0.75)))
    P.append(box("Cushion", "charcoal", (0, 0, 14.8), (23, 19, 3)))
    return P

def lowline_bed():
    P = []
    for sx in (-1, 1):
        P.append(box("Side rail", "oak", (sx * 31.25, 0, 6), (1.5, 84, 8)))
    for sy in (-1, 1):
        P.append(box("End rail", "oak", (0, sy * 41.25, 6), (61, 1.5, 8)))
    P.append(box("Center beam", "oak", (0, 0, 6), (1.5, 81, 5.5)))
    for sx in (-1, 0, 1):
        for sy in (-1, 1):
            P.append(box("Foot", "oak", (sx * 28, sy * 38, 1), (3, 3, 2)))
    for i in range(14):
        P.append(box("Slat", "oak", (0, -39 + i * 6, 9.4), (61, 3.5, 0.75)))
    P.append(box("Mattress", "foam", (0, 0, 15.3), (60, 80, 11)))
    return P


# ------------------------------------------------------------------ garden line (Rootward Gardens)
def round_pot(d, mat):
    rt = d / 2; rb = rt * 0.72; h = d * 0.88; t = max(0.4, d * 0.035)
    lip = t * 1.8
    prof = [(0, 0), (rb, 0), (rt - t * 0.4, h - lip), (rt + t * 0.35, h - lip), (rt + t * 0.35, h), (rt - t * 1.2, h),
            (rb - t * 0.6, t * 1.5), (0, t * 1.5)]
    zs = h * 0.86; rs = rb - t * 0.6 + (rt - t * 1.2 - (rb - t * 0.6)) * ((zs - t * 1.5) / (h - t * 1.5)) - 0.05
    return [lathe("Pot", mat, (0, 0, 0), prof), lathe("Soil line", "soil", (0, 0, 0), [(rs, zs), (0, zs)])]

def cylinder_pot(d, h, mat):
    r = d / 2; t = max(0.45, d * 0.035)
    prof = [(0, 0), (r, 0), (r, h), (r - t, h), (r - t, t * 1.5), (0, t * 1.5)]
    return [lathe("Planter", mat, (0, 0, 0), prof), lathe("Soil line", "soil", (0, 0, 0), [(r - t - 0.05, h * 0.88), (0, h * 0.88)])]

def slat_box(W, D, H, mat, boards, posts=True, soil=True, gap=0.0, name="Side board"):
    """Rectangular planter or bed: stacked boards on four sides, corner posts, soil on top."""
    P = []; bh = (H - gap * (boards - 1)) / boards; t = 1.5
    for i in range(boards):
        z = bh / 2 + i * (bh + gap)
        for sy in (-1, 1):
            P.append(box(name, mat, (0, sy * (D / 2 - t / 2), z), (W, t, bh)))
        for sx in (-1, 1):
            P.append(box("End board", mat, (sx * (W / 2 - t / 2), 0, z), (t, D - 2 * t, bh)))
    if posts:
        for sx in (-1, 1):
            for sy in (-1, 1):
                P.append(box("Corner post", mat, (sx * (W / 2 - t - 1.75), sy * (D / 2 - t - 1.75), H / 2), (3.5, 3.5, H)))
    if soil:
        P.append(box("Soil", "soil", (0, 0, H - 1.5), (W - 2 * t, D - 2 * t, 0.1)))
    return P

def raised_bed(W, D):
    P = slat_box(W, D, 11, "cedar", 2)
    for sx in (-1, 1):
        for sy in (-1, 1):
            P.append(box("Bolt head", "steel", (sx * (W / 2 - 3.25), sy * (D / 2 + 0.1), 5.5), (0.8, 0.2, 0.8)))
    return P

def self_watering(W, D, H):
    P = slat_box(W, D, H, "white", 3, posts=False)
    P.append(box("Water reservoir", "slate", (0, 0, 1.75), (W - 3.2, D - 3.2, 3.5)))
    P.append(cyl("Fill tube", "slate", (W / 2 - 3, 0, 0), 0.75, H + 1.5))
    return P

def compost_bin():
    S = 36; P = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            P.append(box("Corner post", "gray", (sx * 16.25, sy * 16.25, 18), (3.5, 3.5, 36)))
    for i in range(6):
        z = 2.75 + i * 6.2
        P.append(box("Back board", "gray", (0, 17.25, z), (36, 1.5, 5.5)))
        for sx in (-1, 1):
            P.append(box("Side board", "gray", (sx * 17.25, 0, z), (1.5, 33, 5.5)))
        if i < 5:
            P.append(box("Removable front board", "gray", (0, -17.25, z), (29, 1.5, 5.5)))
    P.append(box("Compost", "soil", (0, 0, 20), (32, 32, 0.1)))
    return P

def trellis():
    P = [box("Post", "white", (sx * 11.25, 0, 36), (1.5, 1.5, 72)) for sx in (-1, 1)]
    for i in range(9):
        P.append(box("Cross slat", "white", (0, 0, 8 + i * 7.5), (21, 0.75, 1.25)))
    for x in (-5.25, 0, 5.25):
        P.append(box("Upright slat", "white", (x, 0.8, 40), (1.25, 0.75, 62)))
    return P

def arbor():
    P = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            P.append(box("Post", "white", (sx * 28.25, sy * 10.25, 42), (3.5, 3.5, 84)))
        for i in range(8):
            P.append(box("Side slat", "white", (sx * 28.25, 0, 14 + i * 8), (1.5, 17, 1.5)))
    for sy in (-1, 1):
        P.append(box("Top beam", "white", (0, sy * 10.25, 82), (68, 1.5, 5.5)))
    for i in range(9):
        P.append(box("Top rafter", "white", (-28 + i * 7, 0, 85.5), (1.5, 26, 1.5)))
    return P

def plant_stand():
    P = []
    for i, (y, z) in enumerate(((-3.75, 10), (0, 20), (3.75, 30))):
        P.append(box("Shelf", "white", (0, y, z - 0.4), (30, 4.5, 0.75)))
    for sx in (-1, 1):
        P.append(box("Front leg", "white", (sx * 14.25, -5.25, 5), (1.5, 1.5, 10)))
        P.append(box("Middle leg", "white", (sx * 14.25, -1.5, 10), (1.5, 1.5, 20)))
        P.append(box("Back leg", "white", (sx * 14.25, 5.25, 15), (1.5, 1.5, 30)))
        P.append(box("Side brace", "white", (sx * 14.25, 0, 4), (1.5, 12, 1.5)))
    return P

def birdbath():
    ped = lathe("Pedestal", "sand", (0, 0, 0), [(0, 0), (7, 0), (7, 2), (3, 4), (2.4, 20), (4, 22), (0, 22)])
    bowl = lathe("Bowl", "sand", (0, 0, 0), [(0, 21), (5, 21), (10, 24.5), (10, 26), (9.2, 26), (4, 23), (0, 23)])
    water = lathe("Water", "water", (0, 0, 0), [(8.4, 25.3), (0, 25.3)])
    return [ped, bowl, water]

def bee_house():
    P = slat_box(8, 6, 10, "cedar", 1, posts=False, soil=False)
    P.append(box("Back", "cedar", (0, 2.6, 5), (5, 0.75, 10)))
    P.append(box("Roof", "cedar", (0, 0, 10.4), (9, 7.5, 0.75)))
    for i in range(4):
        for j in range(3):
            P.append(box("Nesting tube end", "sand", (-2.4 + j * 2.4, -2.95, 1.8 + i * 2.2), (1.8, 0.2, 1.8)))
    P.append(box("Mounting post", "cedar", (0, 2.5, -24), (3.5, 3.5, 48)))
    return P

def rain_barrel():
    body = lathe("Barrel", "green", (0, 0, 0), [(0, 0), (10, 0), (11, 4), (11.5, 18), (11, 32), (10, 36), (0, 36)])
    lid = lathe("Screen lid", "slate", (0, 0, 0), [(8, 36), (8, 36.6), (0, 36.6)])
    tap = box("Brass-free spigot (316 steel)", "steel", (0, -11.6, 4), (1, 1.6, 1))
    return [body, lid, tap]


GARDEN = [
    dict(id="round-pot-10", name="Round pot, 10 in", cat="Pots and planters", where="both", round=True, build=lambda: round_pot(10, "clay"),
         note="A classic tapered pot with a rolled lip and a drain hole. Fits herbs, succulents and small houseplants."),
    dict(id="round-pot-14", name="Round pot, 14 in", cat="Pots and planters", where="both", round=True, build=lambda: round_pot(14, "clay"),
         note="Our everyday pot for a 3-gallon plant, inside or out."),
    dict(id="round-pot-20", name="Round pot, 20 in", cat="Pots and planters", where="both", round=True, build=lambda: round_pot(20, "sand"),
         note="Big enough for a small citrus, a palm or a fiddle-leaf fig."),
    dict(id="round-pot-28", name="Patio pot, 28 in", cat="Pots and planters", where="both", round=True, build=lambda: round_pot(28, "slate"),
         note="A statement pot for a patio, porch or entry. Holds a 15-gallon plant."),
    dict(id="tall-planter-16", name="Tall cylinder planter", cat="Pots and planters", where="both", round=True, build=lambda: cylinder_pot(16, 28, "slate"),
         note="Tall and narrow for entryways and hallways. 16 in across, 28 in tall."),
    dict(id="cube-planter-18", name="Slat cube planter, 18 in", cat="Pots and planters", where="both", build=lambda: slat_box(18, 18, 18, "white", 4, posts=False),
         note="Built from the same recycled-plastic lumber as our raised beds, with stainless screws. Never rots."),
    dict(id="window-box-36", name="Window box, 36 in", cat="Pots and planters", where="both", build=lambda: slat_box(36, 9, 8, "white", 2, posts=False),
         note="Sits on a railing bracket or a sill. Herbs by the kitchen window."),
    dict(id="self-watering-30", name="Self-watering planter", cat="Pots and planters", where="both", build=lambda: self_watering(30, 12, 12),
         note="A hidden water tank under the soil and a fill tube. Water about once a week."),
    dict(id="raised-bed-4x8", name="Raised bed, 4 x 8 ft", cat="Beds and growing", where="yard", build=lambda: raised_bed(96, 48),
         note="Two boards high (11 in) with corner posts and stainless bolts. Holds about 1 cubic yard of soil."),
    dict(id="raised-bed-4x4", name="Raised bed, 4 x 4 ft", cat="Beds and growing", where="yard", build=lambda: raised_bed(48, 48),
         note="A small square bed for herbs and greens."),
    dict(id="raised-bed-2x6", name="Raised bed, 2 x 6 ft", cat="Beds and growing", where="yard", build=lambda: raised_bed(72, 24),
         note="Narrow enough to reach across from one side. Fits along a fence or a patio."),
    dict(id="compost-bin", name="Compost bin, 3 ft", cat="Beds and growing", where="yard", build=compost_bin,
         note="Slatted for air, with front boards that lift out to turn and empty."),
    dict(id="trellis-6ft", name="Trellis panel, 6 ft", cat="Beds and growing", where="both", build=trellis,
         note="For coral honeysuckle, passion vine and climbing beans. Set the posts 12 in deep."),
    dict(id="arbor", name="Garden arbor", cat="Garden goods", where="yard", build=arbor,
         note="A walk-through arch with slatted sides for climbing vines. 7 ft tall."),
    dict(id="plant-stand", name="Three-step plant stand", cat="Pots and planters", where="both", build=plant_stand,
         note="Three shelves stepped back so every plant gets light."),
    dict(id="birdbath", name="Birdbath", cat="Garden goods", where="yard", round=True, build=birdbath,
         note="A shallow bowl with a gentle slope so small birds can wade in. Rinse and refill every few days."),
    dict(id="bee-house", name="Native bee house", cat="Garden goods", where="yard", build=bee_house,
         note="Nesting tubes for gentle solitary bees that pollinate gardens. Mount facing morning sun."),
    dict(id="rain-barrel", name="Rain barrel, 50 gal", cat="Garden goods", where="yard", round=True, build=rain_barrel,
         note="Catches roof water for the garden. Screened lid keeps mosquitoes out."),
]

FURNITURE = [
    dict(id="lanai-lounge-chair", name="Lanai lounge chair", cat="Outdoor seating", where="both", build=lambda: lanai_seating(1),
         note="A low, angled seat with wide arms and a thick removable cushion. Bolted boards, so any part can be replaced."),
    dict(id="lanai-loveseat", name="Lanai loveseat", cat="Outdoor seating", where="both", build=lambda: lanai_seating(2),
         note="Two deep seats with the same low profile and replaceable boards."),
    dict(id="lanai-coffee-table", name="Lanai coffee table", cat="Tables", where="both", build=coffee_table,
         note="A low gray slatted top on a solid white base."),
    dict(id="flat-pack-side-table", name="Flat-pack side table", cat="Tables", where="both", build=side_table,
         note="Two slotted boards cross to make the base. Ships flat, assembles without tools."),
    dict(id="lowline-chair", name="Lowline chair", cat="Outdoor seating", where="both", build=lowline_chair,
         note="An Adirondack in how it sits, not how it looks. Low seat, gentle recline, easy arms, straight back boards."),
    dict(id="lowline-leg-rest", name="Lowline leg rest", cat="Outdoor seating", where="both", build=leg_rest,
         note="A matching leg rest with a fitted cushion."),
    dict(id="lowline-bed-queen", name="Lowline bed, queen", cat="Indoors", where="home", build=lowline_bed,
         note="A low solid platform bed with our own memory foam mattress. Nothing glued, every part replaceable."),
]

LINES = {
    "garden": dict(site="rootwardgardens.ai", items=GARDEN, title="Rootward Gardens garden line"),
    "furniture": dict(site="sidestreetmakers.com", items=FURNITURE, title="Side Street Makers furniture line"),
}


def settle(parts):
    """Center the product on x/y and stand it on the ground (z = 0)."""
    x0, x1, y0, y1, z0, _ = bounds(parts)
    d = ((x0 + x1) / 2, (y0 + y1) / 2, z0)
    mv = lambda p: (p[0] - d[0], p[1] - d[1], p[2] - d[2])
    for p in parts:
        p.tris = [tuple(mv(v) for v in t) for t in p.tris]
        p.pts = [mv(v) for v in p.pts]
        if p.center:
            p.center = mv(p.center)
    return parts


def build_line(key):
    L = LINES[key]
    out = os.path.join(SITES, L["site"], "models")
    os.makedirs(out, exist_ok=True)
    rows = []
    for it in L["items"]:
        parts = settle(it["build"]())
        write_glb(os.path.join(out, it["id"] + ".glb"), it["name"], parts)
        write_dxf(os.path.join(out, it["id"] + ".dxf"), it, parts)
        write_svg(os.path.join(out, it["id"] + ".svg"), it, parts)
        x0, x1, y0, y1, z0, z1 = bounds(parts)
        mats = sorted({MATS[p.mat][0] for p in parts if p.mat not in ("soil", "water")})
        base = f"https://{L['site']}/models/{it['id']}"
        rows.append({"id": it["id"], "name": it["name"], "cat": it["cat"], "where": it["where"], "round": bool(it.get("round")),
                     "line": key, "dims_in": {"w": round(x1 - x0, 2), "d": round(y1 - y0, 2), "h": round(z1 - z0, 2)},
                     "footprint_ft": {"w": round((x1 - x0) / 12, 3), "d": round((y1 - y0) / 12, 3)},
                     "materials": mats, "cut_list": cut_list(parts), "note": it["note"],
                     "glb": base + ".glb", "dxf": base + ".dxf", "svg": base + ".svg",
                     "parts": len(parts), "triangles": sum(len(p.tris) for p in parts)})
    manifest = {"line": key, "title": L["title"], "site": L["site"], "license": "Unlicense (public domain)",
                "status": "Our own designs, in development. Not for sale yet.", "items": rows}
    open(os.path.join(out, "models.json"), "w").write(json.dumps(manifest, indent=1))
    # offline copy for the app
    dst = os.path.join(APP_ASSETS, key)
    shutil.rmtree(dst, ignore_errors=True); os.makedirs(dst)
    shutil.copy(os.path.join(out, "models.json"), dst)
    for r in rows:
        shutil.copy(os.path.join(out, r["id"] + ".glb"), dst)
    shutil.copy(os.path.join(HERE, "viewer.js"), os.path.join(out, "viewer.js"))
    print(key, len(rows), "models ->", out)
    return manifest


if __name__ == "__main__":
    for k in LINES:
        build_line(k)
