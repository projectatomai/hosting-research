// Tradenook market API (tradenook.ai/api/*). TypeScript, Cloudflare Pages Functions + D1 (binding TRADENOOK_DB).
// Open source (Unlicense). Schema: tools/tradenook-app/schema.sql.
//
// Model:
// - BioLock-only sign-in (WebAuthn, verified here). No usernames, passwords or email.
// - No listed prices. A buyer makes one offer in sats. The first offer that meets the seller's private
//   minimum (if they set one) takes the item. No counter-offers, no haggling.
// - Every trade is paid in Bitcoin straight to the seller's wallet. We check the payment on chain.
// - Consignment at a local nook: the payment is split in one transaction, seller share + nook share.
//   The seller share starts at 50% and rises with their trust tier (Explorer 50, Builder 55, Guide 60).
// - Small-item shipping: standard box sizes (S, M, L), buyer adds a ship-to address, seller prints a label.
// - Every trade must be rated by both sides (open honesty rating, public). You can't make a new offer
//   while you owe a rating.
// - After rating, the buyer can send the seller extra with a slider (up to the full trade amount).
// - TEST MODE: Bitcoin signet only (test coins, no value) until TRADENOOK_NETWORK is switched.

interface Env {
  TRADENOOK_DB: D1Database;
  TRADENOOK_NOOK_ADDRESS?: string;
}

const NOOK_ADDRESS_DEFAULT = 'tb1qzdlu5qc8kj35djult4gpg893kv65us9303zn2w'; // signet test wallet
const CHAIN = 'https://mempool.space/signet/api';
const SESSION_DAYS = 30;
const MAX_PHOTO_BYTES = 450_000;
const BOXES: Record<string, string> = {
  S: 'Small box, 9 × 6 × 3 in, up to 2 lb',
  M: 'Medium box, 12 × 9 × 4 in, up to 5 lb',
  L: 'Large box, 14 × 12 × 6 in, up to 10 lb',
};
const CATEGORIES = ['Home', 'Tools', 'Kids', 'Books', 'Clothing', 'Garden', 'Kitchen', 'Sports', 'Electronics', 'Art', 'Other'];
const CONDITIONS = ['Like new', 'Good', 'Fair', 'Needs repair'];
const MODES = ['local', 'ship', 'consign'];

const enc = new TextEncoder();
const dec = new TextDecoder();

// ---------- small helpers ----------
const b64u = (bytes: Uint8Array): string => {
  let s = '';
  for (let i = 0; i < bytes.length; i++) s += String.fromCharCode(bytes[i]);
  return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
};
const unb64u = (s: string): Uint8Array => {
  const b = atob(s.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((s.length + 3) % 4));
  const out = new Uint8Array(b.length);
  for (let i = 0; i < b.length; i++) out[i] = b.charCodeAt(i);
  return out;
};
const rand = (n = 16): string => b64u(crypto.getRandomValues(new Uint8Array(n)));
const sha256 = async (data: Uint8Array | string): Promise<Uint8Array> =>
  new Uint8Array(await crypto.subtle.digest('SHA-256', typeof data === 'string' ? enc.encode(data) : data));
const concat = (...parts: Uint8Array[]): Uint8Array => {
  const out = new Uint8Array(parts.reduce((n, p) => n + p.length, 0));
  let o = 0;
  for (const p of parts) { out.set(p, o); o += p.length; }
  return out;
};
const equal = (a: Uint8Array, b: Uint8Array): boolean => {
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a[i] ^ b[i];
  return d === 0;
};

class HttpError extends Error {
  constructor(public status: number, message: string) { super(message); }
}
const fail = (status: number, message: string): never => { throw new HttpError(status, message); };

function json(o: unknown, status = 200, extra: Record<string, string> = {}): Response {
  return new Response(JSON.stringify(o), {
    status,
    headers: { 'content-type': 'application/json', 'cache-control': 'no-store', 'x-robots-tag': 'noindex', ...extra },
  });
}

const str = (v: unknown, max: number): string => String(v ?? '').replace(/[\u0000-\u0008\u000b-\u001f]/g, '').trim().slice(0, max);
const int = (v: unknown): number => {
  const n = Number(v);
  return Number.isSafeInteger(n) ? n : NaN;
};

// ---------- CBOR (just enough for WebAuthn) ----------
type Cbor = number | bigint | string | Uint8Array | Cbor[] | Map<Cbor, Cbor> | boolean | null | undefined;
function cborDecode(buf: Uint8Array): { value: Cbor; end: number } {
  let p = 0;
  const readLen = (info: number): number => {
    if (info < 24) return info;
    if (info === 24) return buf[p++];
    if (info === 25) { const v = (buf[p] << 8) | buf[p + 1]; p += 2; return v; }
    if (info === 26) { const v = ((buf[p] << 24) >>> 0) + (buf[p + 1] << 16) + (buf[p + 2] << 8) + buf[p + 3]; p += 4; return v; }
    if (info === 27) {
      let v = 0;
      for (let i = 0; i < 8; i++) v = v * 256 + buf[p + i];
      p += 8;
      return v;
    }
    throw new Error('cbor length');
  };
  const item = (): Cbor => {
    if (p >= buf.length) throw new Error('cbor eof');
    const b = buf[p++];
    const major = b >> 5, info = b & 31;
    switch (major) {
      case 0: return readLen(info);
      case 1: return -1 - readLen(info);
      case 2: { const n = readLen(info); const v = buf.slice(p, p + n); p += n; return v; }
      case 3: { const n = readLen(info); const v = dec.decode(buf.slice(p, p + n)); p += n; return v; }
      case 4: { const n = readLen(info); const a: Cbor[] = []; for (let i = 0; i < n; i++) a.push(item()); return a; }
      case 5: { const n = readLen(info); const m = new Map<Cbor, Cbor>(); for (let i = 0; i < n; i++) { const k = item(); m.set(k, item()); } return m; }
      case 6: readLen(info); return item();
      case 7:
        if (info === 20) return false;
        if (info === 21) return true;
        if (info === 22) return null;
        if (info === 23) return undefined;
        throw new Error('cbor simple');
    }
    throw new Error('cbor major');
  };
  const value = item();
  return { value, end: p };
}

// ---------- WebAuthn ----------
interface AuthData { rpIdHash: Uint8Array; flags: number; counter: number; credId?: Uint8Array; cose?: Map<Cbor, Cbor>; }
function parseAuthData(ad: Uint8Array): AuthData {
  if (ad.length < 37) fail(400, 'Bad BioLock key data.');
  const rpIdHash = ad.slice(0, 32);
  const flags = ad[32];
  const counter = ((ad[33] << 24) >>> 0) + (ad[34] << 16) + (ad[35] << 8) + ad[36];
  const out: AuthData = { rpIdHash, flags, counter };
  if (flags & 0x40) {
    const len = (ad[53] << 8) | ad[54];
    out.credId = ad.slice(55, 55 + len);
    const { value } = cborDecode(ad.slice(55 + len));
    if (!(value instanceof Map)) fail(400, 'Bad BioLock key.');
    out.cose = value as Map<Cbor, Cbor>;
  }
  return out;
}

function coseToJwk(cose: Map<Cbor, Cbor>): { jwk: JsonWebKey; alg: number } {
  const kty = cose.get(1), alg = Number(cose.get(3));
  if (kty === 2 && alg === -7) {
    const x = cose.get(-2), y = cose.get(-3);
    if (!(x instanceof Uint8Array) || !(y instanceof Uint8Array)) fail(400, 'Bad BioLock key.');
    return { jwk: { kty: 'EC', crv: 'P-256', x: b64u(x as Uint8Array), y: b64u(y as Uint8Array), ext: true }, alg };
  }
  if (kty === 3 && alg === -257) {
    const n = cose.get(-1), e = cose.get(-2);
    if (!(n instanceof Uint8Array) || !(e instanceof Uint8Array)) fail(400, 'Bad BioLock key.');
    return { jwk: { kty: 'RSA', n: b64u(n as Uint8Array), e: b64u(e as Uint8Array), alg: 'RS256', ext: true }, alg };
  }
  if (kty === 1 && alg === -8) {
    const x = cose.get(-2);
    if (!(x instanceof Uint8Array)) fail(400, 'Bad BioLock key.');
    return { jwk: { kty: 'OKP', crv: 'Ed25519', x: b64u(x as Uint8Array), ext: true }, alg };
  }
  return fail(400, 'This BioLock key type is not supported. Try another device.');
}

// ECDSA signatures from authenticators are DER; WebCrypto wants raw r||s.
function derToRaw(der: Uint8Array): Uint8Array {
  let p = 2;
  if (der[1] & 0x80) p += der[1] & 0x7f;
  const read = (): Uint8Array => {
    if (der[p++] !== 0x02) throw new Error('der');
    const len = der[p++];
    let v = der.slice(p, p + len);
    p += len;
    while (v.length > 32 && v[0] === 0) v = v.slice(1);
    const out = new Uint8Array(32);
    out.set(v, 32 - v.length);
    return out;
  };
  return concat(read(), read());
}

async function verifySig(jwkText: string, alg: number, data: Uint8Array, sig: Uint8Array): Promise<boolean> {
  const jwk = JSON.parse(jwkText) as JsonWebKey;
  if (alg === -7) {
    const key = await crypto.subtle.importKey('jwk', jwk, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['verify']);
    return crypto.subtle.verify({ name: 'ECDSA', hash: 'SHA-256' }, key, derToRaw(sig), data);
  }
  if (alg === -257) {
    const key = await crypto.subtle.importKey('jwk', jwk, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
    return crypto.subtle.verify('RSASSA-PKCS1-v1_5', key, sig, data);
  }
  if (alg === -8) {
    const key = await crypto.subtle.importKey('jwk', jwk, { name: 'Ed25519' }, false, ['verify']);
    return crypto.subtle.verify('Ed25519', key, sig, data);
  }
  return false;
}

function checkClientData(raw: Uint8Array, type: string, challenge: string, origin: string): void {
  let cd: { type?: string; challenge?: string; origin?: string };
  try { cd = JSON.parse(dec.decode(raw)); } catch { return fail(400, 'Bad BioLock key data.'); }
  if (cd.type !== type) fail(400, 'Bad BioLock key response.');
  if (cd.challenge !== challenge) fail(400, 'This sign-in expired. Please try again.');
  if (cd.origin !== origin) fail(400, 'This BioLock key belongs to a different site.');
}

// ---------- bech32 check for testnet/signet addresses ----------
const B32 = 'qpzry9x8gf2tvdw0s3jn54khce6mua7l';
function polymod(values: number[]): number {
  const G = [0x3b6a57b2, 0x26508e6d, 0x1ea119fa, 0x3d4233dd, 0x2a1462b3];
  let chk = 1;
  for (const v of values) {
    const top = chk >> 25;
    chk = ((chk & 0x1ffffff) << 5) ^ v;
    for (let i = 0; i < 5; i++) if ((top >> i) & 1) chk ^= G[i];
  }
  return chk >>> 0;
}
export function validTestAddress(addr: string): boolean {
  const a = addr.toLowerCase();
  if (a !== addr && addr.toUpperCase() !== addr) return false;
  if (!a.startsWith('tb1') || a.length < 14 || a.length > 74) return false;
  const data: number[] = [];
  for (const c of a.slice(3)) { const i = B32.indexOf(c); if (i < 0) return false; data.push(i); }
  const hrp = [...'tb'].map((c) => c.charCodeAt(0));
  const pm = polymod([...hrp.map((c) => c >> 5), 0, ...hrp.map((c) => c & 31), ...data]);
  const version = data[0];
  if (version === 0) return pm === 1;
  if (version >= 1 && version <= 16) return pm === 0x2bc830a3;
  return false;
}

// ---------- trust ----------
interface Trust { count: number; score: number; tier: 'Explorer' | 'Builder' | 'Guide'; sellerPct: number; }
function trustFrom(count: number, sum: number): Trust {
  // Every new person starts as if they had two 4-star ratings, so one rating can't swing them wildly.
  const score = Math.round(((sum + 8) / (count + 2)) * 100) / 100;
  let tier: Trust['tier'] = 'Explorer';
  if (count >= 20 && score >= 4.6) tier = 'Guide';
  else if (count >= 5 && score >= 4.3) tier = 'Builder';
  const sellerPct = tier === 'Guide' ? 60 : tier === 'Builder' ? 55 : 50;
  return { count, score, tier, sellerPct };
}
async function trustOf(db: D1Database, userId: string): Promise<Trust> {
  const r = await db.prepare('SELECT COUNT(*) AS n, COALESCE(SUM(honest),0) AS s FROM ratings WHERE to_id=?').bind(userId).first<{ n: number; s: number }>();
  return trustFrom(r?.n ?? 0, r?.s ?? 0);
}

// ---------- sessions ----------
interface User { id: string; name: string; city: string; wallet_kind: string; wallet_address: string; created: number; }
const cookieOf = (req: Request, name: string): string => {
  const m = (req.headers.get('cookie') || '').match(new RegExp('(?:^|;\\s*)' + name + '=([^;]+)'));
  return m ? m[1] : '';
};
async function currentUser(req: Request, db: D1Database): Promise<User | null> {
  const tok = cookieOf(req, 'tn_s');
  if (!tok || tok.length > 100) return null;
  const h = b64u(await sha256(tok));
  return db.prepare('SELECT u.* FROM sessions s JOIN users u ON u.id=s.user_id WHERE s.token_hash=? AND s.expires>?').bind(h, Date.now()).first<User>();
}
async function newSession(db: D1Database, userId: string, secure: boolean): Promise<string> {
  const tok = rand(32);
  await db.prepare('INSERT INTO sessions (token_hash, user_id, expires) VALUES (?,?,?)').bind(b64u(await sha256(tok)), userId, Date.now() + SESSION_DAYS * 864e5).run();
  return `tn_s=${tok}; Path=/; HttpOnly; SameSite=Lax; Max-Age=${SESSION_DAYS * 86400}${secure ? '; Secure' : ''}`;
}

async function limit(db: D1Database, key: string, max: number, windowMs: number): Promise<void> {
  const now = Date.now();
  const r = await db.prepare('SELECT COUNT(*) AS n FROM hits WHERE key=? AND at>?').bind(key, now - windowMs).first<{ n: number }>();
  if ((r?.n ?? 0) >= max) fail(429, 'Too many tries. Wait a few minutes and try again.');
  await db.batch([
    db.prepare('INSERT INTO hits (key, at) VALUES (?,?)').bind(key, now),
    db.prepare('DELETE FROM hits WHERE at<?').bind(now - 864e5),
  ]);
}

// ---------- chain (signet) ----------
interface ChainTx { txid: string; vout: { scriptpubkey_address?: string; value: number }[]; status: { confirmed: boolean } }
async function getTx(txid: string): Promise<ChainTx | null> {
  if (!/^[0-9a-f]{64}$/.test(txid)) return null;
  const r = await fetch(`${CHAIN}/tx/${txid}`).catch(() => null);
  if (!r || !r.ok) return null;
  return (await r.json().catch(() => null)) as ChainTx | null;
}
const paidTo = (tx: ChainTx, address: string): number =>
  tx.vout.filter((o) => o.scriptpubkey_address === address).reduce((n, o) => n + o.value, 0);

// ---------- public shapes ----------
async function publicUser(db: D1Database, id: string) {
  const u = await db.prepare('SELECT id, name, city, created FROM users WHERE id=?').bind(id).first<{ id: string; name: string; city: string; created: number }>();
  if (!u) return null;
  return { ...u, trust: await trustOf(db, id) };
}
interface ListingRow {
  id: string; seller_id: string; title: string; description: string; category: string; item_condition: string; city: string;
  mode: string; box: string; floor_sats: number; photos: number; status: string; created: number;
}
const publicListing = (l: ListingRow) => ({
  id: l.id, sellerId: l.seller_id, title: l.title, description: l.description, category: l.category, condition: l.item_condition,
  city: l.city, mode: l.mode, box: l.box, boxLabel: BOXES[l.box] || '', photos: l.photos, status: l.status, created: l.created,
  hasMinimum: l.floor_sats > 0,
});
interface TradeRow {
  id: string; listing_id: string; seller_id: string; buyer_id: string; sats: number; mode: string; seller_pct: number; seller_sats: number;
  nook_sats: number; seller_address: string; nook_address: string; status: string; txid: string; ship_to: string; tracking: string;
  thanks_sats: number; thanks_txid: string; created: number; updated: number;
}

// ---------- the router ----------
export async function tradenookApi(request: Request, env: Env, url: URL): Promise<Response> {
  try {
    return await handle(request, env, url);
  } catch (e) {
    if (e instanceof HttpError) return json({ error: e.message }, e.status);
    console.error('tradenook api', e);
    return json({ error: 'Something went wrong on our side. Please try again.' }, 500);
  }
}

// Network calls to the Bitcoin explorer: a failure there is a 502, not our crash.
async function chainFetch(input: string, init?: RequestInit): Promise<Response> {
  try { return await fetch(input, init); } catch { return fail(502, 'Could not reach the Bitcoin test network. Try again in a moment.'); }
}

async function handle(req: Request, env: Env, url: URL): Promise<Response> {
  const db = env.TRADENOOK_DB;
  if (!db) fail(503, 'The market is starting up. Try again in a minute.');
  const path = url.pathname.replace(/\/+$/, '');
  const method = req.method;
  const host = url.host;
  const origin = url.protocol + '//' + host;
  const rpId = url.hostname;
  const secure = url.protocol === 'https:';
  const ip = req.headers.get('cf-connecting-ip') || 'local';
  const ipKey = b64u(await sha256('tn' + ip)).slice(0, 16);

  // Photos are public and cacheable.
  let m = path.match(/^\/api\/photo\/([A-Za-z0-9_-]{8,40})\/([0-3])$/);
  if (m && method === 'GET') {
    const row = await db.prepare('SELECT mime, data FROM photos WHERE listing_id=? AND idx=?').bind(m[1], Number(m[2])).first<{ mime: string; data: ArrayBuffer }>();
    if (!row) return new Response('Not found', { status: 404 });
    const bytes = Array.isArray(row.data) ? new Uint8Array(row.data as unknown as number[]) : row.data;
    return new Response(bytes, { headers: { 'content-type': row.mime, 'cache-control': 'public, max-age=86400, immutable' } });
  }

  // Signet chain helpers for the in-browser wallet (so the browser only talks to us).
  m = path.match(/^\/api\/chain\/(utxo|balance)\/([a-z0-9]{14,90})$/);
  if (m && method === 'GET') {
    if (!validTestAddress(m[2])) fail(400, 'That is not a test Bitcoin address.');
    if (m[1] === 'utxo') {
      const r = await chainFetch(`${CHAIN}/address/${m[2]}/utxo`);
      return json(r.ok ? await r.json() : [], r.ok ? 200 : 502);
    }
    const r = await chainFetch(`${CHAIN}/address/${m[2]}`);
    if (!r.ok) return json({ error: 'Could not reach the Bitcoin network.' }, 502);
    const a = (await r.json()) as { chain_stats: { funded_txo_sum: number; spent_txo_sum: number }; mempool_stats: { funded_txo_sum: number; spent_txo_sum: number } };
    const confirmed = a.chain_stats.funded_txo_sum - a.chain_stats.spent_txo_sum;
    const pending = a.mempool_stats.funded_txo_sum - a.mempool_stats.spent_txo_sum;
    return json({ confirmed, pending });
  }
  if (path === '/api/chain/fees' && method === 'GET') {
    const r = await fetch('https://mempool.space/signet/api/v1/fees/recommended', { cf: { cacheTtl: 60, cacheEverything: true } } as RequestInit).catch(() => null);
    const f = r && r.ok ? ((await r.json()) as { halfHourFee: number }) : { halfHourFee: 2 };
    return json({ rate: Math.max(1, Math.min(50, f.halfHourFee || 2)) });
  }
  if (path === '/api/chain/tx' && method === 'POST') {
    await limit(db, 'tx:' + ipKey, 30, 6e5);
    const hex = str(((await req.json().catch(() => ({}))) as { hex?: string }).hex, 200_000);
    if (!/^[0-9a-f]+$/.test(hex)) fail(400, 'Bad transaction.');
    const r = await chainFetch(`${CHAIN}/tx`, { method: 'POST', body: hex });
    const t = await r.text();
    if (!r.ok) fail(400, 'The network refused this payment: ' + t.slice(0, 160));
    return json({ txid: t.trim() });
  }

  // Open data: every rating, for anyone to check or copy.
  if (path === '/api/ratings.json' && method === 'GET') {
    const { results } = await db.prepare('SELECT r.trade_id AS trade, r.from_id AS fromUser, r.to_id AS toUser, r.role, r.honest, r.described, r.note, r.created FROM ratings r ORDER BY r.created DESC LIMIT 5000').all();
    return json({ about: 'Every Tradenook trade rating, public by design. honest and described are 1 to 5.', ratings: results }, 200, { 'access-control-allow-origin': '*' });
  }

  // Everything below that changes state must come from our own pages.
  if (method !== 'GET' && method !== 'HEAD') {
    const o = req.headers.get('origin');
    if (o && o !== origin) fail(403, 'Wrong site.');
    if (!(req.headers.get('content-type') || '').includes('application/json')) fail(415, 'Send JSON.');
  }
  const body: Record<string, unknown> = method === 'POST' ? ((await req.json().catch(() => ({}))) as Record<string, unknown>) : {};

  // ----- BioLock keys -----
  if (path === '/api/auth/register/start' && method === 'POST') {
    await limit(db, 'reg:' + ipKey, 20, 36e5);
    const name = str(body.name, 40);
    if (name.length < 2) fail(400, 'Please enter the name neighbors will see (at least 2 letters).');
    const cid = rand(), challenge = rand(32), userId = rand(12);
    await db.batch([
      db.prepare('DELETE FROM challenges WHERE created<?').bind(Date.now() - 6e5),
      db.prepare('INSERT INTO challenges (id, challenge, user_id, created) VALUES (?,?,?,?)').bind(cid, JSON.stringify({ c: challenge, name }), userId, Date.now()),
    ]);
    return json({ cid, options: { challenge, rp: { id: rpId, name: 'Tradenook' }, user: { id: userId, name, displayName: name } } });
  }
  if (path === '/api/auth/register/finish' && method === 'POST') {
    const ch = await db.prepare('SELECT * FROM challenges WHERE id=? AND created>?').bind(str(body.cid, 64), Date.now() - 6e5).first<{ challenge: string; user_id: string }>();
    if (!ch || !ch.user_id) fail(400, 'This sign-up expired. Please try again.');
    const { c, name } = JSON.parse(ch!.challenge) as { c: string; name: string };
    const clientData = unb64u(str(body.clientDataJSON, 4000));
    checkClientData(clientData, 'webauthn.create', c, origin);
    const att = cborDecode(unb64u(str(body.attestationObject, 20000))).value as Map<Cbor, Cbor>;
    const authData = att instanceof Map ? att.get('authData') : null;
    if (!(authData instanceof Uint8Array)) fail(400, 'Bad BioLock key data.');
    const ad = parseAuthData(authData as Uint8Array);
    if (!equal(ad.rpIdHash, await sha256(rpId))) fail(400, 'This BioLock key belongs to a different site.');
    if (!(ad.flags & 0x01)) fail(400, 'Please confirm with your face, fingerprint or screen lock.');
    if (!ad.credId || !ad.cose) fail(400, 'Bad BioLock key data.');
    const { jwk, alg } = coseToJwk(ad.cose!);
    const credId = b64u(ad.credId!);
    const now = Date.now();
    await db.batch([
      db.prepare('DELETE FROM challenges WHERE id=?').bind(str(body.cid, 64)),
      db.prepare('INSERT INTO users (id, name, city, created) VALUES (?,?,?,?)').bind(ch!.user_id, name, '', now),
      db.prepare('INSERT INTO creds (id, user_id, jwk, alg, counter, created) VALUES (?,?,?,?,?,?)').bind(credId, ch!.user_id, JSON.stringify(jwk), alg, ad.counter, now),
    ]);
    return json({ ok: true, userId: ch!.user_id }, 200, { 'set-cookie': await newSession(db, ch!.user_id, secure) });
  }
  if (path === '/api/auth/login/start' && method === 'POST') {
    await limit(db, 'login:' + ipKey, 60, 36e5);
    const cid = rand(), challenge = rand(32);
    await db.prepare('INSERT INTO challenges (id, challenge, user_id, created) VALUES (?,?,?,?)').bind(cid, JSON.stringify({ c: challenge }), null, Date.now()).run();
    return json({ cid, options: { challenge, rpId } });
  }
  if (path === '/api/auth/login/finish' && method === 'POST') {
    const ch = await db.prepare('SELECT * FROM challenges WHERE id=? AND created>?').bind(str(body.cid, 64), Date.now() - 6e5).first<{ challenge: string }>();
    if (!ch) fail(400, 'This sign-in expired. Please try again.');
    const { c } = JSON.parse(ch!.challenge) as { c: string };
    const cred = await db.prepare('SELECT * FROM creds WHERE id=?').bind(str(body.id, 400)).first<{ id: string; user_id: string; jwk: string; alg: number; counter: number }>();
    if (!cred) fail(400, 'We don’t know this BioLock key. If you’re new, create an account first.');
    const clientData = unb64u(str(body.clientDataJSON, 4000));
    checkClientData(clientData, 'webauthn.get', c, origin);
    const authData = unb64u(str(body.authenticatorData, 4000));
    const ad = parseAuthData(authData);
    if (!equal(ad.rpIdHash, await sha256(rpId))) fail(400, 'This BioLock key belongs to a different site.');
    if (!(ad.flags & 0x01)) fail(400, 'Please confirm with your face, fingerprint or screen lock.');
    const ok = await verifySig(cred!.jwk, cred!.alg, concat(authData, await sha256(clientData)), unb64u(str(body.signature, 2000)));
    if (!ok) fail(400, 'That BioLock key didn’t check out. Please try again.');
    if (ad.counter && cred!.counter && ad.counter <= cred!.counter) fail(400, 'This BioLock key looks copied. Please use your own device.');
    await db.batch([
      db.prepare('DELETE FROM challenges WHERE id=?').bind(str(body.cid, 64)),
      db.prepare('UPDATE creds SET counter=? WHERE id=?').bind(ad.counter, cred!.id),
    ]);
    return json({ ok: true, userId: cred!.user_id }, 200, { 'set-cookie': await newSession(db, cred!.user_id, secure) });
  }
  if (path === '/api/auth/logout' && method === 'POST') {
    const tok = cookieOf(req, 'tn_s');
    if (tok) await db.prepare('DELETE FROM sessions WHERE token_hash=?').bind(b64u(await sha256(tok))).run();
    return json({ ok: true }, 200, { 'set-cookie': `tn_s=; Path=/; HttpOnly; SameSite=Lax; Max-Age=0${secure ? '; Secure' : ''}` });
  }

  // ----- public reads -----
  if (path === '/api/config' && method === 'GET') {
    return json({ network: 'signet', test: true, boxes: BOXES, categories: CATEGORIES, conditions: CONDITIONS, nookAddress: env.TRADENOOK_NOOK_ADDRESS || NOOK_ADDRESS_DEFAULT, splits: { Explorer: 50, Builder: 55, Guide: 60 } });
  }
  if (path === '/api/listings' && method === 'GET') {
    const q = str(url.searchParams.get('q'), 60).toLowerCase();
    const mode = str(url.searchParams.get('mode'), 10);
    const cat = str(url.searchParams.get('category'), 20);
    const seller = str(url.searchParams.get('seller'), 40);
    let sql = 'SELECT * FROM listings WHERE ';
    const args: unknown[] = [];
    if (seller) { sql += 'seller_id=?'; args.push(seller); } else sql += "status='open'";
    if (MODES.includes(mode)) { sql += ' AND mode=?'; args.push(mode); }
    if (CATEGORIES.includes(cat)) { sql += ' AND category=?'; args.push(cat); }
    if (q) { sql += ' AND (lower(title) LIKE ? OR lower(description) LIKE ? OR lower(city) LIKE ?)'; args.push(`%${q}%`, `%${q}%`, `%${q}%`); }
    sql += ' ORDER BY created DESC LIMIT 60';
    const { results } = await db.prepare(sql).bind(...args).all<ListingRow>();
    const sellers = new Map<string, unknown>();
    for (const l of results) if (!sellers.has(l.seller_id)) sellers.set(l.seller_id, await publicUser(db, l.seller_id));
    return json({ listings: results.map((l) => ({ ...publicListing(l), seller: sellers.get(l.seller_id) })) });
  }
  m = path.match(/^\/api\/users\/([A-Za-z0-9_-]{8,40})$/);
  if (m && method === 'GET') {
    const u = await publicUser(db, m[1]);
    if (!u) fail(404, 'We couldn’t find that person.');
    const { results } = await db.prepare('SELECT r.role, r.honest, r.described, r.note, r.created, u.name AS from_name, r.from_id FROM ratings r LEFT JOIN users u ON u.id=r.from_id WHERE r.to_id=? ORDER BY r.created DESC LIMIT 200').bind(m[1]).all();
    const done = await db.prepare("SELECT COUNT(*) AS n FROM trades WHERE (seller_id=? OR buyer_id=?) AND status='complete'").bind(m[1], m[1]).first<{ n: number }>();
    return json({ user: u, ratings: results, completedTrades: done?.n ?? 0 });
  }

  const me = await currentUser(req, db);

  m = path.match(/^\/api\/listings\/([A-Za-z0-9_-]{8,40})$/);
  if (m && method === 'GET') {
    const l = await db.prepare('SELECT * FROM listings WHERE id=?').bind(m[1]).first<ListingRow>();
    if (!l) fail(404, 'This item isn’t here anymore.');
    const out: Record<string, unknown> = { listing: publicListing(l!), seller: await publicUser(db, l!.seller_id) };
    if (me) {
      out.myOffer = await db.prepare('SELECT sats, status, created FROM offers WHERE listing_id=? AND buyer_id=?').bind(l!.id, me.id).first();
      const t = await db.prepare('SELECT id FROM trades WHERE listing_id=? AND (buyer_id=? OR seller_id=?)').bind(l!.id, me.id, me.id).first<{ id: string }>();
      if (t) out.tradeId = t.id;
      if (me.id === l!.seller_id) {
        out.mine = true;
        out.floorSats = l!.floor_sats;
        const d = await db.prepare("SELECT COUNT(*) AS n FROM offers WHERE listing_id=? AND status='declined'").bind(l!.id).first<{ n: number }>();
        out.declinedOffers = d?.n ?? 0;
      }
    }
    return json(out);
  }

  // ----- signed-in only -----
  if (!me) fail(401, 'Please sign in with your BioLock first.');
  const user = me!;

  if (path === '/api/me' && method === 'GET') {
    const owed = await db.prepare("SELECT t.id FROM trades t WHERE (t.buyer_id=? OR t.seller_id=?) AND t.status IN ('received','rating') AND NOT EXISTS (SELECT 1 FROM ratings r WHERE r.trade_id=t.id AND r.from_id=?)").bind(user.id, user.id, user.id).all<{ id: string }>();
    const vault = await db.prepare('SELECT cred, updated FROM vault WHERE user_id=?').bind(user.id).first();
    return json({ user: { id: user.id, name: user.name, city: user.city, walletKind: user.wallet_kind, walletAddress: user.wallet_address, created: user.created }, trust: await trustOf(db, user.id), owedRatings: owed.results.map((r) => r.id), vault });
  }
  if (path === '/api/me' && method === 'POST') {
    const name = str(body.name, 40), city = str(body.city, 60);
    if (name.length < 2) fail(400, 'Please enter a name (at least 2 letters).');
    await db.prepare('UPDATE users SET name=?, city=? WHERE id=?').bind(name, city, user.id).run();
    return json({ ok: true });
  }
  if (path === '/api/wallet' && method === 'POST') {
    const kind = str(body.kind, 10), address = str(body.address, 90);
    if (kind !== 'mine' && kind !== 'own') fail(400, 'Pick a wallet option.');
    if (!validTestAddress(address)) fail(400, 'That address doesn’t check out. While we test, use a Bitcoin signet address starting with tb1.');
    await db.prepare('UPDATE users SET wallet_kind=?, wallet_address=? WHERE id=?').bind(kind, address, user.id).run();
    // Open trades that haven't been paid yet follow the seller's new address.
    await db.prepare("UPDATE trades SET seller_address=? WHERE seller_id=? AND status='awaiting_payment'").bind(address, user.id).run();
    return json({ ok: true });
  }
  if (path === '/api/vault' && method === 'GET') {
    const row = await db.prepare('SELECT cred, blob, salt, updated FROM vault WHERE user_id=?').bind(user.id).first();
    return row ? json(row) : json({ error: 'No wallet backup yet.' }, 404);
  }
  if (path === '/api/vault' && method === 'POST') {
    const cred = str(body.cred, 400), blob = str(body.blob, 4096), salt = str(body.salt, 64);
    const B = /^[A-Za-z0-9_-]+$/;
    if (!B.test(cred) || !B.test(blob) || !B.test(salt)) fail(400, 'Bad backup.');
    const owns = await db.prepare('SELECT 1 FROM creds WHERE id=? AND user_id=?').bind(cred, user.id).first();
    if (!owns) fail(400, 'That BioLock key isn’t yours.');
    await db.prepare('INSERT INTO vault (user_id, cred, blob, salt, updated) VALUES (?,?,?,?,?) ON CONFLICT(user_id) DO UPDATE SET cred=excluded.cred, blob=excluded.blob, salt=excluded.salt, updated=excluded.updated').bind(user.id, cred, blob, salt, Date.now()).run();
    return json({ ok: true });
  }

  // ----- listings -----
  if (path === '/api/listings' && method === 'POST') {
    await limit(db, 'list:' + user.id, 30, 864e5);
    if (!user.wallet_address) fail(400, 'Set up your wallet first so buyers can pay you.');
    const title = str(body.title, 80), description = str(body.description, 2000);
    const category = str(body.category, 20), condition = str(body.condition, 20), mode = str(body.mode, 10);
    const city = str(body.city, 60) || user.city;
    const box = mode === 'ship' ? str(body.box, 1) : '';
    const floor = body.floorSats === '' || body.floorSats == null ? 0 : int(body.floorSats);
    if (title.length < 3) fail(400, 'Give the item a short name.');
    if (description.length < 10) fail(400, 'Describe the item in a sentence or two, including any flaws.');
    if (!CATEGORIES.includes(category)) fail(400, 'Pick a category.');
    if (!CONDITIONS.includes(condition)) fail(400, 'Pick the condition.');
    if (!MODES.includes(mode)) fail(400, 'Pick how the trade happens.');
    if (mode === 'ship' && !BOXES[box]) fail(400, 'Pick the box it fits in. Shipping is for small items only.');
    if (mode !== 'ship' && city.length < 2) fail(400, 'Add your town or neighborhood for local pickup.');
    if (!Number.isSafeInteger(floor) || floor < 0 || floor > 2_100_000_000_000_000) fail(400, 'Your private minimum should be a whole number of sats.');
    const photos = Array.isArray(body.photos) ? (body.photos as unknown[]).slice(0, 4) : [];
    if (photos.length < 1) fail(400, 'Add at least one photo.');
    const decoded: { mime: string; data: Uint8Array }[] = [];
    for (const p of photos) {
      const mm = String(p).match(/^data:(image\/(?:jpeg|webp|png));base64,([A-Za-z0-9+/=]+)$/);
      if (!mm) fail(400, 'Photos must be JPEG, PNG or WebP.');
      const bin = Uint8Array.from(atob(mm![2]), (ch) => ch.charCodeAt(0));
      if (bin.length > MAX_PHOTO_BYTES) fail(400, 'One photo is too large. Try a smaller one.');
      decoded.push({ mime: mm![1], data: bin });
    }
    const id = rand(12), now = Date.now();
    await db.batch([
      db.prepare('INSERT INTO listings (id, seller_id, title, description, category, item_condition, city, mode, box, floor_sats, photos, status, created) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)')
        .bind(id, user.id, title, description, category, condition, city, mode, box, floor, decoded.length, 'open', now),
      ...decoded.map((d, i) => db.prepare('INSERT INTO photos (listing_id, idx, mime, data) VALUES (?,?,?,?)').bind(id, i, d.mime, d.data)),
    ]);
    if (city && !user.city) await db.prepare('UPDATE users SET city=? WHERE id=?').bind(city, user.id).run();
    return json({ ok: true, id });
  }
  m = path.match(/^\/api\/listings\/([A-Za-z0-9_-]{8,40})\/(withdraw|offer)$/);
  if (m && method === 'POST') {
    const l = await db.prepare('SELECT * FROM listings WHERE id=?').bind(m[1]).first<ListingRow>();
    if (!l) fail(404, 'This item isn’t here anymore.');
    const listing = l!;
    if (m[2] === 'withdraw') {
      if (listing.seller_id !== user.id) fail(403, 'Only the person who listed it can take it down.');
      const r = await db.prepare("UPDATE listings SET status='withdrawn' WHERE id=? AND status='open'").bind(listing.id).run();
      if (!r.meta.changes) fail(409, 'This item already has a buyer.');
      return json({ ok: true });
    }
    // Offer
    await limit(db, 'offer:' + user.id, 60, 36e5);
    if (listing.seller_id === user.id) fail(400, 'You can’t make an offer on your own item.');
    if (listing.status !== 'open') fail(409, 'Someone else’s offer already took this item.');
    if (!user.wallet_address) fail(400, 'Set up your wallet first.');
    const owed = await db.prepare("SELECT t.id FROM trades t WHERE (t.buyer_id=? OR t.seller_id=?) AND t.status IN ('received','rating') AND NOT EXISTS (SELECT 1 FROM ratings r WHERE r.trade_id=t.id AND r.from_id=?) LIMIT 1").bind(user.id, user.id, user.id).first<{ id: string }>();
    if (owed) fail(409, 'Please rate your last trade first. Every trade gets a rating before the next one.');
    const sats = int(body.sats);
    if (!Number.isSafeInteger(sats) || sats < 1000) fail(400, 'Offers start at 1,000 sats.');
    if (sats > 2_100_000_000_000_000) fail(400, 'That’s more Bitcoin than exists.');
    const prior = await db.prepare('SELECT status FROM offers WHERE listing_id=? AND buyer_id=?').bind(listing.id, user.id).first();
    if (prior) fail(409, 'You’ve already made your one offer on this item. No haggling here.');
    const won = sats >= listing.floor_sats;
    const offerId = rand(12), now = Date.now();
    if (!won) {
      await db.prepare('INSERT INTO offers (id, listing_id, buyer_id, sats, status, created) VALUES (?,?,?,?,?,?)').bind(offerId, listing.id, user.id, sats, 'declined', now).run();
      return json({ ok: true, won: false, message: 'Your offer was below what the seller will take, so it wasn’t accepted. Each person gets one offer per item.' });
    }
    // First qualifying offer takes the item. The conditional update makes this safe if two people offer at once.
    const take = await db.prepare("UPDATE listings SET status='taken' WHERE id=? AND status='open'").bind(listing.id).run();
    if (!take.meta.changes) fail(409, 'Someone else’s offer took this item a moment ago.');
    const seller = await db.prepare('SELECT * FROM users WHERE id=?').bind(listing.seller_id).first<User>();
    const trust = await trustOf(db, listing.seller_id);
    const consign = listing.mode === 'consign';
    const sellerPct = consign ? trust.sellerPct : 100;
    const sellerSats = consign ? Math.floor((sats * sellerPct) / 100) : sats;
    const nookSats = sats - sellerSats;
    const tradeId = rand(12);
    await db.batch([
      db.prepare('INSERT INTO offers (id, listing_id, buyer_id, sats, status, created) VALUES (?,?,?,?,?,?)').bind(offerId, listing.id, user.id, sats, 'won', now),
      db.prepare('INSERT INTO trades (id, listing_id, seller_id, buyer_id, sats, mode, seller_pct, seller_sats, nook_sats, seller_address, nook_address, status, created, updated) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)')
        .bind(tradeId, listing.id, listing.seller_id, user.id, sats, listing.mode, sellerPct, sellerSats, nookSats, seller!.wallet_address, consign ? env.TRADENOOK_NOOK_ADDRESS || NOOK_ADDRESS_DEFAULT : '', 'awaiting_payment', now, now),
    ]);
    return json({ ok: true, won: true, tradeId });
  }

  // ----- trades -----
  if (path === '/api/trades' && method === 'GET') {
    const { results } = await db.prepare('SELECT t.*, l.title, l.photos FROM trades t JOIN listings l ON l.id=t.listing_id WHERE t.buyer_id=? OR t.seller_id=? ORDER BY t.updated DESC LIMIT 100').bind(user.id, user.id).all<TradeRow & { title: string }>();
    return json({ trades: results.map((t) => ({ id: t.id, listingId: t.listing_id, title: t.title, sats: t.sats, status: t.status, mode: t.mode, role: t.buyer_id === user.id ? 'buyer' : 'seller', updated: t.updated })) });
  }
  m = path.match(/^\/api\/trades\/([A-Za-z0-9_-]{8,40})(?:\/(ship-to|paid|shipped|received|rate|thanks|cancel))?$/);
  if (m) {
    const t0 = await db.prepare('SELECT * FROM trades WHERE id=?').bind(m[1]).first<TradeRow>();
    if (!t0 || (t0.buyer_id !== user.id && t0.seller_id !== user.id)) fail(404, 'We couldn’t find that trade.');
    const t = t0!;
    const role = t.buyer_id === user.id ? 'buyer' : 'seller';
    const action = m[2];
    const set = async (fields: Record<string, unknown>, fromStatus: string[]): Promise<void> => {
      const keys = Object.keys(fields);
      const r = await db.prepare(`UPDATE trades SET ${keys.map((k) => k + '=?').join(', ')}, updated=? WHERE id=? AND status IN (${fromStatus.map(() => '?').join(',')})`)
        .bind(...keys.map((k) => fields[k]), Date.now(), t.id, ...fromStatus).run();
      if (!r.meta.changes) fail(409, 'This trade moved on already. Refresh the page.');
    };
    if (!action && method === 'GET') {
      const listing = await db.prepare('SELECT * FROM listings WHERE id=?').bind(t.listing_id).first<ListingRow>();
      const { results: ratings } = await db.prepare('SELECT from_id, role, honest, described, note, created FROM ratings WHERE trade_id=?').bind(t.id).all();
      return json({
        trade: {
          id: t.id, status: t.status, mode: t.mode, sats: t.sats, sellerPct: t.seller_pct, sellerSats: t.seller_sats, nookSats: t.nook_sats,
          sellerAddress: t.seller_address, nookAddress: t.nook_address, txid: t.txid, shipTo: t.ship_to, tracking: t.tracking,
          thanksSats: t.thanks_sats, thanksTxid: t.thanks_txid, created: t.created, updated: t.updated, role,
        },
        listing: listing ? publicListing(listing) : null,
        buyer: await publicUser(db, t.buyer_id), seller: await publicUser(db, t.seller_id),
        ratings, box: listing ? BOXES[listing.box] || '' : '',
      });
    }
    if (method !== 'POST') fail(405, 'Not allowed.');
    if (action === 'cancel') {
      if (t.status !== 'awaiting_payment') fail(409, 'Paid trades can’t be cancelled here. Settle it with the other person, then rate honestly.');
      await set({ status: 'cancelled' }, ['awaiting_payment']);
      await db.prepare("UPDATE listings SET status='open' WHERE id=? AND status='taken'").bind(t.listing_id).run();
      return json({ ok: true });
    }
    if (action === 'ship-to') {
      if (role !== 'buyer' || t.mode !== 'ship') fail(403, 'Only the buyer adds a shipping address.');
      const addr = str(body.shipTo, 400);
      if (addr.split('\n').filter(Boolean).length < 3) fail(400, 'Write the full address: name, street, and city, state, ZIP.');
      await set({ ship_to: addr }, ['awaiting_payment', 'paid']);
      return json({ ok: true });
    }
    if (action === 'paid') {
      if (role !== 'buyer') fail(403, 'Only the buyer can mark the payment.');
      if (t.mode === 'ship' && !t.ship_to) fail(400, 'Add your shipping address first.');
      const txid = str(body.txid, 64).toLowerCase();
      const tx = await getTx(txid);
      if (!tx) fail(400, 'We can’t see that payment on the test network yet. Wait a few seconds and try again.');
      const dup = await db.prepare('SELECT 1 FROM trades WHERE txid=? AND id<>?').bind(txid, t.id).first();
      if (dup) fail(400, 'That payment is already used for another trade.');
      if (paidTo(tx!, t.seller_address) < t.seller_sats) fail(400, `That payment doesn’t send ${t.seller_sats.toLocaleString('en-US')} sats to the seller’s address.`);
      if (t.nook_sats > 0 && paidTo(tx!, t.nook_address) < t.nook_sats) fail(400, `That payment doesn’t send the nook’s ${t.nook_sats.toLocaleString('en-US')} sats.`);
      await set({ status: 'paid', txid }, ['awaiting_payment']);
      await db.prepare("UPDATE listings SET status='sold' WHERE id=?").bind(t.listing_id).run();
      return json({ ok: true });
    }
    if (action === 'shipped') {
      if (role !== 'seller' || t.mode !== 'ship') fail(403, 'Only the seller marks a package as shipped.');
      await set({ status: 'shipped', tracking: str(body.tracking, 60) }, ['paid']);
      return json({ ok: true });
    }
    if (action === 'received') {
      if (role !== 'buyer') fail(403, 'Only the buyer confirms they have the item.');
      await set({ status: 'received' }, t.mode === 'ship' ? ['shipped', 'paid'] : ['paid']);
      return json({ ok: true });
    }
    if (action === 'rate') {
      if (!['received', 'rating'].includes(t.status)) fail(409, 'You can rate once the buyer has the item.');
      const honest = int(body.honest), described = int(body.described);
      if (!(honest >= 1 && honest <= 5) || !(described >= 1 && described <= 5)) fail(400, 'Pick 1 to 5 stars for both questions.');
      const note = str(body.note, 500);
      const r = await db.prepare('INSERT OR IGNORE INTO ratings (trade_id, from_id, to_id, role, honest, described, note, created) VALUES (?,?,?,?,?,?,?,?)')
        .bind(t.id, user.id, role === 'buyer' ? t.seller_id : t.buyer_id, role, honest, described, note, Date.now()).run();
      if (!r.meta.changes) fail(409, 'You already rated this trade.');
      const n = await db.prepare('SELECT COUNT(*) AS n FROM ratings WHERE trade_id=?').bind(t.id).first<{ n: number }>();
      await db.prepare('UPDATE trades SET status=?, updated=? WHERE id=?').bind((n?.n ?? 0) >= 2 ? 'complete' : 'rating', Date.now(), t.id).run();
      return json({ ok: true });
    }
    if (action === 'thanks') {
      if (role !== 'buyer') fail(403, 'Only the buyer can send extra.');
      const mine = await db.prepare('SELECT 1 FROM ratings WHERE trade_id=? AND from_id=?').bind(t.id, user.id).first();
      if (!mine) fail(409, 'Rate the trade first.');
      if (t.thanks_txid) fail(409, 'You already sent extra on this trade. Thank you!');
      const sats = int(body.sats);
      if (!(sats >= 1 && sats <= t.sats)) fail(400, 'Extra can be anything up to the full trade amount.');
      const txid = str(body.txid, 64).toLowerCase();
      const tx = await getTx(txid);
      if (!tx) fail(400, 'We can’t see that payment on the test network yet.');
      if (txid === t.txid) fail(400, 'That’s the original payment.');
      if (paidTo(tx!, t.seller_address) < sats) fail(400, 'That payment doesn’t reach the seller’s address.');
      await db.prepare('UPDATE trades SET thanks_sats=?, thanks_txid=?, updated=? WHERE id=?').bind(sats, txid, Date.now(), t.id).run();
      return json({ ok: true });
    }
  }

  return json({ error: 'Not found.' }, 404);
}
