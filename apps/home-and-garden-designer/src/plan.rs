//! A plan: the space (yard or room) and everything placed in it. Feet, x right, y toward the front.
use crate::data::{fmt_ft, Entry, Kind, Mode};
use serde::{Deserialize, Serialize};
use std::collections::HashMap;

#[derive(Clone, Serialize, Deserialize, Debug)]
pub struct Item {
    pub uid: u64,
    pub cid: String,
    pub x: f32,
    pub y: f32,
    #[serde(default)]
    pub rot: f32,
    /// size for areas and space pieces (0 = catalog size)
    #[serde(default)]
    pub w: f32,
    #[serde(default)]
    pub d: f32,
}

#[derive(Clone, Serialize, Deserialize, Debug)]
pub struct Plan {
    #[serde(default = "one")]
    pub v: u32,
    pub name: String,
    pub mode: Mode,
    pub w: f32,
    pub d: f32,
    #[serde(default)]
    pub pets: bool,
    #[serde(default)]
    pub salt: bool,
    pub items: Vec<Item>,
    #[serde(default)]
    pub next: u64,
}

fn one() -> u32 {
    1
}

impl Plan {
    pub fn blank(mode: Mode) -> Plan {
        let (w, d, name) = match mode {
            Mode::Yard => (60.0, 45.0, "My yard"),
            Mode::Home => (16.0, 14.0, "My room"),
        };
        Plan { v: 1, name: name.into(), mode, w, d, pets: false, salt: false, items: vec![], next: 1 }
    }
    pub fn add(&mut self, cid: &str, x: f32, y: f32) -> u64 {
        self.next = self.next.max(self.items.iter().map(|i| i.uid).max().unwrap_or(0)) + 1;
        let uid = self.next;
        self.items.push(Item { uid, cid: cid.into(), x, y, rot: 0.0, w: 0.0, d: 0.0 });
        uid
    }
    pub fn get(&self, uid: u64) -> Option<&Item> {
        self.items.iter().find(|i| i.uid == uid)
    }
    pub fn get_mut(&mut self, uid: u64) -> Option<&mut Item> {
        self.items.iter_mut().find(|i| i.uid == uid)
    }
}

/// Footprint of a placed item at a growth stage: (w, d, round).
pub fn size_of(it: &Item, e: &Entry, stage: u8) -> (f32, f32, bool) {
    match e.kind {
        Kind::Plant => {
            let s = e.spread(stage);
            (s, s, true)
        }
        Kind::Area | Kind::Space => {
            let w = if it.w > 0.0 { it.w } else { e.w };
            let d = if e.round { w } else if it.d > 0.0 { it.d } else { e.d };
            (w, d, e.round)
        }
        Kind::Product => (e.w, e.d, e.round),
    }
}

pub fn to_local(it: &Item, p: (f32, f32)) -> (f32, f32) {
    let (s, c) = (-it.rot.to_radians()).sin_cos();
    let (dx, dy) = (p.0 - it.x, p.1 - it.y);
    (dx * c - dy * s, dx * s + dy * c)
}

pub fn to_world(it: &Item, l: (f32, f32)) -> (f32, f32) {
    let (s, c) = it.rot.to_radians().sin_cos();
    (it.x + l.0 * c - l.1 * s, it.y + l.0 * s + l.1 * c)
}

pub fn contains(it: &Item, e: &Entry, stage: u8, p: (f32, f32)) -> bool {
    let (w, d, round) = size_of(it, e, stage);
    if round {
        let r = (w / 2.0).max(0.6);
        (p.0 - it.x).powi(2) + (p.1 - it.y).powi(2) <= r * r
    } else {
        let l = to_local(it, p);
        l.0.abs() <= (w / 2.0).max(0.4) && l.1.abs() <= (d / 2.0).max(0.4)
    }
}

/// Distance from a point to the edge of an item (0 if inside).
pub fn dist_to(it: &Item, e: &Entry, stage: u8, p: (f32, f32)) -> f32 {
    let (w, d, round) = size_of(it, e, stage);
    if round {
        (((p.0 - it.x).powi(2) + (p.1 - it.y).powi(2)).sqrt() - w / 2.0).max(0.0)
    } else {
        let l = to_local(it, p);
        let dx = (l.0.abs() - w / 2.0).max(0.0);
        let dy = (l.1.abs() - d / 2.0).max(0.0);
        (dx * dx + dy * dy).sqrt()
    }
}

pub struct Check {
    pub uid: u64,
    pub text: String,
}

/// Plain-English checks on the plan, measured when everything is fully grown.
pub fn checks(plan: &Plan, cat: &[Entry], idx: &HashMap<String, usize>) -> Vec<Check> {
    let mut out = vec![];
    let get = |it: &Item| idx.get(&it.cid).map(|&i| &cat[i]);
    let items: Vec<(&Item, &Entry)> = plan.items.iter().filter_map(|it| get(it).map(|e| (it, e))).collect();
    for (it, e) in &items {
        let (w, d, _) = size_of(it, e, 2);
        // outside the space
        if it.x < -w * 0.25 || it.y < -d * 0.25 || it.x > plan.w + w * 0.25 || it.y > plan.d + d * 0.25 {
            out.push(Check { uid: it.uid, text: format!("{} is outside your space.", e.name) });
        }
        if e.kind != Kind::Plant {
            continue;
        }
        if plan.pets && e.pets == Some(false) {
            out.push(Check { uid: it.uid, text: format!("{} is not safe for pets that chew plants.", e.name) });
        }
        if plan.salt && plan.mode == Mode::Yard && e.salt == "low" {
            out.push(Check { uid: it.uid, text: format!("{} does not like salt spray. Pick a salt-tolerant plant near the water.", e.name) });
        }
        if plan.mode == Mode::Yard {
            // shade from bigger trees
            if e.full_sun_only() {
                for (o, oe) in &items {
                    let tree = (oe.kind == Kind::Plant && oe.h > e.h * 1.8 && oe.h >= 12.0) || oe.shape == "tree";
                    if o.uid == it.uid || !tree {
                        continue;
                    }
                    let (ow, _, _) = size_of(o, oe, 2);
                    let dd = ((o.x - it.x).powi(2) + (o.y - it.y).powi(2)).sqrt();
                    if dd < ow / 2.0 * 0.8 {
                        out.push(Check { uid: it.uid, text: format!("{} wants full sun but will sit under the {}.", e.name, oe.name.to_lowercase()) });
                        break;
                    }
                }
            }
            // big trees too close to the house
            if e.is_tree() && e.shape != "palm" && e.shape != "fan" && e.h >= 25.0 {
                let need = if e.h >= 40.0 { 20.0 } else { 12.0 };
                for (o, oe) in &items {
                    if oe.shape == "house" {
                        let dd = dist_to(o, oe, 2, (it.x, it.y));
                        if dd < need {
                            out.push(Check {
                                uid: it.uid,
                                text: format!("{} grows {} tall. Plant it at least {} from the house (now {}).", e.name, fmt_ft(e.h), fmt_ft(need), fmt_ft(dd)),
                            });
                        }
                    }
                }
            }
        } else {
            // light indoors
            let need = match e.light.as_str() {
                "bright" => Some(5.0),
                "medium" => Some(10.0),
                _ => None,
            };
            if let Some(need) = need {
                let near = items.iter().filter(|(_, oe)| oe.shape == "window").map(|(o, oe)| dist_to(o, oe, 2, (it.x, it.y))).fold(f32::MAX, f32::min);
                if near > need {
                    let what = if e.light == "bright" { "bright light" } else { "medium light" };
                    out.push(Check { uid: it.uid, text: format!("{} needs {}. Move it within {} of a window.", e.name, what, fmt_ft(need)) });
                }
            }
        }
    }
    // crowding between plants that are not massed groundcovers
    let plants: Vec<&(&Item, &Entry)> = items.iter().filter(|(_, e)| e.kind == Kind::Plant && e.h >= 1.0).collect();
    for i in 0..plants.len() {
        for j in i + 1..plants.len() {
            let (a, ae) = plants[i];
            let (b, be) = plants[j];
            if ae.id == be.id && ae.w <= 4.0 {
                continue; // a drift of the same small plant is meant to knit together
            }
            let (ra, rb) = (ae.w / 2.0, be.w / 2.0);
            let dd = ((a.x - b.x).powi(2) + (a.y - b.y).powi(2)).sqrt();
            let tall = |e: &Entry| e.h;
            // a small plant under a tall tree's canopy is fine (that is a layer), crowding is between similar sizes
            if tall(ae) > tall(be) * 2.5 || tall(be) > tall(ae) * 2.5 {
                continue;
            }
            if dd < (ra + rb) * 0.6 {
                let need = (ra + rb) * 0.75;
                out.push(Check { uid: b.uid, text: format!("{} and {} will crowd each other when grown. Space them about {} apart.", ae.name, be.name.to_lowercase(), fmt_ft(need)) });
            }
        }
    }
    out
}

/// Shopping list lines: (group, text).
pub fn shopping(plan: &Plan, cat: &[Entry], idx: &HashMap<String, usize>) -> Vec<(String, String)> {
    let mut counts: Vec<(String, usize, f32)> = vec![];
    for it in &plan.items {
        let Some(&i) = idx.get(&it.cid) else { continue };
        let e = &cat[i];
        if e.kind == Kind::Space {
            continue;
        }
        let area = if e.kind == Kind::Area { let (w, d, _) = size_of(it, e, 2); w * d } else { 0.0 };
        if let Some(c) = counts.iter_mut().find(|c| c.0 == e.id) {
            c.1 += 1;
            c.2 += area;
        } else {
            counts.push((e.id.clone(), 1, area));
        }
    }
    let mut out = vec![];
    for (id, n, area) in counts {
        let e = &cat[idx[&id]];
        let (group, text) = match e.kind {
            Kind::Plant => ("Plants".to_string(), format!("{} x {}{}", n, e.name, if e.size.is_empty() { String::new() } else { format!(", {}", e.size) })),
            Kind::Area => {
                let extra = match e.est.as_str() {
                    "mulch3" => format!(", about {:.1} cubic yards at 3 in deep", area * 0.25 / 27.0),
                    "shell2" => format!(", about {:.1} cubic yards at 2 in deep", area / 6.0 / 27.0),
                    "straw" => format!(", about {} bales", (area / 50.0).ceil() as i32),
                    "sod" => format!(", about {} pallets", (area / 400.0).ceil() as i32),
                    "flats" => format!(", about {} flats", (area / 18.0).ceil() as i32),
                    _ => String::new(),
                };
                ("Ground and paths".to_string(), format!("{}: {} sq ft{}", e.name, area.round() as i32, extra))
            }
            _ => (
                if e.line == "furniture" { "Furniture".to_string() } else { "Pots, beds and garden goods".to_string() },
                format!("{} x {}", n, e.name),
            ),
        };
        out.push((group, text));
    }
    let order = ["Plants", "Ground and paths", "Pots, beds and garden goods", "Furniture"];
    out.sort_by_key(|(g, t)| (order.iter().position(|o| o == g).unwrap_or(9), t.clone()));
    out
}

#[derive(Deserialize)]
pub struct Sample {
    pub title: String,
    pub plan: Plan,
}

pub fn samples() -> Vec<Sample> {
    serde_json::from_str(crate::data::SAMPLES_JSON).unwrap_or_default()
}
