#!/usr/bin/env bash
# Builds the web version into dist/ (needs: rustup target add wasm32-unknown-unknown; cargo install wasm-bindgen-cli --version 0.2.100)
set -euo pipefail
cd "$(dirname "$0")/.."
cargo build --release --target wasm32-unknown-unknown
rm -rf dist && mkdir -p dist
wasm-bindgen --target web --no-typescript --out-dir dist --out-name home_and_garden_designer target/wasm32-unknown-unknown/release/home-and-garden-designer.wasm
cp web/index.html dist/
echo "built dist/"
