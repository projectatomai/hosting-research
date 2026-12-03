// Calendarley request inbox (calendarley.ai/api/...). Cloudflare Pages Functions + D1 (binding CALENDARLEY_DB, database "calendarley").
// Brad 2026-12-03: Calendarley connects only to itself and our own tools. Booking requests never go out by email:
// the booking page seals each request with the calendar owner's public key (in the booking link) and drops it here.
// Only the owner's browser holds the private key, so we store sealed requests we cannot read.
// The owner proves they own an inbox with a secret key made in their browser; we keep only its hash.
// Schema:
//   inbox(id TEXT PRIMARY KEY, key_hash TEXT, created INTEGER, seen INTEGER)
//   req(id TEXT PRIMARY KEY, inbox TEXT, blob TEXT, status TEXT, note TEXT, created INTEGER, updated INTEGER)
//   limits(k TEXT PRIMARY KEY, day TEXT, n INTEGER)
// Public domain (Unlicense).

const ID = /^[A-Za-z0-9_-]{16,40}$/;
const KEEP_DAYS = 60;
const PER_PERSON_DAY = 20;
const PER_INBOX_DAY = 300;

const json = (data, status = 200) => new Response(JSON.stringify(data), {
  status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
});
async function sha(s) {
  const b = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode('calendarley:v1:' + s)));
  return [...b].map((x) => x.toString(16).padStart(2, '0')).join('');
}
function rid() {
  const b = crypto.getRandomValues(new Uint8Array(16));
  return btoa(String.fromCharCode(...b)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}
async function overLimit(db, key, cap) {
  const day = new Date().toISOString().slice(0, 10);
  const row = await db.prepare('SELECT n, day FROM limits WHERE k = ?').bind(key).first();
  if (row && row.day === day && row.n >= cap) return true;
  if (row && row.day === day) await db.prepare('UPDATE limits SET n = n + 1 WHERE k = ?').bind(key).run();
  else await db.prepare('INSERT INTO limits (k, day, n) VALUES (?, ?, 1) ON CONFLICT(k) DO UPDATE SET day = excluded.day, n = 1').bind(key, day).run();
  return false;
}
async function owner(db, inbox, key) {
  if (!ID.test(inbox || '') || typeof key !== 'string' || key.length < 32 || key.length > 100) return false;
  const row = await db.prepare('SELECT key_hash FROM inbox WHERE id = ?').bind(inbox).first();
  return !!row && row.key_hash === (await sha(key));
}

export async function calendarleyApi(request, env, url) {
  const db = env.CALENDARLEY_DB;
  if (!db) return json({ error: 'The request inbox is not switched on yet.' }, 503);
  const path = url.pathname.replace(/^\/api\//, '');
  const now = Date.now();

  if (request.method === 'GET' && path === 'status') {
    const id = url.searchParams.get('id') || '';
    if (!ID.test(id)) return json({ error: 'bad id' }, 400);
    const row = await db.prepare('SELECT status, note, updated FROM req WHERE id = ?').bind(id).first();
    return row ? json({ status: row.status, note: row.note, updated: row.updated }) : json({ status: 'gone' });
  }
  if (request.method !== 'POST') return json({ error: 'not found' }, 404);
  const len = +(request.headers.get('content-length') || 0);
  if (len > 12000) return json({ error: 'too big' }, 413);
  let b; try { b = await request.json(); } catch { return json({ error: 'bad request' }, 400); }

  if (path === 'inbox') { // make or check an inbox
    if (!ID.test(b.id || '') || typeof b.key !== 'string' || b.key.length < 32 || b.key.length > 100) return json({ error: 'bad inbox' }, 400);
    const row = await db.prepare('SELECT key_hash FROM inbox WHERE id = ?').bind(b.id).first();
    const kh = await sha(b.key);
    if (row) return row.key_hash === kh ? json({ ok: true }) : json({ error: 'taken' }, 409);
    const ip = await sha('ip:' + (request.headers.get('cf-connecting-ip') || ''));
    if (await overLimit(db, 'newinbox:' + ip, 10)) return json({ error: 'Too many new calendars today.' }, 429);
    await db.prepare('INSERT INTO inbox (id, key_hash, created, seen) VALUES (?, ?, ?, ?)').bind(b.id, kh, now, now).run();
    return json({ ok: true, made: true });
  }

  if (path === 'request') { // a visitor drops a sealed request
    if (!ID.test(b.inbox || '') || typeof b.blob !== 'string' || b.blob.length < 40 || b.blob.length > 8000 || !/^[A-Za-z0-9_.-]+$/.test(b.blob)) return json({ error: 'bad request' }, 400);
    if (b.website) return json({ ok: true, id: rid() }); // honeypot
    const box = await db.prepare('SELECT id FROM inbox WHERE id = ?').bind(b.inbox).first();
    if (!box) return json({ error: 'This booking link is no longer open.' }, 404);
    const ip = await sha('ip:' + (request.headers.get('cf-connecting-ip') || ''));
    if (await overLimit(db, 'req:' + ip, PER_PERSON_DAY)) return json({ error: 'Too many requests today. Try again tomorrow.' }, 429);
    if (await overLimit(db, 'box:' + b.inbox, PER_INBOX_DAY)) return json({ error: 'This calendar has too many requests today.' }, 429);
    const id = rid();
    await db.prepare('INSERT INTO req (id, inbox, blob, status, note, created, updated) VALUES (?, ?, ?, ?, ?, ?, ?)').bind(id, b.inbox, b.blob, 'waiting', '', now, now).run();
    return json({ ok: true, id });
  }

  if (!(await owner(db, b.inbox, b.key))) return json({ error: 'not yours' }, 403);

  if (path === 'requests') { // the owner reads their inbox
    await db.batch([
      db.prepare('DELETE FROM req WHERE inbox = ? AND updated < ?').bind(b.inbox, now - KEEP_DAYS * 864e5),
      db.prepare('UPDATE inbox SET seen = ? WHERE id = ?').bind(now, b.inbox),
    ]);
    const { results } = await db.prepare('SELECT id, blob, status, note, created, updated FROM req WHERE inbox = ? ORDER BY created DESC LIMIT 200').bind(b.inbox).all();
    return json({ ok: true, requests: results });
  }
  if (path === 'answer') { // confirm or decline; the visitor sees it on their booking page
    if (!ID.test(b.id || '') || !['confirmed', 'declined'].includes(b.status)) return json({ error: 'bad answer' }, 400);
    const note = String(b.note || '').replace(/[<>]/g, '').slice(0, 200);
    const r = await db.prepare('UPDATE req SET status = ?, note = ?, updated = ? WHERE id = ? AND inbox = ?').bind(b.status, note, now, b.id, b.inbox).run();
    return json({ ok: r.meta.changes > 0 });
  }
  if (path === 'remove') {
    if (!ID.test(b.id || '')) return json({ error: 'bad id' }, 400);
    await db.prepare('DELETE FROM req WHERE id = ? AND inbox = ?').bind(b.id, b.inbox).run();
    return json({ ok: true });
  }
  return json({ error: 'not found' }, 404);
}
