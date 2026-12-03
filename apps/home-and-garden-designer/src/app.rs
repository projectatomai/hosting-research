use crate::data::{self, fmt_ft, fmt_in, Entry, Kind, Mode};
use crate::paint2d::{self, alpha, View};
use crate::paint3d::{self, Cam};
use crate::plan::{self, checks, contains, shopping, size_of, to_local, to_world, Plan};
use egui::{pos2, vec2, Align2, Color32, CornerRadius, FontId, Key, Pos2, Rect, RichText, Sense, Shape, Stroke, StrokeKind};
use std::collections::HashMap;
use std::sync::{Arc, Mutex};

const GREEN: Color32 = Color32::from_rgb(47, 106, 58);
const PAPER: Color32 = Color32::from_rgb(246, 243, 232);
const INK: Color32 = Color32::from_rgb(27, 36, 24);
const MUTED: Color32 = Color32::from_rgb(88, 97, 79);
const WARN: Color32 = Color32::from_rgb(214, 110, 32);

#[derive(PartialEq, Clone, Copy)]
enum Tab {
    Selected,
    Checks,
    List,
}

enum Drag {
    Move { uid: u64, off: (f32, f32), before: Plan, moved: bool },
    Resize { uid: u64, before: Plan },
    Rotate { uid: u64, before: Plan },
    Pan,
}

enum Fetched {
    Catalog(String),
    Models(String),
    Glb(String, Vec<u8>),
    Failed,
}

pub struct App {
    cat: Vec<Entry>,
    idx: HashMap<String, usize>,
    plan: Plan,
    undo: Vec<Plan>,
    redo: Vec<Plan>,
    sel: Option<u64>,
    stage: u8,
    view3d: bool,
    cx: f32,
    cy: f32,
    s: f32,
    fit: bool,
    cam: Cam,
    q: String,
    catf: String,
    sun_f: String,
    water_f: String,
    native_f: bool,
    pets_f: bool,
    snap: bool,
    names: bool,
    ghost: bool,
    tab: Tab,
    drag: Option<Drag>,
    inbox: Arc<Mutex<Vec<Fetched>>>,
    pending: usize,
    online: Option<bool>,
    show_size: bool,
    show_about: bool,
    show_left: bool,
    show_right: bool,
    adds: u32,
    edit_tag: Option<(u64, &'static str)>,
    fill_with: String,
    samples: Vec<plan::Sample>,
}

impl App {
    pub fn new(cc: &eframe::CreationContext<'_>) -> App {
        style(&cc.egui_ctx);
        let cat = data::builtin();
        let idx = data::index(&cat);
        let samples = plan::samples();
        let saved = cc.storage.and_then(|s| s.get_string("plan")).and_then(|t| serde_json::from_str::<Plan>(&t).ok());
        let first = saved.is_none();
        let plan = saved.or_else(|| samples.first().map(|s| s.plan.clone())).unwrap_or_else(|| Plan::blank(Mode::Yard));
        let mut app = App {
            cat,
            idx,
            plan,
            undo: vec![],
            redo: vec![],
            sel: None,
            stage: 1,
            view3d: false,
            cx: 0.0,
            cy: 0.0,
            s: 10.0,
            fit: true,
            cam: Cam { yaw: 0.5, pitch: 0.55, dist: 80.0, target: [30.0, 22.0, 0.0] },
            q: String::new(),
            catf: "All".into(),
            sun_f: String::new(),
            water_f: String::new(),
            native_f: false,
            pets_f: false,
            snap: true,
            names: true,
            ghost: true,
            tab: Tab::Selected,
            drag: None,
            inbox: Arc::new(Mutex::new(vec![])),
            pending: 0,
            online: None,
            show_size: false,
            show_about: first,
            show_left: true,
            show_right: true,
            adds: 0,
            edit_tag: None,
            fill_with: "muhly-grass".into(),
            samples,
        };
        app.refresh(&cc.egui_ctx);
        app.aim_camera();
        app
    }

    // ------------------------------------------------------------ catalog refresh from our sites
    fn fetch(&mut self, ctx: &egui::Context, url: &str, kind: u8) {
        let inbox = self.inbox.clone();
        let ctx = ctx.clone();
        let u = url.to_string();
        self.pending += 1;
        ehttp::fetch(ehttp::Request::get(url), move |res| {
            let msg = match res {
                Ok(r) if r.ok => match kind {
                    0 => Fetched::Catalog(r.text().unwrap_or_default().to_string()),
                    1 => Fetched::Models(r.text().unwrap_or_default().to_string()),
                    _ => Fetched::Glb(u.clone(), r.bytes),
                },
                _ => Fetched::Failed,
            };
            inbox.lock().unwrap().push(msg);
            ctx.request_repaint();
        });
    }

    fn refresh(&mut self, ctx: &egui::Context) {
        self.fetch(ctx, data::CATALOG_URL, 0);
        self.fetch(ctx, data::GARDEN_URL, 1);
        self.fetch(ctx, data::FURNITURE_URL, 1);
    }

    fn take_inbox(&mut self, ctx: &egui::Context) {
        let msgs: Vec<Fetched> = std::mem::take(&mut *self.inbox.lock().unwrap());
        for m in msgs {
            self.pending = self.pending.saturating_sub(1);
            match m {
                Fetched::Catalog(t) => {
                    if let Ok(list) = data::parse_catalog(&t) {
                        self.cat.retain(|e| e.kind == Kind::Product);
                        self.cat.extend(list);
                        self.online.get_or_insert(true);
                    }
                }
                Fetched::Models(t) => {
                    if let Ok((line, items)) = data::parse_models(&t) {
                        for m in items {
                            let mesh = self.cat.iter().find(|e| e.id == m.id).and_then(|e| e.mesh.clone()).or_else(|| data::embedded_mesh(&m.id));
                            if mesh.is_none() {
                                let url = m.glb.clone();
                                self.fetch(ctx, &url, 2);
                            }
                            let e = data::model_entry(&line, &m, mesh);
                            if let Some(old) = self.cat.iter_mut().find(|x| x.id == e.id) {
                                *old = e;
                            } else {
                                self.cat.push(e);
                            }
                        }
                        self.online.get_or_insert(true);
                    }
                }
                Fetched::Glb(url, bytes) => {
                    if let Some(mesh) = data::parse_glb(&bytes) {
                        let mesh = Arc::new(mesh);
                        for e in self.cat.iter_mut().filter(|e| e.links.first().map(|l| l.1 == url).unwrap_or(false)) {
                            e.color = mesh.tris.first().map(|t| Color32::from_rgb((t.c[0] * 255.0) as u8, (t.c[1] * 255.0) as u8, (t.c[2] * 255.0) as u8)).unwrap_or(e.color);
                            e.mesh = Some(mesh.clone());
                        }
                    }
                }
                Fetched::Failed => {
                    if self.online.is_none() {
                        self.online = Some(false);
                    }
                }
            }
            self.idx = data::index(&self.cat);
        }
    }

    // ------------------------------------------------------------ edits
    fn commit(&mut self) {
        self.undo.push(self.plan.clone());
        if self.undo.len() > 200 {
            self.undo.remove(0);
        }
        self.redo.clear();
        self.edit_tag = None;
    }
    fn commit_from(&mut self, before: Plan) {
        self.undo.push(before);
        self.redo.clear();
        self.edit_tag = None;
    }
    fn do_undo(&mut self) {
        if let Some(p) = self.undo.pop() {
            self.redo.push(std::mem::replace(&mut self.plan, p));
            self.fix_sel();
        }
    }
    fn do_redo(&mut self) {
        if let Some(p) = self.redo.pop() {
            self.undo.push(std::mem::replace(&mut self.plan, p));
            self.fix_sel();
        }
    }
    fn fix_sel(&mut self) {
        if let Some(u) = self.sel {
            if self.plan.get(u).is_none() {
                self.sel = None;
            }
        }
    }
    fn entry(&self, cid: &str) -> Option<&Entry> {
        self.idx.get(cid).map(|&i| &self.cat[i])
    }
    fn snapv(&self, v: f32) -> f32 {
        if self.snap {
            (v * 2.0).round() / 2.0
        } else {
            v
        }
    }
    fn add(&mut self, cid: &str, at: Option<(f32, f32)>) {
        let Some(e) = self.entry(cid).cloned() else { return };
        let (x, y) = at.unwrap_or_else(|| {
            self.adds += 1;
            let a = self.adds as f32 * 2.4;
            let r = (self.adds % 7) as f32 * 0.9;
            (self.cx + r * a.cos(), self.cy + r * a.sin())
        });
        let x = self.snapv(x.clamp(0.0, self.plan.w));
        let y = self.snapv(y.clamp(0.0, self.plan.d));
        self.commit();
        if !e.fits(self.plan.mode) && self.plan.items.is_empty() {
            self.plan.mode = if e.yard { Mode::Yard } else { Mode::Home };
        }
        let uid = self.plan.add(cid, x, y);
        self.sel = Some(uid);
        self.tab = Tab::Selected;
    }
    fn delete_sel(&mut self) {
        if let Some(u) = self.sel {
            self.commit();
            self.plan.items.retain(|i| i.uid != u);
            self.sel = None;
        }
    }
    fn duplicate_sel(&mut self) {
        if let Some(it) = self.sel.and_then(|u| self.plan.get(u)).cloned() {
            self.commit();
            let uid = self.plan.add(&it.cid, it.x + 1.5, it.y + 1.5);
            if let Some(n) = self.plan.get_mut(uid) {
                n.rot = it.rot;
                n.w = it.w;
                n.d = it.d;
            }
            self.sel = Some(uid);
        }
    }
    fn load(&mut self, p: Plan) {
        self.commit();
        self.plan = p;
        self.sel = None;
        self.fit = true;
        self.aim_camera();
    }
    fn aim_camera(&mut self) {
        let m = self.plan.w.max(self.plan.d);
        self.cam.target = [self.plan.w / 2.0, self.plan.d / 2.0, 0.0];
        self.cam.dist = m * 1.35 + 8.0;
    }

    fn fill_bed(&mut self, uid: u64, cid: &str) {
        let (Some(it), Some(pe)) = (self.plan.get(uid).cloned(), self.entry(cid).cloned()) else { return };
        let Some(be) = self.entry(&it.cid).cloned() else { return };
        let (w, d, _) = size_of(&it, &be, 2);
        let sp = (pe.w * 0.9).max(0.6);
        self.commit();
        let mut row = 0;
        let mut y = -d / 2.0 + sp / 2.0;
        let mut n = 0;
        while y <= d / 2.0 - sp / 2.0 + 0.01 && n < 300 {
            let mut x = -w / 2.0 + sp / 2.0 + if row % 2 == 1 { sp / 2.0 } else { 0.0 };
            while x <= w / 2.0 - sp / 2.0 + 0.01 && n < 300 {
                let q = to_world(&it, (x, y));
                self.plan.add(cid, q.0, q.1);
                n += 1;
                x += sp;
            }
            y += sp * 0.87;
            row += 1;
        }
    }

    // ------------------------------------------------------------ file
    fn save_file(&self) {
        let json = serde_json::to_string_pretty(&self.plan).unwrap_or_default();
        #[cfg(not(target_arch = "wasm32"))]
        {
            if let Some(path) = rfd::FileDialog::new().add_filter("Plan", &["json"]).set_file_name(format!("{}.json", self.plan.name)).save_file() {
                let _ = std::fs::write(path, json);
            }
        }
        #[cfg(target_arch = "wasm32")]
        crate::web_download(&format!("{}.json", self.plan.name), &json);
    }
    #[cfg(not(target_arch = "wasm32"))]
    fn open_file(&mut self) {
        if let Some(path) = rfd::FileDialog::new().add_filter("Plan", &["json"]).pick_file() {
            if let Ok(t) = std::fs::read_to_string(path) {
                if let Ok(p) = serde_json::from_str::<Plan>(&t) {
                    self.load(p);
                }
            }
        }
    }

    // ------------------------------------------------------------ panels
    fn top_bar(&mut self, ui: &mut egui::Ui, narrow: bool) {
        ui.horizontal_wrapped(|ui| {
            ui.spacing_mut().item_spacing.x = 6.0;
            ui.label(RichText::new("Home and Garden Designer").strong().size(16.0).color(INK));
            ui.separator();
            let mut mode = self.plan.mode;
            ui.selectable_value(&mut mode, Mode::Yard, "Yard and garden");
            ui.selectable_value(&mut mode, Mode::Home, "Inside the home");
            if mode != self.plan.mode {
                if self.plan.items.is_empty() {
                    self.load(Plan::blank(mode));
                } else {
                    self.commit();
                    self.plan.mode = mode;
                }
                self.catf = "All".into();
            }
            ui.separator();
            ui.selectable_value(&mut self.view3d, false, "Plan");
            ui.selectable_value(&mut self.view3d, true, "3D");
            ui.separator();
            ui.selectable_value(&mut self.stage, 0, "Planting day");
            ui.selectable_value(&mut self.stage, 1, "In 3 years");
            ui.selectable_value(&mut self.stage, 2, "Fully grown");
            ui.separator();
            if ui.add_enabled(!self.undo.is_empty(), egui::Button::new("Undo")).clicked() {
                self.do_undo();
            }
            if ui.add_enabled(!self.redo.is_empty(), egui::Button::new("Redo")).clicked() {
                self.do_redo();
            }
            if ui.button("Fit").clicked() {
                self.fit = true;
                self.aim_camera();
            }
            ui.menu_button("Plan", |ui| {
                if ui.button("New yard").clicked() {
                    self.load(Plan::blank(Mode::Yard));
                    ui.close_menu();
                }
                if ui.button("New room").clicked() {
                    self.load(Plan::blank(Mode::Home));
                    ui.close_menu();
                }
                ui.menu_button("Start from a sample", |ui| {
                    let mut pick = None;
                    for (i, s) in self.samples.iter().enumerate() {
                        if ui.button(&s.title).clicked() {
                            pick = Some(i);
                        }
                    }
                    if let Some(i) = pick {
                        let p = self.samples[i].plan.clone();
                        self.load(p);
                        ui.close_menu();
                    }
                });
                if ui.button("Size and options...").clicked() {
                    self.show_size = true;
                    ui.close_menu();
                }
                ui.separator();
                if ui.button(if cfg!(target_arch = "wasm32") { "Download plan file" } else { "Save plan file..." }).clicked() {
                    self.save_file();
                    ui.close_menu();
                }
                #[cfg(not(target_arch = "wasm32"))]
                if ui.button("Open plan file...").clicked() {
                    self.open_file();
                    ui.close_menu();
                }
                ui.separator();
                ui.checkbox(&mut self.snap, "Snap to half a foot");
                ui.checkbox(&mut self.names, "Show names");
                ui.checkbox(&mut self.ghost, "Show grown size");
                ui.separator();
                if ui.button("About this app").clicked() {
                    self.show_about = true;
                    ui.close_menu();
                }
            });
            if narrow {
                ui.separator();
                ui.toggle_value(&mut self.show_left, "Add");
                ui.toggle_value(&mut self.show_right, "Details");
            }
        });
    }

    fn catalog_panel(&mut self, ui: &mut egui::Ui) {
        ui.add_space(6.0);
        ui.label(RichText::new("Add to your plan").strong().size(15.0));
        ui.label(RichText::new("Only what we grow, make and carry. Drag onto the plan or click to add.").small().color(MUTED));
        ui.add_space(4.0);
        ui.add(egui::TextEdit::singleline(&mut self.q).hint_text("Search plants and products").desired_width(f32::INFINITY));
        let mode = self.plan.mode;
        let cats: Vec<&str> = if mode == Mode::Yard { data::YARD_CATS.to_vec() } else { data::HOME_CATS.to_vec() };
        ui.horizontal(|ui| {
            egui::ComboBox::from_id_salt("catf").width(170.0).selected_text(&self.catf).show_ui(ui, |ui| {
                ui.selectable_value(&mut self.catf, "All".to_string(), "All");
                for c in &cats {
                    ui.selectable_value(&mut self.catf, c.to_string(), *c);
                }
            });
            let (label, opts): (&str, &[(&str, &str)]) = if mode == Mode::Yard {
                ("Sun", &[("", "Any sun"), ("full", "Full sun"), ("part", "Part sun"), ("shade", "Shade")])
            } else {
                ("Light", &[("", "Any light"), ("low", "Low light"), ("medium", "Medium"), ("bright", "Bright")])
            };
            egui::ComboBox::from_id_salt("sunf")
                .width(90.0)
                .selected_text(opts.iter().find(|o| o.0 == self.sun_f).map(|o| o.1).unwrap_or(label))
                .show_ui(ui, |ui| {
                    for (v, t) in opts {
                        ui.selectable_value(&mut self.sun_f, v.to_string(), *t);
                    }
                });
        });
        ui.horizontal_wrapped(|ui| {
            egui::ComboBox::from_id_salt("waterf")
                .width(100.0)
                .selected_text(match self.water_f.as_str() { "low" => "Low water", "med" => "Some water", "high" => "Lots of water", _ => "Any water" })
                .show_ui(ui, |ui| {
                    for (v, t) in [("", "Any water"), ("low", "Low water"), ("med", "Some water"), ("high", "Lots of water")] {
                        ui.selectable_value(&mut self.water_f, v.to_string(), t);
                    }
                });
            if mode == Mode::Yard {
                ui.checkbox(&mut self.native_f, "Native");
            }
            ui.checkbox(&mut self.pets_f, "Pet safe");
        });
        ui.separator();
        let q = self.q.to_lowercase();
        let mut shown: Vec<usize> = (0..self.cat.len())
            .filter(|&i| {
                let e = &self.cat[i];
                if !e.fits(mode) || (self.catf != "All" && e.cat != self.catf) || !cats.contains(&e.cat.as_str()) {
                    return false;
                }
                if !q.is_empty() && !e.name.to_lowercase().contains(&q) && !e.sci.to_lowercase().contains(&q) && !e.cat.to_lowercase().contains(&q) {
                    return false;
                }
                let plant = e.kind == Kind::Plant;
                if !self.sun_f.is_empty() && (!plant || !(if mode == Mode::Yard { e.sun.contains(&self.sun_f) } else { light_ok(&e.light, &self.sun_f) })) {
                    return false;
                }
                if !self.water_f.is_empty() && (!plant || e.water != self.water_f) {
                    return false;
                }
                if self.native_f && !e.native {
                    return false;
                }
                if self.pets_f && plant && e.pets != Some(true) {
                    return false;
                }
                true
            })
            .collect();
        shown.sort_by_key(|&i| (cats.iter().position(|c| *c == self.cat[i].cat).unwrap_or(99), i));
        let mut add: Option<String> = None;
        egui::ScrollArea::vertical().auto_shrink([false, false]).show(ui, |ui| {
            let mut last = String::new();
            for i in shown {
                let e = &self.cat[i];
                if e.cat != last {
                    last = e.cat.clone();
                    ui.add_space(6.0);
                    ui.label(RichText::new(&e.cat).strong().color(GREEN));
                }
                let id = egui::Id::new(("card", &e.id));
                let r = ui.dnd_drag_source(id, e.id.clone(), |ui| card(ui, e)).response;
                if r.clicked() {
                    add = Some(e.id.clone());
                }
            }
            ui.add_space(12.0);
        });
        if let Some(id) = add {
            self.add(&id, None);
        }
    }

    fn details_panel(&mut self, ui: &mut egui::Ui) {
        let found = checks(&self.plan, &self.cat, &self.idx);
        ui.add_space(6.0);
        ui.horizontal(|ui| {
            ui.selectable_value(&mut self.tab, Tab::Selected, "Selected");
            ui.selectable_value(&mut self.tab, Tab::Checks, if found.is_empty() { "Checks".to_string() } else { format!("Checks ({})", found.len()) });
            ui.selectable_value(&mut self.tab, Tab::List, "Your list");
        });
        ui.separator();
        egui::ScrollArea::vertical().auto_shrink([false, false]).show(ui, |ui| match self.tab {
            Tab::Selected => self.selected_ui(ui, &found),
            Tab::Checks => {
                if found.is_empty() {
                    ui.label("Everything looks good. We check spacing, sun, distance from the house, salt, pets and indoor light, measured at full size.");
                }
                for c in &found {
                    let r = ui.add(egui::Label::new(RichText::new(format!("•  {}", c.text)).color(INK)).sense(Sense::click()));
                    if r.clicked() {
                        self.sel = Some(c.uid);
                    }
                    r.on_hover_text("Select it on the plan");
                    ui.add_space(4.0);
                }
            }
            Tab::List => {
                let list = shopping(&self.plan, &self.cat, &self.idx);
                if list.is_empty() {
                    ui.label("Add plants and products and your list builds here.");
                }
                let mut last = String::new();
                let mut text = format!("{}\n", self.plan.name);
                for (g, t) in &list {
                    if *g != last {
                        last = g.clone();
                        ui.add_space(6.0);
                        ui.label(RichText::new(g).strong().color(GREEN));
                        text += &format!("\n{}\n", g);
                    }
                    ui.label(t);
                    text += &format!("  {}\n", t);
                }
                if !list.is_empty() {
                    ui.add_space(8.0);
                    if ui.button("Copy list").clicked() {
                        ui.ctx().copy_text(text);
                    }
                    ui.label(RichText::new("No prices here. Every job gets a written quote before work starts.").small().color(MUTED));
                }
            }
        });
    }

    fn selected_ui(&mut self, ui: &mut egui::Ui, found: &[plan::Check]) {
        let Some(it) = self.sel.and_then(|u| self.plan.get(u)).cloned() else {
            ui.label("Pick something on the plan to see what it needs, change its size or remove it.");
            ui.add_space(8.0);
            ui.label(RichText::new("Tips").strong());
            ui.label("Drag to move. Drag the empty plan to pan. Scroll or pinch to zoom. Delete removes, Ctrl+Z undoes, Ctrl+D duplicates, R rotates.");
            return;
        };
        let Some(e) = self.entry(&it.cid).cloned() else { return };
        let (rect, _) = ui.allocate_exact_size(vec2(ui.available_width().min(240.0), 140.0), Sense::hover());
        paint2d::thumb(ui.painter(), rect, &e);
        ui.add_space(4.0);
        ui.label(RichText::new(&e.name).strong().size(17.0));
        if !e.sci.is_empty() {
            ui.label(RichText::new(&e.sci).italics().color(MUTED));
        }
        if e.kind == Kind::Product {
            ui.label(RichText::new(if e.line == "furniture" { "Our own furniture design" } else { "Our own garden design" }).color(GREEN));
        }
        ui.add_space(4.0);
        for c in found.iter().filter(|c| c.uid == it.uid) {
            ui.label(RichText::new(format!("!  {}", c.text)).color(WARN));
        }
        egui::Grid::new("facts").num_columns(2).spacing([10.0, 3.0]).show(ui, |ui| {
            let mut row = |k: &str, v: String| {
                if !v.is_empty() {
                    ui.label(RichText::new(k).color(MUTED));
                    ui.label(v);
                    ui.end_row();
                }
            };
            match e.kind {
                Kind::Plant => {
                    row("Grown size", format!("{} wide, {} tall", fmt_ft(e.w), fmt_ft(e.h)));
                    row("Right now", format!("{} wide", fmt_ft(e.spread(self.stage))));
                    row("Comes in", e.size.clone());
                    if self.plan.mode == Mode::Yard || !e.sun.is_empty() {
                        row("Sun", e.sun.iter().map(|s| match s.as_str() { "full" => "full sun", "part" => "part sun", _ => "shade" }).collect::<Vec<_>>().join(", "));
                    }
                    row("Light", match e.light.as_str() { "low" => "low light is fine".into(), "medium" => "medium light".into(), "bright" => "bright light".into(), _ => String::new() });
                    row("Water", match e.water.as_str() { "low" => "low once settled".into(), "med" => "some".into(), "high" => "lots".into(), _ => String::new() });
                    row("Salt", match e.salt.as_str() { "high" => "takes salt spray".into(), "med" => "some salt".into(), "low" => "keep away from salt".into(), _ => String::new() });
                    row("Native", if e.native { "yes, Florida native".into() } else { String::new() });
                    row("Pets", match e.pets { Some(true) => "safe".into(), Some(false) => "not safe for pets that chew".into(), None => String::new() });
                }
                Kind::Product => {
                    row("Size", format!("{} W x {} D x {} H", fmt_in(e.dims_in[0]), fmt_in(e.dims_in[1]), fmt_in(e.dims_in[2])));
                    row("Made of", e.materials.join(", "));
                    row("Status", "In development. Not for sale yet.".into());
                }
                _ => {
                    let (w, d, _) = size_of(&it, &e, 2);
                    row("Area", if e.kind == Kind::Area { format!("{} sq ft", (w * d).round() as i32) } else { String::new() });
                }
            }
        });
        if !e.note.is_empty() {
            ui.add_space(4.0);
            ui.label(&e.note);
        }
        if !e.cut_list.is_empty() {
            ui.collapsing("Cut list", |ui| {
                for l in &e.cut_list {
                    ui.label(RichText::new(l).small());
                }
            });
        }
        for (t, u) in &e.links {
            ui.hyperlink_to(t, u);
        }
        ui.add_space(8.0);
        let uid = it.uid;
        if e.resizable() {
            let (w0, d0, round) = size_of(&it, &e, 2);
            let (mut w, mut d) = (w0, d0);
            let mut ch = false;
            ui.horizontal(|ui| {
                ui.label(if round { "Across" } else { "Width" });
                ch |= ui.add(egui::DragValue::new(&mut w).range(0.5..=400.0).speed(0.1).suffix(" ft")).changed();
                if !round {
                    ui.label("Depth");
                    ch |= ui.add(egui::DragValue::new(&mut d).range(0.3..=400.0).speed(0.1).suffix(" ft")).changed();
                }
            });
            if ch {
                if self.edit_tag != Some((uid, "size")) {
                    self.commit();
                    self.edit_tag = Some((uid, "size"));
                }
                if let Some(m) = self.plan.get_mut(uid) {
                    m.w = w;
                    m.d = d;
                }
            }
        }
        if e.kind != Kind::Plant || e.shape == "palm" {
            let mut r = it.rot;
            ui.horizontal(|ui| {
                ui.label("Turn");
                if ui.add(egui::DragValue::new(&mut r).range(-360.0..=360.0).speed(1.0).suffix("°")).changed() {
                    if self.edit_tag != Some((uid, "rot")) {
                        self.commit();
                        self.edit_tag = Some((uid, "rot"));
                    }
                    if let Some(m) = self.plan.get_mut(uid) {
                        m.rot = r;
                    }
                }
                if ui.button("Turn 90°").clicked() {
                    self.commit();
                    if let Some(m) = self.plan.get_mut(uid) {
                        m.rot = (m.rot + 90.0) % 360.0;
                    }
                }
            });
        }
        if e.kind == Kind::Area && matches!(e.shape.as_str(), "mulch" | "straw") {
            ui.add_space(6.0);
            ui.label(RichText::new("Fill this bed").strong());
            let choices: Vec<(String, String)> = self
                .cat
                .iter()
                .filter(|p| p.kind == Kind::Plant && p.yard && p.w <= 5.0 && p.h <= 6.0 && !matches!(p.cat.as_str(), "Vegetables and herbs" | "Vines"))
                .map(|p| (p.id.clone(), p.name.clone()))
                .collect();
            ui.horizontal(|ui| {
                let cur = choices.iter().find(|c| c.0 == self.fill_with).map(|c| c.1.clone()).unwrap_or_default();
                egui::ComboBox::from_id_salt("fill").width(160.0).selected_text(cur).show_ui(ui, |ui| {
                    for (id, n) in &choices {
                        ui.selectable_value(&mut self.fill_with, id.clone(), n);
                    }
                });
                if ui.button("Fill").clicked() {
                    let f = self.fill_with.clone();
                    self.fill_bed(uid, &f);
                }
            });
        }
        ui.add_space(8.0);
        ui.horizontal(|ui| {
            if ui.button("Duplicate").clicked() {
                self.duplicate_sel();
            }
            if ui.button(RichText::new("Remove").color(Color32::from_rgb(170, 50, 40))).clicked() {
                self.delete_sel();
            }
        });
    }

    // ------------------------------------------------------------ plan canvas
    fn view(&self, rect: Rect) -> View {
        View { origin: pos2(rect.center().x - self.cx * self.s, rect.center().y - self.cy * self.s), s: self.s }
    }

    fn hit(&self, p: (f32, f32)) -> Option<u64> {
        let mut best: Option<(f32, u64)> = None;
        for it in &self.plan.items {
            let Some(e) = self.entry(&it.cid) else { continue };
            if contains(it, e, self.stage, p) {
                let (w, d, _) = size_of(it, e, self.stage);
                let a = (w * d).max(0.5) * if e.kind == Kind::Space && e.shape != "tree" { 4.0 } else { 1.0 };
                if best.map(|b| a < b.0).unwrap_or(true) {
                    best = Some((a, it.uid));
                }
            }
        }
        best.map(|b| b.1)
    }

    /// Screen positions of the resize and rotate handles of the selected item.
    fn handles(&self, v: &View) -> (Option<Pos2>, Option<Pos2>) {
        let Some(it) = self.sel.and_then(|u| self.plan.get(u)) else { return (None, None) };
        let Some(e) = self.entry(&it.cid) else { return (None, None) };
        let (w, d, round) = size_of(it, e, self.stage);
        let rs = if e.resizable() {
            let l = if round { (w / 2.0, 0.0) } else { (w / 2.0, d / 2.0) };
            let q = to_world(it, l);
            Some(v.pt(q.0, q.1))
        } else {
            None
        };
        let ro = if e.kind != Kind::Plant && !round {
            let q = to_world(it, (0.0, -d / 2.0));
            let top = v.pt(q.0, q.1);
            let (s, c) = it.rot.to_radians().sin_cos();
            Some(top + vec2(s, -c) * 22.0)
        } else {
            None
        };
        (rs, ro)
    }

    fn canvas(&mut self, ui: &mut egui::Ui) {
        let (rect, resp) = ui.allocate_exact_size(ui.available_size(), Sense::click_and_drag());
        let painter = ui.painter_at(rect);
        if self.fit {
            self.fit = false;
            self.cx = self.plan.w / 2.0;
            self.cy = self.plan.d / 2.0;
            self.s = ((rect.width() - 60.0) / self.plan.w).min((rect.height() - 60.0) / self.plan.d).clamp(1.0, 200.0);
        }
        // zoom
        if resp.hovered() {
            let (scroll, zoom) = ui.input(|i| (i.smooth_scroll_delta.y, i.zoom_delta()));
            let f = (scroll * 0.0018).exp() * zoom;
            if (f - 1.0).abs() > 1e-4 {
                if let Some(hp) = resp.hover_pos() {
                    let v = self.view(rect);
                    let before = v.to_plan(hp);
                    self.s = (self.s * f).clamp(0.8, 300.0);
                    let v2 = self.view(rect);
                    let after = v2.to_plan(hp);
                    self.cx += before.0 - after.0;
                    self.cy += before.1 - after.1;
                }
            }
        }
        let v = self.view(rect);
        let ptr = resp.interact_pointer_pos().or(resp.hover_pos());
        let pp = ptr.map(|p| v.to_plan(p));
        // drops from the catalog
        if let Some(id) = resp.dnd_release_payload::<String>() {
            let at = pp.unwrap_or((self.cx, self.cy));
            self.add(&id, Some(at));
        }
        let (h_resize, h_rot) = self.handles(&v);
        if resp.drag_started() {
            let p = resp.interact_pointer_pos().unwrap_or_default();
            let near = |h: Option<Pos2>| h.map(|h| h.distance(p) < 12.0).unwrap_or(false);
            let secondary = ui.input(|i| i.pointer.secondary_down() || i.pointer.middle_down());
            let q = v.to_plan(p);
            self.drag = Some(if secondary {
                Drag::Pan
            } else if near(h_resize) {
                Drag::Resize { uid: self.sel.unwrap(), before: self.plan.clone() }
            } else if near(h_rot) {
                Drag::Rotate { uid: self.sel.unwrap(), before: self.plan.clone() }
            } else if let Some(uid) = self.hit(q) {
                self.sel = Some(uid);
                let it = self.plan.get(uid).unwrap();
                Drag::Move { uid, off: (it.x - q.0, it.y - q.1), before: self.plan.clone(), moved: false }
            } else {
                Drag::Pan
            });
        }
        if resp.dragged() {
            let delta = resp.drag_delta();
            let shift = ui.input(|i| i.modifiers.shift);
            if let (Some(d), Some(q)) = (&mut self.drag, pp) {
                match d {
                    Drag::Pan => {
                        self.cx -= delta.x / self.s;
                        self.cy -= delta.y / self.s;
                    }
                    Drag::Move { uid, off, moved, .. } => {
                        let (nx, ny) = (q.0 + off.0, q.1 + off.1);
                        let (nx, ny) = if self.snap && !shift { ((nx * 2.0).round() / 2.0, (ny * 2.0).round() / 2.0) } else { (nx, ny) };
                        if let Some(it) = self.plan.items.iter_mut().find(|i| i.uid == *uid) {
                            if it.x != nx || it.y != ny {
                                *moved = true;
                            }
                            it.x = nx;
                            it.y = ny;
                        }
                    }
                    Drag::Resize { uid, .. } => {
                        let uid = *uid;
                        let snap = self.snap && !shift;
                        let round = self.plan.get(uid).and_then(|it| self.idx.get(&it.cid)).map(|&i| self.cat[i].round).unwrap_or(false);
                        if let Some(it) = self.plan.items.iter_mut().find(|i| i.uid == uid) {
                            let l = to_local(it, q);
                            let s = |v: f32| if snap { ((v * 2.0).round() / 2.0).max(0.5) } else { v.max(0.3) };
                            if round {
                                it.w = s(2.0 * (l.0 * l.0 + l.1 * l.1).sqrt());
                            } else {
                                it.w = s(2.0 * l.0.abs());
                                it.d = s(2.0 * l.1.abs());
                            }
                        }
                    }
                    Drag::Rotate { uid, .. } => {
                        if let Some(it) = self.plan.items.iter_mut().find(|i| i.uid == *uid) {
                            let a = (q.1 - it.y).atan2(q.0 - it.x).to_degrees() + 90.0;
                            it.rot = if shift { a } else { (a / 15.0).round() * 15.0 };
                        }
                    }
                }
            }
        }
        if resp.drag_stopped() {
            match self.drag.take() {
                Some(Drag::Move { before, moved: true, .. }) | Some(Drag::Resize { before, .. }) | Some(Drag::Rotate { before, .. }) => self.commit_from(before),
                _ => {}
            }
        }
        if resp.clicked() {
            if let Some(q) = pp {
                self.sel = self.hit(q);
                if self.sel.is_some() {
                    self.tab = Tab::Selected;
                }
            }
        }
        self.draw_plan(&painter, rect, &v);
        if let Some(p) = resp.dnd_hover_payload::<String>() {
            if let (Some(e), Some(hp)) = (self.entry(&p), resp.hover_pos()) {
                painter.circle_stroke(hp, (e.spread(self.stage).max(e.d) / 2.0 * self.s).max(6.0), Stroke::new(2.0_f32, alpha(GREEN, 0.8)));
            }
        }
    }

    fn draw_plan(&self, p: &egui::Painter, rect: Rect, v: &View) {
        p.rect_filled(rect, CornerRadius::ZERO, Color32::from_rgb(229, 226, 214));
        let home = self.plan.mode == Mode::Home;
        let (w, d) = (self.plan.w, self.plan.d);
        let plot = Rect::from_two_pos(v.pt(0.0, 0.0), v.pt(w, d));
        p.rect_filled(plot, CornerRadius::ZERO, if home { Color32::from_rgb(239, 230, 212) } else { PAPER });
        // grid
        let minor = Stroke::new(1.0_f32, Color32::from_rgba_unmultiplied(80, 90, 70, 22));
        let major = Stroke::new(1.0_f32, Color32::from_rgba_unmultiplied(80, 90, 70, 55));
        let step = if self.s >= 6.0 { 1.0 } else { 5.0 };
        let mut x = 0.0;
        while x <= w + 0.001 {
            let m = (x / 5.0).fract().abs() < 1e-3;
            if m || step == 1.0 {
                p.line_segment([v.pt(x, 0.0), v.pt(x, d)], if m { major } else { minor });
            }
            x += step;
        }
        let mut y = 0.0;
        while y <= d + 0.001 {
            let m = (y / 5.0).fract().abs() < 1e-3;
            if m || step == 1.0 {
                p.line_segment([v.pt(0.0, y), v.pt(w, y)], if m { major } else { minor });
            }
            y += step;
        }
        if home {
            p.rect_stroke(plot.expand(0.2 * self.s), CornerRadius::ZERO, Stroke::new((0.4 * self.s).max(3.0), Color32::from_rgb(110, 104, 94)), StrokeKind::Middle);
        } else {
            let pts = vec![plot.left_top(), plot.right_top(), plot.right_bottom(), plot.left_bottom(), plot.left_top()];
            p.extend(Shape::dashed_line(&pts, Stroke::new(1.5_f32, Color32::from_rgb(120, 110, 90)), 8.0, 5.0));
        }
        // rulers
        let gap = if home { 0.4 * self.s + 8.0 } else { 6.0 };
        let lab = if self.s * 5.0 >= 28.0 { 5.0 } else if self.s * 10.0 >= 28.0 { 10.0 } else { 25.0 };
        let mut x = 0.0;
        while x <= w + 0.001 {
            p.text(v.pt(x, 0.0) - vec2(0.0, gap), Align2::CENTER_BOTTOM, format!("{}", x as i32), FontId::proportional(10.0), MUTED);
            x += lab;
        }
        let mut y = lab;
        while y <= d + 0.001 {
            p.text(v.pt(0.0, y) - vec2(gap, 0.0), Align2::RIGHT_CENTER, format!("{}", y as i32), FontId::proportional(10.0), MUTED);
            y += lab;
        }
        // items, in layers
        let layer = |e: &Entry, h: f32| -> (u8, f32) {
            match e.kind {
                Kind::Space if matches!(e.shape.as_str(), "drive" | "pool" | "door") => (0, 0.0),
                Kind::Area => (1, 0.0),
                Kind::Space if e.shape == "tree" => (6, 0.0),
                Kind::Space => (2, 0.0),
                Kind::Product => (3, h),
                Kind::Plant => (4, h),
            }
        };
        let mut order: Vec<(u8, f32, usize)> = self
            .plan
            .items
            .iter()
            .enumerate()
            .filter_map(|(i, it)| self.entry(&it.cid).map(|e| { let (l, h) = layer(e, e.height(self.stage)); (l, h, i) }))
            .collect();
        order.sort_by(|a, b| (a.0, a.1).partial_cmp(&(b.0, b.1)).unwrap_or(std::cmp::Ordering::Equal));
        for &(_, _, i) in &order {
            let it = &self.plan.items[i];
            let e = self.entry(&it.cid).unwrap();
            let (iw, id, _) = size_of(it, e, self.stage);
            match e.kind {
                Kind::Plant => {
                    let c = v.pt(it.x, it.y);
                    if home {
                        p.circle_filled(c, (e.s * 0.36).clamp(0.35, 1.1) * self.s, Color32::from_rgb(184, 107, 72));
                    }
                    if self.ghost && self.stage < 2 && e.w > e.spread(self.stage) + 0.2 {
                        let r = e.w / 2.0 * self.s;
                        let pts: Vec<Pos2> = (0..=48).map(|k| { let a = k as f32 / 48.0 * std::f32::consts::TAU; pos2(c.x + r * a.cos(), c.y + r * a.sin()) }).collect();
                        p.extend(Shape::dashed_line(&pts, Stroke::new(1.0_f32, alpha(e.color, 0.7)), 4.0, 4.0));
                    }
                    paint2d::plant_symbol(p, c, iw / 2.0 * self.s, e, it.uid);
                }
                Kind::Area => paint2d::area(p, v, it, e, iw, id),
                Kind::Space => paint2d::space(p, v, it, e, iw, id),
                Kind::Product => {
                    if let Some(m) = &e.mesh {
                        paint2d::product_top(p, v.pt(it.x, it.y), self.s, it.rot, m);
                    } else {
                        p.add(Shape::convex_polygon(paint2d::rect_pts(v, it, iw, id), e.color, Stroke::new(1.0_f32, INK)));
                    }
                }
            }
        }
        // labels
        if self.names {
            let mut taken: Vec<Rect> = vec![];
            for &(_, _, i) in order.iter().rev() {
                let it = &self.plan.items[i];
                let e = self.entry(&it.cid).unwrap();
                let (iw, id, _) = size_of(it, e, self.stage);
                let px = iw.max(id) * self.s;
                let big = e.kind == Kind::Space && !matches!(e.shape.as_str(), "fence" | "door" | "window" | "wall");
                if px < 26.0 && !big {
                    continue;
                }
                let (pos, al) = if e.kind == Kind::Plant { (v.pt(it.x, it.y + iw / 2.0) + vec2(0.0, 2.0), Align2::CENTER_TOP) } else { (v.pt(it.x, it.y), Align2::CENTER_CENTER) };
                let g = p.layout_no_wrap(e.name.clone(), FontId::proportional(11.0), INK);
                let r = al.anchor_size(pos, g.size()).expand2(vec2(3.0, 1.0));
                if taken.iter().any(|t| t.intersects(r)) {
                    continue;
                }
                taken.push(r);
                p.rect_filled(r, CornerRadius::same(3), Color32::from_rgba_unmultiplied(255, 253, 246, 200));
                p.galley(r.min + vec2(3.0, 1.0), g, INK);
            }
        }
        // check markers
        let found = checks(&self.plan, &self.cat, &self.idx);
        for c in &found {
            if let Some(it) = self.plan.get(c.uid) {
                let e = self.entry(&it.cid).unwrap();
                let (iw, _, _) = size_of(it, e, self.stage);
                let q = v.pt(it.x, it.y) + vec2(iw / 2.0 * self.s * 0.7, -iw / 2.0 * self.s * 0.7);
                p.circle_filled(q, 7.0, WARN);
                p.text(q, Align2::CENTER_CENTER, "!", FontId::proportional(11.0), Color32::WHITE);
            }
        }
        // selection
        if let Some(it) = self.sel.and_then(|u| self.plan.get(u)) {
            if let Some(e) = self.entry(&it.cid) {
                let (iw, id, round) = size_of(it, e, self.stage);
                let st = Stroke::new(2.0_f32, Color32::from_rgb(230, 120, 40));
                if round {
                    p.circle_stroke(v.pt(it.x, it.y), (iw / 2.0 * self.s).max(5.0) + 2.0, st);
                } else {
                    let mut pts = paint2d::rect_pts(v, it, iw, id);
                    pts.push(pts[0]);
                    p.add(Shape::line(pts, st));
                }
                let (hr, hro) = self.handles(v);
                if let Some(h) = hr {
                    p.rect_filled(Rect::from_center_size(h, vec2(11.0, 11.0)), CornerRadius::same(2), Color32::WHITE);
                    p.rect_stroke(Rect::from_center_size(h, vec2(11.0, 11.0)), CornerRadius::same(2), st, StrokeKind::Middle);
                }
                if let Some(h) = hro {
                    let q = to_world(it, (0.0, -id / 2.0));
                    p.line_segment([v.pt(q.0, q.1), h], Stroke::new(1.0_f32, st.color));
                    p.circle_filled(h, 6.0, Color32::WHITE);
                    p.circle_stroke(h, 6.0, st);
                }
            }
        }
        // scale bar
        let bar_ft = if self.s * 10.0 > 160.0 { 5.0 } else if self.s * 10.0 > 50.0 { 10.0 } else { 25.0 };
        let b0 = rect.left_bottom() + vec2(16.0, -16.0);
        p.line_segment([b0, b0 + vec2(bar_ft * self.s, 0.0)], Stroke::new(3.0_f32, INK));
        p.text(b0 + vec2(0.0, -6.0), Align2::LEFT_BOTTOM, format!("{} ft", bar_ft as i32), FontId::proportional(11.0), INK);
    }

    fn canvas3d(&mut self, ui: &mut egui::Ui) {
        let (rect, resp) = ui.allocate_exact_size(ui.available_size(), Sense::click_and_drag());
        let painter = ui.painter_at(rect);
        painter.rect_filled(rect, CornerRadius::ZERO, Color32::from_rgb(214, 228, 236));
        if resp.dragged() {
            let d = resp.drag_delta();
            let secondary = ui.input(|i| i.pointer.secondary_down() || i.pointer.middle_down() || i.modifiers.shift);
            if secondary {
                let (s, c) = self.cam.yaw.sin_cos();
                let k = self.cam.dist / rect.height() * 1.2;
                self.cam.target[0] -= (d.x * c - d.y * s) * k;
                self.cam.target[1] -= (-d.x * s - d.y * c) * k;
            } else {
                self.cam.yaw -= d.x * 0.008;
                self.cam.pitch = (self.cam.pitch + d.y * 0.006).clamp(0.08, 1.5);
            }
        }
        if resp.hovered() {
            let (scroll, zoom) = ui.input(|i| (i.smooth_scroll_delta.y, i.zoom_delta()));
            let f = (-scroll * 0.0018).exp() / zoom;
            self.cam.dist = (self.cam.dist * f).clamp(4.0, 600.0);
        }
        if let Some(id) = resp.dnd_release_payload::<String>() {
            let at = (self.cam.target[0], self.cam.target[1]);
            self.add(&id, Some(at));
        }
        paint3d::render(&painter, rect, &self.cam, &self.plan, &self.cat, &self.idx, self.stage, self.sel);
        painter.text(rect.left_bottom() + vec2(14.0, -12.0), Align2::LEFT_BOTTOM, "Drag to turn. Right-drag or Shift-drag to move. Scroll to zoom.", FontId::proportional(12.0), INK);
    }

    fn keys(&mut self, ctx: &egui::Context) {
        if ctx.wants_keyboard_input() {
            return;
        }
        let (del, z, y, dup, esc, r, mods, arrows) = ctx.input(|i| {
            (
                i.key_pressed(Key::Delete) || i.key_pressed(Key::Backspace),
                i.key_pressed(Key::Z),
                i.key_pressed(Key::Y),
                i.key_pressed(Key::D),
                i.key_pressed(Key::Escape),
                i.key_pressed(Key::R),
                i.modifiers,
                (
                    i.key_pressed(Key::ArrowLeft) as i32 * -1 + i.key_pressed(Key::ArrowRight) as i32,
                    i.key_pressed(Key::ArrowUp) as i32 * -1 + i.key_pressed(Key::ArrowDown) as i32,
                ),
            )
        });
        if mods.command && z {
            if mods.shift {
                self.do_redo();
            } else {
                self.do_undo();
            }
        } else if mods.command && y {
            self.do_redo();
        } else if mods.command && dup {
            self.duplicate_sel();
        } else if del {
            self.delete_sel();
        } else if esc {
            self.sel = None;
        } else if r && !mods.command {
            if let Some(u) = self.sel {
                self.commit();
                if let Some(it) = self.plan.get_mut(u) {
                    it.rot = (it.rot + if mods.shift { 90.0 } else { 15.0 }) % 360.0;
                }
            }
        } else if arrows != (0, 0) {
            if let Some(u) = self.sel {
                let step = if mods.shift { 5.0 } else { 0.5 };
                if self.edit_tag != Some((u, "nudge")) {
                    self.commit();
                    self.edit_tag = Some((u, "nudge"));
                }
                if let Some(it) = self.plan.get_mut(u) {
                    it.x += arrows.0 as f32 * step;
                    it.y += arrows.1 as f32 * step;
                }
            }
        }
    }

    fn windows(&mut self, ctx: &egui::Context) {
        if self.show_size {
            let mut open = true;
            egui::Window::new("Size and options").open(&mut open).collapsible(false).resizable(false).show(ctx, |ui| {
                let mut p = self.plan.clone();
                ui.horizontal(|ui| {
                    ui.label("Name");
                    ui.text_edit_singleline(&mut p.name);
                });
                ui.horizontal(|ui| {
                    ui.label(if p.mode == Mode::Yard { "Yard width" } else { "Room width" });
                    ui.add(egui::DragValue::new(&mut p.w).range(4.0..=400.0).speed(0.5).suffix(" ft"));
                    ui.label("Depth");
                    ui.add(egui::DragValue::new(&mut p.d).range(4.0..=400.0).speed(0.5).suffix(" ft"));
                });
                ui.checkbox(&mut p.pets, "We have pets that chew plants");
                if p.mode == Mode::Yard {
                    ui.checkbox(&mut p.salt, "We are near salt water");
                }
                if p.name != self.plan.name || p.w != self.plan.w || p.d != self.plan.d || p.pets != self.plan.pets || p.salt != self.plan.salt {
                    if self.edit_tag != Some((0, "plan")) {
                        self.commit();
                        self.edit_tag = Some((0, "plan"));
                    }
                    let resized = p.w != self.plan.w || p.d != self.plan.d;
                    self.plan = p;
                    if resized {
                        self.fit = true;
                        self.aim_camera();
                    }
                }
            });
            self.show_size = open;
        }
        if self.show_about {
            let mut open = true;
            egui::Window::new("Home and Garden Designer").open(&mut open).collapsible(false).resizable(false).default_width(420.0).show(ctx, |ui| {
                ui.label("Lay out your yard, garden or home with only the plants and products we grow, make and carry. Every plant shows its real size on planting day, in three years and fully grown, and the checks tell you when something will crowd, sit in too much shade or grow too close to the house.");
                ui.add_space(6.0);
                ui.label("Our own pots, beds, garden goods and furniture appear from their real 3D models. Their CAD drawings and models are free to download.");
                ui.add_space(6.0);
                ui.label("Your plan stays on this device. Nothing is sent anywhere.");
                ui.add_space(6.0);
                ui.horizontal_wrapped(|ui| {
                    ui.label("Open source, public domain.");
                    ui.hyperlink_to("Source", "https://branchwell.ai/rootwardgardens/home-and-garden-designer");
                });
                ui.add_space(6.0);
                ui.label(RichText::new("To start, pick a sample from the Plan menu, or drag plants in from the left.").color(MUTED));
                if ui.button("Start designing").clicked() {
                    self.show_about = false;
                }
            });
            if !open {
                self.show_about = false;
            }
        }
    }
}

fn light_ok(have: &str, want: &str) -> bool {
    match want {
        "low" => have == "low",
        "medium" => have == "low" || have == "medium",
        _ => true,
    }
}

fn card(ui: &mut egui::Ui, e: &Entry) {
    let w = ui.available_width();
    let (rect, resp) = ui.allocate_exact_size(vec2(w, 54.0), Sense::click());
    let p = ui.painter();
    if resp.hovered() {
        p.rect_filled(rect, CornerRadius::same(10), Color32::from_rgb(230, 238, 216));
    }
    paint2d::thumb(p, Rect::from_min_size(rect.min + vec2(4.0, 4.0), vec2(46.0, 46.0)), e);
    let tx = rect.min.x + 58.0;
    p.text(pos2(tx, rect.min.y + 8.0), Align2::LEFT_TOP, &e.name, FontId::proportional(13.5), INK);
    let line = match e.kind {
        Kind::Plant => {
            let mut s = format!("{} wide, {} tall", fmt_ft(e.w), fmt_ft(e.h));
            if e.native {
                s += " · native";
            }
            if e.pets == Some(true) {
                s += " · pet safe";
            }
            s
        }
        Kind::Product => format!("{} x {} · our design", fmt_in(e.dims_in[0]), fmt_in(e.dims_in[1])),
        Kind::Area => "Sold by area".into(),
        Kind::Space => "Part of your space".into(),
    };
    p.text(pos2(tx, rect.min.y + 28.0), Align2::LEFT_TOP, line, FontId::proportional(11.5), MUTED);
    resp.on_hover_text(if e.note.is_empty() { "Drag onto the plan or click to add" } else { &e.note });
}

fn style(ctx: &egui::Context) {
    let mut v = egui::Visuals::light();
    v.panel_fill = Color32::from_rgb(250, 248, 241);
    v.window_fill = Color32::from_rgb(255, 253, 246);
    v.extreme_bg_color = Color32::WHITE;
    v.selection.bg_fill = Color32::from_rgb(206, 226, 196);
    v.selection.stroke = Stroke::new(1.0_f32, GREEN);
    v.hyperlink_color = GREEN;
    v.widgets.inactive.corner_radius = CornerRadius::same(12);
    v.widgets.hovered.corner_radius = CornerRadius::same(12);
    v.widgets.active.corner_radius = CornerRadius::same(12);
    v.widgets.open.corner_radius = CornerRadius::same(12);
    v.widgets.inactive.weak_bg_fill = Color32::from_rgb(236, 240, 226);
    v.widgets.hovered.weak_bg_fill = Color32::from_rgb(222, 234, 208);
    v.override_text_color = Some(INK);
    ctx.set_theme(egui::ThemePreference::Light);
    ctx.set_visuals_of(egui::Theme::Light, v);
    ctx.all_styles_mut(|s| {
        s.spacing.button_padding = vec2(10.0, 4.0);
        s.spacing.item_spacing = vec2(8.0, 6.0);
    });
}

impl eframe::App for App {
    fn update(&mut self, ctx: &egui::Context, _frame: &mut eframe::Frame) {
        self.take_inbox(ctx);
        self.keys(ctx);
        let narrow = ctx.screen_rect().width() < 900.0;
        egui::TopBottomPanel::top("top").frame(egui::Frame::new().fill(Color32::from_rgb(250, 248, 241)).inner_margin(egui::Margin::symmetric(10, 6))).show(ctx, |ui| self.top_bar(ui, narrow));
        egui::TopBottomPanel::bottom("status").frame(egui::Frame::new().fill(Color32::from_rgb(250, 248, 241)).inner_margin(egui::Margin::symmetric(10, 3))).show(ctx, |ui| {
            ui.horizontal(|ui| {
                ui.label(RichText::new(format!("{}  ·  {} x {}  ·  {} items", self.plan.name, fmt_ft(self.plan.w), fmt_ft(self.plan.d), self.plan.items.len())).small().color(MUTED));
                ui.with_layout(egui::Layout::right_to_left(egui::Align::Center), |ui| {
                    let t = match (self.pending > 0, self.online) {
                        (true, _) => "Checking for catalog updates...",
                        (false, Some(true)) => "Catalog up to date",
                        (false, Some(false)) => "Offline: using the catalog built into the app",
                        _ => "",
                    };
                    ui.label(RichText::new(t).small().color(MUTED));
                });
            });
        });
        let show_left = !narrow || self.show_left;
        let show_right = !narrow || self.show_right;
        if show_left {
            egui::SidePanel::left("catalog").resizable(true).default_width(if narrow { ctx.screen_rect().width() * 0.8 } else { 300.0 }).show(ctx, |ui| self.catalog_panel(ui));
        }
        if show_right && !(narrow && show_left) {
            egui::SidePanel::right("details").resizable(true).default_width(290.0).show(ctx, |ui| self.details_panel(ui));
        }
        egui::CentralPanel::default().frame(egui::Frame::new()).show(ctx, |ui| {
            if self.view3d {
                self.canvas3d(ui);
            } else {
                self.canvas(ui);
            }
        });
        self.windows(ctx);
    }

    fn save(&mut self, storage: &mut dyn eframe::Storage) {
        if let Ok(t) = serde_json::to_string(&self.plan) {
            storage.set_string("plan", t);
        }
    }
}
