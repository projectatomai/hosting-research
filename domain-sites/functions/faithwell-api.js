// Faithwell groups API (faithwell.ai/api/groups). Cloudflare Pages Functions + D1 (binding FAITHWELL_DB).
// Brad 2026-12-03: anyone can post a group, it goes up at once (no checks, no approvals). Upvotes move it up,
// downvotes move it down, and 3 downvotes remove it.
// Voting needs a BioLock unlock (faithwell-bio.ts): one vote per group per person. That is the only use of BioLock.
// Abuse protection:
// a daily cap on new posts and votes per person, no links/emails/phone numbers in posts, size limits, a honeypot.
// We store no IP addresses, only salted hashes. Schema: see tools/sites-gen/faithwell.py (GROUPS_SQL).

import { bioPerson, faithwellBio } from './faithwell-bio.ts';

const DOWN_LIMIT = 3;
const POSTS_PER_DAY = 3;
const VOTES_PER_DAY = 60;
const MAX = { name: 80, area: 80, place: 140, meets: 100, about: 500 };
const LINKY = /(https?:|www\.|\.(com|net|org|ai|io|co|xyz|ru|info|biz|app|link|ly)\b|@[a-z0-9-]+\.|\b\d{3}[\s.-]?\d{3}[\s.-]?\d{4}\b|<[^>]*>)/i;

const json = (data, status = 200) => new Response(JSON.stringify(data), {
  status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
});

async function hash(s) {
  const b = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode('faithwell:v1:' + s)));
  return [...b].map((x) => x.toString(16).padStart(2, '0')).join('').slice(0, 40);
}

async function overLimit(db, key, cap) {
  const day = new Date().toISOString().slice(0, 10);
  const row = await db.prepare('SELECT n, day FROM limits WHERE k = ?').bind(key).first();
  if (row && row.day === day && row.n >= cap) return true;
  if (row && row.day === day) await db.prepare('UPDATE limits SET n = n + 1 WHERE k = ?').bind(key).run();
  else await db.prepare('INSERT OR REPLACE INTO limits (k, n, day) VALUES (?, 1, ?)').bind(key, day).run();
  return false;
}

const clean = (v, n) => String(v || '').replace(/[\u0000-\u001f\u007f]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, n);

export async function faithwellApi(request, env, url) {
  const db = env.FAITHWELL_DB;
  if (!db) return json({ error: 'Groups are not available right now.' }, 503);
  const ip = request.headers.get('cf-connecting-ip') || '';
  const person = await hash('ip:' + ip);
  if (url.pathname.startsWith('/api/bio/')) return faithwellBio(request, db, url);

  if (url.pathname === '/api/groups' && request.method === 'GET') {
    const { results } = await db.prepare(
      `SELECT id, name, area, place, meets, about, up, down, created FROM groups WHERE down < ?
       ORDER BY (up - down) DESC, created DESC LIMIT 500`).bind(DOWN_LIMIT).all();
    return json({ groups: results });
  }

  if (url.pathname === '/api/groups' && request.method === 'POST') {
    let b;
    try { b = await request.json(); } catch { return json({ error: 'Please fill in the form.' }, 400); }
    if (b.website) return json({ ok: true }); // honeypot
    const g = {};
    for (const k of Object.keys(MAX)) g[k] = clean(b[k], MAX[k]);
    if (!g.name || !g.area || !g.place || !g.meets) return json({ error: 'Please add a name, town, place and when you meet.' }, 400);
    if (Object.values(g).some((v) => LINKY.test(v))) return json({ error: 'Please leave out links, emails and phone numbers. Just say where and when you meet.' }, 400);
    if (await overLimit(db, 'post:' + person, POSTS_PER_DAY)) return json({ error: 'You can add up to 3 groups a day. Please try again tomorrow.' }, 429);
    const id = crypto.randomUUID().replace(/-/g, '').slice(0, 16);
    await db.prepare('INSERT INTO groups (id, name, area, place, meets, about, created, poster) VALUES (?, ?, ?, ?, ?, ?, ?, ?)')
      .bind(id, g.name, g.area, g.place, g.meets, g.about, Date.now(), person).run();
    return json({ ok: true, id });
  }

  const m = url.pathname.match(/^\/api\/groups\/([a-f0-9]{16})\/vote$/);
  if (m && request.method === 'POST') {
    let b;
    try { b = await request.json(); } catch { b = {}; }
    const dir = b.dir === 1 ? 1 : b.dir === -1 ? -1 : 0;
    if (!dir) return json({ error: 'Bad vote.' }, 400);
    const pid = await bioPerson(request, db);
    if (!pid) return json({ error: 'Unlock with BioLock to vote.', unlock: true }, 401);
    const voter = await hash('bio:' + pid);
    const group = await db.prepare('SELECT id, up, down FROM groups WHERE id = ? AND down < ?').bind(m[1], DOWN_LIMIT).first();
    if (!group) return json({ error: 'That group is no longer listed.' }, 404);
    const seen = await db.prepare('SELECT 1 FROM votes WHERE group_id = ? AND voter = ?').bind(m[1], voter).first();
    if (seen) return json({ error: 'You already voted on this group.' }, 409);
    if (await overLimit(db, 'vote:' + person, VOTES_PER_DAY)) return json({ error: 'That’s enough votes for today. Thank you!' }, 429);
    const now = Date.now();
    await db.batch([
      db.prepare('INSERT INTO votes (group_id, voter, dir, created) VALUES (?, ?, ?, ?)').bind(m[1], voter, dir, now),
      db.prepare(dir > 0 ? 'UPDATE groups SET up = up + 1 WHERE id = ?' : 'UPDATE groups SET down = down + 1 WHERE id = ?').bind(m[1]),
    ]);
    return json({ ok: true, up: group.up + (dir > 0 ? 1 : 0), down: group.down + (dir < 0 ? 1 : 0), removed: group.down + (dir < 0 ? 1 : 0) >= DOWN_LIMIT });
  }

  return json({ error: 'Not found' }, 404);
}
