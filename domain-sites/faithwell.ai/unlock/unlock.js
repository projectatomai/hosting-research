// Faithwell BioLock unlock: face or fingerprint, used only so each person gets one vote per group.
(() => {
  'use strict';
  const msg = document.getElementById('bio-msg');
  const b64u = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  const unb64u = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((s.length + 3) % 4)), (c) => c.charCodeAt(0));
  const post = async (path, body) => {
    const r = await fetch(path, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body || {}) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(j.error || 'Something went wrong. Please try again.');
    return j;
  };
  let next = '/groups/';
  try { const n = new URLSearchParams(location.search).get('next'); if (n && /^\/[a-z0-9/_-]*$/i.test(n)) next = n; } catch (e) {}
  const done = () => { msg.textContent = 'Unlocked. Thank you!'; setTimeout(() => { location.href = next; }, 600); };
  const say = (t) => { msg.textContent = t; };

  async function unlock() {
    say('Confirm with your face or fingerprint…');
    try {
      const s = await post('/api/bio/login/start');
      const cred = await navigator.credentials.get({ publicKey: { challenge: unb64u(s.options.challenge), rpId: s.options.rpId, userVerification: 'required', timeout: 60000 } });
      await post('/api/bio/login/finish', { cid: s.cid, id: cred.id, clientDataJSON: b64u(cred.response.clientDataJSON), authenticatorData: b64u(cred.response.authenticatorData), signature: b64u(cred.response.signature) });
      done();
    } catch (e) { say(e.name === 'NotAllowedError' ? 'Not unlocked. If this is your first time here, tap “Set up BioLock”.' : e.message); }
  }

  async function setup() {
    say('Confirm with your face or fingerprint…');
    try {
      const s = await post('/api/bio/register/start');
      const o = s.options;
      const cred = await navigator.credentials.create({ publicKey: {
        challenge: unb64u(o.challenge), rp: o.rp, user: { id: unb64u(o.user.id), name: o.user.name, displayName: o.user.displayName },
        pubKeyCredParams: [{ type: 'public-key', alg: -7 }, { type: 'public-key', alg: -257 }, { type: 'public-key', alg: -8 }],
        authenticatorSelection: { authenticatorAttachment: 'platform', userVerification: 'required', residentKey: 'required' },
        attestation: 'none', timeout: 60000 } });
      await post('/api/bio/register/finish', { cid: s.cid, clientDataJSON: b64u(cred.response.clientDataJSON), attestationObject: b64u(cred.response.attestationObject) });
      done();
    } catch (e) { say(e.name === 'NotAllowedError' ? 'Setup was cancelled. Please try again.' : e.name === 'InvalidStateError' ? 'This device is already set up. Tap “Unlock”.' : e.message); }
  }

  if (!window.PublicKeyCredential) { say('This browser can’t use BioLock. Try a recent phone or computer with a fingerprint reader or face unlock.'); return; }
  document.getElementById('bio-unlock').addEventListener('click', unlock);
  document.getElementById('bio-setup').addEventListener('click', setup);
  fetch('/api/bio/me').then((r) => r.json()).then((j) => { if (j.unlocked) say('You’re already unlocked on this device.'); }).catch(() => {});
})();
