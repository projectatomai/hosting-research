// Bookley library API (bookley.ai/api/...). Cloudflare Pages Functions + R2 (binding BOOKLEY_R2 = bucket atom-data).
// Bookley is a free online library of public domain books (Brad, 2026-12-03: "pull in every EPUB book on the internet").
// We only ever copy and serve books that are public domain in the USA. Each book's rights line is checked before
// it is stored or served; anything else is skipped and never shown.
// Everything lives in R2 under bookley/ (all our data stays in Cloudflare, never on anyone's computer):
//   bookley/catalog/index.json   [[id, title, author, lang, subject], ...] for every public domain text
//   bookley/state.json           copy progress: { pos, copied, skipped, total, lastTick, catalogAt }
//   bookley/epub/<id>.epub       the book file
//   bookley/meta/<id>.json       { id, title, author, lang, rights, bytes, copied }
//   bookley/skip/<id>            a book we must not serve (not public domain in the USA, or no file)
// A small cron Worker (bookley-tick) calls /api/tick every minute; each tick copies the next few books.
// Source URLs are kept here in code only (never shown on the site). Public domain (Unlicense).

const SRC = 'https://www.gutenberg.org';
const CATALOG_URL = SRC + '/cache/epub/feeds/pg_catalog.csv';
const PER_TICK = 24;          // books per tick, about one request a second to the source
const TICK_GAP_MS = 50_000;   // ticks closer than this are ignored, so nobody can make us hammer the source
const CATALOG_DAYS = 7;       // refresh the catalog weekly to pick up new books
const UA = { 'user-agent': 'BookleyLibrary/1.0 (public domain library mirror)' };

const json = (data, status = 200, cache = 'no-store') => new Response(JSON.stringify(data), {
  status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': cache, 'access-control-allow-origin': '*' },
});

let INDEX = null, INDEX_AT = 0;

async function getJSON(r2, key) {
  const o = await r2.get(key);
  return o ? o.json() : null;
}

async function loadIndex(r2) {
  if (INDEX && Date.now() - INDEX_AT < 600_000) return INDEX;
  INDEX = (await getJSON(r2, 'bookley/catalog/index.json')) || [];
  INDEX_AT = Date.now();
  return INDEX;
}

// ---------- catalog: one CSV row per book; keep texts only ----------
function parseCSV(text) {
  const rows = []; let row = [], f = '', q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (c === '"') { if (text[i + 1] === '"') { f += '"'; i++; } else q = false; }
      else f += c;
    } else if (c === '"') q = true;
    else if (c === ',') { row.push(f); f = ''; }
    else if (c === '\n') { row.push(f); rows.push(row); row = []; f = ''; }
    else if (c !== '\r') f += c;
  }
  if (f || row.length) { row.push(f); rows.push(row); }
  return rows;
}

function cleanAuthor(a) {
  // "Austen, Jane, 1775-1817; Smith, John [Illustrator]" -> "Jane Austen"
  const first = (a || '').split(';')[0].replace(/\[.*?\]/g, '').replace(/,?\s*-?\d{3,4}\??-?(\d{3,4})?\??\s*(BCE|CE)?/g, '').trim().replace(/,$/, '');
  const parts = first.split(',').map((s) => s.trim()).filter(Boolean);
  return parts.length >= 2 ? parts[1] + ' ' + parts[0] : (parts[0] || '');
}

async function refreshCatalog(r2) {
  const res = await fetch(CATALOG_URL, { headers: UA });
  if (!res.ok) throw new Error('catalog ' + res.status);
  const rows = parseCSV(await res.text());
  const head = rows.shift().map((h) => h.trim().toLowerCase());
  const col = (n) => head.indexOf(n);
  const [iId, iType, iTitle, iLang, iAuth, iSubj] = [col('text#'), col('type'), col('title'), col('language'), col('authors'), col('subjects')];
  const out = [];
  for (const r of rows) {
    const id = parseInt(r[iId], 10);
    if (!id || (r[iType] || '').trim() !== 'Text') continue;
    out.push([id, (r[iTitle] || '').replace(/\s+/g, ' ').trim(), cleanAuthor(r[iAuth]), (r[iLang] || '').trim(), ((r[iSubj] || '').split(';')[0] || '').replace(/\s+--.*$/, '').trim()]);
  }
  out.sort((a, b) => a[0] - b[0]);
  await r2.put('bookley/catalog/index.json', JSON.stringify(out), { httpMetadata: { contentType: 'application/json' } });
  INDEX = out; INDEX_AT = Date.now();
  return out.length;
}

// ---------- copying one book ----------
async function rights(id) {
  const r = await fetch(`${SRC}/cache/epub/${id}/pg${id}.rdf`, { headers: UA });
  if (!r.ok) return null;
  const t = await r.text();
  const m = t.match(/<dcterms:rights>([^<]*)<\/dcterms:rights>/);
  return m ? m[1].trim() : null;
}

async function copyBook(r2, id, row) {
  if (await r2.head(`bookley/epub/${id}.epub`)) return 'have';
  if (await r2.head(`bookley/skip/${id}`)) return 'skip';
  const rt = await rights(id);
  if (!rt || !/^public domain in the usa/i.test(rt)) {
    await r2.put(`bookley/skip/${id}`, rt || 'no rights line');
    return 'skip';
  }
  let res = await fetch(`${SRC}/cache/epub/${id}/pg${id}-images-3.epub`, { headers: UA });
  if (!res.ok) res = await fetch(`${SRC}/cache/epub/${id}/pg${id}.epub`, { headers: UA });
  if (!res.ok) { await r2.put(`bookley/skip/${id}`, 'no epub ' + res.status); return 'skip'; }
  const buf = await res.arrayBuffer();
  await r2.put(`bookley/epub/${id}.epub`, buf, { httpMetadata: { contentType: 'application/epub+zip' } });
  const meta = { id, title: row?.[1] || '', author: row?.[2] || '', lang: row?.[3] || '', subject: row?.[4] || '', rights: rt, bytes: buf.byteLength, copied: new Date().toISOString() };
  await r2.put(`bookley/meta/${id}.json`, JSON.stringify(meta), { httpMetadata: { contentType: 'application/json' } });
  return 'copied';
}

async function tick(r2) {
  const st = (await getJSON(r2, 'bookley/state.json')) || { pos: 0, copied: 0, skipped: 0, total: 0, lastTick: 0, catalogAt: 0 };
  if (Date.now() - st.lastTick < TICK_GAP_MS) return { busy: true, ...st };
  st.lastTick = Date.now();
  await r2.put('bookley/state.json', JSON.stringify(st));
  if (!st.catalogAt || Date.now() - st.catalogAt > CATALOG_DAYS * 86400_000) {
    st.total = await refreshCatalog(r2);
    st.catalogAt = Date.now();
    await r2.put('bookley/state.json', JSON.stringify(st));
    return { catalog: true, ...st };
  }
  const idx = await loadIndex(r2);
  if (st.pos >= idx.length) st.pos = 0; // start over: picks up books added since the last pass
  const batch = idx.slice(st.pos, st.pos + PER_TICK);
  for (const row of batch) {
    try {
      const r = await copyBook(r2, row[0], row);
      if (r === 'copied') st.copied++;
      else if (r === 'skip') st.skipped++;
    } catch (e) { /* try again on the next pass */ }
  }
  st.pos += batch.length;
  st.total = idx.length;
  await r2.put('bookley/state.json', JSON.stringify(st));
  return st;
}

// ---------- search ----------
function norm(s) { return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }

function search(idx, q, lang, limit) {
  const words = norm(q).split(/\s+/).filter(Boolean);
  if (!words.length) return [];
  const out = [];
  for (const r of idx) {
    if (lang && r[3] !== lang) continue;
    const t = norm(r[1]), a = norm(r[2]), s = norm(r[4]);
    let score = 0, ok = true;
    for (const w of words) {
      if (t.includes(w)) score += t.startsWith(w) ? 4 : 3;
      else if (a.includes(w)) score += 2;
      else if (s.includes(w)) score += 1;
      else { ok = false; break; }
    }
    if (ok) out.push([score, r]);
  }
  out.sort((x, y) => y[0] - x[0] || x[1][0] - y[1][0]);
  return out.slice(0, limit).map(([, r]) => ({ id: r[0], title: r[1], author: r[2], lang: r[3], subject: r[4] }));
}

export async function bookleyApi(request, env, url, waitUntil) {
  const r2 = env.BOOKLEY_R2;
  if (!r2) return json({ error: 'The library is being set up. Please try again soon.' }, 503);
  const p = url.pathname;
  if (request.method !== 'GET' && request.method !== 'HEAD') return json({ error: 'method' }, 405);

  if (p === '/api/tick') return json(await tick(r2));

  if (p === '/api/stats') {
    const st = (await getJSON(r2, 'bookley/state.json')) || {};
    return json({ books: st.total || 0, copied: st.copied || 0, skipped: st.skipped || 0, pass: st.pos || 0 }, 200, 'public, max-age=60');
  }

  if (p === '/api/search') {
    const q = (url.searchParams.get('q') || '').slice(0, 120);
    const lang = (url.searchParams.get('lang') || '').slice(0, 5);
    const idx = await loadIndex(r2);
    return json({ q, results: search(idx, q, lang, 60), total: idx.length }, 200, 'public, max-age=300');
  }

  let m = p.match(/^\/api\/book\/(\d{1,7})$/);
  if (m) {
    const id = +m[1];
    if (await r2.head(`bookley/skip/${id}`)) return json({ error: 'not available' }, 404);
    const meta = await getJSON(r2, `bookley/meta/${id}.json`);
    if (meta) return json({ ...meta, ready: true }, 200, 'public, max-age=3600');
    const idx = await loadIndex(r2);
    const row = idx.find((r) => r[0] === id);
    if (!row) return json({ error: 'not found' }, 404);
    return json({ id, title: row[1], author: row[2], lang: row[3], subject: row[4], ready: false }, 200, 'public, max-age=600');
  }

  m = p.match(/^\/api\/book\/(\d{1,7})\.epub$/);
  if (m) {
    const id = +m[1];
    let obj = await r2.get(`bookley/epub/${id}.epub`);
    if (!obj) {
      // Not copied yet: check it is public domain, copy it now, then serve it.
      const idx = await loadIndex(r2);
      const row = idx.find((r) => r[0] === id);
      if (!row) return json({ error: 'not found' }, 404);
      const r = await copyBook(r2, id, row);
      if (r === 'skip') return json({ error: 'not available' }, 404);
      obj = await r2.get(`bookley/epub/${id}.epub`);
      if (!obj) return json({ error: 'not available' }, 404);
    }
    const dl = url.searchParams.has('download');
    return new Response(request.method === 'HEAD' ? null : obj.body, { headers: {
      'content-type': 'application/epub+zip', 'cache-control': 'public, max-age=86400',
      'content-disposition': `${dl ? 'attachment' : 'inline'}; filename="bookley-${id}.epub"`,
    } });
  }

  return json({ error: 'not found' }, 404);
}
