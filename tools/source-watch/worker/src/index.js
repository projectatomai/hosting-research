// Weekly research source monitor (Brad 2026-12-03: source URLs live only in code and are monitored so our
// research stays current; nothing is credited or linked on the sites).
// Each Sunday the cron walks every URL in hosting-research tools/research-gen/sources.json in batches,
// hashes each page's visible text, compares with state.json in R2 and, when the pass ends, writes
// changes.json (changed + unreachable sources) to R2. A Claude Code cloud routine then updates our
// own-words summaries for the changed sources, rebuilds and pushes. Read: GET /changes.json, /status.
const UA = 'Mozilla/5.0 (compatible; research-watch/1.0)';
const json = (o, status = 200) => new Response(JSON.stringify(o, null, 1), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });

async function getJSON(env, key, fallback) {
  const obj = await env.BUCKET.get(key);
  return obj ? obj.json() : fallback;
}
const putJSON = (env, key, value) => env.BUCKET.put(key, JSON.stringify(value), { httpMetadata: { contentType: 'application/json' } });

async function sha(text) {
  const buf = await crypto.subtle.digest('SHA-256', typeof text === 'string' ? new TextEncoder().encode(text) : text);
  return [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('').slice(0, 20);
}

function visibleText(body) {
  return body
    .replace(/<script\b[\s\S]*?<\/script>|<style\b[\s\S]*?<\/style>|<[^>]+>/gi, ' ')
    .replace(/\s+/g, ' ')
    .replace(/\b\d{1,2}:\d{2}(:\d{2})?\b/g, ''); // clocks that change on every load
}

async function check(url) {
  try {
    const r = await fetch(url, { headers: { 'User-Agent': UA }, redirect: 'follow', signal: AbortSignal.timeout(25000) });
    if (!r.ok) return { status: r.status, hash: null };
    const type = r.headers.get('content-type') || '';
    const buf = (await r.arrayBuffer()).slice(0, 3_000_000);
    if (type.includes('html') || type.includes('text')) return { status: r.status, hash: await sha(visibleText(new TextDecoder('utf-8', { fatal: false }).decode(buf))) };
    return { status: r.status, hash: await sha(buf) };
  } catch (e) {
    return { status: 0, hash: null };
  }
}

function weekOf(d = new Date()) {
  const s = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate() - d.getUTCDay()));
  return s.toISOString().slice(0, 10); // the Sunday that starts this week
}

async function step(env, { force = false } = {}) {
  const week = weekOf();
  let run = await getJSON(env, 'run.json', null);
  if (!run || run.week !== week || force) {
    if (run && run.week === week && run.done && !force) return { skipped: 'already done this week', run };
    const src = await (await fetch(env.SOURCES_URL, { headers: { 'User-Agent': UA } })).json();
    const jobs = {};
    for (const [domain, rows] of Object.entries(src))
      for (const r of rows) if (r.url && r.url.startsWith('http')) (jobs[r.url] ||= []).push([domain, r.title]);
    run = { week, started: new Date().toISOString(), urls: Object.keys(jobs), used_on: jobs, cursor: 0, changed: [], dead: [], done: false };
  }
  if (run.done) return { skipped: 'already done this week', week };
  const state = await getJSON(env, 'state.json', {});
  const batch = run.urls.slice(run.cursor, run.cursor + Number(env.BATCH || 250));
  const today = new Date().toISOString().slice(0, 10);
  for (let i = 0; i < batch.length; i += 25) {
    const part = batch.slice(i, i + 25);
    const results = await Promise.all(part.map(check));
    part.forEach((url, k) => {
      const { status, hash } = results[k];
      const old = state[url] || {};
      if (!hash) { run.dead.push({ url, status, used_on: run.used_on[url] }); return; }
      if (old.hash && old.hash !== hash) run.changed.push({ url, used_on: run.used_on[url], last_seen: old.seen });
      state[url] = { hash, seen: today };
    });
  }
  run.cursor += batch.length;
  run.last_step = new Date().toISOString();
  await putJSON(env, 'state.json', state);
  if (run.cursor >= run.urls.length) {
    run.done = true;
    run.finished = new Date().toISOString();
    const changes = { checked: run.urls.length, date: today, week, changed: run.changed, dead: run.dead };
    await putJSON(env, 'changes.json', changes);
    await putJSON(env, `history/${week}.json`, changes);
  }
  const { urls, used_on, ...light } = run;
  await putJSON(env, 'run.json', run);
  return { ...light, changed: run.changed.length, dead: run.dead.length, total: urls.length };
}

export default {
  async scheduled(event, env, ctx) {
    await step(env);
  },
  async fetch(req, env) {
    const { pathname } = new URL(req.url);
    if (pathname === '/changes.json') {
      const obj = await env.BUCKET.get('changes.json');
      return obj ? new Response(obj.body, { headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } }) : json({ error: 'no run yet' }, 404);
    }
    if (pathname === '/run' && req.method === 'POST') {
      // Advance this week's pass by one batch. Safe to call: public pages only, at most once a minute.
      const run = await getJSON(env, 'run.json', null);
      if (run && run.last_step && Date.now() - Date.parse(run.last_step) < 60000) return json({ skipped: 'too soon' }, 429);
      return json(await step(env));
    }
    if (pathname === '/status') {
      const run = await getJSON(env, 'run.json', null);
      if (!run) return json({ status: 'no run yet' });
      return json({ week: run.week, started: run.started, finished: run.finished || null, done: run.done, checked: run.cursor, total: run.urls.length, changed: run.changed.length, dead: run.dead.length });
    }
    return new Response('atom-source-watch: GET /status or /changes.json\n', { headers: { 'content-type': 'text/plain' } });
  },
};
