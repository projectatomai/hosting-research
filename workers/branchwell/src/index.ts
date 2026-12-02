// Branchwell: open Git hosting. Clone, pull and push over HTTPS; BioLock sign-in; commits and branches
// are kept or removed by votes. One Worker, one D1 database, one Durable Object per repository.
import type { Env } from './env';
import { page, esc, ago, sizeText, markdown, diffHtml, SITE, SECURITY } from './html';
import { handleAuth, currentAccount, canVote, pusherFromBasic, RESERVED, sha256, randomId, type Account } from './auth';
import { featuresApi, featureVote, WIDGET_JS } from './features';
import { ODOMETER_CSS, ODOMETER_JS, APP_JS } from './static';
import * as C from './content';
import { isText } from './repo';

export { RepoDO } from './repo';

// Every repository lives under an owner: a company account (org) or a person, as owner/project.
const OWNER_RE = /^[a-z0-9](?:[a-z0-9-]{0,38}[a-z0-9])?$/;
const PROJ_RE = /^[a-z0-9][a-z0-9._-]{0,62}$/;
const FULL_RE = /^[a-z0-9](?:[a-z0-9-]{0,38}[a-z0-9])?\/[a-z0-9][a-z0-9._-]{0,62}$/;
const VIEWS = new Set(['tree', 'blob', 'raw', 'commits', 'commit', 'branches', 'for']);
const GIT_RE = /^\/([a-z0-9][a-z0-9-]{0,39})\/([a-z0-9][a-z0-9._-]{0,62}?)(?:\.git)?\/(info\/refs|git-upload-pack|git-receive-pack)$/;
const OLD_GIT_RE = /^\/([a-z0-9][a-z0-9._-]{0,62}?)(?:\.git)?\/(info\/refs|git-upload-pack|git-receive-pack)$/;
const json = (b: unknown, s = 200, h: Record<string, string> = {}) => new Response(JSON.stringify(b), { status: s, headers: { 'content-type': 'application/json', 'cache-control': 'no-store', ...h } });
// do_name is the storage key. Older repos keep the flat name they were first pushed under.
const stub = (env: Env, doName: string) => env.REPO.get(env.REPO.idFromName(doName.toLowerCase()));
type RepoRow = { name: string; owner: string; do_name: string; description: string; created_by: string; created_at: number; updated_at: number };
type Org = { handle: string; name: string; domain: string | null; about: string | null; created_at: number };
const asset = (body: string, type: string) => new Response(body, { headers: { 'content-type': type, 'cache-control': 'public, max-age=3600', 'access-control-allow-origin': '*' } });
const APP = ['/assets/app.js'];

async function repoRow(env: Env, name: string) {
  return env.DB.prepare('SELECT name, owner, COALESCE(do_name, name) AS do_name, description, created_by, created_at, updated_at FROM repos WHERE name = ?').bind(name.toLowerCase()).first<RepoRow>();
}
const orgRow = (env: Env, handle: string) => env.DB.prepare('SELECT handle, name, domain, about, created_at FROM orgs WHERE handle = ?').bind(handle.toLowerCase()).first<Org>();
async function myOrgs(env: Env, me: Account) {
  return (await env.DB.prepare('SELECT o.handle, o.name, o.domain, o.about, o.created_at FROM org_members m JOIN orgs o ON o.handle = m.org WHERE m.account_id = ? ORDER BY o.name').bind(me.id).all<Org>()).results;
}
async function canCreateUnder(env: Env, owner: string, by: Account) {
  if (owner === by.handle.toLowerCase()) return true;
  return !!(await env.DB.prepare('SELECT 1 AS x FROM org_members WHERE org = ? AND account_id = ?').bind(owner, by.id).first('x'));
}
async function createRepo(env: Env, owner: string, project: string, description: string, by: Account): Promise<string | null> {
  owner = owner.toLowerCase(); project = project.toLowerCase().replace(/\.git$/, '');
  if (!PROJ_RE.test(project) || VIEWS.has(project)) return 'Use 1 to 63 lowercase letters, numbers, dots, dashes or underscores.';
  if (!(await canCreateUnder(env, owner, by))) return `You can start projects under your own name, or under a company you belong to. ${owner} isn't one of those.`;
  const name = owner + '/' + project;
  if (await repoRow(env, name)) return 'That name is taken.';
  if (owner === by.handle.toLowerCase()) {
    const n = await env.DB.prepare('SELECT COUNT(*) AS n FROM repos WHERE created_by = ? AND owner = ? AND created_at > ?').bind(by.handle, owner, Date.now() - 864e5).first<number>('n');
    if ((n || 0) >= 5) return 'You can make 5 projects a day. Try again tomorrow.';
  }
  await env.DB.prepare('INSERT INTO repos (name, owner, do_name, description, created_by, created_at) VALUES (?, ?, ?, ?, ?, ?)').bind(name, owner, name, description.slice(0, 300), by.handle, Date.now()).run();
  await stub(env, name).init(name);
  return null;
}

export default {
  async fetch(req: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    const url = new URL(req.url);
    if (url.hostname === 'www.branchwell.ai') return Response.redirect(SITE + url.pathname + url.search, 301);
    const path = decodeURIComponent(url.pathname);
    try {
      // ---------- Git over HTTPS ----------
      const g = url.pathname.match(GIT_RE);
      if (g) return await git(req, env, ctx, g[1] + '/' + g[2], g[3], url);
      const og = url.pathname.match(OLD_GIT_RE);
      if (og) {
        // Old one-part addresses (branchwell.ai/sunlaid.git) now live at the company's research project.
        const to = await repoRow(env, og[1].toLowerCase() + '/research');
        if (to) return Response.redirect(`${SITE}/${to.name}.git/${og[2]}${url.search}`, 301);
        return new Response(`Repositories now live under an owner, like https://branchwell.ai/sunlaid/research.git\n`, { status: 404, headers: { 'content-type': 'text/plain' } });
      }

      // ---------- assets and APIs ----------
      if (path === '/assets/app.js') return asset(APP_JS, 'text/javascript; charset=utf-8');
      if (path === '/assets/visitor-odometer.v1.js') return asset(ODOMETER_JS, 'text/javascript; charset=utf-8');
      if (path === '/assets/visitor-odometer.v1.css') return asset(ODOMETER_CSS, 'text/css; charset=utf-8');
      if (path === '/widget/features.v1.js') return asset(WIDGET_JS, 'text/javascript; charset=utf-8');
      if (path === '/robots.txt') return new Response(`User-agent: *\nAllow: /\nDisallow: /api/\nSitemap: ${SITE}/sitemap.xml\n`, { headers: { 'content-type': 'text/plain' } });
      if (path === '/sitemap.xml') return sitemap(env);
      if (path === '/llms.txt') return new Response(LLMS, { headers: { 'content-type': 'text/plain; charset=utf-8' } });
      if (path === '/favicon.ico' || path === '/favicon.svg') return new Response(null, { status: 404 });
      if (path.startsWith('/api/auth/')) return await handleAuth(req, env, path.slice(10));
      if (path === '/api/features') return await featuresApi(req, env, url);
      if (path === '/api/feature-vote' && req.method === 'POST') return await featureVote(req, env);
      if (path === '/api/vote' && req.method === 'POST') return await vote(req, env);
      if (path === '/api/repos' && req.method === 'POST') return await apiCreateRepo(req, env);
      if (path === '/api/repos' && req.method === 'GET') return await apiListRepos(env, url);
      if (path === '/api/companies' && req.method === 'GET') return await apiCompanies(env);
      if (path === '/api/keys/request' && req.method === 'POST') return await keyRequest(req, env);
      if (path === '/api/keys/approve' && req.method === 'POST') return await keyApprove(req, env);
      if (path === '/api/keys/poll' && req.method === 'POST') return await keyPoll(req, env);
      if (path === '/api/request') {
        if (!env.CAREERS) return json({ ok: false, error: 'Unavailable' }, 503);
        return await env.CAREERS.fetch(new Request('https://careers-intake/api/request', req));
      }
      if (path.startsWith('/api/')) return json({ error: 'Not found' }, 404);

      // ---------- pages ----------
      const me = await currentAccount(req, env);
      const P = (title: string, body: string, extra: Partial<Parameters<typeof page>[0]> = {}) => page({ title, body, path: url.pathname, me, scripts: APP, ...extra });
      switch (path.replace(/\/$/, '') || '/') {
        case '/': {
          const repos = await env.DB.prepare('SELECT COUNT(*) AS n FROM repos').first<number>('n');
          const companies = await env.DB.prepare('SELECT COUNT(*) AS n FROM orgs').first<number>('n');
          return P('Branchwell: open Git hosting where votes decide', C.home({ repos: repos || 0, companies: companies || 0 }), {
            head: '<link rel="stylesheet" href="/assets/visitor-odometer.v1.css"><script src="/assets/visitor-odometer.v1.js" defer></script>' + ORG_LD,
            description: 'Branchwell hosts open Git repositories. Anyone can pull, anyone signed in can push straight to a branch, and 3 votes keep or remove each commit.' });
        }
        case '/how-to-pull': return P('How to pull', C.howToPull, { current: '/how-to-pull', description: 'Clone and pull any Branchwell repository with plain Git. No account needed.' });
        case '/how-to-contribute': return P('How to contribute', C.howToContribute, { current: '/how-to-contribute', description: 'Sign in with BioLock, make a push key and push straight to a branch. No pull requests.' });
        case '/rules': return P('How votes work', C.rules, { current: '/rules', description: '3 votes down removes a commit or branch. 3 votes up keeps it for good. Everything else stays.' });
        case '/features': return P('New features, voted in', C.features, { current: '/features', description: 'Add a New badge with thumbs up and down to any app. 3 up keeps a feature, 3 down switches it off.' });
        case '/careers': return P('Careers', C.careers, { current: '/careers', description: 'Careers at Branchwell. Send us a short request to work with us.' });
        case '/privacy': return P('Privacy', C.privacy, { description: 'What Branchwell keeps and what it never does.' });
        case '/source': return Response.redirect(SITE + '/branchwell/source', 302);
        case '/repos': return reposPage(env, P);
        case '/companies': return companiesPage(env, P);
        case '/research': return researchPage(env, P);
        case '/signin': return P('Sign in', signinBody(me), { noindex: true });
        case '/approve-key': return approveKeyPage(env, url, me, P);
        case '/add-device': return P('Add this device', `<section class="hero" style="grid-template-columns:1fr"><div class="prose"><span class="eyebrow">BioLock</span><h1 class="sm">Add this device</h1>
<p class="lede">Use this device's fingerprint or face reader to sign in to your Branchwell account from now on.</p>
<p><button class="btn" id="add-device" type="button">Add this device</button></p><p id="add-msg" role="status" aria-live="polite"></p>
<p class="small muted">The link works once and only for 10 minutes. If it has expired, make a new one on a device where you are signed in.</p></div></section>`, { noindex: true });
        case '/account': return me ? accountPage(env, me, P) : Response.redirect(SITE + '/signin?back=/account', 302);
        case '/new': return P('New project', newRepoBody(me, me ? await myOrgs(env, me) : []), { noindex: true });
        case '/feature-vote': return featureVotePage(env, url, me, P);
      }

      // ---------- repository pages ----------
      const o = url.pathname.match(/^\/([a-z0-9][a-z0-9-]{0,39})\/?$/);
      if (o && !RESERVED.has(o[1])) {
        const r = await ownerPage(env, o[1], me, P);
        if (r) return r;
      }
      const m = url.pathname.match(/^\/([a-z0-9][a-z0-9-]{0,39})\/([a-z0-9][a-z0-9._-]{0,62}?)(?:\.git)?(?:\/(tree|blob|raw|commits|commit|branches|for)(?:\/(.*))?)?\/?$/);
      if (m && !RESERVED.has(m[1])) {
        const row = await repoRow(env, m[1] + '/' + m[2]);
        if (row) return await repoPage(env, req, url, me, row, m[3] || '', m[4] ? decodeURIComponent(m[4]) : '', P);
      }
      return page({ title: 'Not found', path: url.pathname, me, noindex: true, body: '<section class="hero" style="grid-template-columns:1fr"><div class="prose"><h1 class="sm">We couldn\'t find that page</h1><p class="lede">It may have moved, or a vote may have removed it.</p><p class="btns"><a class="btn" href="/">Home</a><a class="btn ghost" href="/repos">All repositories</a></p></div></section>' }).then404();
    } catch (e) {
      console.error(e);
      return new Response('Something went wrong on our side. Please try again.', { status: 500 });
    }
  },
};

declare global { interface Response { then404(): Response } }
Response.prototype.then404 = function (this: Response) { return new Response(this.body, { status: 404, headers: this.headers }); };

// ---------------- Git ----------------
async function git(req: Request, env: Env, ctx: ExecutionContext, name: string, op: string, url: URL): Promise<Response> {
  name = name.toLowerCase();
  const service = op === 'info/refs' ? url.searchParams.get('service') : op;
  const write = service === 'git-receive-pack';
  let pusher: Account | null = null;
  if (write) {
    pusher = await pusherFromBasic(req, env);
    if (!pusher) return new Response('Sign in at https://branchwell.ai/account and make a push key. Use your Branchwell name as the username and the push key as the password.\n', {
      status: 401, headers: { 'www-authenticate': 'Basic realm="Branchwell"', 'content-type': 'text/plain' } });
  }
  let row = await repoRow(env, name);
  if (!row) {
    if (!write || !pusher) return new Response(`Repository ${name} not found on Branchwell.\n`, { status: 404, headers: { 'content-type': 'text/plain' } });
    const [owner, project] = name.split('/');
    const err = await createRepo(env, owner, project, '', pusher);
    if (err) return new Response(err + '\n', { status: 403, headers: { 'content-type': 'text/plain' } });
    row = await repoRow(env, name);
  }
  if (!row) return new Response('Not found\n', { status: 404 });
  const target = new URL('https://repo/' + (op === 'info/refs' ? 'info/refs' : op) + url.search);
  const headers = new Headers({ 'content-type': req.headers.get('content-type') || '' });
  headers.set('x-repo', row.name);
  if (pusher) headers.set('x-pusher', JSON.stringify({ id: pusher.id, handle: pusher.handle }));
  let body: BodyInit | null = null;
  if (req.method === 'POST') {
    let buf = new Uint8Array(await req.arrayBuffer());
    if ((req.headers.get('content-encoding') || '').includes('gzip')) buf = new Uint8Array(await new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
    body = buf;
  }
  const res = await stub(env, row.do_name).fetch(new Request(target, { method: req.method, headers, body }));
  if (write && req.method === 'POST') ctx.waitUntil(env.DB.prepare('UPDATE repos SET updated_at = ? WHERE name = ?').bind(Date.now(), name).run());
  return res;
}

// ---------------- APIs ----------------
async function vote(req: Request, env: Env): Promise<Response> {
  if (req.headers.get('origin') !== new URL(req.url).origin) return json({ error: 'Bad origin.' }, 403);
  const me = await currentAccount(req, env);
  if (!me) return json({ error: 'Sign in with BioLock to vote.' }, 401);
  const b = await req.json<{ repo: string; kind: string; target: string; value: number }>().catch(() => null);
  if (!b || !FULL_RE.test(b.repo || '') || (b.kind !== 'commit' && b.kind !== 'branch') || !b.target) return json({ error: 'Bad vote.' }, 400);
  const row = await repoRow(env, b.repo);
  if (!row) return json({ error: 'No such repository.' }, 404);
  const r = await stub(env, row.do_name).vote(b.kind, String(b.target).slice(0, 120), { id: me.id, handle: me.handle, canVote: canVote(me) }, Number(b.value) || 0);
  return json(r);
}
// ---------------- API for apps (OpenTalon and others) ----------------
const cors = { 'access-control-allow-origin': '*' };
async function apiListRepos(env: Env, url: URL): Promise<Response> {
  const owner = (url.searchParams.get('owner') || '').toLowerCase();
  const q = owner ? env.DB.prepare('SELECT name, owner, description, created_at, updated_at FROM repos WHERE owner = ? ORDER BY name').bind(owner)
    : env.DB.prepare('SELECT name, owner, description, created_at, updated_at FROM repos ORDER BY name LIMIT 5000');
  const rows = (await q.all<{ name: string; owner: string; description: string; created_at: number; updated_at: number }>()).results;
  return json({ repos: rows.map((r) => ({ ...r, clone_url: `${SITE}/${r.name}.git`, web_url: `${SITE}/${r.name}` })) }, 200, cors);
}
async function apiCompanies(env: Env): Promise<Response> {
  const rows = (await env.DB.prepare('SELECT handle, name, domain FROM orgs ORDER BY name COLLATE NOCASE').all<{ handle: string; name: string; domain: string }>()).results;
  return json({ companies: rows.map((o) => ({ ...o, web_url: `${SITE}/${o.handle}` })) }, 200, cors);
}
// Desktop apps get a push key without a browser session: the app asks, the person approves on a signed-in
// device (BioLock), and the app picks up a new push key once. Requests last 10 minutes.
const CODE_CHARS = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
async function keyRequest(req: Request, env: Env): Promise<Response> {
  const b = await req.json<{ name?: string }>().catch(() => ({} as { name?: string }));
  const name = String(b.name || 'App').replace(/[^\w .()-]/g, '').slice(0, 60) || 'App';
  const ip = await sha256((req.headers.get('cf-connecting-ip') || '') + (env.IP_SALT || ''));
  const n = await env.DB.prepare('SELECT COUNT(*) AS n FROM key_requests WHERE ip_hash = ? AND created_at > ?').bind(ip, Date.now() - 3600_000).first<number>('n');
  if ((n || 0) >= 20) return json({ error: 'Too many requests. Try again in an hour.' }, 429);
  const requestId = randomId(32);
  const r = crypto.getRandomValues(new Uint8Array(8));
  const code = Array.from(r, (x) => CODE_CHARS[x % CODE_CHARS.length]).join('').replace(/^(.{4})/, '$1-');
  await env.DB.prepare('DELETE FROM key_requests WHERE expires_at < ?').bind(Date.now() - 3600_000).run();
  await env.DB.prepare('INSERT INTO key_requests (id, code, name, status, ip_hash, created_at, expires_at) VALUES (?, ?, ?, ?, ?, ?, ?)')
    .bind(await sha256(requestId), code, name, 'pending', ip, Date.now(), Date.now() + 600_000).run();
  return json({ request_id: requestId, code, approve_url: `${SITE}/approve-key?code=${code}`, expires_in: 600, interval: 3 });
}
async function keyApprove(req: Request, env: Env): Promise<Response> {
  if (req.headers.get('origin') !== new URL(req.url).origin) return json({ error: 'Bad origin.' }, 403);
  const me = await currentAccount(req, env);
  if (!me) return json({ error: 'Sign in with BioLock first.' }, 401);
  const b = await req.json<{ code?: string; deny?: boolean }>().catch(() => ({} as { code?: string; deny?: boolean }));
  const r = await env.DB.prepare("UPDATE key_requests SET status = ?, account_id = ? WHERE code = ? AND status = 'pending' AND expires_at > ?")
    .bind(b.deny ? 'denied' : 'approved', me.id, String(b.code || '').toUpperCase(), Date.now()).run();
  if ((r.meta.changes || 0) !== 1) return json({ error: 'That code has expired or was already used.' }, 400);
  return json({ ok: true });
}
async function keyPoll(req: Request, env: Env): Promise<Response> {
  const b = await req.json<{ request_id?: string }>().catch(() => ({} as { request_id?: string }));
  const id = await sha256(String(b.request_id || ''));
  const row = await env.DB.prepare('SELECT name, status, account_id, expires_at FROM key_requests WHERE id = ?').bind(id).first<{ name: string; status: string; account_id: string; expires_at: number }>();
  if (!row) return json({ status: 'unknown' }, 404);
  if (row.status === 'denied') return json({ status: 'denied' });
  if (row.status === 'done') return json({ status: 'done' });
  if (row.status === 'pending') return json({ status: Date.now() > row.expires_at ? 'expired' : 'pending' });
  // Approved: make the key now, hand it over once.
  const claimed = await env.DB.prepare("UPDATE key_requests SET status = 'done' WHERE id = ? AND status = 'approved'").bind(id).run();
  if ((claimed.meta.changes || 0) !== 1) return json({ status: 'done' });
  const acct = await env.DB.prepare('SELECT handle FROM accounts WHERE id = ?').bind(row.account_id).first<string>('handle');
  const key = 'bw_push_' + randomId(24).replace(/[-_]/g, 'x');
  await env.DB.prepare('INSERT INTO push_keys (id, account_id, name, hash, created_at) VALUES (?, ?, ?, ?, ?)').bind(randomId(9), row.account_id, row.name, await sha256(key), Date.now()).run();
  return json({ status: 'approved', username: acct, key });
}
async function approveKeyPage(env: Env, url: URL, me: Account | null, P: PFn) {
  const code = (url.searchParams.get('code') || '').toUpperCase().replace(/[^A-Z0-9-]/g, '').slice(0, 9);
  const back = encodeURIComponent('/approve-key?code=' + code);
  const row = code ? await env.DB.prepare('SELECT name, status, expires_at FROM key_requests WHERE code = ?').bind(code).first<{ name: string; status: string; expires_at: number }>() : null;
  const live = row && row.status === 'pending' && row.expires_at > Date.now();
  const body = !me ? `<p class="lede">Sign in with BioLock to approve this.</p><p><a class="btn" href="/signin?back=${back}">Sign in</a></p>`
    : !live ? '<p class="lede">That code has expired or was already used. Ask the app for a new one.</p>'
    : `<p class="lede"><b>${esc(row!.name)}</b> is asking for a push key for your account <b>${esc(me.handle)}</b>, so it can pull and push your projects here.</p>
<p>Check the app shows the same code: <code style="font-size:22px">${esc(code)}</code></p>
<p class="btns"><button class="btn" type="button" data-key-approve="${esc(code)}">Approve</button><button class="btn ghost" type="button" data-key-deny="${esc(code)}">Deny</button></p><p id="ka-msg" role="status" aria-live="polite"></p>
<p class="small muted">You can remove the key any time on your account page.</p>`;
  return P('Approve an app', `<section class="hero" style="grid-template-columns:1fr"><div class="prose"><span class="eyebrow">Push key</span><h1 class="sm">Approve an app</h1>${body}</div></section>`, { noindex: true });
}

async function apiCreateRepo(req: Request, env: Env): Promise<Response> {
  if (req.headers.get('origin') !== new URL(req.url).origin) return json({ error: 'Bad origin.' }, 403);
  const me = await currentAccount(req, env);
  if (!me) return json({ error: 'Sign in first.' }, 401);
  const b = await req.json<{ owner: string; name: string; description: string }>().catch(() => ({ owner: '', name: '', description: '' }));
  const owner = String(b.owner || me.handle).toLowerCase(), project = String(b.name || '').toLowerCase();
  if (!OWNER_RE.test(owner)) return json({ error: 'Pick who owns it.' }, 400);
  const err = await createRepo(env, owner, project, String(b.description || ''), me);
  if (err) return json({ error: err }, 400);
  return json({ ok: true, name: owner + '/' + project });
}

// ---------------- pages ----------------
type PFn = (title: string, body: string, extra?: Record<string, unknown>) => Response;

async function reposPage(env: Env, P: PFn) {
  const rows = (await env.DB.prepare('SELECT name, description, created_by, created_at, updated_at FROM repos ORDER BY COALESCE(updated_at, created_at) DESC LIMIT 1000').all<{ name: string; description: string; created_by: string; created_at: number; updated_at: number }>()).results;
  const list = rows.length ? `<table class="list"><thead><tr><th>Repository</th><th class="hide">About</th><th class="r">Updated</th></tr></thead><tbody>${rows.map((r) =>
    `<tr><td><a href="/${esc(r.name)}">${esc(r.name)}</a></td><td class="m hide">${esc(r.description || '')}</td><td class="r m">${ago(r.updated_at || r.created_at)}</td></tr>`).join('')}</tbody></table>` : '<p class="muted">No repositories yet.</p>';
  return P('Repositories', `<section class="hero" style="grid-template-columns:1fr;padding-bottom:20px"><div><span class="eyebrow">Repositories</span><h1 class="sm">Everything here is open</h1>
<p class="lede">Pull any of these with plain Git. Sign in to push, vote, or start your own.</p><div class="btns"><a class="btn" href="/new">New project</a><a class="btn ghost" href="/companies">Companies</a></div></div></section>${list}`, { current: '/repos', description: 'Every repository on Branchwell. All public, all open to pull.' });
}

function signinBody(me: Account | null) {
  if (me) return `<section class="hero" style="grid-template-columns:1fr"><div class="prose"><h1 class="sm">You're signed in as ${esc(me.handle)}</h1><p class="btns"><a class="btn" href="/account">Your account</a></p></div></section>`;
  return `<section class="hero" style="grid-template-columns:1fr"><div class="grid2">
<div class="prose"><span class="eyebrow">Sign in</span><h1 class="sm">BioLock only</h1>
<p class="lede">Sign in with BioLock: the fingerprint or face reader on this device. No passwords, no email, no codes.</p>
<p><button class="btn" id="signin" type="button">Sign in with BioLock</button></p><p id="signin-msg" role="status" aria-live="polite"></p></div>
<div class="card"><h2 style="font-size:26px">New here?</h2><p>Pick a public name, then use your fingerprint or face to lock it to this device.</p>
<form id="signup" class="stack" style="margin-top:14px"><label for="handle">Your name on Branchwell</label>
<input id="handle" name="handle" required minlength="3" maxlength="30" pattern="[a-z0-9][a-z0-9-]{1,28}[a-z0-9]" autocomplete="username webauthn" autocapitalize="none" spellcheck="false" placeholder="for example river-maple">
<span class="small muted">3 to 30 lowercase letters, numbers or dashes.</span>
<button class="btn" type="submit">Make my account</button><p id="signup-msg" role="status" aria-live="polite"></p></form></div>
</div></section>`;
}

async function accountPage(env: Env, me: Account, P: PFn) {
  const keys = (await env.DB.prepare('SELECT id, name, created_at, last_used FROM push_keys WHERE account_id = ? ORDER BY created_at DESC').bind(me.id).all<{ id: string; name: string; created_at: number; last_used: number }>()).results;
  const orgs = await myOrgs(env, me);
  const pks = (await env.DB.prepare('SELECT created_at, last_used FROM passkeys WHERE account_id = ? ORDER BY created_at').bind(me.id).all<{ created_at: number; last_used: number }>()).results;
  const wait = canVote(me) ? '<p class="muted">You can vote.</p>' : `<p class="muted">You can vote from ${new Date(me.created_at + 864e5).toUTCString().slice(0, 22)} UTC. New accounts wait a day so votes stay fair.</p>`;
  return P('Your account', `<section class="hero" style="grid-template-columns:1fr;padding-bottom:12px"><div><span class="eyebrow">Your account</span><h1 class="sm">${esc(me.handle)}</h1>${wait}</div></section>
<div class="grid2"><div>
<h2 style="font-size:28px">Push keys</h2><p class="muted">Git can't use BioLock, so make a push key for each computer. Use your name as the username and the key as the password.</p>
<form id="make-key" class="stack"><label for="keyname">Name this key</label><input id="keyname" name="keyname" maxlength="60" value="My computer"><button class="btn" type="submit">Make a push key</button><p id="key-msg" role="status" aria-live="polite"></p></form>
<div id="new-key" class="card" hidden style="margin:12px 0"><p><b>Username:</b> <code id="new-key-user"></code></p><p><b>Push key:</b></p><div class="copy"><code id="new-key-value"></code><button class="btn sm" type="button" data-copy="new-key-value">Copy</button></div></div>
${keys.length ? `<table class="list" style="margin-top:14px"><tbody>${keys.map((k) => `<tr><td>${esc(k.name)}<br><span class="small muted">made ${ago(k.created_at)}${k.last_used ? ', used ' + ago(k.last_used) : ', not used yet'}</span></td><td class="r"><button class="btn ghost sm" type="button" data-del-key="${esc(k.id)}">Remove</button></td></tr>`).join('')}</tbody></table>` : ''}
</div><div>
<h2 style="font-size:28px">Your devices</h2><p class="muted">BioLock is on ${pks.length} device${pks.length === 1 ? '' : 's'} for this account. To add another phone or computer, make a one-time link here and open it there.</p>
<p><button class="btn ghost" id="make-link" type="button">Make a one-time link</button></p><p id="link-msg" role="status" aria-live="polite"></p>
<div id="link-box" class="card" hidden style="margin:10px 0"><div class="copy"><code id="link-value"></code><button class="btn sm" type="button" data-copy="link-value">Copy</button></div></div>
${orgs.length ? `<h2 style="font-size:28px;margin-top:30px">Your companies</h2><p>${orgs.map((o) => `<a href="/${esc(o.handle)}">${esc(o.name)}</a>`).join(' · ')}</p>` : ''}
<h2 style="font-size:28px;margin-top:30px">Get started</h2><pre><code>git clone https://branchwell.ai/sunlaid/research.git</code></pre>
<p><a href="/how-to-contribute">How to contribute</a> · <a href="/new">New repository</a></p>
<p><button class="btn ghost sm" id="signout" type="button">Sign out</button></p></div></div>`, { noindex: true });
}

function newRepoBody(me: Account | null, orgs: Org[]) {
  if (!me) return `<section class="hero" style="grid-template-columns:1fr"><div class="prose"><h1 class="sm">Start a project</h1><p class="lede">Sign in with BioLock first.</p><p class="btns"><a class="btn" href="/signin?back=/new">Sign in</a></p></div></section>`;
  return `<section class="hero" style="grid-template-columns:1fr"><div class="prose"><span class="eyebrow">New project</span><h1 class="sm">Start a project</h1>
<p class="lede">Every project is public. Anyone can pull it and anyone signed in can push to it.</p>
<form id="new-repo" class="stack"><label for="owner">Owner</label><select id="owner" name="owner" style="font:inherit;border-radius:999px;padding:12px 16px;border:1.5px solid var(--line);background:var(--card);color:var(--fg)"><option value="${esc(me.handle)}">${esc(me.handle)} (you)</option>${orgs.map((o) => `<option value="${esc(o.handle)}">${esc(o.name)}</option>`).join('')}</select>
<label for="repo">Name</label><input id="repo" name="repo" required maxlength="63" pattern="[a-z0-9][a-z0-9._-]{0,62}" autocapitalize="none" spellcheck="false" placeholder="my-project">
<label for="description">What it's for (optional)</label><input id="description" name="description" maxlength="300">
<button class="btn" type="submit">Make it</button><p id="repo-msg" role="status" aria-live="polite"></p></form>
<p class="muted">Or just push to a new name: <code>git push https://branchwell.ai/${esc(me.handle)}/my-project.git main</code></p></div></section>`;
}

async function featureVotePage(env: Env, url: URL, me: Account | null, P: PFn) {
  const app = (url.searchParams.get('app') || '').toLowerCase(), feature = (url.searchParams.get('feature') || '').toLowerCase();
  const f = await env.DB.prepare('SELECT status, up, down FROM features WHERE app = ? AND feature = ?').bind(app, feature).first<{ status: string; up: number; down: number }>();
  if (!f) return P('Feature vote', '<section class="hero" style="grid-template-columns:1fr"><div class="prose"><h1 class="xs">We couldn\'t find that feature</h1></div></section>', { noindex: true });
  const back = encodeURIComponent(url.pathname + url.search);
  const v = url.searchParams.get('v') === 'down' ? -1 : 1;
  const body = !me ? `<p class="lede">Sign in with BioLock to vote.</p><p><a class="btn" href="/signin?back=${back}">Sign in</a></p>`
    : f.status !== 'new' ? `<p class="lede">${f.status === 'kept' ? 'This feature already got 3 thumbs up. It stays for good.' : 'This feature got 3 thumbs down and is switched off.'}</p>`
    : `<p class="lede">3 thumbs up keeps it for good. 3 thumbs down switches it off.</p><p class="btns">
<button class="btn${v > 0 ? '' : ' ghost'}" type="button" data-fvote="1" data-app="${esc(app)}" data-feature="${esc(feature)}">&#128077; Keep it (${f.up})</button>
<button class="btn${v < 0 ? '' : ' ghost'}" type="button" data-fvote="-1" data-app="${esc(app)}" data-feature="${esc(feature)}">&#128078; Remove it (${f.down})</button></p><p id="fv-msg" role="status" aria-live="polite"></p>`;
  return P('Vote on a new feature', `<section class="hero" style="grid-template-columns:1fr;padding-top:0"><div class="prose"><span class="eyebrow">New feature</span><h1 class="xs">${esc(feature.replace(/[-_.]/g, ' '))}</h1><p class="muted">in ${esc(app)}</p>${body}</div></section>`, { noindex: true });
}

// ---------------- owners and companies ----------------
type ProjRow = { name: string; description: string; updated_at: number; created_at: number };
const projTable = (rows: ProjRow[], showOwner = false) => rows.length ? `<table class="list"><tbody>${rows.map((r) =>
  `<tr><td><a href="/${esc(r.name)}">${esc(showOwner ? r.name : r.name.split('/')[1])}</a>${r.description ? `<br><span class="small muted">${esc(r.description)}</span>` : ''}</td><td class="r m">${ago(r.updated_at || r.created_at)}</td></tr>`).join('')}</tbody></table>` : '<p class="muted">No projects yet.</p>';

async function ownerPage(env: Env, handle: string, me: Account | null, P: PFn): Promise<Response | null> {
  const org = await orgRow(env, handle);
  const person = org ? null : await env.DB.prepare('SELECT handle, created_at FROM accounts WHERE handle = ?').bind(handle).first<{ handle: string; created_at: number }>();
  if (!org && !person) return null;
  const rows = (await env.DB.prepare('SELECT name, description, updated_at, created_at FROM repos WHERE owner = ? ORDER BY name').bind(handle).all<ProjRow>()).results;
  const member = !!(me && (await canCreateUnder(env, handle, me)));
  const title = org ? org.name : handle;
  const site = org?.domain ? `<p class="small"><a href="https://${esc(org.domain)}" rel="noopener">${esc(org.domain)}</a></p>` : '';
  return P(title, `<section class="hero" style="grid-template-columns:1fr;padding-bottom:20px"><div><span class="eyebrow">${org ? 'Company' : 'Person'}</span><h1 class="sm">${esc(title)}</h1>
${org?.about ? `<p class="lede">${esc(org.about)}</p>` : ''}${site}<p class="small muted">${rows.length} project${rows.length === 1 ? '' : 's'}. Every one is public: pull it with plain Git, push to it once you sign in.</p>
${member ? '<div class="btns"><a class="btn" href="/new">New project</a></div>' : ''}</div></section>
<h2 style="font-size:28px">Projects</h2>${projTable(rows)}`, { description: org ? `${org.name} on Branchwell: every project, open to pull and to push.` : `${handle} on Branchwell.` });
}

async function companiesPage(env: Env, P: PFn) {
  const orgs = (await env.DB.prepare('SELECT o.handle, o.name, o.domain, o.about, (SELECT COUNT(*) FROM repos r WHERE r.owner = o.handle) AS n FROM orgs o ORDER BY o.name COLLATE NOCASE').all<Org & { n: number }>()).results;
  const cards = orgs.map((o) => `<a class="card" href="/${esc(o.handle)}" style="text-decoration:none;color:inherit;display:block"><h3 style="font-size:20px;margin:0 0 4px">${esc(o.name)}</h3><p class="small muted" style="margin:0">${o.domain ? esc(o.domain) + ' · ' : ''}${o.n} project${o.n === 1 ? '' : 's'}</p></a>`).join('');
  return P('Companies', `<section class="hero" style="grid-template-columns:1fr;padding-bottom:20px"><div><span class="eyebrow">Companies</span><h1 class="sm">Every company, in the open</h1>
<p class="lede">Each company has its own account here, and its projects live inside it. Everything is public: pull any project, or sign in and push.</p></div></section>
<div class="cards" style="grid-template-columns:repeat(auto-fill,minmax(220px,1fr))">${cards}</div>`, { current: '/companies', description: 'Every company on Branchwell, each with its own account and open projects.' });
}

async function researchPage(env: Env, P: PFn) {
  const rows = (await env.DB.prepare("SELECT r.name, o.name AS org, o.domain, r.updated_at, r.created_at FROM repos r JOIN orgs o ON o.handle = r.owner WHERE r.name LIKE '%/research' ORDER BY o.name COLLATE NOCASE").all<{ name: string; org: string; domain: string; updated_at: number; created_at: number }>()).results;
  const list = `<table class="list"><thead><tr><th>Company</th><th>Clone</th></tr></thead><tbody>${rows.map((r) => `<tr><td><a href="/${esc(r.name)}">${esc(r.org)}</a>${r.domain ? `<br><span class="small muted">${esc(r.domain)}</span>` : ''}</td><td class="m"><code style="word-break:break-all">git clone https://branchwell.ai/${esc(r.name)}.git</code></td></tr>`).join('')}</tbody></table>`;
  return P('Research', `<section class="hero" style="grid-template-columns:1fr;padding-bottom:20px"><div><span class="eyebrow">Research</span><h1 class="sm">Every company's research</h1>
<p class="lede">Each company keeps its research in its own project: the full plan behind it, and every public source summarized in plain words with a link to the original. It is all public domain. Pull it, read it, add to it.</p></div></section>${list}`,
    { current: '/research', description: 'The research behind every company on Branchwell, one open project each. Public domain.' });
}

// ---------------- repository views ----------------
const voteBox = (repo: string, kind: string, target: string, up: number, down: number, mine?: number) =>
  `<div class="votes" data-repo="${esc(repo)}" data-kind="${kind}" data-target="${esc(target)}"><button type="button" data-vote="1" aria-pressed="${mine === 1}" aria-label="Vote up">&#128077; <span>${up}</span></button><button type="button" data-vote="-1" aria-pressed="${mine === -1}" aria-label="Vote down">&#128078; <span>${down}</span></button></div>`;
const statusTag = (s?: string) => s ? `<span class="tag ${esc(s)}">${s === 'system' ? 'removal' : esc(s)}</span>` : '';
const MIME: Record<string, string> = { png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', gif: 'image/gif', webp: 'image/webp', avif: 'image/avif', pdf: 'application/pdf', json: 'application/json; charset=utf-8', mp4: 'video/mp4', webm: 'video/webm', mp3: 'audio/mpeg', zip: 'application/zip' };

async function repoPage(env: Env, req: Request, url: URL, me: Account | null, row: RepoRow, view: string, rest: string, P: PFn): Promise<Response> {
  const s = stub(env, row.do_name);
  const ov = await s.overview();
  const branchNames = (ov.branches as { name: string; status: string }[]).filter((b) => b.status !== 'removed').map((b) => b.name);
  // Split "<ref>/<path>" where ref may contain slashes.
  const split = (x: string) => {
    const parts = x.split('/').filter((p, i) => p || i === 0);
    for (let i = parts.length; i > 0; i--) { const ref = parts.slice(0, i).join('/'); if (branchNames.includes(ref)) return { ref, path: parts.slice(i).join('/') }; }
    return { ref: parts[0] || ov.defaultBranch, path: parts.slice(1).join('/') };
  };
  const R = esc(row.name);
  const tabs = (cur: string, ref: string) => `<div class="tabs"><a href="/${R}/tree/${esc(ref)}"${cur === 'files' ? ' aria-current="page"' : ''}>Files</a><a href="/${R}/commits/${esc(ref)}"${cur === 'commits' ? ' aria-current="page"' : ''}>Commits</a><a href="/${R}/branches"${cur === 'branches' ? ' aria-current="page"' : ''}>Branches (${branchNames.length})</a></div>`;
  const branchPicker = (ref: string, kind: string) => branchNames.length > 1 ? `<form method="get" onsubmit="location.href='/${R}/${kind}/'+this.b.value;return false" style="display:inline-flex;gap:6px"><label class="small muted" for="b">Branch</label><select id="b" name="b" onchange="this.form.onsubmit()" style="font:inherit;border-radius:999px;padding:6px 12px;border:1.5px solid var(--line);background:var(--card);color:var(--fg)">${branchNames.map((b) => `<option${b === ref ? ' selected' : ''}>${esc(b)}</option>`).join('')}</select></form>` : `<span class="tag">${esc(ref)}</span>`;
  const ownerName = row.name.split('/')[0];
  const org = await orgRow(env, ownerName);
  const head = (title: string) => `<p class="crumbs"><a href="/${esc(ownerName)}">${esc(org?.name || ownerName)}</a> / <a href="/${R}">${esc(row.name.split('/')[1])}</a>${title}</p>`;
  const cloneBox = `<div class="copy"><code id="clone">git clone https://branchwell.ai/${R}.git</code><button class="btn sm" type="button" data-copy="clone">Copy</button></div>`;

  if (ov.empty) {
    return P(row.name, `<section class="hero" style="grid-template-columns:1fr"><div class="prose">${head('')}<span class="eyebrow">Project</span><h1 class="sm">${esc(row.name.split('/')[1])}</h1><p class="lede">${esc(row.description || 'This repository is empty. Push the first commit.')}</p>
<pre><code>git clone https://branchwell.ai/${R}.git
cd ${esc(row.name.split('/')[1])}
echo "# ${R}" &gt; README.md
git add README.md
git commit -m "First commit"
git push -u origin main</code></pre><p><a href="/how-to-contribute">How to contribute</a></p></div></section>`);
  }

  if (view === 'for') {
    // /owner/project/for/<page path>: sites link here from every page. We find the file that builds that
    // page (path, path/index.html, path.html, also under a <domain>/ folder) and open it, or the repo itself.
    const ref = ov.defaultBranch;
    const page = rest.replace(/^\/+|\/+$/g, '').replace(/\.\.+/g, '');
    const org = await orgRow(env, row.name.split('/')[0]);
    const bases = ['', ...(org?.domain ? [org.domain + '/', 'domain-sites/' + org.domain + '/', 'public/', 'site/'] : ['public/', 'site/'])];
    const names = page ? [page + '/index.html', page + '.html', page + '/index.htm', page] : ['index.html', 'README.md'];
    for (const b of bases) for (const n of names) {
      const t = await s.listTree(ref, b + n);
      if (t && t.kind === 'blob') return Response.redirect(`${SITE}/${row.name}/blob/${ref}/${b + n}`, 302);
      if (t && n === page && page) return Response.redirect(`${SITE}/${row.name}/tree/${ref}/${b + n}`, 302);
    }
    return Response.redirect(`${SITE}/${row.name}`, 302);
  }

  if (view === '' || view === 'tree') {
    const { ref, path } = view === '' ? { ref: ov.defaultBranch, path: '' } : split(rest);
    const t = await s.listTree(ref, path);
    if (!t) return P('Not found', `${head('')}<p>That folder isn't on <b>${esc(ref)}</b>. It may have been removed by a vote.</p>`, { noindex: true }).then404();
    if (t.kind === 'blob') return Response.redirect(`${SITE}/${row.name}/blob/${ref}/${path}`, 302);
    const crumbs = path.split('/').filter(Boolean).map((p, i, a) => ` / <a href="/${R}/tree/${esc(ref)}/${esc(a.slice(0, i + 1).join('/'))}">${esc(p)}</a>`).join('');
    const rows = t.entries.map((e) => `<tr><td>${e.dir ? '&#128193;' : '&#128196;'} <a href="/${R}/${e.dir ? 'tree' : 'blob'}/${esc(ref)}/${esc((path ? path + '/' : '') + e.name)}">${esc(e.name)}</a></td><td class="r m">${e.dir ? '' : sizeText(e.size)}</td></tr>`).join('');
    const readme = t.entries.find((e) => !e.dir && /^readme(\.md|\.markdown|\.txt)?$/i.test(e.name));
    let readmeHtml = '';
    if (readme) {
      const b = await s.readBlob(ref, (path ? path + '/' : '') + readme.name);
      if (b && isText(b.data)) {
        const dir = path ? path + '/' : '';
        const text = new TextDecoder().decode(b.data);
        readmeHtml = `<div class="md" style="margin-top:22px">${/\.txt$/i.test(readme.name) ? `<pre>${esc(text)}</pre>` : markdown(text, `/${row.name}/blob/${ref}/${dir}`, `/${row.name}/raw/${ref}/${dir}`)}</div>`;
      }
    }
    const top = view === '' ? `<section style="padding:8px 0 22px"><span class="eyebrow"><a href="/${esc(ownerName)}" style="color:inherit">${esc(org?.name || ownerName)}</a> project</span><h1 class="sm" style="margin-bottom:8px">${esc(row.name.split('/')[1])}</h1>${row.description ? `<p class="lede" style="margin-bottom:16px">${esc(row.description)}</p>` : ''}${cloneBox}
<p class="small muted" style="margin-top:10px">${(ov.commits as { n: number }).n || 0} commit${(ov.commits as { n: number }).n === 1 ? '' : 's'} pushed here · ${(ov.commits as { open: number }).open || 0} open to votes · ${(ov.commits as { removed: number }).removed || 0} removed by votes${ov.updatedAt ? ' · updated ' + ago(ov.updatedAt) : ''}</p></section>` : head(crumbs);
    const last = t.last ? `<p class="small muted">Latest: <a href="/${R}/commit/${t.last.sha}">${esc(t.last.subject)}</a> by ${esc(t.last.author)}, ${ago(t.last.time * 1000)}</p>` : '';
    const extra = view === '' && row.name === 'branchwell/research' ? C.research() : '';
    return P(view === '' ? row.name : `${path || ref} · ${row.name}`, `${top}<div class="bar">${tabs('files', ref)}${branchPicker(ref, 'tree')}</div>${last}<table class="list"><tbody>${rows}</tbody></table>${readmeHtml}${extra}`,
      { description: row.description || `The ${row.name} repository on Branchwell. Open to pull and to push.`, noindex: view !== '' });
  }

  if (view === 'blob' || view === 'raw') {
    const { ref, path } = split(rest);
    const b = await s.readBlob(ref, path);
    if (!b) return P('Not found', `${head('')}<p>That file isn't on <b>${esc(ref)}</b>. It may have been removed by a vote.</p>`, { noindex: true }).then404();
    const ext = (path.split('.').pop() || '').toLowerCase();
    if (view === 'raw') {
      const type = MIME[ext] || (isText(b.data) ? 'text/plain; charset=utf-8' : 'application/octet-stream');
      return new Response(b.data, { headers: { 'content-type': type, 'cache-control': 'public, max-age=300', 'content-security-policy': 'sandbox', 'x-content-type-options': 'nosniff', etag: `"${b.sha}"` } });
    }
    const crumbs = path.split('/').map((p, i, a) => i === a.length - 1 ? ` / <b>${esc(p)}</b>` : ` / <a href="/${R}/tree/${esc(ref)}/${esc(a.slice(0, i + 1).join('/'))}">${esc(p)}</a>`).join('');
    const raw = `/${R}/raw/${esc(ref)}/${esc(path)}`;
    let content: string;
    if (/^(png|jpe?g|gif|webp|avif)$/.test(ext)) content = `<div class="md" style="padding:20px"><img src="${raw}" alt="${esc(path)}"></div>`;
    else if (!isText(b.data)) content = `<p class="muted">This file isn't text (${sizeText(b.data.length)}). <a href="${raw}">Download it</a>.</p>`;
    else {
      const text = new TextDecoder().decode(b.data);
      const dir = path.includes('/') ? path.slice(0, path.lastIndexOf('/') + 1) : '';
      if (/^(md|markdown)$/.test(ext) && url.searchParams.get('plain') === null) content = `<p class="small"><a href="?plain">Show the source</a></p><div class="md">${markdown(text, `/${row.name}/blob/${ref}/${dir}`, `/${row.name}/raw/${ref}/${dir}`)}</div>`;
      else { const lines = text.replace(/\n$/, '').split('\n'); content = `<div class="src"><table>${lines.slice(0, 20000).map((l, i) => `<tr><td class="n">${i + 1}</td><td>${esc(l) || ' '}</td></tr>`).join('')}</table></div>`; }
    }
    return P(`${path} · ${row.name}`, `${head(crumbs)}<div class="bar">${tabs('files', ref)}<span><a class="btn ghost sm" href="${raw}">Raw</a> <span class="small muted">${sizeText(b.data.length)} on ${esc(ref)}</span></span></div>${content}`, { noindex: true });
  }

  if (view === 'commits') {
    const { ref } = split(rest || ov.defaultBranch);
    const pageN = Math.max(0, parseInt(url.searchParams.get('page') || '0', 10) || 0);
    const lg = (await s.log(ref, pageN * 30, 30)) as { commits: unknown[]; more: boolean } | null;
    if (!lg) return P('Not found', `${head('')}<p>There's no branch called <b>${esc(ref)}</b>. It may have been removed by a vote.</p>`, { noindex: true }).then404();
    type CRow = { sha: string; subject: string; author: string; time: number; meta: { status: string; up: number; down: number; pusher: string; pushed_at: number; note: string } | null };
    const commits = lg.commits as unknown as CRow[];
    const mine: Record<string, number> = me ? await s.myVotes(me.id, 'commit', commits.filter((c) => c.meta?.status === 'new').map((c) => c.sha)) : {};
    const rows = commits.map((c) => {
      const m = c.meta;
      const who = m && m.pusher && m.pusher !== 'branchwell' ? `pushed by ${esc(m.pusher)}` : esc(c.author);
      const v = m && m.status === 'new' ? voteBox(row.name, 'commit', c.sha, m.up, m.down, mine[c.sha]) : m && (m.status === 'kept' || m.status === 'removed') ? `<span class="small muted">&#128077; ${m.up} &#128078; ${m.down}</span>` : '';
      return `<tr><td><a href="/${R}/commit/${c.sha}">${esc(c.subject || '(no message)')}</a> ${statusTag(m?.status)}<br><span class="small muted"><code>${c.sha.slice(0, 8)}</code> ${who}, ${ago(c.time * 1000)}</span></td><td class="r">${v}</td></tr>`;
    }).join('');
    const nav = `<p class="btns">${pageN > 0 ? `<a class="btn ghost sm" href="?page=${pageN - 1}">Newer</a>` : ''}${lg.more ? `<a class="btn ghost sm" href="?page=${pageN + 1}">Older</a>` : ''}</p>`;
    return P(`Commits on ${ref} · ${row.name}`, `${head(' / commits')}<div class="bar">${tabs('commits', ref)}${branchPicker(ref, 'commits')}</div>
<p class="small muted">New commits are open to votes. 3 down takes one back out; 3 up keeps it for good. <a href="/rules">How votes work</a></p><p id="vote-msg" role="status" aria-live="polite"></p>
<table class="list"><tbody>${rows}</tbody></table>${nav}`, { noindex: true });
  }

  if (view === 'commit') {
    const info = await s.commitInfo(rest);
    if (!info) return P('Not found', `${head('')}<p>We couldn't find that commit.</p>`, { noindex: true }).then404();
    const m = info.meta as { status: string; up: number; down: number; pusher: string; pushed_at: number; note: string; branch: string } | null;
    const mine = me && m?.status === 'new' ? (await s.myVotes(me.id, 'commit', [info.sha]))[info.sha] : undefined;
    const voters = (info.voters as { handle: string; value: number }[]);
    const c = info.commit;
    const msgBody = c.message.split('\n').slice(1).join('\n').trim();
    const diffs = (info.diffs as { path: string; status: string; before: string | null; after: string | null }[]).map((d) =>
      `<div class="file"><h3>${esc(d.path)} <span class="tag">${d.status}</span></h3>${d.before === null || d.after === null ? '<p class="muted small">Not a text file.</p>' : diffHtml(d.before, d.after)}</div>`).join('');
    const more = info.files.length > info.diffs.length ? `<p class="muted">${info.files.length - info.diffs.length} more files changed.</p>` : '';
    const noteLine = m?.status === 'removed' ? `<div class="notice">This commit was voted down and taken back out of <b>${esc(m.branch)}</b>: ${esc(m.note || '')}.</div>`
      : m?.status === 'system' ? `<div class="notice">Branchwell made this commit to take <a href="/${R}/commit/${esc(m.note)}">${esc((m.note || '').slice(0, 8))}</a> back out after 3 votes down.</div>` : '';
    return P(`${c.message.split('\n')[0]} · ${row.name}`, `${head(` / <a href="/${R}/commits/${esc(m?.branch || ov.defaultBranch)}">commits</a> / <code>${info.sha.slice(0, 8)}</code>`)}
<h1 class="xs">${esc(c.message.split('\n')[0] || '(no message)')} ${statusTag(m?.status)}</h1>${msgBody ? `<pre style="white-space:pre-wrap">${esc(msgBody)}</pre>` : ''}
<p class="small muted">${m && m.pusher !== 'branchwell' ? `Pushed by <b>${esc(m.pusher)}</b> to ${esc(m.branch)} ${ago(m.pushed_at)} · ` : ''}written by ${esc(c.author.replace(/\s*<.*$/, ''))} · <code>${info.sha}</code>${c.parents.length ? ` · parent <a href="/${R}/commit/${c.parents[0]}"><code>${c.parents[0].slice(0, 8)}</code></a>` : ''}</p>
${noteLine}${m?.status === 'new' ? `<div style="margin:14px 0">${voteBox(row.name, 'commit', info.sha, m.up, m.down, mine)} <span class="vote-msg small muted" role="status" aria-live="polite"></span></div>` : ''}
${voters.length ? `<p class="small muted">Votes: ${voters.map((v) => `${esc(v.handle)} ${v.value > 0 ? '&#128077;' : '&#128078;'}`).join(', ')}</p>` : ''}
<h2 style="font-size:24px;margin-top:24px">${info.files.length} file${info.files.length === 1 ? '' : 's'} changed</h2>${diffs}${more}
<p><a class="btn ghost sm" href="/${R}/tree/${info.sha}">Browse files at this commit</a></p>`, { noindex: true });
  }

  if (view === 'branches') {
    type BRow = { name: string; status: string; up: number; down: number; created_by: string; created_at: number; removed_at: number; last_sha: string };
    const all = ov.branches as unknown as BRow[];
    const mine: Record<string, number> = me ? await s.myVotes(me.id, 'branch', all.filter((b) => b.status === 'new').map((b) => b.name)) : {};
    const rows = all.map((b) => `<tr><td>${b.status === 'removed' ? `<s>${esc(b.name)}</s>` : `<a href="/${R}/tree/${esc(b.name)}">${esc(b.name)}</a>`} ${b.name === ov.defaultBranch ? '<span class="tag">main branch</span>' : statusTag(b.status)}<br>
<span class="small muted">opened by ${esc(b.created_by || 'unknown')} ${ago(b.created_at)}${b.removed_at ? ', removed ' + ago(b.removed_at) : ''}</span></td>
<td class="r">${b.status === 'new' && b.name !== ov.defaultBranch ? voteBox(row.name, 'branch', b.name, b.up, b.down, mine[b.name]) : b.status === 'removed' || b.name === ov.defaultBranch ? '' : `<span class="small muted">&#128077; ${b.up} &#128078; ${b.down}</span>`}</td></tr>`).join('');
    return P(`Branches · ${row.name}`, `${head(' / branches')}<div class="bar">${tabs('branches', ov.defaultBranch)}</div>
<p class="small muted">Anyone can open a branch: <code>git push origin HEAD:your-idea</code>. 3 votes down removes a branch; 3 up keeps it. The main branch always stays.</p><p id="vote-msg" role="status" aria-live="polite"></p>
<table class="list"><tbody>${rows}</tbody></table>`, { noindex: true });
  }
  return new Response('Not found', { status: 404 });
}

async function sitemap(env: Env) {
  const rows = (await env.DB.prepare('SELECT name FROM repos ORDER BY name LIMIT 5000').all<{ name: string }>()).results;
  const orgs = (await env.DB.prepare('SELECT handle FROM orgs ORDER BY handle').all<{ handle: string }>()).results;
  const urls = ['/', '/companies', '/research', '/repos', '/how-to-pull', '/how-to-contribute', '/rules', '/features', '/careers', '/privacy', ...orgs.map((o) => '/' + o.handle), ...rows.map((r) => '/' + r.name)];
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls.map((u) => `<url><loc>${SITE}${u}</loc></url>`).join('')}</urlset>`, { headers: { 'content-type': 'application/xml' } });
}

const ORG_LD = `<script type="application/ld+json">${JSON.stringify({ '@context': 'https://schema.org', '@type': 'Organization', name: 'Branchwell', url: SITE, description: 'Open Git hosting where anyone can pull, anyone signed in can push, and votes decide what stays.' })}</script>`;
const LLMS = `# Branchwell

> Open Git hosting. Anyone can pull. Anyone signed in (BioLock only: fingerprint or face on your own device) can push straight to a branch. No pull requests, no reviews. 3 votes down removes a commit or branch; 3 votes up keeps it for good.

- Clone: git clone https://branchwell.ai/<owner>/<project>.git
- Companies (each has its own account and projects): ${SITE}/companies
- Research, one project per company (public domain sources): ${SITE}/research
- How to pull: ${SITE}/how-to-pull
- How to contribute: ${SITE}/how-to-contribute
- How votes work: ${SITE}/rules
- New-feature votes for apps: ${SITE}/features
- Source code: ${SITE}/branchwell/source
`;
void SECURITY;
