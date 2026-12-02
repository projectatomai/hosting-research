// One Cloudflare Pages project serves every small domain site: the request's host picks the folder.
// evenharbor.ai/x -> /evenharbor.ai/x. www. is redirected to the bare domain.
// Brand aliases: these domains 301 to their main site.
import { clearwakeFetch } from './clearwake-fetch.js';

const ALIASES = {
  'inkspring.si': 'inkspring.ai',
  'jotley.si': 'jotley.ai',
  'lumenandgesso.com': 'lumengesso.com',
  'noctvrne.si': 'noctvrne.ai',
  'protomota.ai': 'protomota.com',
};

export async function onRequest({ request, env, next }) {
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
  if (host.endsWith('.pages.dev') || host === 'localhost') return next();
  const assetUrl = new URL(url);
  assetUrl.pathname = '/' + host + url.pathname;
  let res = await env.ASSETS.fetch(new Request(assetUrl, request));
  if (res.status === 404) {
    const nf = await env.ASSETS.fetch(new Request(new URL('/' + host + '/404.html', url), request));
    if (nf.ok) return new Response(nf.body, { status: 404, headers: nf.headers });
  }
  return res;
}
