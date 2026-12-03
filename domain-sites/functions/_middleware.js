// One Cloudflare Pages project serves every small domain site: the request's host picks the folder.
// evenharbor.ai/x -> /evenharbor.ai/x. www. is redirected to the bare domain.
// Brand aliases: these domains 301 to their main site.
import { clearwakeFetch } from './clearwake-fetch.js';
import { paywellApi } from './paywell-api.js';
import { tradenookApi } from './tradenook-api.ts';
import { calendarleyApi } from './calendarley-api.js';
import { bookleyApi } from './bookley-api.js';
import { faithwellApi } from './faithwell-api.js';
import { moneyLive } from './money-live.js';
import { NO_ORPHANS } from './_no-orphans.js';

// Branch previews (<branch>.atom-domain-sites.pages.dev) for sites whose domain isn't attached yet.
const PREVIEWS = { sidestreet: 'sidestreetmakers.com', freeshift: 'freeshift.ai',
  // Open tools waiting on their domains (Brad buys them): tillwell.atom-domain-sites.pages.dev and so on.
  tillwell: 'tillwell.ai', stockley: 'stockley.ai', rosterley: 'rosterley.ai', bookley: 'bookley.ai', crewwell: 'crewwell.ai', storewell: 'storewell.ai', mailley: 'mailley.ai', glintwell: 'glintwell.ai', lenswell: 'lenswell.ai', reformwell: 'reformwell.ai', brewwell: 'brewwell.ai', vinewell: 'vinewell.ai', popwell: 'popwell.ai', teawell: 'teawell.ai', crumbwell: 'crumbwell.ai', sipwell: 'sipwell.ai' };

const ALIASES = {
  'inkspring.si': 'inkspring.ai',
  'jotley.si': 'jotley.ai',
  'lumenandgesso.com': 'lumengesso.com',
  'noctvrne.si': 'noctvrne.ai',
  'protomota.ai': 'protomota.com',
  'paywell.company': 'paywell.site', // Paywell moved to paywell.site (Brad, 2026-12-03)
};

// Every site's code lives in its own company account on Branchwell (Brad, 2026-12-02): <company>/website.
// Each page links straight to the file that builds it, through branchwell.ai/<company>/website/for/<path>.
// Kept off Branchwell: Bright Patch Stories, Neverwas TV (Brad); Cyclical, Side Street Makers wait on Brad.
const SOURCE = {
  'brightiris.ai': 'brightiris', 'bucksley.ai': 'bucksley', 'calendarley.ai': 'calendarley', 'carryspan.ai': 'carryspan',
 'chewandrinse.com': 'chewandrinse', 'clearmeadow.ai': 'clearmeadow',
  'clearwake.ai': 'clearwake', 'clothworks.ai': 'clothworks', 'commongrocer.ai': 'commongrocer',
  'commonwakemarine.org': 'commonwakemarine', 'cypressinbloom.com': 'cypressinbloom', 'evenharbor.ai': 'evenharbor',
  'everbuilt.ai': 'everbuilt', 'faithwell.ai': 'faithwell', 'fieldofwhy.ai': 'fieldofwhy', 'freeshift.ai': 'freeshift', 'groundroom.ai': 'groundroom',
  'hellolightwell.com': 'lightwell', 'homeandroad.ai': 'homeandroad', 'homegrove.ai': 'homegrove',
  'jobley.ai': 'jobley', 'kindpaw.ai': 'kindpaw', 'laceless.ai': 'laceless',
  'makeaclip.ai': 'makeaclip', 'moontrace.ai': 'moontrace',
  'paywell.site': 'paywell', 'petgrove.ai': 'petgrove', 'platewell.ai': 'platewell', 'pulsecanvas.ai': 'pulsecanvas',
  'pureloo.ai': 'pureloo', 'rollwell.ai': 'rollwell', 'roofwell.ai': 'roofwell', 'stormwell.ai': 'stormwell', 'glintwell.ai': 'glintwell', 'lenswell.ai': 'lenswell', 'reformwell.ai': 'reformwell', 'brewwell.ai': 'brewwell', 'vinewell.ai': 'vinewell', 'popwell.ai': 'popwell', 'teawell.ai': 'teawell', 'crumbwell.ai': 'crumbwell', 'sipwell.ai': 'sipwell', 'rootwardgardens.ai': 'rootwardgardens',
  'stridewell.ai': 'stridewell', 'sunlaid.com': 'sunlaid', 'swapwell.ai': 'swapwell', 'textley.ai': 'textley',
  'tradenook.ai': 'tradenook', 'vexley.ai': 'vexley', 'voxley.si': 'voxley',
  'watchencyclopedia.org': 'watchencyclopedia',
  'tillwell.ai': 'tillwell', 'rosterley.ai': 'rosterley', 'stockley.ai': 'stockley', 'storewell.ai': 'storewell',
  'bookley.ai': 'bookley', 'crewwell.ai': 'crewwell', 'mailley.ai': 'mailley',
};
// Every footer is just "Research · Source" (Brad, 2026-12-03): no company name, nothing else, cleanly spaced.
const NO_RESEARCH = new Set(['vexley.ai']);
const SRC_CSS = '<style id="bw-src">footer .ft-min{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:8px 14px;width:100%;margin:0;padding:18px 0;font-size:15px;line-height:1.5}footer .ft-min a{color:inherit;text-decoration:underline;text-underline-offset:3px;padding:4px 0}footer .ft-min span{opacity:.55}.bw-src-wrap{margin:0;padding:18px 0;text-align:center}</style>';

// The same non-destructive grayscale treatment used for Branchwell sites. Root filtering
// includes CSS backgrounds, inline SVG and video without changing assets or layout.
const MONOCHROME = '<style id="atom-monochrome">html:root{filter:grayscale(1);accent-color:#767676;scrollbar-color:#aaa #222}html:root::-webkit-scrollbar-thumb{background-color:#aaa}html:root::-webkit-scrollbar-track{background-color:#222}@media(forced-colors:active){html:root{filter:none;accent-color:auto;scrollbar-color:auto}html:root::-webkit-scrollbar-thumb,html:root::-webkit-scrollbar-track{background-color:revert}}</style>';

// Every HTML page gets the no-orphans fix (no single word alone on a last line), whatever generator built it,
// and a footer that is only "Research · Source" (Source = the file on Branchwell that builds the page).
// NO SEO on any site (Brad, 2026-12-02): nothing on our sites tries to optimize for a search engine.
// Backstop for tools/no-seo/strip.py: drop canonical/hreflang links, schema.org JSON-LD, keyword and
// search-console verification tags, and index/follow robots tuning (a plain "noindex" stays: it keeps private pages private).
const SEO_SEL = [
  'link[rel="canonical"]', 'link[hreflang]', 'link[rel="sitemap"]', 'script[type="application/ld+json"]',
  'meta[name="keywords"]', 'meta[name="news_keywords"]', 'meta[name="google-site-verification"]', 'meta[name="msvalidate.01"]',
  'meta[name="yandex-verification"]', 'meta[name="baidu-site-verification"]', 'meta[name="p:domain_verify"]', 'meta[name="naver-site-verification"]',
];
function noSeo(rw) {
  for (const sel of SEO_SEL) rw = rw.on(sel, { element(el) { el.remove(); } });
  return rw.on('meta[name="robots"], meta[name="googlebot"], meta[name="bingbot"]', { element(el) {
    const c = (el.getAttribute('content') || '').toLowerCase();
    if (!c.includes('noindex') || /max-(snippet|image-preview|video-preview)/.test(c)) el.remove();
  } });
}

function finish(res, host, path) {
  const type = res.headers.get('content-type') || '';
  if (!type.includes('text/html') || typeof HTMLRewriter === 'undefined') return res;
  let rw = noSeo(new HTMLRewriter()).on('head', { element(el) { el.append(NO_ORPHANS, { html: true }); } });
  if (host !== 'clearmeadow.ai' && !(host === 'clearwake.ai' && path === '/fetch')) {
    rw = rw.on('head', { element(el) { el.append(MONOCHROME, { html: true }); } });
  }
  const org = SOURCE[host];
  if (org) {
    const href = `https://branchwell.ai/${org}/website/for${path.replace(/[^A-Za-z0-9._~\/-]/g, '')}`;
    const src = `<a href="${href}" rel="noopener">Source</a>`;
    const line = `<nav class="ft-min" aria-label="Footer">${NO_RESEARCH.has(host) ? '' : '<a href="/research/">Research</a><span aria-hidden="true">·</span>'}${src}</nav>`;
    let done = false;
    rw = rw
      .on('head', { element(el) { el.append(SRC_CSS, { html: true }); } })
      .on('footer', { element(el) { if (!done) { done = true; el.setInnerContent(line, { html: true }); } } })
      .on('body', { element(el) { el.onEndTag((end) => { if (!done) { done = true; end.before(`<footer class="bw-src-wrap">${line}</footer>`, { html: true }); } }); } });
  }
  return rw.transform(res);
}

// Our product models and catalogs (/models/, /designer/catalog.json) load into the Home and Garden Designer
// from any of our sites and from the desktop app, so they are readable cross-origin.
const OPEN_DATA = /^\/(models\/[A-Za-z0-9._-]+\.(glb|json|dxf|svg)|designer\/catalog\.json)$/;

export async function onRequest(ctx) {
  const u = new URL(ctx.request.url);
  if (OPEN_DATA.test(u.pathname)) {
    if (ctx.request.method === 'OPTIONS') return new Response(null, { status: 204, headers: { 'access-control-allow-origin': '*', 'access-control-allow-methods': 'GET, HEAD, OPTIONS' } });
    const res = await route(ctx);
    const out = new Response(res.body, res);
    out.headers.set('access-control-allow-origin', '*');
    out.headers.set('cache-control', 'public, max-age=3600');
    return out;
  }
  return finish(await route(ctx), u.hostname.toLowerCase(), u.pathname);
}

async function route({ request, env, next, waitUntil }) {
  const url = new URL(request.url);
  let host = url.hostname.toLowerCase();
  if (host.startsWith('www.')) {
    url.hostname = host.slice(4);
    return Response.redirect(url.toString(), 301);
  }
  if (ALIASES[host]) {
    url.hostname = ALIASES[host];
    return Response.redirect(url.toString(), 301);
  }
  // Clearwake on the web loads pages through clearwake.ai/fetch (filter in Rust, clearwake_fetch.wasm).
  if (url.pathname === '/fetch' && host === 'clearwake.ai') return clearwakeFetch(request);
  if (host.endsWith('.pages.dev') && PREVIEWS[host.split('.')[0]]) host = PREVIEWS[host.split('.')[0]];
  // Local testing: `wrangler pages dev --binding DEV_HOST=tradenook.ai` serves that site on localhost.
  if (host === 'localhost' && env.DEV_HOST) host = env.DEV_HOST;
  // Public compensation pages were retired. Keep old bookmarks useful.
  if (/^\/fair-pay\/?$/.test(url.pathname) && !['clearmeadow.ai', 'cypressinbloom.com'].includes(host)) {
    url.pathname = host === 'paywell.site' ? '/how-it-works/' : '/careers/';
    return Response.redirect(url.toString(), 301);
  }
  // Pureloo moved from a whole toilet to a bidet attachment (2026-12-02): old pages point to the new ones.
  if (host === 'pureloo.ai' && /^\/(toilet|installation)\/?$/.test(url.pathname)) {
    url.pathname = url.pathname.startsWith('/toilet') ? '/bidet/' : '/setup/';
    return Response.redirect(url.toString(), 301);
  }
  // Live money widget (U.S. debt, Bitcoin, dollar buying power) for any of our sites that shows it.
  if (url.pathname === '/api/money-live') return moneyLive(request, url);
  if (host === 'paywell.site') {
    if (/^\/api\/(rate|vault|app|chain)\//.test(url.pathname)) return paywellApi(request, env, url.pathname);
    if (/^\/r\/[A-Za-z0-9_.-]+\/?$/.test(url.pathname)) url.pathname = '/rate/';
  }
  // Tradenook market API (TypeScript, D1). The market itself is static pages in /tradenook.ai/market/.
  if (host === 'tradenook.ai' && url.pathname.startsWith('/api/')) return tradenookApi(request, env, url);
  // Calendarley request inbox: sealed booking requests, read only by the calendar owner (D1 calendarley).
  if (host === 'calendarley.ai' && url.pathname.startsWith('/api/')) return calendarleyApi(request, env, url);
  // Bookley library: public domain books copied into R2 (binding BOOKLEY_R2 = atom-data, under bookley/).
  if (host === 'bookley.ai' && url.pathname.startsWith('/api/')) return bookleyApi(request, env, url, waitUntil);
  // Watch Encyclopedia: pictures and data for its big entries are stored in our media bucket.
  if (host === 'watchencyclopedia.org' && /^\/media\/(five-thousand-years|everything-launched)\/[A-Za-z0-9._\/-]+$/.test(url.pathname) && !url.pathname.includes('..')) {
    if (request.method !== 'GET' && request.method !== 'HEAD') return new Response(null, { status: 405 });
    const up = await fetch('https://media.protomota.com' + url.pathname.slice('/media'.length), { method: request.method, cf: { cacheEverything: true, cacheTtl: 86400 } });
    const headers = new Headers(up.headers);
    headers.set('cache-control', up.ok ? 'public, max-age=86400' : 'no-store');
    return new Response(up.body, { status: up.status, headers });
  }
  // Faithwell never uses the word church (Brad 2026-12-03): the old page moved.
  if (host === 'faithwell.ai' && /^\/your-church\/?$/.test(url.pathname)) { url.pathname = '/your-congregation/'; return Response.redirect(url.toString(), 301); }
  // Faithwell groups: anyone posts, votes rank them, 3 downvotes remove one (D1 binding FAITHWELL_DB).
  if (host === 'faithwell.ai' && (url.pathname.startsWith('/api/groups') || url.pathname.startsWith('/api/bio/'))) return faithwellApi(request, env, url);
  // Faithwell daily sermons: video, audio, posters and captions are stored in our media bucket.
  if (host === 'faithwell.ai' && /^\/media\/sermons\/\d{4}-\d{2}-\d{2}\/[A-Za-z0-9._-]+$/.test(url.pathname)) {
    if (request.method !== 'GET' && request.method !== 'HEAD') return new Response(null, { status: 405 });
    const h = new Headers();
    const range = request.headers.get('range');
    if (range) h.set('range', range);
    const up = await fetch('https://media.protomota.com/faithwell' + url.pathname.slice('/media'.length), { method: request.method, headers: h, cf: { cacheEverything: true, cacheTtl: 86400 } });
    const headers = new Headers(up.headers);
    headers.set('cache-control', up.ok || up.status === 206 ? 'public, max-age=86400' : 'no-store');
    return new Response(up.body, { status: up.status, headers });
  }
  if (host.endsWith('.pages.dev') || host === 'localhost') return next();
  // No sitemaps or llms.txt (they exist only for search engines), and robots.txt never points at one.
  if (/^\/(sitemap[\w-]*\.xml(\.gz)?|llms(-full)?\.txt)$/i.test(url.pathname)) return new Response('Not found', { status: 404, headers: { 'content-type': 'text/plain' } });
  if (url.pathname === '/robots.txt') {
    const r = await env.ASSETS.fetch(new Request(new URL('/' + host + '/robots.txt', url), request));
    const body = r.ok && !(r.headers.get('content-type') || '').includes('html') ? (await r.text()).split('\n').filter((l) => !/^\s*sitemap\s*:/i.test(l)).join('\n') : 'User-agent: *\nAllow: /\n';
    return new Response(body, { headers: { 'content-type': 'text/plain; charset=utf-8' } });
  }
  const assetUrl = new URL(url);
  assetUrl.pathname = '/' + host + url.pathname;
  let res = await env.ASSETS.fetch(new Request(assetUrl, request));
  // Pages adds a trailing slash with a redirect to the internal /<host>/... path; send the visitor's own path instead.
  const location = res.headers.get('location');
  if (res.status >= 300 && res.status < 400 && location && location.startsWith('/' + host + '/')) {
    const headers = new Headers(res.headers);
    headers.set('location', location.slice(host.length + 1));
    return new Response(null, { status: res.status, headers });
  }
  if (res.status === 404) {
    const nf = await env.ASSETS.fetch(new Request(new URL('/' + host + '/404.html', url), request));
    if (nf.ok) return new Response(nf.body, { status: 404, headers: nf.headers });
  }
  return res;
}
