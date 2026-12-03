//! Catalog: plants and ground covers we carry, our own made products (garden line and furniture line),
//! and the "your space" pieces. Everything ships inside the app and refreshes from our sites when online.
use egui::Color32;
use serde::Deserialize;
use std::collections::HashMap;
use std::sync::Arc;

include!(concat!(env!("OUT_DIR"), "/embedded.rs"));

pub const CATALOG_URL: &str = "https://rootwardgardens.ai/designer/catalog.json";
pub const GARDEN_URL: &str = "https://rootwardgardens.ai/models/models.json";
pub const FURNITURE_URL: &str = "https://sidestreetmakers.com/models/models.json";

pub const CATALOG_JSON: &str = include_str!("../assets/catalog.json");
pub const GARDEN_JSON: &str = include_str!("../assets/models/garden/models.json");
pub const FURNITURE_JSON: &str = include_str!("../assets/models/furniture/models.json");
pub const SAMPLES_JSON: &str = include_str!("../assets/samples.json");

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Kind {
    Plant,
    Area,
    Space,
    Product,
}

#[derive(Clone, Copy, PartialEq, Eq, Debug, serde::Serialize, serde::Deserialize)]
pub enum Mode {
    Yard,
    Home,
}

/// One triangle of a product model, in feet: x right, y toward the front, z up.
#[derive(Clone, Copy)]
pub struct Tri {
    pub p: [[f32; 3]; 3],
    pub n: [f32; 3],
    pub c: [f32; 3],
}

pub struct Mesh {
    pub tris: Vec<Tri>,
}

#[derive(Clone)]
pub struct Entry {
    pub id: String,
    pub name: String,
    pub sci: String,
    pub cat: String,
    pub yard: bool,
    pub home: bool,
    pub kind: Kind,
    pub shape: String,
    pub color: Color32,
    pub accent: Option<Color32>,
    /// grown spread (plants) or footprint width (others), feet
    pub w: f32,
    /// footprint depth, feet
    pub d: f32,
    /// grown height, feet
    pub h: f32,
    /// spread at planting, feet
    pub s: f32,
    /// height at planting, feet (0 = from the size ratio)
    pub sh: f32,
    pub size: String,
    pub yrs: f32,
    pub sun: Vec<String>,
    pub light: String,
    pub water: String,
    pub salt: String,
    pub native: bool,
    pub pets: Option<bool>,
    pub note: String,
    pub round: bool,
    pub est: String,
    pub line: String,
    pub dims_in: [f32; 3],
    pub materials: Vec<String>,
    pub cut_list: Vec<String>,
    pub links: Vec<(String, String)>,
    pub mesh: Option<Arc<Mesh>>,
}

impl Entry {
    pub fn fits(&self, mode: Mode) -> bool {
        match mode {
            Mode::Yard => self.yard,
            Mode::Home => self.home,
        }
    }
    /// Spread in feet at a growth stage: 0 planting day, 1 in three years, 2 fully grown.
    pub fn spread(&self, stage: u8) -> f32 {
        if self.kind != Kind::Plant {
            return self.w;
        }
        self.s + (self.w - self.s) * growth(self.yrs, stage)
    }
    pub fn height(&self, stage: u8) -> f32 {
        if self.kind != Kind::Plant {
            return self.h;
        }
        let start = if self.sh > 0.0 { self.sh.min(self.h) } else { (self.h * self.s / self.w.max(0.1)).clamp(0.3, self.h) };
        start + (self.h - start) * growth(self.yrs, stage)
    }
    pub fn resizable(&self) -> bool {
        matches!(self.kind, Kind::Area | Kind::Space)
    }
    pub fn is_tree(&self) -> bool {
        self.kind == Kind::Plant && matches!(self.cat.as_str(), "Shade trees" | "Fruit trees" | "Palms") && self.h >= 10.0
    }
    pub fn full_sun_only(&self) -> bool {
        self.sun.len() == 1 && self.sun[0] == "full"
    }
}

pub fn growth(yrs: f32, stage: u8) -> f32 {
    match stage {
        0 => 0.0,
        1 => (3.0 / yrs.max(0.1)).min(1.0),
        _ => 1.0,
    }
}

pub fn hex(s: &str) -> Option<Color32> {
    let s = s.trim_start_matches('#');
    if s.len() != 6 {
        return None;
    }
    let v = u32::from_str_radix(s, 16).ok()?;
    Some(Color32::from_rgb((v >> 16) as u8, (v >> 8) as u8, v as u8))
}

// ------------------------------------------------------------------ JSON shapes
#[derive(Deserialize)]
struct CatalogDoc {
    items: Vec<CatJson>,
}

#[derive(Deserialize)]
struct CatJson {
    id: String,
    name: String,
    #[serde(default)]
    sci: String,
    cat: String,
    #[serde(rename = "where")]
    where_: String,
    kind: String,
    #[serde(default)]
    shape: String,
    #[serde(default)]
    color: String,
    #[serde(default)]
    accent: String,
    #[serde(default)]
    w: f32,
    #[serde(default)]
    d: f32,
    #[serde(default)]
    h: f32,
    #[serde(default)]
    s: f32,
    #[serde(default)]
    sh: f32,
    #[serde(default)]
    size: String,
    #[serde(default)]
    yrs: f32,
    #[serde(default)]
    sun: Vec<String>,
    #[serde(default)]
    light: String,
    #[serde(default)]
    water: String,
    #[serde(default)]
    salt: String,
    #[serde(default)]
    native: bool,
    #[serde(default)]
    pets: Option<bool>,
    #[serde(default)]
    note: String,
    #[serde(default)]
    round: bool,
    #[serde(default)]
    est: String,
}

#[derive(Deserialize)]
pub struct ModelsDoc {
    pub line: String,
    pub items: Vec<ModelJson>,
}

#[derive(Deserialize, Clone)]
pub struct ModelJson {
    pub id: String,
    pub name: String,
    pub cat: String,
    #[serde(rename = "where")]
    pub where_: String,
    #[serde(default)]
    pub round: bool,
    pub dims_in: Dims,
    #[serde(default)]
    pub materials: Vec<String>,
    #[serde(default)]
    pub cut_list: Vec<CutRow>,
    #[serde(default)]
    pub note: String,
    pub glb: String,
    #[serde(default)]
    pub dxf: String,
    #[serde(default)]
    pub svg: String,
}

#[derive(Deserialize, Clone)]
pub struct Dims {
    pub w: f32,
    pub d: f32,
    pub h: f32,
}

#[derive(Deserialize, Clone)]
pub struct CutRow {
    pub qty: u32,
    pub material: String,
    pub size_in: Vec<f32>,
}

fn kind_of(s: &str) -> Kind {
    match s {
        "plant" => Kind::Plant,
        "area" => Kind::Area,
        _ => Kind::Space,
    }
}

pub fn parse_catalog(text: &str) -> Result<Vec<Entry>, String> {
    let doc: CatalogDoc = serde_json::from_str(text).map_err(|e| e.to_string())?;
    Ok(doc
        .items
        .into_iter()
        .map(|c| {
            let kind = kind_of(&c.kind);
            Entry {
                yard: c.where_ != "home",
                home: c.where_ != "yard",
                color: hex(&c.color).unwrap_or(Color32::from_rgb(90, 140, 70)),
                accent: hex(&c.accent),
                d: if kind == Kind::Plant { c.w } else { c.d },
                yrs: if c.yrs > 0.0 { c.yrs } else { 3.0 },
                id: c.id,
                name: c.name,
                sci: c.sci,
                cat: c.cat,
                kind,
                shape: c.shape,
                w: c.w,
                h: c.h,
                s: if c.s > 0.0 { c.s } else { c.w * 0.3 },
                sh: c.sh,
                size: c.size,
                sun: c.sun,
                light: c.light,
                water: c.water,
                salt: c.salt,
                native: c.native,
                pets: c.pets,
                note: c.note,
                round: c.round,
                est: c.est,
                line: String::new(),
                dims_in: [0.0; 3],
                materials: vec![],
                cut_list: vec![],
                links: vec![],
                mesh: None,
            }
        })
        .collect())
}

pub fn parse_models(text: &str) -> Result<(String, Vec<ModelJson>), String> {
    let doc: ModelsDoc = serde_json::from_str(text).map_err(|e| e.to_string())?;
    Ok((doc.line, doc.items))
}

pub fn model_entry(line: &str, m: &ModelJson, mesh: Option<Arc<Mesh>>) -> Entry {
    let color = mesh
        .as_ref()
        .and_then(|m| m.tris.first())
        .map(|t| Color32::from_rgb((t.c[0] * 255.0) as u8, (t.c[1] * 255.0) as u8, (t.c[2] * 255.0) as u8))
        .unwrap_or(Color32::from_rgb(220, 218, 210));
    let mut links = vec![("3D model (.glb)".to_string(), m.glb.clone())];
    if !m.dxf.is_empty() {
        links.push(("CAD drawing (.dxf)".into(), m.dxf.clone()));
    }
    if !m.svg.is_empty() {
        links.push(("Drawing (.svg)".into(), m.svg.clone()));
    }
    Entry {
        id: m.id.clone(),
        name: m.name.clone(),
        sci: String::new(),
        cat: m.cat.clone(),
        yard: m.where_ != "home",
        home: m.where_ != "yard",
        kind: Kind::Product,
        shape: String::new(),
        color,
        accent: None,
        w: m.dims_in.w / 12.0,
        d: m.dims_in.d / 12.0,
        h: m.dims_in.h / 12.0,
        s: m.dims_in.w / 12.0,
        sh: 0.0,
        size: String::new(),
        yrs: 1.0,
        sun: vec![],
        light: String::new(),
        water: String::new(),
        salt: String::new(),
        native: false,
        pets: None,
        note: m.note.clone(),
        round: m.round,
        est: String::new(),
        line: line.to_string(),
        dims_in: [m.dims_in.w, m.dims_in.d, m.dims_in.h],
        materials: m.materials.clone(),
        cut_list: m
            .cut_list
            .iter()
            .map(|r| format!("{} x {}  ({})", r.qty, r.size_in.iter().map(|v| fmt_in(*v)).collect::<Vec<_>>().join(" x "), r.material))
            .collect(),
        links,
        mesh,
    }
}

pub fn fmt_in(v: f32) -> String {
    let q = (v * 4.0).round() / 4.0;
    if (q - q.round()).abs() < 1e-3 {
        format!("{} in", q.round() as i32)
    } else {
        format!("{} in", q)
    }
}

pub fn fmt_ft(v: f32) -> String {
    if v >= 2.0 {
        let r = (v * 2.0).round() / 2.0;
        if (r - r.round()).abs() < 1e-3 {
            format!("{} ft", r.round() as i32)
        } else {
            format!("{:.1} ft", r)
        }
    } else {
        fmt_in(v * 12.0)
    }
}

/// Reads our own .glb files (one mesh, flat-shaded triangles, one color per material).
pub fn parse_glb(bytes: &[u8]) -> Option<Mesh> {
    let u32at = |o: usize| -> Option<u32> { Some(u32::from_le_bytes(bytes.get(o..o + 4)?.try_into().ok()?)) };
    if u32at(0)? != 0x4654_6C67 {
        return None;
    }
    let jl = u32at(12)? as usize;
    let js: serde_json::Value = serde_json::from_slice(bytes.get(20..20 + jl)?).ok()?;
    let bin = 20 + jl + 8;
    let acc = js["accessors"].as_array()?;
    let views = js["bufferViews"].as_array()?;
    let mats = js["materials"].as_array()?;
    let read = |ai: usize| -> Option<Vec<f32>> {
        let a = &acc[ai];
        let v = &views[a["bufferView"].as_u64()? as usize];
        let off = bin + v["byteOffset"].as_u64().unwrap_or(0) as usize;
        let n = a["count"].as_u64()? as usize * 3;
        let raw = bytes.get(off..off + n * 4)?;
        Some(raw.chunks_exact(4).map(|c| f32::from_le_bytes([c[0], c[1], c[2], c[3]])).collect())
    };
    let m2f = 1.0 / 0.3048;
    let mut tris = vec![];
    for pr in js["meshes"][0]["primitives"].as_array()? {
        let pos = read(pr["attributes"]["POSITION"].as_u64()? as usize)?;
        let nor = read(pr["attributes"]["NORMAL"].as_u64()? as usize)?;
        let col = &mats[pr["material"].as_u64().unwrap_or(0) as usize]["pbrMetallicRoughness"]["baseColorFactor"];
        let c = [col[0].as_f64().unwrap_or(0.8) as f32, col[1].as_f64().unwrap_or(0.8) as f32, col[2].as_f64().unwrap_or(0.8) as f32];
        // glTF: X right, Y up, +Z front  ->  ours: x right, y front, z up (feet)
        let conv = |i: usize| [pos[i * 3] * m2f, pos[i * 3 + 2] * m2f, pos[i * 3 + 1] * m2f];
        for t in 0..pos.len() / 9 {
            let n = [nor[t * 9], nor[t * 9 + 2], nor[t * 9 + 1]];
            tris.push(Tri { p: [conv(t * 3), conv(t * 3 + 1), conv(t * 3 + 2)], n, c });
        }
    }
    Some(Mesh { tris })
}

pub fn embedded_mesh(id: &str) -> Option<Arc<Mesh>> {
    MODELS.iter().find(|(k, _)| *k == id).and_then(|(_, b)| parse_glb(b)).map(Arc::new)
}

/// Builds the full catalog from the copies inside the app.
pub fn builtin() -> Vec<Entry> {
    let mut out = parse_catalog(CATALOG_JSON).unwrap_or_default();
    for text in [GARDEN_JSON, FURNITURE_JSON] {
        if let Ok((line, items)) = parse_models(text) {
            for m in &items {
                out.push(model_entry(&line, m, embedded_mesh(&m.id)));
            }
        }
    }
    out
}

pub fn index(entries: &[Entry]) -> HashMap<String, usize> {
    entries.iter().enumerate().map(|(i, e)| (e.id.clone(), i)).collect()
}

pub const YARD_CATS: &[&str] = &[
    "Shade trees",
    "Palms",
    "Fruit trees",
    "Shrubs",
    "Flowers",
    "Grasses",
    "Ferns and groundcovers",
    "Vines",
    "Vegetables and herbs",
    "Ground and paths",
    "Pots and planters",
    "Beds and growing",
    "Garden goods",
    "Outdoor seating",
    "Tables",
    "Your space",
];
pub const HOME_CATS: &[&str] = &["Houseplants", "Pots and planters", "Outdoor seating", "Tables", "Indoors", "Beds and growing", "Your space"];
