//! Home and Garden Designer. Public domain (Unlicense).
//! Lay out a yard, garden or room with only the plants and products we carry.
#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

mod app;
mod data;
mod paint2d;
mod paint3d;
mod plan;

#[cfg(not(target_arch = "wasm32"))]
fn main() -> eframe::Result {
    let options = eframe::NativeOptions {
        viewport: egui::ViewportBuilder::default()
            .with_title("Home and Garden Designer")
            .with_inner_size([1360.0, 860.0])
            .with_min_inner_size([720.0, 480.0]),
        ..Default::default()
    };
    eframe::run_native("Home and Garden Designer", options, Box::new(|cc| Ok(Box::new(app::App::new(cc)))))
}

#[cfg(target_arch = "wasm32")]
fn main() {}

#[cfg(target_arch = "wasm32")]
#[wasm_bindgen::prelude::wasm_bindgen(start)]
pub fn start() {
    use wasm_bindgen::JsCast;
    wasm_bindgen_futures::spawn_local(async {
        let doc = web_sys::window().unwrap().document().unwrap();
        let canvas = doc.get_element_by_id("hgd").unwrap().dyn_into::<web_sys::HtmlCanvasElement>().unwrap();
        let r = eframe::WebRunner::new().start(canvas, eframe::WebOptions::default(), Box::new(|cc| Ok(Box::new(app::App::new(cc))))).await;
        if let Some(el) = doc.get_element_by_id("hgd-loading") {
            match r {
                Ok(_) => el.remove(),
                Err(_) => el.set_inner_html("This designer needs a browser with WebGL turned on."),
            }
        }
    });
}

#[cfg(target_arch = "wasm32")]
pub fn web_download(name: &str, text: &str) {
    use wasm_bindgen::JsCast;
    let parts = js_sys_array(text);
    let bag = web_sys::BlobPropertyBag::new();
    bag.set_type("application/json");
    if let Ok(blob) = web_sys::Blob::new_with_str_sequence_and_options(&parts, &bag) {
        if let Ok(url) = web_sys::Url::create_object_url_with_blob(&blob) {
            let doc = web_sys::window().unwrap().document().unwrap();
            if let Ok(a) = doc.create_element("a") {
                let a: web_sys::HtmlAnchorElement = a.unchecked_into();
                a.set_href(&url);
                a.set_download(name);
                a.click();
            }
            let _ = web_sys::Url::revoke_object_url(&url);
        }
    }
}

#[cfg(target_arch = "wasm32")]
fn js_sys_array(text: &str) -> wasm_bindgen::JsValue {
    let arr = js_sys::Array::new();
    arr.push(&wasm_bindgen::JsValue::from_str(text));
    arr.into()
}
