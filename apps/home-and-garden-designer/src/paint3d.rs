//! 3D view: a small software renderer (painter's algorithm, flat shading) drawn with egui meshes.
//! Plants are simple shapes sized by growth stage; our own products use their real 3D models.
use crate::data::{Entry, Kind, Mode};
use crate::paint2d::Rng;
use crate::plan::{size_of, Plan};
use egui::{pos2, Color32, Painter, Pos2, Rect, Shape, Stroke};
use std::collections::HashMap;
use std::f32::consts::TAU;

type V3 = [f32; 3];

pub struct Cam {
    pub yaw: f32,
    pub pitch: f32,
    pub dist: f32,
    pub target: V3,
}

struct T {
    p: [V3; 3],
    c: [f32; 3],
}

#[derive(Default)]
struct Scene {
    ground: Vec<T>,
    flat: Vec<T>,
    solid: Vec<T>,
}

fn c3(c: Color32) -> [f32; 3] {
    [c.r() as f32 / 255.0, c.g() as f32 / 255.0, c.b() as f32 / 255.0]
}
fn sub(a: V3, b: V3) -> V3 {
    [a[0] - b[0], a[1] - b[1], a[2] - b[2]]
}
fn dot(a: V3, b: V3) -> f32 {
    a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
}
fn cross(a: V3, b: V3) -> V3 {
    [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
}
fn norm(a: V3) -> V3 {
    let l = dot(a, a).sqrt().max(1e-9);
    [a[0] / l, a[1] / l, a[2] / l]
}

struct Xf {
    x: f32,
    y: f32,
    z: f32,
    s: f32,
    c: f32,
}
impl Xf {
    fn new(x: f32, y: f32, z: f32, rot: f32) -> Xf {
        let (s, c) = rot.to_radians().sin_cos();
        Xf { x, y, z, s, c }
    }
    fn p(&self, l: V3) -> V3 {
        [self.x + l[0] * self.c - l[1] * self.s, self.y + l[0] * self.s + l[1] * self.c, self.z + l[2]]
    }
}

fn quad(out: &mut Vec<T>, a: V3, b: V3, c: V3, d: V3, col: [f32; 3]) {
    out.push(T { p: [a, b, c], c: col });
    out.push(T { p: [a, c, d], c: col });
}

fn boxx(out: &mut Vec<T>, xf: &Xf, cx: f32, cy: f32, z0: f32, w: f32, d: f32, h: f32, col: [f32; 3]) {
    // long boxes are cut into short pieces so the depth sort stays right
    let n = (w.max(d) / 3.0).ceil() as usize;
    if n > 1 {
        for i in 0..n {
            let t = (i as f32 + 0.5) / n as f32 - 0.5;
            if w >= d {
                box1(out, xf, cx + t * w, cy, z0, w / n as f32, d, h, col);
            } else {
                box1(out, xf, cx, cy + t * d, z0, w, d / n as f32, h, col);
            }
        }
    } else {
        box1(out, xf, cx, cy, z0, w, d, h, col);
    }
}

fn box1(out: &mut Vec<T>, xf: &Xf, cx: f32, cy: f32, z0: f32, w: f32, d: f32, h: f32, col: [f32; 3]) {
    let (x0, x1, y0, y1, z1) = (cx - w / 2.0, cx + w / 2.0, cy - d / 2.0, cy + d / 2.0, z0 + h);
    let v = |x: f32, y: f32, z: f32| xf.p([x, y, z]);
    quad(out, v(x0, y0, z1), v(x1, y0, z1), v(x1, y1, z1), v(x0, y1, z1), col);
    quad(out, v(x0, y1, z0), v(x1, y1, z0), v(x1, y1, z1), v(x0, y1, z1), col);
    quad(out, v(x0, y0, z0), v(x1, y0, z0), v(x1, y0, z1), v(x0, y0, z1), col);
    quad(out, v(x0, y0, z0), v(x0, y1, z0), v(x0, y1, z1), v(x0, y0, z1), col);
    quad(out, v(x1, y0, z0), v(x1, y1, z0), v(x1, y1, z1), v(x1, y0, z1), col);
}

fn ellipsoid(out: &mut Vec<T>, c: V3, rx: f32, ry: f32, rz: f32, col: [f32; 3], half: bool) {
    let (lon, lat) = (12, 7);
    let pt = |i: usize, j: usize| {
        let a = i as f32 / lon as f32 * TAU;
        let b = if half { j as f32 / lat as f32 * std::f32::consts::FRAC_PI_2 } else { -std::f32::consts::FRAC_PI_2 + j as f32 / lat as f32 * std::f32::consts::PI };
        [c[0] + rx * b.cos() * a.cos(), c[1] + ry * b.cos() * a.sin(), c[2] + rz * b.sin()]
    };
    for i in 0..lon {
        for j in 0..lat {
            quad(out, pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1), col);
        }
    }
}

fn cylinder(out: &mut Vec<T>, c: V3, r0: f32, r1: f32, h: f32, col: [f32; 3], seg: usize) {
    for i in 0..seg {
        let (a0, a1) = (i as f32 / seg as f32 * TAU, (i + 1) as f32 / seg as f32 * TAU);
        let p = |r: f32, a: f32, z: f32| [c[0] + r * a.cos(), c[1] + r * a.sin(), c[2] + z];
        quad(out, p(r0, a0, 0.0), p(r0, a1, 0.0), p(r1, a1, h), p(r1, a0, h), col);
        if r1 > 0.0 {
            out.push(T { p: [[c[0], c[1], c[2] + h], p(r1, a0, h), p(r1, a1, h)], c: col });
        }
    }
}

fn frond(out: &mut Vec<T>, top: V3, a: f32, len: f32, wid: f32, droop: f32, lift: f32, col: [f32; 3]) {
    let (ca, sa) = (a.cos(), a.sin());
    let at = |t: f32, side: f32| {
        let along = len * t;
        let z = top[2] + lift * t * 2.0 - droop * t * t;
        [top[0] + ca * along - sa * side, top[1] + sa * along + ca * side, z]
    };
    out.push(T { p: [top, at(0.5, wid), at(0.5, -wid)], c: col });
    out.push(T { p: [at(0.5, wid), at(1.0, 0.0), at(0.5, -wid)], c: col });
}

const BARK: [f32; 3] = [0.47, 0.36, 0.25];
const POT: [f32; 3] = [0.72, 0.42, 0.28];

fn plant(sc: &mut Scene, e: &Entry, x: f32, y: f32, d: f32, h: f32, seed: u64, home: bool) {
    let col = c3(e.color);
    let acc = e.accent.map(c3);
    let mut g = Rng::new(seed);
    let base = if home {
        cylinder(&mut sc.solid, [x, y, 0.0], (d * 0.28).clamp(0.3, 0.9), (d * 0.36).clamp(0.35, 1.1), 0.9, POT, 10);
        0.9
    } else {
        0.0
    };
    let r = d / 2.0;
    let o = &mut sc.solid;
    match e.shape.as_str() {
        "canopy" | "fruit" => {
            let rz = (h * 0.32).max(r * 0.35).min(h * 0.6);
            cylinder(o, [x, y, base], (d * 0.035).max(0.15), (d * 0.025).max(0.1), h - rz, BARK, 6);
            ellipsoid(o, [x, y, base + h - rz], r, r, rz, col, false);
            if let Some(a) = acc {
                for _ in 0..if e.shape == "fruit" { 7 } else { 10 } {
                    let t = g.f() * TAU;
                    let el = g.f() * 0.9;
                    ellipsoid(o, [x + r * 0.95 * el.cos() * t.cos(), y + r * 0.95 * el.cos() * t.sin(), base + h - rz + rz * el.sin()], r * 0.07 + 0.1, r * 0.07 + 0.1, r * 0.07 + 0.1, a, false);
                }
            }
        }
        "palm" | "fan" | "cycad" => {
            let trunk = if e.shape == "cycad" || h < 9.0 { 0.0 } else { h - r * 0.6 };
            if trunk > 0.0 {
                cylinder(o, [x, y, base], 0.38, 0.3, trunk, BARK, 7);
            }
            let top = [x, y, base + trunk.max(h * 0.35)];
            let n = if e.shape == "fan" { 14 } else { 11 };
            for i in 0..n {
                let a = i as f32 / n as f32 * TAU + g.f() * 0.3;
                let w = if e.shape == "fan" { r * 0.3 } else { r * 0.14 };
                let shade = if i % 2 == 0 { col } else { [col[0] * 1.15, col[1] * 1.1, col[2] * 1.1] };
                frond(o, top, a, r, w, r * if trunk > 0.0 { 0.75 } else { 0.4 }, r * 0.35, shade);
            }
        }
        "grass" => {
            cylinder(o, [x, y, base], r * 0.35, r, h, col, 10);
            if let Some(a) = acc {
                ellipsoid(o, [x, y, base + h * 0.95], r * 0.9, r * 0.9, h * 0.12, a, false);
            }
        }
        "ground" => ellipsoid(o, [x, y, base], r, r, h.max(0.25), col, true),
        "vine" => ellipsoid(o, [x, y, base], (r * 0.45).max(0.4), (r * 0.45).max(0.4), h.min(7.0), col, true),
        _ => {
            ellipsoid(o, [x, y, base], r, r, h, col, true);
            if let Some(a) = acc {
                if matches!(e.shape.as_str(), "flower" | "shrub" | "tropical" | "succulent" | "veg") {
                    for _ in 0..7 {
                        let t = g.f() * TAU;
                        let el = 0.35 + g.f() * 0.6;
                        let rr = (r * 0.12).max(0.12);
                        ellipsoid(o, [x + r * el.cos() * t.cos(), y + r * el.cos() * t.sin(), base + h * el.sin()], rr, rr, rr, a, false);
                    }
                }
            }
        }
    }
}

fn space(sc: &mut Scene, e: &Entry, xf: &Xf, w: f32, d: f32) {
    let col = c3(e.color);
    let (hw, hd) = (w / 2.0, d / 2.0);
    let v = |x: f32, y: f32, z: f32| xf.p([x, y, z]);
    match e.shape.as_str() {
        "house" | "shed" => {
            let wall = if e.shape == "house" { 10.0 } else { 7.5 };
            boxx(&mut sc.solid, xf, 0.0, 0.0, 0.0, w, d, wall, col);
            let roof = [0.55, 0.5, 0.46];
            let long_x = w >= d;
            let (l, s) = if long_x { (hw, hd) } else { (hd, hw) };
            let r = (l - s).max(0.0);
            let rh = wall + s * 0.55;
            let p = |a: f32, b: f32, z: f32| if long_x { v(a, b, z) } else { v(b, a, z) };
            let (a, b, c, dd) = (p(-l, -s, wall), p(l, -s, wall), p(l, s, wall), p(-l, s, wall));
            let (r0, r1) = (p(-r, 0.0, rh), p(r, 0.0, rh));
            quad(&mut sc.solid, a, b, r1, r0, roof);
            quad(&mut sc.solid, c, dd, r0, r1, roof);
            sc.solid.push(T { p: [b, c, r1], c: roof });
            sc.solid.push(T { p: [dd, a, r0], c: roof });
        }
        "drive" => quad(&mut sc.flat, v(-hw, -hd, 0.03), v(hw, -hd, 0.03), v(hw, hd, 0.03), v(-hw, hd, 0.03), col),
        "pool" => {
            quad(&mut sc.flat, v(-hw, -hd, 0.03), v(hw, -hd, 0.03), v(hw, hd, 0.03), v(-hw, hd, 0.03), [0.91, 0.89, 0.84]);
            quad(&mut sc.flat, v(-hw + 1.0, -hd + 1.0, 0.04), v(hw - 1.0, -hd + 1.0, 0.04), v(hw - 1.0, hd - 1.0, 0.04), v(-hw + 1.0, hd - 1.0, 0.04), col);
        }
        "tree" => {
            let c = v(0.0, 0.0, 0.0);
            let h = (w * 0.9).max(10.0);
            cylinder(&mut sc.solid, c, (w * 0.035).max(0.3), (w * 0.025).max(0.2), h * 0.55, BARK, 7);
            ellipsoid(&mut sc.solid, [c[0], c[1], h * 0.7], hw, hw, h * 0.3, [0.42, 0.56, 0.36], false);
        }
        "fence" => boxx(&mut sc.solid, xf, 0.0, 0.0, 0.0, w, d.max(0.3), 6.0, col),
        "ac" => boxx(&mut sc.solid, xf, 0.0, 0.0, 0.0, w, d, 3.0, col),
        "door" => quad(&mut sc.flat, v(-hw, -hd, 0.05), v(hw, -hd, 0.05), v(hw, hd, 0.05), v(-hw, hd, 0.05), col),
        "window" => boxx(&mut sc.solid, xf, 0.0, 0.0, 2.6, w, d.max(0.3), 0.5, col),
        "sofa" | "chair" => {
            boxx(&mut sc.solid, xf, 0.0, 0.0, 0.0, w, d, 1.4, col);
            boxx(&mut sc.solid, xf, 0.0, -hd + d * 0.12, 1.4, w, d * 0.24, 1.2, col);
            let arm = (w * 0.12).min(0.7);
            boxx(&mut sc.solid, xf, -hw + arm / 2.0, 0.0, 1.4, arm, d, 0.6, col);
            boxx(&mut sc.solid, xf, hw - arm / 2.0, 0.0, 1.4, arm, d, 0.6, col);
        }
        "table" => {
            let top = if e.id == "counter" { 3.0 } else { 2.4 };
            boxx(&mut sc.solid, xf, 0.0, 0.0, top - 0.15, w, d, 0.15, col);
            for (sx, sy) in [(-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0)] {
                boxx(&mut sc.solid, xf, sx * (hw - 0.2), sy * (hd - 0.2), 0.0, 0.2, 0.2, top - 0.15, col);
            }
        }
        "bed" => {
            boxx(&mut sc.solid, xf, 0.0, 0.0, 0.0, w, d, 2.0, col);
            boxx(&mut sc.solid, xf, 0.0, -hd + 0.9, 2.0, w - 0.8, 1.2, 0.4, [1.0, 1.0, 1.0]);
        }
        "wall" => boxx(&mut sc.solid, xf, 0.0, 0.0, 0.0, w, d.max(0.3), 3.0, col),
        _ => boxx(&mut sc.solid, xf, 0.0, 0.0, 0.0, w, d, 1.0, col),
    }
}

/// Draws the whole plan in 3D inside rect.
#[allow(clippy::too_many_arguments)]
pub fn render(p: &Painter, rect: Rect, cam: &Cam, plan: &Plan, cat: &[Entry], idx: &HashMap<String, usize>, stage: u8, sel: Option<u64>) {
    let mut sc = Scene::default();
    let home = plan.mode == Mode::Home;
    // ground
    let (gw, gd) = (plan.w, plan.d);
    let m = gw.max(gd) * 0.6 + 10.0;
    if !home {
        quad(&mut sc.ground, [-m, -m, 0.0], [gw + m, -m, 0.0], [gw + m, gd + m, 0.0], [-m, gd + m, 0.0], [0.90, 0.89, 0.83]);
    }
    let floor = if home { [0.87, 0.80, 0.69] } else { [0.80, 0.85, 0.70] };
    quad(&mut sc.ground, [0.0, 0.0, 0.0], [gw, 0.0, 0.0], [gw, gd, 0.0], [0.0, gd, 0.0], floor);
    if home {
        let wc = [0.92, 0.90, 0.85];
        let id = Xf::new(0.0, 0.0, 0.0, 0.0);
        boxx(&mut sc.solid, &id, gw / 2.0, -0.2, 0.0, gw + 0.8, 0.4, 3.0, wc);
        boxx(&mut sc.solid, &id, gw / 2.0, gd + 0.2, 0.0, gw + 0.8, 0.4, 3.0, wc);
        boxx(&mut sc.solid, &id, -0.2, gd / 2.0, 0.0, 0.4, gd, 3.0, wc);
        boxx(&mut sc.solid, &id, gw + 0.2, gd / 2.0, 0.0, 0.4, gd, 3.0, wc);
    }
    for it in &plan.items {
        let Some(&i) = idx.get(&it.cid) else { continue };
        let e = &cat[i];
        let (w, d, _) = size_of(it, e, stage);
        match e.kind {
            Kind::Plant => plant(&mut sc, e, it.x, it.y, w, e.height(stage), it.uid, home),
            Kind::Area => {
                let xf = Xf::new(it.x, it.y, 0.0, it.rot);
                let z = 0.02;
                quad(&mut sc.flat, xf.p([-w / 2.0, -d / 2.0, z]), xf.p([w / 2.0, -d / 2.0, z]), xf.p([w / 2.0, d / 2.0, z]), xf.p([-w / 2.0, d / 2.0, z]), c3(e.color));
            }
            Kind::Space => space(&mut sc, e, &Xf::new(it.x, it.y, 0.0, it.rot), w, d),
            Kind::Product => {
                if let Some(mesh) = &e.mesh {
                    let xf = Xf::new(it.x, it.y, 0.0, it.rot);
                    for t in &mesh.tris {
                        sc.solid.push(T { p: [xf.p(t.p[0]), xf.p(t.p[1]), xf.p(t.p[2])], c: t.c });
                    }
                }
            }
        }
    }

    // camera
    let eye = [
        cam.target[0] + cam.dist * cam.pitch.cos() * cam.yaw.sin(),
        cam.target[1] + cam.dist * cam.pitch.cos() * cam.yaw.cos(),
        cam.target[2] + cam.dist * cam.pitch.sin(),
    ];
    let f = norm(sub(cam.target, eye));
    let r = norm(cross([0.0, 0.0, 1.0], f));
    let u = cross(f, r);
    let focal = rect.height() / (2.0 * (0.45f32).tan());
    let c = rect.center();
    let light = norm([-0.35, 0.55, 0.85]);
    let near = 0.3;
    let proj = |v: V3| -> Option<(Pos2, f32)> {
        let q = sub(v, eye);
        let z = dot(q, f);
        if z < near {
            return None;
        }
        Some((pos2(c.x + dot(q, r) / z * focal, c.y - dot(q, u) / z * focal), z))
    };
    let shade = |t: &T| -> Color32 {
        let mut n = norm(cross(sub(t.p[1], t.p[0]), sub(t.p[2], t.p[0])));
        let mid = [(t.p[0][0] + t.p[1][0] + t.p[2][0]) / 3.0, (t.p[0][1] + t.p[1][1] + t.p[2][1]) / 3.0, (t.p[0][2] + t.p[1][2] + t.p[2][2]) / 3.0];
        if dot(n, sub(eye, mid)) < 0.0 {
            n = [-n[0], -n[1], -n[2]];
        }
        let k = 0.5 + 0.5 * dot(n, light).max(0.0);
        Color32::from_rgb((t.c[0] * k * 255.0).min(255.0) as u8, (t.c[1] * k * 255.0).min(255.0) as u8, (t.c[2] * k * 255.0).min(255.0) as u8)
    };
    let emit = |tris: Vec<(f32, [Pos2; 3], Color32)>| {
        let mut mesh = egui::Mesh::default();
        for (_, q, col) in tris {
            let i = mesh.vertices.len() as u32;
            for v in q {
                mesh.colored_vertex(v, col);
            }
            mesh.add_triangle(i, i + 1, i + 2);
        }
        p.add(Shape::mesh(mesh));
    };
    let projected = |list: &Vec<T>, flat_light: bool| -> Vec<(f32, [Pos2; 3], Color32)> {
        let mut out = Vec::with_capacity(list.len());
        for t in list {
            let (Some(a), Some(b), Some(cc)) = (proj(t.p[0]), proj(t.p[1]), proj(t.p[2])) else { continue };
            let col = if flat_light { Color32::from_rgb((t.c[0] * 255.0) as u8, (t.c[1] * 255.0) as u8, (t.c[2] * 255.0) as u8) } else { shade(t) };
            out.push(((a.1 + b.1 + cc.1) / 3.0, [a.0, b.0, cc.0], col));
        }
        out
    };
    let p = p.with_clip_rect(rect);
    emit(projected(&sc.ground, true));
    // grid every 5 ft on the ground
    let grid = Stroke::new(1.0_f32, Color32::from_rgba_unmultiplied(60, 80, 50, 40));
    let mut x = 0.0;
    while x <= gw + 0.01 {
        if let (Some(a), Some(b)) = (proj([x, 0.0, 0.0]), proj([x, gd, 0.0])) {
            p.line_segment([a.0, b.0], grid);
        }
        x += 5.0;
    }
    let mut y = 0.0;
    while y <= gd + 0.01 {
        if let (Some(a), Some(b)) = (proj([0.0, y, 0.0]), proj([gw, y, 0.0])) {
            p.line_segment([a.0, b.0], grid);
        }
        y += 5.0;
    }
    emit(projected(&sc.flat, true));
    // selection ring on the ground, under the solids
    if let Some(it) = sel.and_then(|u| plan.get(u)) {
        if let Some(&i) = idx.get(&it.cid) {
            let (w, d, round) = size_of(it, &cat[i], stage);
            let xf = Xf::new(it.x, it.y, 0.0, it.rot);
            let pts: Vec<V3> = if round {
                (0..=40).map(|k| { let a = k as f32 / 40.0 * TAU; [it.x + w / 2.0 * a.cos(), it.y + w / 2.0 * a.sin(), 0.06] }).collect()
            } else {
                [(-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0), (-1.0, -1.0)].iter().map(|(a, b)| xf.p([a * w / 2.0, b * d / 2.0, 0.06])).collect()
            };
            let sp: Vec<Pos2> = pts.iter().filter_map(|q| proj(*q).map(|v| v.0)).collect();
            p.add(Shape::line(sp, Stroke::new(2.5_f32, Color32::from_rgb(230, 120, 40))));
        }
    }
    let mut solids = projected(&sc.solid, false);
    solids.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
    emit(solids);
}
