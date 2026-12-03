// Embeds every product model in assets/models so the app works with no internet.
use std::{env, fs, path::Path};
fn main() {
    let root = Path::new(env!("CARGO_MANIFEST_DIR")).join("assets/models");
    println!("cargo:rerun-if-changed=assets");
    let mut out = String::from("pub static MODELS: &[(&str, &[u8])] = &[\n");
    let mut files = vec![];
    if let Ok(lines) = fs::read_dir(&root) {
        for line in lines.flatten() {
            if let Ok(rd) = fs::read_dir(line.path()) {
                for f in rd.flatten() {
                    let p = f.path();
                    if p.extension().map(|e| e == "glb").unwrap_or(false) {
                        files.push(p);
                    }
                }
            }
        }
    }
    files.sort();
    for p in files {
        let id = p.file_stem().unwrap().to_string_lossy().to_string();
        out += &format!("    ({:?}, include_bytes!({:?})),\n", id, p.to_string_lossy());
    }
    out += "];\n";
    fs::write(Path::new(&env::var("OUT_DIR").unwrap()).join("embedded.rs"), out).unwrap();
}
