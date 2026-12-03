//! Plan view drawing: top-down plant symbols, ground textures, space pieces, and products drawn from their 3D models.
use crate::data::{Entry, Kind, Mesh};
use crate::plan::{to_world, Item};
use egui::{pos2, vec2, Color32, Painter, Pos2, Shape, Stroke};
use std::f32::consts::TAU;

#[derive(Clone, Copy)]
pub struct View {
    pub origin: Pos2,
    pub s: f32,
}

impl View {
    pub fn pt(&self, x: f32, y: f32) -> Pos2 {
        pos2(self.origin.x + x * self.s, self.origin.y + y * self.s)
    }
    pub fn to_plan(&self, p: Pos2) -> (f32, f32) {
        ((p.x - self.origin.x) / self.s, (p.y - self.origin.y) / self.s)
    }
}

pub fn shade(c: Color32, k: f32) -> Color32 {
    let f = |v: u8| -> u8 {
        let v = v as f32;
        (if k < 0.0 { v * (1.0 + k) } else { v + (255.0 - v) * k }).clamp(0.0, 255.0) as u8
    };
    Color32::from_rgba_unmultiplied(f(c.r()), f(c.g()), f(c.b()), c.a())
}

pub fn alpha(c: Color32, a: f32) -> Color32 {
    Color32::from_rgba_unmultiplied(c.r(), c.g(), c.b(), (a * 255.0) as u8)
}

/// Small deterministic random numbers, so a plant looks the same every frame.
pub struct Rng(u64);
impl Rng {
    pub fn new(seed: u64) -> Rng {
        Rng(seed.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407) | 1)
    }
    pub fn f(&mut self) -> f32 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        (self.0 % 10_000) as f32 / 10_000.0
    }
}

fn polar(c: Pos2, r: f32, a: f32) -> Pos2 {
    pos2(c.x + r * a.cos(), c.y + r * a.sin())
}

fn leaf(c: Pos2, a: f32, len: f32, wid: f32, start: f32) -> Vec<Pos2> {
    let b = polar(c, start, a);
    let m = polar(c, start + (len - start) * 0.45, a);
    let n = vec2(-a.sin(), a.cos()) * wid;
    vec![b, m + n, polar(c, len, a), m - n]
}

fn lobed(p: &Painter, c: Pos2, r: f32, n: usize, lobe: f32, fill: Color32, edge: Color32, rot: f32) {
    for i in 0..n {
        let q = polar(c, r * (1.0 - lobe), rot + i as f32 / n as f32 * TAU);
        p.circle_filled(q, r * lobe + 1.0, edge);
    }
    for i in 0..n {
        let q = polar(c, r * (1.0 - lobe), rot + i as f32 / n as f32 * TAU);
        p.circle_filled(q, r * lobe, fill);
    }
    p.circle_filled(c, r * (1.0 - lobe), fill);
}

/// A top-down plant symbol at center c with radius r (pixels).
pub fn plant_symbol(p: &Painter, c: Pos2, r: f32, e: &Entry, seed: u64) {
    let col = e.color;
    let dark = shade(col, -0.45);
    let light = shade(col, 0.28);
    let acc = e.accent.unwrap_or(light);
    let mut g = Rng::new(seed ^ 0x9e37);
    let rot = g.f() * TAU;
    let r = r.max(2.0);
    let fine = r > 7.0;
    match e.shape.as_str() {
        "canopy" | "fruit" => {
            lobed(p, c, r, 11, 0.24, col, dark, rot);
            p.circle_filled(c + vec2(-r * 0.18, -r * 0.18), r * 0.42, alpha(light, 0.45));
            if fine {
                for i in 0..5 {
                    let a = rot + i as f32 * TAU / 5.0;
                    p.line_segment([c, polar(c, r * 0.55, a)], Stroke::new((r * 0.03).max(0.8), alpha(dark, 0.5)));
                }
                if e.accent.is_some() {
                    let k = if e.shape == "fruit" { 7 } else { 12 };
                    for _ in 0..k {
                        let q = polar(c, r * (0.3 + g.f() * 0.45), g.f() * TAU);
                        p.circle_filled(q, r * if e.shape == "fruit" { 0.09 } else { 0.05 }, acc);
                    }
                }
            }
            p.circle_filled(c, (r * 0.06).max(1.0), dark);
        }
        "palm" | "fan" | "cycad" => {
            let n = match e.shape.as_str() { "palm" => 9, "fan" => 8, _ => 12 };
            for i in 0..n {
                let a = rot + i as f32 / n as f32 * TAU;
                if e.shape == "fan" {
                    let mut pts = vec![polar(c, r * 0.12, a)];
                    for k in 0..=6 {
                        pts.push(polar(c, r, a - 0.3 + 0.6 * k as f32 / 6.0));
                    }
                    p.add(Shape::convex_polygon(pts, if i % 2 == 0 { col } else { shade(col, 0.12) }, Stroke::new(0.8_f32, dark)));
                    if fine {
                        for k in 0..5 {
                            let b = a - 0.24 + 0.48 * k as f32 / 4.0;
                            p.line_segment([polar(c, r * 0.2, a), polar(c, r * 0.95, b)], Stroke::new(0.6_f32, alpha(dark, 0.6)));
                        }
                    }
                } else if e.shape == "palm" {
                    p.add(Shape::convex_polygon(leaf(c, a, r, r * 0.16, r * 0.05), if i % 2 == 0 { col } else { light }, Stroke::new(0.8_f32, dark)));
                    p.line_segment([c, polar(c, r * 0.95, a)], Stroke::new(0.8_f32, dark));
                } else {
                    p.line_segment([c, polar(c, r, a)], Stroke::new((r * 0.05).max(1.0), dark));
                    if fine {
                        for k in 1..7 {
                            let q = polar(c, r * k as f32 / 7.0, a);
                            let nrm = vec2(-a.sin(), a.cos()) * r * 0.12;
                            p.line_segment([q - nrm, q + nrm], Stroke::new(1.2_f32, col));
                        }
                    }
                }
            }
            p.circle_filled(c, (r * 0.09).max(1.5), Color32::from_rgb(120, 92, 60));
        }
        "shrub" => {
            lobed(p, c, r, 14, 0.22, col, dark, rot);
            p.circle_filled(c + vec2(-r * 0.15, -r * 0.15), r * 0.4, alpha(light, 0.4));
            if fine {
                for _ in 0..8 {
                    p.circle_filled(polar(c, r * g.f() * 0.7, g.f() * TAU), r * 0.06, alpha(dark, 0.35));
                }
                if e.accent.is_some() {
                    for _ in 0..9 {
                        p.circle_filled(polar(c, r * (0.2 + g.f() * 0.6), g.f() * TAU), r * 0.08, acc);
                    }
                }
            }
        }
        "flower" => {
            lobed(p, c, r * 0.85, 8, 0.3, col, dark, rot);
            for i in 0..6 {
                let q = polar(c, r * 0.5, rot + i as f32 * TAU / 6.0);
                p.circle_filled(q, r * 0.2, acc);
                p.circle_filled(q, r * 0.06, Color32::from_rgb(240, 200, 60));
            }
            p.circle_filled(c, r * 0.18, acc);
        }
        "grass" => {
            let n = if fine { 26 } else { 12 };
            for i in 0..n {
                let a = rot + i as f32 / n as f32 * TAU + g.f() * 0.2;
                let l = r * (0.7 + g.f() * 0.3);
                let tip = polar(c, l, a + 0.15);
                let mid = polar(c, l * 0.5, a);
                let cc = if i % 3 == 0 { light } else { col };
                p.line_segment([c, mid], Stroke::new((r * 0.06).max(1.0), cc));
                p.line_segment([mid, tip], Stroke::new((r * 0.05).max(0.8), cc));
                if e.accent.is_some() && fine && i % 2 == 0 {
                    p.circle_filled(tip, r * 0.08, alpha(acc, 0.7));
                }
            }
        }
        "fern" => {
            for i in 0..9 {
                let a = rot + i as f32 / 9.0 * TAU;
                let tip = polar(c, r, a);
                p.line_segment([c, tip], Stroke::new((r * 0.04).max(0.8), dark));
                let nrm = vec2(-a.sin(), a.cos());
                for k in 1..7 {
                    let t = k as f32 / 7.0;
                    let q = polar(c, r * t, a);
                    let w = r * 0.16 * (1.0 - t * 0.7);
                    p.line_segment([q - nrm * w, q + nrm * w], Stroke::new((r * 0.06).max(1.0), if k % 2 == 0 { col } else { light }));
                }
            }
        }
        "vine" => {
            let mut prev = c;
            for k in 0..28 {
                let t = k as f32 / 27.0;
                let q = polar(c, r * t * 0.95, rot + t * 9.0);
                p.line_segment([prev, q], Stroke::new(1.0_f32, dark));
                if k % 2 == 0 {
                    p.circle_filled(q, r * 0.12, if k % 4 == 0 { col } else { light });
                }
                if e.accent.is_some() && k % 7 == 3 {
                    p.circle_filled(q, r * 0.09, acc);
                }
                prev = q;
            }
        }
        "veg" => {
            for i in 0..6 {
                let q = polar(c, r * 0.45, rot + i as f32 * TAU / 6.0);
                p.circle_filled(q, r * 0.42, if i % 2 == 0 { col } else { light });
                p.circle_stroke(q, r * 0.42, Stroke::new(0.7_f32, alpha(dark, 0.6)));
            }
            if let Some(a) = e.accent {
                for i in 0..4 {
                    p.circle_filled(polar(c, r * 0.35, rot + 0.4 + i as f32 * TAU / 4.0), r * 0.14, a);
                }
            }
        }
        "succulent" => {
            for (ring, rr) in [(0usize, 1.0f32), (1, 0.6)] {
                let n = 10 - ring * 3;
                for i in 0..n {
                    let a = rot + (i as f32 + ring as f32 * 0.5) / n as f32 * TAU;
                    p.add(Shape::convex_polygon(leaf(c, a, r * rr, r * 0.16 * rr, 0.0), if ring == 0 { col } else { light }, Stroke::new(0.7_f32, dark)));
                }
            }
            p.circle_filled(c, r * 0.18, e.accent.unwrap_or(light));
        }
        "sword" => {
            for i in 0..8 {
                let a = rot + i as f32 / 8.0 * TAU;
                p.add(Shape::convex_polygon(leaf(c, a, r, r * 0.12, 0.0), if i % 2 == 0 { col } else { shade(col, 0.15) }, Stroke::new(0.7_f32, dark)));
                if let (Some(acc), true) = (e.accent, fine) {
                    p.line_segment([polar(c, r * 0.3, a), polar(c, r * 0.85, a)], Stroke::new(0.8_f32, alpha(acc, 0.8)));
                }
            }
        }
        "trail" => {
            for _ in 0..12 {
                let q = polar(c, r * (0.2 + g.f() * 0.7), g.f() * TAU);
                p.circle_filled(q, r * 0.17, if g.f() > 0.5 { col } else { light });
            }
            if let Some(a) = e.accent {
                for _ in 0..5 {
                    p.circle_filled(polar(c, r * g.f() * 0.8, g.f() * TAU), r * 0.06, alpha(a, 0.8));
                }
            }
        }
        "tropical" => {
            for i in 0..6 {
                let a = rot + i as f32 / 6.0 * TAU;
                p.add(Shape::convex_polygon(leaf(c, a, r, r * 0.3, 0.0), if i % 2 == 0 { col } else { light }, Stroke::new(0.8_f32, dark)));
                p.line_segment([c, polar(c, r * 0.9, a)], Stroke::new(0.8_f32, dark));
            }
            if let Some(a) = e.accent {
                p.circle_filled(c, r * 0.16, a);
            }
        }
        _ => {
            // groundcover
            p.circle_filled(c, r, alpha(col, 0.35));
            for _ in 0..18 {
                p.circle_filled(polar(c, r * g.f().sqrt() * 0.9, g.f() * TAU), r * 0.13, if g.f() > 0.5 { col } else { light });
            }
            if let Some(a) = e.accent {
                for _ in 0..7 {
                    p.circle_filled(polar(c, r * g.f().sqrt() * 0.85, g.f() * TAU), r * 0.06, a);
                }
            }
        }
    }
}

/// A product drawn from above using its own 3D model.
pub fn product_top(p: &Painter, c: Pos2, s: f32, rot: f32, mesh: &Mesh) {
    let (sn, cs) = rot.to_radians().sin_cos();
    let mut tris: Vec<(f32, [Pos2; 3], Color32)> = Vec::with_capacity(mesh.tris.len());
    for t in &mesh.tris {
        if t.n[2].abs() < 0.15 {
            continue;
        }
        let top = t.p.iter().map(|q| q[2]).fold(f32::MIN, f32::max);
        let mut pts = [Pos2::ZERO; 3];
        for (k, q) in t.p.iter().enumerate() {
            pts[k] = pos2(c.x + (q[0] * cs - q[1] * sn) * s, c.y + (q[0] * sn + q[1] * cs) * s);
        }
        let lit = 0.72 + 0.28 * t.n[2].abs() - if t.n[2] < 0.0 { 0.2 } else { 0.0 };
        let col = Color32::from_rgb((t.c[0] * lit * 255.0) as u8, (t.c[1] * lit * 255.0) as u8, (t.c[2] * lit * 255.0) as u8);
        tris.push((top, pts, col));
    }
    tris.sort_by(|a, b| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal));
    let mut m = egui::Mesh::default();
    for (_, pts, col) in tris {
        let i = m.vertices.len() as u32;
        for q in pts {
            m.colored_vertex(q, col);
        }
        m.add_triangle(i, i + 1, i + 2);
    }
    p.add(Shape::mesh(m));
}

pub fn rect_pts(v: &View, it: &Item, w: f32, d: f32) -> Vec<Pos2> {
    [(-w / 2.0, -d / 2.0), (w / 2.0, -d / 2.0), (w / 2.0, d / 2.0), (-w / 2.0, d / 2.0)]
        .iter()
        .map(|&l| {
            let q = to_world(it, l);
            v.pt(q.0, q.1)
        })
        .collect()
}

fn local(v: &View, it: &Item, x: f32, y: f32) -> Pos2 {
    let q = to_world(it, (x, y));
    v.pt(q.0, q.1)
}

/// Ground covers and paths: a filled shape with a simple texture.
pub fn area(p: &Painter, v: &View, it: &Item, e: &Entry, w: f32, d: f32) {
    let col = e.color;
    let pts = rect_pts(v, it, w, d);
    p.add(Shape::convex_polygon(pts.clone(), col, Stroke::new(1.0_f32, shade(col, -0.3))));
    if v.s < 4.0 {
        return;
    }
    let mut g = Rng::new(it.uid ^ 0x51ed);
    let dot = |p: &Painter, g: &mut Rng, n: usize, r: f32, cols: &[Color32]| {
        for i in 0..n {
            let (x, y) = ((g.f() - 0.5) * w, (g.f() - 0.5) * d);
            p.circle_filled(local(v, it, x, y), r, cols[i % cols.len()]);
        }
    };
    let area = (w * d).max(1.0);
    let n = |per: f32| ((area * per) as usize).min(2500);
    match e.shape.as_str() {
        "mulch" => dot(p, &mut g, n(6.0), (v.s * 0.09).max(0.8), &[shade(col, -0.25), shade(col, 0.2)]),
        "straw" | "sod" | "peanut" => {
            let k = if e.shape == "straw" { 0.45 } else { 0.18 };
            for i in 0..n(if e.shape == "straw" { 3.0 } else { 5.0 }) {
                let (x, y) = ((g.f() - 0.5) * w, (g.f() - 0.5) * d);
                let a = if e.shape == "straw" { g.f() * TAU } else { -1.4 + g.f() * 0.5 };
                let (dx, dy) = (a.cos() * k, a.sin() * k);
                let cc = if i % 2 == 0 { shade(col, -0.2) } else { shade(col, 0.18) };
                p.line_segment([local(v, it, x, y), local(v, it, (x + dx).clamp(-w / 2.0, w / 2.0), (y + dy).clamp(-d / 2.0, d / 2.0))], Stroke::new(1.0_f32, cc));
            }
            if let Some(a) = e.accent {
                dot(p, &mut g, n(0.4), (v.s * 0.06).max(0.8), &[a]);
            }
        }
        "shell" | "gravel" => dot(p, &mut g, n(10.0), (v.s * 0.05).max(0.7), &[shade(col, -0.18), shade(col, 0.4), shade(col, -0.08)]),
        "pavers" | "stone" => {
            let (bw, bh) = if e.shape == "pavers" { (0.67, 0.33) } else { (2.0, 2.0) };
            let st = Stroke::new(1.0_f32, shade(col, -0.28));
            let mut y = -d / 2.0 + bh;
            let mut row = 0;
            while y < d / 2.0 {
                p.line_segment([local(v, it, -w / 2.0, y), local(v, it, w / 2.0, y)], st);
                y += bh;
                row += 1;
            }
            let rows = (d / bh).ceil() as i32;
            for r in 0..rows {
                let y0 = -d / 2.0 + r as f32 * bh;
                let y1 = (y0 + bh).min(d / 2.0);
                let mut x = -w / 2.0 + if r % 2 == 1 && e.shape == "pavers" { bw / 2.0 } else { bw };
                while x < w / 2.0 {
                    p.line_segment([local(v, it, x, y0), local(v, it, x, y1)], st);
                    x += bw;
                }
            }
            let _ = row;
        }
        "flag" => {
            for _ in 0..n(0.35) {
                let (x, y) = ((g.f() - 0.5) * (w - 1.0), (g.f() - 0.5) * (d - 1.0));
                let r = 0.4 + g.f() * 0.5;
                let pts: Vec<Pos2> = (0..6).map(|k| local(v, it, x + r * (k as f32 * TAU / 6.0).cos() * (0.8 + g.f() * 0.3), y + r * (k as f32 * TAU / 6.0).sin() * (0.8 + g.f() * 0.3))).collect();
                p.add(Shape::convex_polygon(pts, shade(col, 0.15), Stroke::new(0.8_f32, shade(col, -0.3))));
            }
        }
        _ => {}
    }
}

/// The pieces of your space: house, driveway, walls, furniture you already own.
pub fn space(p: &Painter, v: &View, it: &Item, e: &Entry, w: f32, d: f32) {
    let col = e.color;
    let edge = shade(col, -0.4);
    let st = Stroke::new(1.2_f32, edge);
    let poly = |p: &Painter, x0: f32, y0: f32, x1: f32, y1: f32, fill: Color32, s: Stroke| {
        let pts = vec![local(v, it, x0, y0), local(v, it, x1, y0), local(v, it, x1, y1), local(v, it, x0, y1)];
        p.add(Shape::convex_polygon(pts, fill, s));
    };
    let (hw, hd) = (w / 2.0, d / 2.0);
    match e.shape.as_str() {
        "house" | "shed" => {
            poly(p, -hw, -hd, hw, hd, col, Stroke::new(1.6_f32, edge));
            let thin = Stroke::new(1.0_f32, alpha(edge, 0.7));
            let (long_x, l, s) = if w >= d { (true, hw, hd) } else { (false, hd, hw) };
            let r = (l - s).max(0.0);
            let lp = |a: f32, b: f32| if long_x { local(v, it, a, b) } else { local(v, it, b, a) };
            p.line_segment([lp(-r, 0.0), lp(r, 0.0)], thin);
            for (sx, sy) in [(-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0)] {
                p.line_segment([lp(sx * l, sy * s), lp(sx * r, 0.0)], thin);
            }
        }
        "drive" => poly(p, -hw, -hd, hw, hd, col, Stroke::new(1.0_f32, alpha(edge, 0.5))),
        "pool" => {
            poly(p, -hw, -hd, hw, hd, Color32::from_rgb(232, 227, 214), Stroke::new(1.0_f32, edge));
            poly(p, -hw + 1.0, -hd + 1.0, hw - 1.0, hd - 1.0, col, Stroke::new(1.0_f32, shade(col, -0.3)));
        }
        "tree" => {
            let c = v.pt(it.x, it.y);
            let r = w / 2.0 * v.s;
            p.circle_filled(c, r, alpha(col, 0.28));
            let pts: Vec<Pos2> = (0..=64).map(|k| polar(c, r, k as f32 / 64.0 * TAU)).collect();
            p.extend(Shape::dashed_line(&pts, Stroke::new(1.4_f32, shade(col, -0.45)), 6.0, 4.0));
            p.circle_filled(c, (v.s * 0.6).max(2.0), Color32::from_rgb(120, 92, 60));
        }
        "fence" => {
            poly(p, -hw, -hd, hw, hd, col, Stroke::new(0.8_f32, edge));
            let mut x = -hw;
            while x <= hw + 0.01 {
                p.circle_filled(local(v, it, x, 0.0), (v.s * 0.3).max(1.5), edge);
                x += 6.0;
            }
        }
        "ac" => {
            poly(p, -hw, -hd, hw, hd, col, st);
            p.circle_stroke(v.pt(it.x, it.y), hw.min(hd) * 0.8 * v.s, Stroke::new(1.0_f32, edge));
        }
        "door" => {
            poly(p, -hw, -hd, hw, hd, col, st);
            let pts: Vec<Pos2> = (0..=16).map(|k| {
                let a = k as f32 / 16.0 * std::f32::consts::FRAC_PI_2;
                local(v, it, -hw + w * a.cos(), -hd - w * a.sin())
            }).collect();
            p.add(Shape::line(pts, Stroke::new(1.0_f32, alpha(edge, 0.7))));
            p.line_segment([local(v, it, -hw, -hd), local(v, it, -hw, -hd - w)], Stroke::new(1.0_f32, alpha(edge, 0.7)));
        }
        "window" => {
            poly(p, -hw, -hd, hw, hd, col, Stroke::new(1.0_f32, Color32::from_rgb(70, 110, 130)));
            p.line_segment([local(v, it, -hw, 0.0), local(v, it, hw, 0.0)], Stroke::new(1.0_f32, Color32::from_rgb(70, 110, 130)));
        }
        "sofa" | "chair" => {
            poly(p, -hw, -hd, hw, hd, col, st);
            let arm = (w * 0.12).min(0.7);
            poly(p, -hw, -hd, hw, -hd + d * 0.28, shade(col, -0.08), st);
            poly(p, -hw, -hd, -hw + arm, hd, shade(col, -0.08), st);
            poly(p, hw - arm, -hd, hw, hd, shade(col, -0.08), st);
        }
        "bed" => {
            poly(p, -hw, -hd, hw, hd, col, st);
            poly(p, -hw + 0.4, -hd + 0.4, -0.2, -hd + 1.6, Color32::WHITE, st);
            poly(p, 0.2, -hd + 0.4, hw - 0.4, -hd + 1.6, Color32::WHITE, st);
            poly(p, -hw, -hd + 2.2, hw, hd, shade(col, -0.06), st);
        }
        "wall" => poly(p, -hw, -hd, hw, hd, col, Stroke::new(1.0_f32, shade(col, -0.3))),
        _ => {
            poly(p, -hw, -hd, hw, hd, col, st);
            poly(p, -hw + 0.25, -hd + 0.25, hw - 0.25, hd - 0.25, shade(col, 0.2), Stroke::NONE);
        }
    }
}

/// A small picture of a catalog entry for lists.
pub fn thumb(p: &Painter, rect: egui::Rect, e: &Entry) {
    p.rect_filled(rect, egui::CornerRadius::same(8), Color32::from_rgb(244, 241, 230));
    let c = rect.center();
    let r = rect.width().min(rect.height()) * 0.42;
    let it = Item { uid: e.id.bytes().fold(7u64, |a, b| a.wrapping_mul(31).wrapping_add(b as u64)), cid: e.id.clone(), x: 0.0, y: 0.0, rot: 0.0, w: 0.0, d: 0.0 };
    match e.kind {
        Kind::Plant => plant_symbol(p, c, r, e, it.uid),
        Kind::Product => {
            if let Some(m) = &e.mesh {
                let s = (r * 2.0) / e.w.max(e.d).max(0.1);
                product_top(p, c, s, 0.0, m);
            }
        }
        Kind::Area | Kind::Space => {
            let big = e.w.max(e.d).max(0.1);
            let s = (r * 2.0) / big;
            let v = View { origin: pos2(c.x, c.y), s };
            let p2 = p.with_clip_rect(rect.shrink(2.0));
            if e.kind == Kind::Area {
                area(&p2, &v, &it, e, e.w, e.d);
            } else {
                space(&p2, &v, &it, e, e.w, if e.round { e.w } else { e.d.max(big * 0.08) });
            }
        }
    }
}
