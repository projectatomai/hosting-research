// Count orphans (one word alone on the last line) on pages. Usage:
// node check.js [--inject] [--shots DIR] <url-or-file> ...
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const args = process.argv.slice(2);
const inject = args.includes('--inject');
const si = args.indexOf('--shots'); const shots = si >= 0 ? args[si + 1] : null;
const urls = args.filter((a, i) => !a.startsWith('--') && (si < 0 || i !== si + 1));
const snippet = fs.readFileSync(path.join(__dirname, '../../assets/no-orphans/snippet.html'), 'utf8');
const css = snippet.match(/<style[^>]*>([\s\S]*?)<\/style>/)[1];
const js = snippet.match(/<script[^>]*>([\s\S]*?)<\/script>/)[1];
const detect = () => {
  const out = [], cache = new Map(), groups = new Map(), order = [];
  const SKIP = /^(SCRIPT|STYLE|PRE|CODE|TEXTAREA|NOSCRIPT|TEMPLATE|SVG|TITLE)$/i;
  const blockOf = n => { for (let el = n.parentNode; el && el.nodeType === 1; el = el.parentNode) { let d = cache.get(el); if (d === undefined) { d = getComputedStyle(el).display; cache.set(el, d); } if (d !== 'inline' && d !== 'contents') return el; } return null; };
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let t = tw.nextNode(); t; t = tw.nextNode()) {
    if (!t.nodeValue.trim()) continue;
    let bad = false; for (let e = t.parentNode; e; e = e.parentNode) if (e.nodeType === 1 && SKIP.test(e.nodeName)) { bad = true; break; }
    if (bad) continue;
    const b = blockOf(t); if (!b) continue;
    if (!groups.has(b)) { groups.set(b, []); order.push(b); } groups.get(b).push(t);
  }
  for (const b of order) {
    const r = b.getBoundingClientRect(); if (!r.width || !r.height) continue;
    // character positions of every non-space char, with word index
    const chars = []; let word = 0, inWord = false;
    for (const n of groups.get(b)) { const s = n.nodeValue; for (let i = 0; i < s.length; i++) { if (/[\s]/.test(s[i]) && s[i] !== ' ') { inWord = false; continue; } if (!inWord) { word++; inWord = true; } chars.push([n, i, word]); } }
    if (word < 3) continue;
    const lastStart = chars.find(c => c[2] === word), prevEnd = [...chars].reverse().find(c => c[2] === word - 1);
    const rect = c => { const rg = document.createRange(); rg.setStart(c[0], c[1]); rg.setEnd(c[0], c[1] + 1); return rg.getClientRects()[0]; };
    const a = rect(lastStart), p = rect(prevEnd); if (!a || !p) continue;
    if (a.top > p.top + 2) { const lastText = chars.filter(c => c[2] === word).map(c => c[0].nodeValue[c[1]]).join(''); if (!lastText.includes('\u00a0')) out.push(lastText); }
  }
  return out;
};
(async () => {
  const b = await chromium.launch();
  for (const u of urls) {
    for (const width of [390, 1280]) {
      const p = await b.newPage({ viewport: { width, height: 900 } });
      const url = /^https?:/.test(u) ? u : 'file://' + path.resolve(u);
      await p.goto(url, { waitUntil: 'load', timeout: 30000 }).catch(e => console.log('load fail', u, e.message));
      if (inject) { await p.addStyleTag({ content: css }); await p.addScriptTag({ content: js }); await p.waitForTimeout(150); }
      const o = await p.evaluate(detect);
      console.log(`${width}px ${o.length} orphans ${u}${o.length ? ' -> ' + o.slice(0, 8).join(', ') : ''}`);
      if (shots) await p.screenshot({ path: path.join(shots, `${path.basename(path.dirname(u))}-${path.basename(u)}-${width}${inject ? '-fixed' : ''}.png`), fullPage: true });
      await p.close();
    }
  }
  await b.close();
})();
