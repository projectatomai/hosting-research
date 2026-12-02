// Table: counts(site TEXT, path TEXT, n INTEGER, PRIMARY KEY(site, path))
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
const clean = (p) => {
  p = String(p || '/').split('?')[0].split('#')[0].slice(0, 200);
  if (!p.startsWith('/')) p = '/' + p;
  return p.replace(/\/index\.html$/, '/');
};
export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    const site = url.hostname.replace(/^www\./, '').toLowerCase();
    if (req.method === 'GET') {
      const path = clean(url.searchParams.get('path'));
      const row = await env.DB.prepare('SELECT n FROM counts WHERE site=? AND path=?').bind(site, path).first();
      return json({ site, path, count: row ? row.n : 0 });
    }
    if (req.method === 'POST') {
      const origin = req.headers.get('origin');
      if (origin && new URL(origin).hostname.replace(/^www\./, '') !== site) return json({ error: 'origin' }, 403);
      let body = {};
      try { body = await req.json(); } catch {}
      const path = clean(body.path);
      const row = await env.DB.prepare('INSERT INTO counts (site, path, n) VALUES (?, ?, 1) ON CONFLICT(site, path) DO UPDATE SET n = n + 1 RETURNING n').bind(site, path).first();
      return json({ site, path, count: row.n });
    }
    return json({ error: 'method' }, 405);
  },
};
