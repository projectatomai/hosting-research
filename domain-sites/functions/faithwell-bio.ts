// Faithwell BioLock unlock (WebAuthn, platform authenticators: face, fingerprint or screen lock).
// Used ONLY to make sure each person gets one vote per group (Brad 2026-12-03). No names, emails or passwords.
// WebAuthn helpers copied from tradenook-api.ts (Unlicense). Tables: bio_people, bio_creds, bio_challenges, bio_sessions.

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


const SESSION_DAYS = 365;
const cookieOf = (req: Request, name: string): string => {
  const m = (req.headers.get('cookie') || '').match(new RegExp('(?:^|;\\s*)' + name + '=([^;]+)'));
  return m ? m[1] : '';
};
const str = (v: unknown, max: number): string => String(v ?? '').replace(/[\u0000-\u001f]/g, '').trim().slice(0, max);
const json = (o: unknown, status = 200, extra: Record<string, string> = {}): Response =>
  new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...extra } });

/** The signed-in person's id, or null. */
export async function bioPerson(req: Request, db: D1Database): Promise<string | null> {
  const tok = cookieOf(req, 'fw_s');
  if (!tok || tok.length > 100) return null;
  const row = await db.prepare('SELECT person_id FROM bio_sessions WHERE token_hash=? AND expires>?').bind(b64u(await sha256(tok)), Date.now()).first<{ person_id: string }>();
  return row ? row.person_id : null;
}

async function session(db: D1Database, personId: string): Promise<string> {
  const tok = rand(32);
  await db.prepare('INSERT INTO bio_sessions (token_hash, person_id, expires) VALUES (?,?,?)').bind(b64u(await sha256(tok)), personId, Date.now() + SESSION_DAYS * 864e5).run();
  return `fw_s=${tok}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${SESSION_DAYS * 86400}`;
}

export async function faithwellBio(req: Request, db: D1Database, url: URL): Promise<Response> {
  try {
    const path = url.pathname.replace(/\/+$/, '');
    const origin = url.protocol + '//' + url.host;
    const rpId = url.hostname;
    if (path === '/api/bio/me' && req.method === 'GET') return json({ unlocked: !!(await bioPerson(req, db)) });
    if (req.method !== 'POST') return json({ error: 'Not found' }, 404);
    const body = (await req.json().catch(() => ({}))) as Record<string, unknown>;
    if (path === '/api/bio/register/start') {
      const cid = rand(), challenge = rand(32), personId = rand(12);
      await db.batch([
        db.prepare('DELETE FROM bio_challenges WHERE created<?').bind(Date.now() - 6e5),
        db.prepare('INSERT INTO bio_challenges (id, challenge, person_id, created) VALUES (?,?,?,?)').bind(cid, challenge, personId, Date.now()),
      ]);
      return json({ cid, options: { challenge, rp: { id: rpId, name: 'Faithwell' }, user: { id: personId, name: 'Faithwell vote', displayName: 'Faithwell vote' } } });
    }
    if (path === '/api/bio/register/finish') {
      const ch = await db.prepare('SELECT * FROM bio_challenges WHERE id=? AND created>?').bind(str(body.cid, 64), Date.now() - 6e5).first<{ challenge: string; person_id: string }>();
      if (!ch || !ch.person_id) fail(400, 'This unlock expired. Please try again.');
      const clientData = unb64u(str(body.clientDataJSON, 4000));
      checkClientData(clientData, 'webauthn.create', ch!.challenge, origin);
      const att = cborDecode(unb64u(str(body.attestationObject, 20000))).value as Map<Cbor, Cbor>;
      const authData = att instanceof Map ? att.get('authData') : null;
      if (!(authData instanceof Uint8Array)) fail(400, 'Bad BioLock key data.');
      const ad = parseAuthData(authData as Uint8Array);
      if (!equal(ad.rpIdHash, await sha256(rpId))) fail(400, 'This BioLock key belongs to a different site.');
      if (!(ad.flags & 0x04)) fail(400, 'Please confirm with your face or fingerprint.');
      if (!ad.credId || !ad.cose) fail(400, 'Bad BioLock key data.');
      const { jwk, alg } = coseToJwk(ad.cose!);
      const now = Date.now();
      await db.batch([
        db.prepare('DELETE FROM bio_challenges WHERE id=?').bind(str(body.cid, 64)),
        db.prepare('INSERT INTO bio_people (id, created) VALUES (?,?)').bind(ch!.person_id, now),
        db.prepare('INSERT INTO bio_creds (id, person_id, jwk, alg, counter, created) VALUES (?,?,?,?,?,?)').bind(b64u(ad.credId!), ch!.person_id, JSON.stringify(jwk), alg, ad.counter, now),
      ]);
      return json({ ok: true }, 200, { 'set-cookie': await session(db, ch!.person_id) });
    }
    if (path === '/api/bio/login/start') {
      const cid = rand(), challenge = rand(32);
      await db.prepare('INSERT INTO bio_challenges (id, challenge, person_id, created) VALUES (?,?,?,?)').bind(cid, challenge, null, Date.now()).run();
      return json({ cid, options: { challenge, rpId } });
    }
    if (path === '/api/bio/login/finish') {
      const ch = await db.prepare('SELECT * FROM bio_challenges WHERE id=? AND created>?').bind(str(body.cid, 64), Date.now() - 6e5).first<{ challenge: string }>();
      if (!ch) fail(400, 'This unlock expired. Please try again.');
      const cred = await db.prepare('SELECT * FROM bio_creds WHERE id=?').bind(str(body.id, 400)).first<{ id: string; person_id: string; jwk: string; alg: number; counter: number }>();
      if (!cred) fail(404, 'We don’t know this device yet. Tap “Set up BioLock” first.');
      const clientData = unb64u(str(body.clientDataJSON, 4000));
      checkClientData(clientData, 'webauthn.get', ch!.challenge, origin);
      const authData = unb64u(str(body.authenticatorData, 4000));
      const ad = parseAuthData(authData);
      if (!equal(ad.rpIdHash, await sha256(rpId))) fail(400, 'This BioLock key belongs to a different site.');
      if (!(ad.flags & 0x04)) fail(400, 'Please confirm with your face or fingerprint.');
      const ok = await verifySig(cred!.jwk, cred!.alg, concat(authData, await sha256(clientData)), unb64u(str(body.signature, 2000)));
      if (!ok) fail(400, 'That didn’t check out. Please try again.');
      if (ad.counter && cred!.counter && ad.counter <= cred!.counter) fail(400, 'This key looks copied. Please use your own device.');
      await db.batch([
        db.prepare('DELETE FROM bio_challenges WHERE id=?').bind(str(body.cid, 64)),
        db.prepare('UPDATE bio_creds SET counter=? WHERE id=?').bind(ad.counter, cred!.id),
      ]);
      return json({ ok: true }, 200, { 'set-cookie': await session(db, cred!.person_id) });
    }
    return json({ error: 'Not found' }, 404);
  } catch (e) {
    if (e instanceof HttpError) return json({ error: e.message }, e.status);
    return json({ error: 'Something went wrong. Please try again.' }, 500);
  }
}
