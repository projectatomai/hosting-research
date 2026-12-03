// BioLock sign-in (fingerprint or face on this device only, WebAuthn platform authenticators) and push keys. No passwords, no email, no third-party sign-in.
import {
  generateRegistrationOptions, verifyRegistrationResponse, generateAuthenticationOptions, verifyAuthenticationResponse,
} from '@simplewebauthn/server';
import type { Env } from './env';

export const RP_NAME = 'Branchwell';
export const VOTE_WAIT_MS = 24 * 3600 * 1000;
const SESSION_DAYS = 60;
export interface Account { id: string; handle: string; created_at: number }

const b64u = (b: Uint8Array) => btoa(String.fromCharCode(...b)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const unb64u = (s: string) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((s.length + 3) % 4)), (c) => c.charCodeAt(0));
export const randomId = (n = 18) => b64u(crypto.getRandomValues(new Uint8Array(n)));
export async function sha256(s: string) { return b64u(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))); }

function rp(req: Request) { const u = new URL(req.url); return { rpID: u.hostname, origin: u.origin }; }
export const HANDLE_RE = /^[a-z0-9](?:[a-z0-9-]{1,28}[a-z0-9])$/;

export async function currentAccount(req: Request, env: Env): Promise<Account | null> {
  const m = (req.headers.get('cookie') || '').match(/(?:^|;\s*)bw_s=([A-Za-z0-9_-]+)/);
  if (!m) return null;
  const row = await env.DB.prepare('SELECT a.id, a.handle, a.created_at FROM sessions s JOIN accounts a ON a.id = s.account_id WHERE s.id = ? AND s.expires_at > ?')
    .bind(await sha256(m[1]), Date.now()).first<Account>();
  return row || null;
}
export const canVote = (a: Account) => Date.now() - a.created_at >= VOTE_WAIT_MS;

async function startSession(env: Env, accountId: string): Promise<string> {
  const token = randomId(32);
  const now = Date.now();
  await env.DB.prepare('INSERT INTO sessions (id, account_id, created_at, expires_at) VALUES (?, ?, ?, ?)').bind(await sha256(token), accountId, now, now + SESSION_DAYS * 864e5).run();
  return `bw_s=${token}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${SESSION_DAYS * 86400}`;
}
export const clearCookie = 'bw_s=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0';

const json = (body: unknown, status = 200, headers: Record<string, string> = {}) =>
  new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store', ...headers } });

async function saveChallenge(env: Env, kind: string, challenge: string, data: unknown) {
  const id = randomId();
  await env.DB.prepare('DELETE FROM challenges WHERE created_at < ?').bind(Date.now() - 600_000).run();
  await env.DB.prepare('INSERT INTO challenges (id, challenge, kind, data, created_at) VALUES (?, ?, ?, ?, ?)').bind(id, challenge, kind, JSON.stringify(data ?? null), Date.now()).run();
  return id;
}
async function takeChallenge(env: Env, id: string, kind: string) {
  const row = await env.DB.prepare('SELECT challenge, data, created_at FROM challenges WHERE id = ? AND kind = ?').bind(id, kind).first<{ challenge: string; data: string; created_at: number }>();
  await env.DB.prepare('DELETE FROM challenges WHERE id = ?').bind(id).run();
  if (!row || Date.now() - row.created_at > 600_000) return null;
  return { challenge: row.challenge, data: JSON.parse(row.data) };
}

/** /api/auth/* */
export async function handleAuth(req: Request, env: Env, path: string): Promise<Response> {
  const { rpID, origin } = rp(req);
  if (req.method !== 'POST') return json({ error: 'POST only' }, 405);
  if (req.headers.get('origin') !== origin) return json({ error: 'Bad origin.' }, 403);
  const body = await req.json<Record<string, unknown>>().catch(() => ({} as Record<string, unknown>));
  const me = await currentAccount(req, env);

  if (path === 'register/options') {
    // New account (pick a name), adding this device while signed in, or adding it through a one-time link.
    let handle = me?.handle || String(body.handle || '').trim().toLowerCase();
    let userId = me?.id;
    let link: string | null = null;
    if (!me && body.link) {
      const l = await linkAccount(env, String(body.link));
      if (!l) return json({ error: 'That link has expired or was already used. Make a new one on a signed-in device.' }, 400);
      handle = l.handle; userId = l.id; link = String(body.link);
    } else if (!me) {
      if (!HANDLE_RE.test(handle)) return json({ error: 'Pick a name of 3 to 30 letters, numbers or dashes.' }, 400);
      if (RESERVED.has(handle)) return json({ error: 'That name is taken. Try another.' }, 400);
      if (await env.DB.prepare('SELECT 1 FROM accounts WHERE handle = ?').bind(handle).first()) return json({ error: 'That name is taken. Try another.' }, 400);
      if (await env.DB.prepare('SELECT 1 FROM orgs WHERE handle = ?').bind(handle).first()) return json({ error: 'That name belongs to a program here. Try another.' }, 400);
      const ipHash = await sha256((req.headers.get('cf-connecting-ip') || '') + (env.IP_SALT || ''));
      const n = await env.DB.prepare('SELECT COUNT(*) AS n FROM accounts WHERE ip_hash = ? AND created_at > ?').bind(ipHash, Date.now() - 864e5).first<number>('n');
      if ((n || 0) >= 3) return json({ error: 'Too many new accounts from this network today. Try again tomorrow.' }, 429);
      userId = crypto.randomUUID();
    }
    const opts = await generateRegistrationOptions({
      rpName: RP_NAME, rpID, userName: handle!, userDisplayName: handle!, userID: new TextEncoder().encode(userId!) as Uint8Array<ArrayBuffer>,
      attestationType: 'none', authenticatorSelection: { authenticatorAttachment: 'platform', residentKey: 'required', userVerification: 'required' },
    });
    const cid = await saveChallenge(env, 'reg', opts.challenge, { handle, userId, existing: !!me || !!link, link });
    return json({ cid, options: { ...opts, hints: ['client-device'] } });
  }

  if (path === 'register/verify') {
    const ch = await takeChallenge(env, String(body.cid || ''), 'reg');
    if (!ch) return json({ error: 'That took too long. Try again.' }, 400);
    let v;
    const why = deviceOnly(body.response, true);
    if (why) return json({ error: why }, 400);
    try { v = await verifyRegistrationResponse({ response: body.response as never, expectedChallenge: ch.challenge, expectedOrigin: origin, expectedRPID: rpID, requireUserVerification: true }); }
    catch (e) { return json({ error: 'BioLock could not use this device: ' + (e as Error).message }, 400); }
    if (!v.verified || !v.registrationInfo) return json({ error: 'BioLock could not use this device.' }, 400);
    const { handle, userId, existing, link } = ch.data as { handle: string; userId: string; existing: boolean; link: string | null };
    let viaLink = false;
    if (link) { if (!(await useLink(env, link, userId))) return json({ error: 'That link has expired or was already used.' }, 400); viaLink = true; }
    const now = Date.now();
    if (!existing) {
      const ipHash = await sha256((req.headers.get('cf-connecting-ip') || '') + (env.IP_SALT || ''));
      try { await env.DB.prepare('INSERT INTO accounts (id, handle, created_at, ip_hash) VALUES (?, ?, ?, ?)').bind(userId, handle, now, ipHash).run(); }
      catch { return json({ error: 'That name was just taken. Try another.' }, 400); }
    } else if (!viaLink && (!me || me.id !== userId)) return json({ error: 'Sign in again.' }, 401);
    const cred = v.registrationInfo.credential;
    await env.DB.prepare('INSERT INTO passkeys (id, account_id, public_key, counter, transports, created_at) VALUES (?, ?, ?, ?, ?, ?)')
      .bind(cred.id, userId, b64u(cred.publicKey), cred.counter, JSON.stringify(cred.transports || []), now).run();
    const headers: Record<string, string> = existing && !viaLink ? {} : { 'set-cookie': await startSession(env, userId) };
    return json({ ok: true, handle, id: cred.id }, 200, headers);
  }

  if (path === 'login/options') {
    // Never an empty list: that is what makes browsers offer a QR code for another device.
    // The browser sends the ids it enrolled on this device; no ids means "add this device with a one-time link".
    const ids = (Array.isArray(body.ids) ? body.ids : []).map(String).filter((x) => /^[A-Za-z0-9_-]{16,512}$/.test(x)).slice(0, 20);
    if (!ids.length) return json({ error: 'This device has no BioLock for Branchwell yet. On a device where you are signed in, open your account and make a one-time link to add this one.', code: 'no-device' }, 400);
    const opts = await generateAuthenticationOptions({ rpID, userVerification: 'required', allowCredentials: ids.map((id) => ({ id, transports: ['internal'] })) });
    const cid = await saveChallenge(env, 'auth', opts.challenge, ids);
    return json({ cid, options: { ...opts, hints: ['client-device'] } });
  }

  if (path === 'device-link/create') {
    // A 10-minute, single-use link to add another device to your account. Never a QR code.
    if (!me) return json({ error: 'Sign in first.' }, 401);
    const token = randomId(24);
    await env.DB.prepare('DELETE FROM device_links WHERE expires_at < ?').bind(Date.now()).run();
    await env.DB.prepare('INSERT INTO device_links (id, account_id, created_at, expires_at) VALUES (?, ?, ?, ?)').bind(await sha256(token), me.id, Date.now(), Date.now() + 600_000).run();
    return json({ ok: true, url: `${origin}/add-device#${token}`, minutes: 10 });
  }

  if (path === 'login/verify') {
    const ch = await takeChallenge(env, String(body.cid || ''), 'auth');
    if (!ch) return json({ error: 'That took too long. Try again.' }, 400);
    const resp = body.response as { id: string };
    const pk = await env.DB.prepare('SELECT id, account_id, public_key, counter, transports FROM passkeys WHERE id = ?').bind(resp?.id || '').first<{ id: string; account_id: string; public_key: string; counter: number; transports: string }>();
    if (!pk || !(ch.data as string[]).includes(pk.id)) return json({ error: 'We don\'t know this BioLock. Add this device with a one-time link first.', code: 'no-device' }, 400);
    const why = deviceOnly(body.response, false);
    if (why) return json({ error: why }, 400);
    let v;
    try {
      v = await verifyAuthenticationResponse({ response: body.response as never, expectedChallenge: ch.challenge, expectedOrigin: origin, expectedRPID: rpID, requireUserVerification: true,
        credential: { id: pk.id, publicKey: unb64u(pk.public_key), counter: pk.counter, transports: JSON.parse(pk.transports || '[]') } });
    } catch (e) { return json({ error: 'BioLock did not match: ' + (e as Error).message }, 400); }
    if (!v.verified) return json({ error: 'BioLock did not match.' }, 400);
    await env.DB.prepare('UPDATE passkeys SET counter = ?, last_used = ? WHERE id = ?').bind(v.authenticationInfo.newCounter, Date.now(), pk.id).run();
    const acct = await env.DB.prepare('SELECT handle FROM accounts WHERE id = ?').bind(pk.account_id).first<string>('handle');
    return json({ ok: true, handle: acct }, 200, { 'set-cookie': await startSession(env, pk.account_id) });
  }

  if (path === 'logout') {
    const m = (req.headers.get('cookie') || '').match(/(?:^|;\s*)bw_s=([A-Za-z0-9_-]+)/);
    if (m) await env.DB.prepare('DELETE FROM sessions WHERE id = ?').bind(await sha256(m[1])).run();
    return json({ ok: true }, 200, { 'set-cookie': clearCookie });
  }

  if (path === 'push-keys/create') {
    if (!me) return json({ error: 'Sign in first.' }, 401);
    const count = await env.DB.prepare('SELECT COUNT(*) AS n FROM push_keys WHERE account_id = ?').bind(me.id).first<number>('n');
    if ((count || 0) >= 10) return json({ error: 'You have 10 push keys. Remove one first.' }, 400);
    const name = String(body.name || 'My computer').slice(0, 60);
    const key = 'bw_push_' + randomId(24).replace(/[-_]/g, 'x');
    await env.DB.prepare('INSERT INTO push_keys (id, account_id, name, hash, created_at) VALUES (?, ?, ?, ?, ?)').bind(randomId(9), me.id, name, await sha256(key), Date.now()).run();
    return json({ ok: true, key, handle: me.handle });
  }
  if (path === 'push-keys/delete') {
    if (!me) return json({ error: 'Sign in first.' }, 401);
    await env.DB.prepare('DELETE FROM push_keys WHERE id = ? AND account_id = ?').bind(String(body.id || ''), me.id).run();
    return json({ ok: true });
  }
  return json({ error: 'Not found' }, 404);
}

/** Git over HTTPS sends "Basic name:push-key". */
export async function pusherFromBasic(req: Request, env: Env): Promise<Account | null> {
  const h = req.headers.get('authorization') || '';
  if (!h.startsWith('Basic ')) return null;
  let decoded = '';
  try { decoded = atob(h.slice(6)); } catch { return null; }
  const i = decoded.indexOf(':');
  const key = decoded.slice(i + 1);
  if (!key.startsWith('bw_push_')) return null;
  const row = await env.DB.prepare('SELECT a.id, a.handle, a.created_at, k.id AS kid FROM push_keys k JOIN accounts a ON a.id = k.account_id WHERE k.hash = ?')
    .bind(await sha256(key)).first<Account & { kid: string }>();
  if (!row) return null;
  await env.DB.prepare('UPDATE push_keys SET last_used = ? WHERE id = ?').bind(Date.now(), row.kid).run();
  return { id: row.id, handle: row.handle, created_at: row.created_at };
}

// BioLock: only the fingerprint or face reader built into this device. No security keys, no phone-by-QR.
const BLOCKED_TRANSPORTS = ['usb', 'nfc', 'ble', 'smart-card'];
function deviceOnly(resp: unknown, registering: boolean): string | null {
  const r = resp as { authenticatorAttachment?: string; response?: { transports?: string[] } } | null;
  if (!r || r.authenticatorAttachment !== 'platform') return 'BioLock only works with the fingerprint or face reader built into this device.';
  if (registering) {
    const t = r.response?.transports || [];
    if (!t.includes('internal') || t.some((x) => BLOCKED_TRANSPORTS.includes(x))) return 'BioLock only works with the fingerprint or face reader built into this device, not a security key or another phone.';
  }
  return null;
}
async function linkAccount(env: Env, token: string) {
  return env.DB.prepare('SELECT a.id, a.handle FROM device_links l JOIN accounts a ON a.id = l.account_id WHERE l.id = ? AND l.expires_at > ? AND l.used_at IS NULL')
    .bind(await sha256(token), Date.now()).first<{ id: string; handle: string }>();
}
async function useLink(env: Env, token: string, accountId: string) {
  const r = await env.DB.prepare('UPDATE device_links SET used_at = ? WHERE id = ? AND account_id = ? AND expires_at > ? AND used_at IS NULL')
    .bind(Date.now(), await sha256(token), accountId, Date.now()).run();
  return (r.meta.changes || 0) === 1;
}

export const RESERVED = new Set(['hellolightwell', 'trendii', 'quillflow', 'otherworldvision', 'noctvrne', 'jotkey', 'champagnedamage', 'brightpatchstories', 'neverwastv', 'api', 'assets', 'widget', 'signin', 'signout', 'account', 'new', 'repos', 'how-to-pull', 'how-to-contribute', 'rules',
  'features', 'feature-vote', 'careers', 'privacy', 'source', 'robots.txt', 'sitemap.xml', 'llms.txt', 'favicon.svg', 'admin', 'branchwell-votes',
  'about', 'help', 'login', 'logout', 'settings', 'u', 'static', 'www', 'git', 'root', 'system', 'votes', 'search', 'explore', 'add-device', 'approve-key', 'companies', 'programs', 'research', 'projects', 'orgs']);
