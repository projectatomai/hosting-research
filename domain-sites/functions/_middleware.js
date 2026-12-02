// One Cloudflare Pages project serves every small domain site: the request's host picks the folder.
// evenharbor.ai/x -> /evenharbor.ai/x. www. is redirected to the bare domain.
// Brand aliases: these domains 301 to their main site.
import { clearwakeFetch } from './clearwake-fetch.js';
import { paywellApi } from './paywell-api.js';
import { tradenookApi } from './tradenook-api.ts';
import { NO_ORPHANS } from './_no-orphans.js';

// Branch previews (<branch>.atom-domain-sites.pages.dev) for sites whose domain isn't attached yet.
const PREVIEWS = { sidestreet: 'sidestreetmakers.com', freeshift: 'freeshift.ai' };

const ALIASES = {
  'inkspring.si': 'inkspring.ai',
  'jotley.si': 'jotley.ai',
  'lumenandgesso.com': 'lumengesso.com',
  'noctvrne.si': 'noctvrne.ai',
  'protomota.ai': 'protomota.com',
};

// Every HTML page gets the no-orphans fix (no single word alone on a last line), whatever generator built it.
function noOrphans(res) {
  const type = res.headers.get('content-type') || '';
  if (!type.includes('text/html') || typeof HTMLRewriter === 'undefined') return res;
  return new HTMLRewriter()
    .on('head', { element(el) { el.append(NO_ORPHANS, { html: true }); } })
    .transform(res);
}

export async function onRequest(ctx) {
  return noOrphans(await route(ctx));
}

async function route({ request, env, next }) {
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
  // Pureloo moved from a whole toilet to a bidet attachment (2026-12-02): old pages point to the new ones.
  if (host === 'pureloo.ai' && /^\/(toilet|installation)\/?$/.test(url.pathname)) {
    url.pathname = url.pathname.startsWith('/toilet') ? '/bidet/' : '/setup/';
    return Response.redirect(url.toString(), 301);
  }
  if (host === 'paywell.company') {
    if (/^\/api\/(rate|vault|app|chain)\//.test(url.pathname)) return paywellApi(request, env, url.pathname);
    if (/^\/r\/[A-Za-z0-9_.-]+\/?$/.test(url.pathname)) url.pathname = '/rate/';
  }
  // Tradenook market API (TypeScript, D1). The market itself is static pages in /tradenook.ai/market/.
  if (host === 'tradenook.ai' && url.pathname.startsWith('/api/')) return tradenookApi(request, env, url);
  // Watch Encyclopedia: pictures and data for its big entries are stored in our media bucket.
  if (host === 'watchencyclopedia.org' && /^\/media\/(five-thousand-years|everything-launched)\/[A-Za-z0-9._\/-]+$/.test(url.pathname) && !url.pathname.includes('..')) {
    if (request.method !== 'GET' && request.method !== 'HEAD') return new Response(null, { status: 405 });
    const up = await fetch('https://media.protomota.com' + url.pathname.slice('/media'.length), { method: request.method, cf: { cacheEverything: true, cacheTtl: 86400 } });
    const headers = new Headers(up.headers);
    headers.set('cache-control', up.ok ? 'public, max-age=86400' : 'no-store');
    return new Response(up.body, { status: up.status, headers });
  }
  if (host.endsWith('.pages.dev') || host === 'localhost') return next();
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
