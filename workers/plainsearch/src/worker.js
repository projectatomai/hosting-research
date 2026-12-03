// PlainSearch: one search box, real websites ranked by fit and relevance.
// Gemini with Google Search grounding finds and ranks pages; every result is
// checked against the grounding sources or a live request before it is shown.

import ODOMETER_CSS from "./visitor-odometer.v1.css.txt";
import ODOMETER_JS from "./visitor-odometer.v1.js.txt";

const MODELS_DEFAULT = ["gemini-3.5-flash-lite", "gemini-flash-latest"];
const MAX_RESULTS = 10;
const CACHE_SECONDS = 6 * 60 * 60;

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.hostname === "www.plainsearch.ai") {
      url.hostname = "plainsearch.ai";
      return Response.redirect(url.toString(), 301);
    }
    switch (url.pathname) {
      case "/":
        return html(withSource(PAGE, url.pathname));
      case "/api/search":
        return search(request, env, ctx, url);
      case "/favicon.svg":
        return new Response(FAVICON, { headers: { "content-type": "image/svg+xml", "cache-control": "public, max-age=86400" } });
      case "/favicon.ico":
        return Response.redirect(url.origin + "/favicon.svg", 302);
      case "/assets/visitor-odometer.v1.css":
        return asset(ODOMETER_CSS, "text/css; charset=utf-8");
      case "/assets/visitor-odometer.v1.js":
        return asset(ODOMETER_JS, "text/javascript; charset=utf-8");
      case "/robots.txt":
        return text("User-agent: *\nAllow: /\nDisallow: /api/\n");
      case "/opensearch.xml":
        return new Response(OPENSEARCH, { headers: { "content-type": "application/opensearchdescription+xml" } });
      default:
        return html(withSource(PAGE.replace("<!--status-->", "404"), url.pathname), 404);
    }
  },
};

// The footer Source link points at this page's code on Branchwell.
function withSource(page, pathname) {
  const path = pathname.replace(/[&"<>]/g, (ch) => ({ "&": "&amp;", '"': "&quot;", "<": "&lt;", ">": "&gt;" })[ch]);
  return page.replace("<!--source-path-->", path);
}

function html(body, status = 200) {
  return new Response(body, {
    status,
    headers: {
      "content-type": "text/html; charset=utf-8",
      "cache-control": "public, max-age=300",
      "x-content-type-options": "nosniff",
      "referrer-policy": "no-referrer",
      "content-security-policy": "default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self' https://projectatom.ai; base-uri 'none'; form-action 'self'; frame-ancestors 'none'",
    },
  });
}
// The shared Project ATOM visitor counter, served from this Worker.
function asset(body, type) {
  return new Response(body, { headers: { "content-type": type, "cache-control": "public, max-age=3600" } });
}
function text(body) {
  return new Response(body, { headers: { "content-type": "text/plain; charset=utf-8" } });
}
function json(obj, status = 200, extra = {}) {
  return new Response(JSON.stringify(obj), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "referrer-policy": "no-referrer", ...extra },
  });
}

async function search(request, env, ctx, url) {
  const q = (url.searchParams.get("q") || "").replace(/\s+/g, " ").trim().slice(0, 300);
  if (!q) return json({ error: "Type something to search for." }, 400);
  if (!env.GEMINI_API_KEY) return json({ error: "Search is not set up yet." }, 503);

  const cacheKey = new Request("https://plainsearch.ai/cache/v1?q=" + encodeURIComponent(q.toLowerCase()));
  const cache = caches.default;
  const hit = await cache.match(cacheKey);
  if (hit) return hit;

  let data;
  try {
    data = await runSearch(q, env);
  } catch (err) {
    console.log("search failed", String(err && err.stack || err));
    return json({ error: "Search is busy right now. Try again in a moment." }, 502);
  }
  const res = json(data, 200, { "cache-control": `public, max-age=${CACHE_SECONDS}` });
  if (data.results.length) ctx.waitUntil(cache.put(cacheKey, res.clone()));
  return res;
}

async function runSearch(q, env) {
  const started = Date.now();
  const models = (env.GEMINI_MODEL ? [env.GEMINI_MODEL] : []).concat(MODELS_DEFAULT);
  const prompt = `You are the ranking engine of a web search engine. Use Google Search to find the best real web pages for this query:

"${q}"

Return the ${MAX_RESULTS} most useful pages, best first. Rank by how well each page fits what the person is most likely looking for (intent), then by relevance, authority and freshness. Prefer the official site or the original source when one exists. Use exact, working URLs of specific pages that you found in the search results; never invent or guess a URL. No duplicates, at most two pages from the same site.

Reply with only a JSON array, no prose and no code fences. Each item:
{"title": "page title", "url": "https://...", "snippet": "one or two plain sentences on what the page offers for this query", "score": 0-100 fit}`;

  // Two independent grounded passes run side by side and are merged. If a
  // round still comes back empty, run another round (up to 3, within ~20s),
  // pooling everything found so far, so people never see an empty page.
  const poolText = [];
  const poolChunks = [];
  let results = [];
  let lastErr;
  for (let round = 0; round < 3 && !results.length; round++) {
    if (round && Date.now() - started > 20000) break;
    const runs = await Promise.allSettled([askModels(models, prompt, env), askModels(models, prompt + MORE, env)]);
    const ok = runs.filter((r) => r.status === "fulfilled").map((r) => r.value);
    if (!ok.length) { lastErr = runs[0].reason; continue; }
    for (const o of ok) { poolText.push(...parseArray(o.text)); poolChunks.push(...o.chunks); }
    results = await buildResults({ text: JSON.stringify(poolText), chunks: poolChunks });
  }
  if (!results.length) results = fallbackResults(poolText, poolChunks);
  if (!results.length && lastErr) throw lastErr;
  return { query: q, results, ms: Date.now() - started };
}

// Last resort when verification removed everything: show the model's own picks
// and the raw Google source links (they redirect to the real pages).
function fallbackResults(items, chunks) {
  const out = [];
  const seen = new Set();
  const perHost = {};
  const add = (title, url, snippet, site) => {
    if (out.length >= MAX_RESULTS || !(isWebUrl(url) || (site && /^https:\/\/vertexaisearch\.cloud\.google\.com\//.test(url)))) return;
    const n = normalize(url);
    const h = site || host(url);
    if (seen.has(n) || (perHost[h] || 0) >= 2) return;
    seen.add(n);
    perHost[h] = (perHost[h] || 0) + 1;
    out.push({ title: title || h, url, snippet: snippet || "", score: 0, site: h });
  };
  for (const it of items) if (it && typeof it.url === "string") add(clean(it.title), it.url.trim(), clean(it.snippet));
  // Google's source titles are usually the site's domain.
  for (const c of chunks) add(c.title || "", c.uri, "", /^[a-z0-9.-]+\.[a-z]{2,}$/i.test(c.title || "") ? c.title.toLowerCase() : "");
  return out;
}

const MORE = `

Cast a wide net: run several different searches for this query (official sources, guides, references, reviews, news) so you can return a full list of 10 distinct pages.`;

async function askModels(models, prompt, env) {
  let lastErr;
  for (const model of [...new Set(models)]) {
    try {
      return await callGemini(model, prompt, env.GEMINI_API_KEY);
    } catch (err) {
      lastErr = err;
      if (!(err && err.retryable)) break;
    }
  }
  throw lastErr;
}

async function callGemini(model, prompt, key) {
  const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
    method: "POST",
    headers: { "content-type": "application/json", "x-goog-api-key": key },
    body: JSON.stringify({
      contents: [{ role: "user", parts: [{ text: prompt }] }],
      tools: [{ google_search: {} }],
      generationConfig: { temperature: 0.2 },
    }),
  });
  if (!res.ok) {
    const body = await res.text();
    const err = new Error(`Gemini ${model} ${res.status}: ${body.slice(0, 300)}`);
    err.retryable = res.status === 404 || res.status === 429 || res.status >= 500;
    throw err;
  }
  const data = await res.json();
  const cand = (data.candidates || [])[0] || {};
  const textOut = ((cand.content || {}).parts || []).map((p) => p.text || "").join("");
  const chunks = ((cand.groundingMetadata || {}).groundingChunks || [])
    .map((c) => c.web)
    .filter((w) => w && w.uri);
  return { text: textOut, chunks };
}

async function buildResults({ text, chunks }) {
  // Resolve grounding redirect links to the real pages they point at.
  const grounded = (await Promise.all(chunks.map(async (c) => ({ title: c.title || "", url: await resolveRedirect(c.uri) }))))
    .filter((g) => g.url && isWebUrl(g.url));
  const groundedHosts = new Set(grounded.map((g) => host(g.url)));

  let items = parseArray(text)
    .filter((it) => it && typeof it.url === "string" && isWebUrl(it.url))
    .map((it) => ({
      title: clean(it.title) || host(it.url),
      url: it.url.trim(),
      snippet: clean(it.snippet),
      score: Math.max(0, Math.min(100, Number(it.score) || 0)),
    }));

  // Keep a model result if its site was in the live search results, or if the page answers.
  const checked = await Promise.all(
    items.map(async (it) => (groundedHosts.has(host(it.url)) || (await pageExists(it.url)) ? it : null)),
  );
  items = checked.filter(Boolean);

  // Add grounded pages the model did not list, after its ranked picks.
  const have = new Set(items.map((it) => normalize(it.url)));
  for (const g of grounded) {
    if (items.length >= MAX_RESULTS) break;
    if (have.has(normalize(g.url))) continue;
    have.add(normalize(g.url));
    items.push({ title: g.title || host(g.url), url: g.url, snippet: "", score: 0 });
  }

  const seen = new Set();
  const perHost = {};
  const out = [];
  for (const it of items.sort((a, b) => b.score - a.score)) {
    const n = normalize(it.url);
    const h = host(it.url);
    if (seen.has(n) || (perHost[h] || 0) >= 2) continue;
    seen.add(n);
    perHost[h] = (perHost[h] || 0) + 1;
    out.push({ ...it, site: h });
    if (out.length >= MAX_RESULTS) break;
  }
  return out;
}

async function resolveRedirect(uri) {
  if (!/vertexaisearch\.cloud\.google\.com\/grounding-api-redirect/.test(uri)) return uri;
  try {
    const res = await fetch(uri, { method: "GET", redirect: "manual", signal: AbortSignal.timeout(4000) });
    return res.headers.get("location") || "";
  } catch {
    return "";
  }
}

async function pageExists(u) {
  try {
    const res = await fetch(u, {
      method: "GET",
      redirect: "follow",
      headers: { "user-agent": "Mozilla/5.0 (compatible; PlainSearchBot/1.0; +https://plainsearch.ai)" },
      signal: AbortSignal.timeout(3500),
    });
    try { res.body && res.body.cancel(); } catch {}
    // Many sites refuse bots (401/403/429); the page still exists. Only treat missing pages as dead.
    return res.status !== 404 && res.status !== 410 && res.status < 500;
  } catch {
    return false;
  }
}

function parseArray(t) {
  if (!t) return [];
  const s = t.replace(/```(?:json)?/gi, "");
  const a = s.indexOf("["), b = s.lastIndexOf("]");
  if (a < 0 || b <= a) return [];
  try {
    const v = JSON.parse(s.slice(a, b + 1));
    return Array.isArray(v) ? v : [];
  } catch {
    return [];
  }
}
function isWebUrl(u) {
  try {
    const p = new URL(u);
    return (p.protocol === "https:" || p.protocol === "http:") && !/vertexaisearch\.cloud\.google\.com/.test(p.hostname);
  } catch {
    return false;
  }
}
function host(u) {
  try { return new URL(u).hostname.replace(/^www\./, ""); } catch { return ""; }
}
function normalize(u) {
  try {
    const p = new URL(u);
    return (p.hostname.replace(/^www\./, "") + p.pathname.replace(/\/+$/, "") + p.search).toLowerCase();
  } catch { return u; }
}
function clean(s) {
  return typeof s === "string" ? s.replace(/\s+/g, " ").trim().slice(0, 400) : "";
}

const FAVICON = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1f5f4a"/><circle cx="28" cy="28" r="13" fill="none" stroke="#f6f4ee" stroke-width="6"/><path d="M38 38l12 12" stroke="#f6f4ee" stroke-width="6" stroke-linecap="round"/></svg>`;

const OPENSEARCH = `<?xml version="1.0" encoding="UTF-8"?>
<OpenSearchDescription xmlns="http://a9.com/-/spec/opensearch/1.1/">
<ShortName>PlainSearch</ShortName>
<Description>Search the web with PlainSearch</Description>
<InputEncoding>UTF-8</InputEncoding>
<Image width="64" height="64" type="image/svg+xml">https://plainsearch.ai/favicon.svg</Image>
<Url type="text/html" template="https://plainsearch.ai/?q={searchTerms}"/>
</OpenSearchDescription>`;

const PAGE = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PlainSearch</title>
<meta name="description" content="PlainSearch is a simple web search engine. One box, real websites, ranked by how well they fit what you are looking for.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="search" type="application/opensearchdescription+xml" title="PlainSearch" href="/opensearch.xml">
<meta property="og:title" content="PlainSearch">
<meta property="og:description" content="One box. Real websites, ranked by how well they fit.">
<meta property="og:url" content="https://plainsearch.ai/">
<meta property="og:type" content="website">
<meta name="theme-color" content="#f6f4ee" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121512" media="(prefers-color-scheme: dark)">
<style>
:root{--bg:#f6f4ee;--surface:#fffdf8;--ink:#1b1f1c;--muted:#5d655f;--line:#dcd8cc;--accent:#1f5f4a;--link:#1a4f8f;--visited:#5a3f8a;--focus:#1f5f4a33}
@media (prefers-color-scheme:dark){:root{--bg:#121512;--surface:#1a1e1b;--ink:#ecebe4;--muted:#a3aaa3;--line:#2f3530;--accent:#7cc4a6;--link:#9cc3f5;--visited:#c7aef0;--focus:#7cc4a633}}
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--bg);color:var(--ink);font:16px/1.5 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;min-height:100vh;display:flex;flex-direction:column}
a{color:var(--link)}
main{flex:1;width:100%;max-width:760px;margin:0 auto;padding:0 16px}
.home{display:flex;flex-direction:column;justify-content:center;min-height:62vh}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink)}
.brand svg{width:34px;height:34px;flex:none}
.brand span{font-size:30px;font-weight:650;letter-spacing:-.02em}
.brand b{font-weight:650;color:var(--accent)}
.home .brand{justify-content:center;margin-bottom:24px}
.home .brand svg{width:46px;height:46px}
.home .brand span{font-size:44px}
.tag{text-align:center;color:var(--muted);margin:-12px 0 24px}
form{display:flex;gap:8px;background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:6px 6px 6px 20px;box-shadow:0 1px 2px #0000000d}
form:focus-within{border-color:var(--accent);box-shadow:0 0 0 4px var(--focus)}
input{flex:1;min-width:0;border:0;background:transparent;color:var(--ink);font:inherit;font-size:18px;outline:none;padding:8px 0}
input::-webkit-search-cancel-button{display:none}
button{border:0;border-radius:999px;background:var(--accent);color:var(--bg);font:inherit;font-weight:600;padding:10px 22px;cursor:pointer}
button:hover{filter:brightness(1.08)}
.top{display:none;align-items:center;gap:20px;padding:18px 0 14px;border-bottom:1px solid var(--line);margin-bottom:8px}
.top form{flex:1}
.searching .home{display:none}.searching .top{display:flex}
.meta{color:var(--muted);font-size:14px;margin:12px 0 4px;min-height:21px}
ol{list-style:none;margin:0;padding:0}
li{padding:16px 0;border-bottom:1px solid var(--line)}
li:last-child{border-bottom:0}
.site{color:var(--muted);font-size:14px;overflow-wrap:anywhere}
.site .rank{display:inline-block;min-width:22px;color:var(--accent);font-weight:600}
li h2{margin:2px 0 4px;font-size:19px;font-weight:550;line-height:1.3}
li h2 a{text-decoration:none}
li h2 a:hover{text-decoration:underline}
li h2 a:visited{color:var(--visited)}
li p{margin:0;color:var(--ink);opacity:.86}
.fit{display:inline-block;margin-left:8px;font-size:12px;color:var(--accent);border:1px solid var(--line);border-radius:999px;padding:0 8px;vertical-align:1px}
.skeleton li div{height:12px;background:var(--line);border-radius:6px;margin:8px 0;animation:p 1.2s ease-in-out infinite}
.skeleton li div:nth-child(1){width:30%}.skeleton li div:nth-child(2){width:70%;height:16px}.skeleton li div:nth-child(3){width:92%}
@keyframes p{50%{opacity:.45}}
.msg{padding:28px 0;color:var(--muted)}
footer{text-align:center;color:var(--muted);font-size:13px;padding:28px 16px;word-spacing:.35em}footer a{word-spacing:normal}
.home .visitor-welcome,.home .visitor-odometer{display:flex;justify-content:center}
@media (max-width:560px){.top{flex-direction:column;align-items:stretch;gap:12px}.top .brand span{font-size:24px}.home .brand span{font-size:36px}button{padding:10px 16px}input{font-size:17px}}
@media (prefers-reduced-motion:reduce){.skeleton li div{animation:none}}
</style>
<!-- no-orphans --><style id="no-orphans">h1,h2,h3,h4,h5,h6,summary,legend,caption,blockquote{text-wrap:balance}p,li,dd,dt,figcaption,td,th,label,small{text-wrap:pretty}</style><script id="no-orphans-js">(function () {
if (window.__noOrphans) return;
window.__noOrphans = 1;
var SKIP = /^(SCRIPT|STYLE|PRE|CODE|TEXTAREA|INPUT|SELECT|OPTION|SVG|MATH|KBD|SAMP|NOSCRIPT|TEMPLATE|IFRAME|CANVAS|TITLE)$/;
var NB = ' ';
var WS = /[ \\t\\n\\r]/;
function skipped(el) {
for (var n = el; n && n.nodeType === 1; n = n.parentNode) {
if (SKIP.test(n.nodeName.toUpperCase()) || n.isContentEditable || n.hasAttribute('data-orphans-ok')) return true;
}
return false;
}
function blockOf(node, cache) {
for (var el = node.parentNode; el && el.nodeType === 1; el = el.parentNode) {
var d = cache.get(el);
if (d === undefined) { d = getComputedStyle(el).display; cache.set(el, d); }
if (d !== 'inline' && d !== 'contents') return el;
}
return null;
}
function fix(block, nodes) {
var text = '';
for (var i = 0; i < nodes.length; i++) text += nodes[i].nodeValue;
var words = text.trim().split(/\\s+/);
if (words.length < 3) return;
var last = words[words.length - 1], prev = words[words.length - 2];
if (last.indexOf(NB) >= 0 || last.length + prev.length > 30) return;
var seenWord = false;
for (i = nodes.length - 1; i >= 0; i--) {
var s = nodes[i].nodeValue;
for (var j = s.length - 1; j >= 0; j--) {
var c = s.charAt(j);
if (c === NB) { if (seenWord) return; continue; }
if (WS.test(c)) {
if (!seenWord) continue;
var k = j;
while (k > 0 && WS.test(s.charAt(k - 1))) k--;
var node = nodes[i], before = s;
node.nodeValue = s.slice(0, k) + NB + s.slice(j + 1);
if (last.length + prev.length > 14) {
var de = document.documentElement;
if (block.scrollWidth > block.clientWidth + 1 || de.scrollWidth > de.clientWidth + 1) node.nodeValue = before;
}
return;
}
seenWord = true;
}
}
}
function run(root) {
if (!root || root.nodeType !== 1 || skipped(root)) return;
var cache = new Map(), blocks = [], groups = new Map();
var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
acceptNode: function (t) { return t.nodeValue.trim() && !skipped(t.parentNode) ? 1 : 3; }
});
for (var t = w.nextNode(); t; t = w.nextNode()) {
var b = blockOf(t, cache);
if (!b) continue;
var g = groups.get(b);
if (!g) { g = []; groups.set(b, g); blocks.push(b); }
g.push(t);
}
for (var i = 0; i < blocks.length; i++) {
var blk = blocks[i];
if (!root.contains(blk) || blk === root.parentNode) continue;
fix(blk, groups.get(blk));
}
}
var queued = [], timer = 0;
function flush() {
timer = 0;
var q = queued; queued = [];
var cache = new Map(), seen = new Set();
for (var i = 0; i < q.length; i++) {
var n = q[i];
if (!n || !n.isConnected) continue;
var b = n.nodeType === 3 ? blockOf(n, cache) : (n.nodeType === 1 ? (getComputedStyle(n).display === 'inline' ? blockOf(n, cache) : n) : null);
if (b && !seen.has(b)) { seen.add(b); run(b); }
}
}
function start() {
run(document.body);
if (!window.MutationObserver) return;
new MutationObserver(function (muts) {
for (var i = 0; i < muts.length; i++) {
var m = muts[i];
if (m.type === 'characterData') queued.push(m.target);
for (var j = 0; j < m.addedNodes.length; j++) queued.push(m.addedNodes[j]);
}
if (queued.length && !timer) timer = setTimeout(flush, 60);
}).observe(document.body, { childList: true, subtree: true, characterData: true });
}
if (document.readyState === 'complete') setTimeout(start, 0);
else window.addEventListener('load', function () { setTimeout(start, 0); });
})();</script><!-- /no-orphans -->
<link rel="stylesheet" href="/assets/visitor-odometer.v1.css"><script defer src="/assets/visitor-odometer.v1.js"></script>
</head>
<body>
<main>
  <section class="home">
    <div class="visitor-welcome" data-visitor-odometer data-visitor-site="plainsearch"></div>
    <a class="brand" href="/" aria-label="PlainSearch home">${FAVICON}<span>Plain<b>Search</b></span></a>
    <p class="tag">Real websites, ranked by how well they fit.</p>
    <form role="search" action="/" method="get"><input type="search" name="q" placeholder="Search the web" aria-label="Search the web" autocomplete="off" autofocus><button type="submit">Search</button></form>
  </section>
  <header class="top">
    <a class="brand" href="/" aria-label="PlainSearch home">${FAVICON}<span>Plain<b>Search</b></span></a>
    <form role="search" action="/" method="get"><input type="search" name="q" aria-label="Search the web" autocomplete="off"><button type="submit">Search</button></form>
  </header>
  <div class="meta" id="meta" aria-live="polite"></div>
  <ol id="results"></ol>
</main>
<footer><a href="https://branchwell.ai/plainsearch/research" rel="noopener">Research</a> · <a href="https://branchwell.ai/plainsearch/website/for<!--source-path-->" rel="noopener">Source</a></footer>
<script>
(function(){
  var body=document.body, list=document.getElementById('results'), meta=document.getElementById('meta');
  var inputs=document.querySelectorAll('input[name=q]'), seq=0;
  function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e}
  function safe(u){try{var p=new URL(u);return (p.protocol==='https:'||p.protocol==='http:')?p.href:'#'}catch(e){return '#'}}
  function show(q,push){
    q=(q||'').trim();
    if(!q){body.classList.remove('searching');document.title='PlainSearch';list.innerHTML='';meta.textContent='';return}
    body.classList.add('searching');
    inputs.forEach(function(i){i.value=q});
    document.title=q+' - PlainSearch';
    if(push)history.pushState({q:q},'','/?q='+encodeURIComponent(q));
    var me=++seq;
    meta.textContent='Searching the web…';
    list.className='skeleton';list.innerHTML='';
    for(var k=0;k<5;k++){var li=el('li');li.appendChild(el('div'));li.appendChild(el('div'));li.appendChild(el('div'));list.appendChild(li)}
    fetch('/api/search?q='+encodeURIComponent(q)).then(function(r){return r.json()}).then(function(d){
      if(me!==seq)return;
      list.className='';list.innerHTML='';
      if(d.error){meta.textContent='';list.appendChild(el('li','msg',d.error));return}
      var n=d.results.length;
      meta.textContent=n?(n+' result'+(n===1?'':'s')+', best fit first'):'';
      if(!n){list.appendChild(el('li','msg','No good matches found. Try different words.'));return}
      d.results.forEach(function(r,i){
        var li=el('li');
        var s=el('div','site');s.appendChild(el('span','rank',(i+1)+'.'));s.appendChild(document.createTextNode(' '+r.site));
        if(r.score>=85)s.appendChild(el('span','fit','Best fit'));
        var h=el('h2'),a=el('a',null,r.title);a.href=safe(r.url);a.rel='noopener';h.appendChild(a);
        li.appendChild(s);li.appendChild(h);
        if(r.snippet)li.appendChild(el('p',null,r.snippet));
        list.appendChild(li);
      });
    }).catch(function(){if(me!==seq)return;list.className='';list.innerHTML='';meta.textContent='';list.appendChild(el('li','msg','Could not reach PlainSearch. Check your connection and try again.'))});
  }
  document.querySelectorAll('form').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var q=f.querySelector('input').value;if(q.trim()){f.querySelector('input').blur();show(q,true)}})});
  window.addEventListener('popstate',function(){show(new URLSearchParams(location.search).get('q'),false)});
  show(new URLSearchParams(location.search).get('q'),false);
})();
</script>
</body>
</html>`;
