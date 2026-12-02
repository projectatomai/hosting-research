// Field of Why AI interest form: name, email, role or interest, optional note.
// 1. Checks the Cloudflare Turnstile token. 2. Validates fields. 3. Emails INBOX via the EMAIL binding.
// Nothing is stored.

const ROLES = {
  learner: 'I want to learn',
  family: 'Parent or family member',
  educator: 'Teacher or educator',
  volunteer: 'Volunteer or mentor',
  community: 'Community partner or host site',
  other: 'Something else',
};

const json = (status, body, origin) =>
  new Response(JSON.stringify(body), {
    status,
    headers: {
      'Content-Type': 'application/json',
      'Cache-Control': 'no-store',
      ...(origin ? { 'Access-Control-Allow-Origin': origin, Vary: 'Origin' } : {}),
    },
  });

const esc = (s) =>
  String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);

const clean = (v, max) => (typeof v === 'string' ? v.replace(/\s+/g, ' ').trim().slice(0, max) : '');

async function readFields(request) {
  const type = request.headers.get('Content-Type') || '';
  if (type.includes('application/json')) return (await request.json()) || {};
  if (type.includes('form')) return Object.fromEntries(await request.formData());
  return null;
}

async function turnstileOk(token, ip, secret) {
  if (!token || !secret) return false;
  const body = new FormData();
  body.append('secret', secret);
  body.append('response', token);
  if (ip) body.append('remoteip', ip);
  const r = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', { method: 'POST', body });
  const d = await r.json().catch(() => ({}));
  return d.success === true && (!d.hostname || d.hostname === 'fieldofwhy.ai' || d.hostname.endsWith('.fieldofwhy.ai'));
}

export default {
  async fetch(request, rawEnv) {
    const env = { INBOX: 'hello@projectatom.ai', FROM_EMAIL: 'hello@fieldofwhy.ai', FROM_NAME: 'Field of Why AI', ALLOWED_ORIGINS: 'https://fieldofwhy.ai', ...rawEnv };
    const allowed = (env.ALLOWED_ORIGINS || '').split(',').map((s) => s.trim()).filter(Boolean);
    const origin = request.headers.get('Origin') || '';
    const corsOrigin = allowed.includes(origin) ? origin : '';

    if (request.method === 'OPTIONS') {
      return new Response(null, {
        status: 204,
        headers: corsOrigin
          ? { 'Access-Control-Allow-Origin': corsOrigin, 'Access-Control-Allow-Methods': 'POST, OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type', 'Access-Control-Max-Age': '86400' }
          : {},
      });
    }
    if (request.method !== 'POST') return json(405, { ok: false, error: 'Send a POST.' }, corsOrigin);
    if (origin && !corsOrigin) return json(403, { ok: false, error: 'Not allowed.' });

    let f;
    try { f = await readFields(request); } catch { f = null; }
    if (!f || typeof f !== 'object') return json(400, { ok: false, error: 'Send JSON or form data.' }, corsOrigin);

    // Honeypot: hidden from people. Anything in it is a bot; answer as if it worked.
    if (clean(f.website, 200)) return json(200, { ok: true }, corsOrigin);

    const ip = request.headers.get('CF-Connecting-IP') || '';
    if (!(await turnstileOk(f['cf-turnstile-response'] || f.token, ip, env.TURNSTILE_SECRET))) {
      return json(400, { ok: false, error: 'Please finish the quick check and try again.' }, corsOrigin);
    }

    const name = clean(f.name, 120);
    const email = clean(f.email, 200).toLowerCase();
    const role = ROLES[clean(f.role, 40)] ? clean(f.role, 40) : '';
    const note = typeof f.note === 'string' ? f.note.trim().slice(0, 3000) : '';
    if (!name) return json(400, { ok: false, error: 'Please add your name.' }, corsOrigin);
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return json(400, { ok: false, error: 'Please add a valid email.' }, corsOrigin);
    if (!role) return json(400, { ok: false, error: 'Please pick your role or interest.' }, corsOrigin);

    const roleLabel = ROLES[role];
    const when = new Date().toISOString();
    const text = [
      'New interest from fieldofwhy.ai',
      '',
      `Name: ${name}`,
      `Email: ${email}`,
      `Role or interest: ${roleLabel}`,
      `Note: ${note || '(none)'}`,
      '',
      `Sent ${when}`,
    ].join('\n');
    const row = (k, v) => `<tr><td style="padding:6px 14px 6px 0;color:#5b6472;vertical-align:top">${k}</td><td style="padding:6px 0;color:#1d2430">${v}</td></tr>`;
    const html = `<div style="font:16px/1.5 -apple-system,Segoe UI,Roboto,sans-serif;background:#fff8ec;padding:24px"><div style="max-width:560px;margin:0 auto;background:#ffffff;border-radius:16px;padding:24px;border:1px solid #efe4cf"><p style="margin:0 0 4px;color:#1f6b4f;font-weight:700">Field of Why AI</p><h1 style="margin:0 0 16px;font-size:20px;color:#1d2430">New interest form</h1><table style="border-collapse:collapse">${row('Name', esc(name))}${row('Email', `<a href="mailto:${esc(email)}">${esc(email)}</a>`)}${row('Role or interest', esc(roleLabel))}${row('Note', note ? esc(note).replace(/\n/g, '<br>') : '<span style="color:#8a929e">(none)</span>')}</table><p style="margin:18px 0 0;color:#8a929e;font-size:13px">Sent ${esc(when)} from fieldofwhy.ai. Reply to this email to answer ${esc(name)}.</p></div></div>`;

    try {
      await env.EMAIL.send({
        from: { email: env.FROM_EMAIL, name: env.FROM_NAME || 'Field of Why AI' },
        to: env.INBOX,
        replyTo: { email, name },
        subject: `Field of Why AI interest: ${name} (${roleLabel})`,
        text,
        html,
      });
    } catch (e) {
      console.error('send failed', e && e.message);
      return json(502, { ok: false, error: 'That didn’t go through. Please try again in a minute.' }, corsOrigin);
    }
    return json(200, { ok: true }, corsOrigin);
  },
};
