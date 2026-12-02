// Branchwell client: passkey sign-in, push keys, votes, careers form. No trackers.
(function () {
  'use strict';
  var b2u = function (buf) { var s = ''; new Uint8Array(buf).forEach(function (b) { s += String.fromCharCode(b); }); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); };
  var u2b = function (s) { s = s.replace(/-/g, '+').replace(/_/g, '/'); while (s.length % 4) s += '='; var bin = atob(s), out = new Uint8Array(bin.length); for (var i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i); return out.buffer; };
  function post(url, body) {
    return fetch(url, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body || {}), credentials: 'same-origin' })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok || j.error) throw new Error(j.error || j.message || 'Something went wrong.'); return j; }); });
  }
  function say(el, text, bad) { if (!el) return; el.textContent = text; el.className = bad ? 'err' : 'muted'; }
  var back = function () { var p = new URLSearchParams(location.search).get('back'); return p && p.charAt(0) === '/' && p.charAt(1) !== '/' ? p : '/account'; };

  function register(handle, msg) {
    if (!window.PublicKeyCredential) { say(msg, 'This browser does not support passkeys. Try a recent Safari, Chrome, Edge or Firefox.', true); return Promise.resolve(); }
    say(msg, 'Follow your device to make a passkey…');
    return post('/api/auth/register/options', { handle: handle }).then(function (r) {
      var o = r.options;
      var pk = { challenge: u2b(o.challenge), rp: o.rp, user: { id: u2b(o.user.id), name: o.user.name, displayName: o.user.displayName },
        pubKeyCredParams: o.pubKeyCredParams, timeout: o.timeout, attestation: o.attestation, authenticatorSelection: o.authenticatorSelection,
        excludeCredentials: (o.excludeCredentials || []).map(function (c) { return { id: u2b(c.id), type: c.type, transports: c.transports }; }) };
      return navigator.credentials.create({ publicKey: pk }).then(function (c) {
        return post('/api/auth/register/verify', { cid: r.cid, response: { id: c.id, rawId: b2u(c.rawId), type: c.type,
          response: { clientDataJSON: b2u(c.response.clientDataJSON), attestationObject: b2u(c.response.attestationObject), transports: c.response.getTransports ? c.response.getTransports() : [] },
          clientExtensionResults: c.getClientExtensionResults ? c.getClientExtensionResults() : {}, authenticatorAttachment: c.authenticatorAttachment } });
      });
    });
  }
  function login(msg) {
    if (!window.PublicKeyCredential) { say(msg, 'This browser does not support passkeys.', true); return Promise.resolve(); }
    say(msg, 'Follow your device to use your passkey…');
    return post('/api/auth/login/options').then(function (r) {
      var o = r.options;
      return navigator.credentials.get({ publicKey: { challenge: u2b(o.challenge), rpId: o.rpId, timeout: o.timeout, userVerification: o.userVerification, allowCredentials: [] } }).then(function (c) {
        return post('/api/auth/login/verify', { cid: r.cid, response: { id: c.id, rawId: b2u(c.rawId), type: c.type,
          response: { clientDataJSON: b2u(c.response.clientDataJSON), authenticatorData: b2u(c.response.authenticatorData), signature: b2u(c.response.signature), userHandle: c.response.userHandle ? b2u(c.response.userHandle) : undefined },
          clientExtensionResults: {}, authenticatorAttachment: c.authenticatorAttachment } });
      });
    });
  }
  var fail = function (msg) { return function (e) { say(msg, e && e.name === 'NotAllowedError' ? 'Cancelled. Try again when you are ready.' : (e.message || 'Something went wrong.'), true); }; };

  var signup = document.getElementById('signup');
  if (signup) signup.addEventListener('submit', function (e) {
    e.preventDefault(); var msg = document.getElementById('signup-msg');
    register(signup.handle.value.trim().toLowerCase(), msg).then(function (r) { if (r && r.ok) location.href = back(); }).catch(fail(msg));
  });
  var signin = document.getElementById('signin');
  if (signin) signin.addEventListener('click', function () {
    var msg = document.getElementById('signin-msg');
    login(msg).then(function (r) { if (r && r.ok) location.href = back(); }).catch(fail(msg));
  });
  var addpk = document.getElementById('add-passkey');
  if (addpk) addpk.addEventListener('click', function () {
    var msg = document.getElementById('pk-msg');
    register('', msg).then(function (r) { if (r && r.ok) location.reload(); }).catch(fail(msg));
  });
  var out = document.getElementById('signout');
  if (out) out.addEventListener('click', function () { post('/api/auth/logout').then(function () { location.href = '/'; }); });
  var mk = document.getElementById('make-key');
  if (mk) mk.addEventListener('submit', function (e) {
    e.preventDefault(); var msg = document.getElementById('key-msg');
    post('/api/auth/push-keys/create', { name: mk.keyname.value }).then(function (r) {
      var box = document.getElementById('new-key'); box.hidden = false;
      document.getElementById('new-key-value').textContent = r.key;
      document.getElementById('new-key-user').textContent = r.handle;
      say(msg, 'Copy it now. We only show it once.');
    }).catch(fail(msg));
  });
  document.querySelectorAll('[data-del-key]').forEach(function (b) {
    b.addEventListener('click', function () { post('/api/auth/push-keys/delete', { id: b.getAttribute('data-del-key') }).then(function () { location.reload(); }); });
  });
  document.querySelectorAll('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var t = document.getElementById(b.getAttribute('data-copy')).textContent;
      (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () { b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy'; }, 1500); }).catch(function () {});
    });
  });
  // Votes on commits and branches
  document.querySelectorAll('.votes button[data-vote]').forEach(function (b) {
    b.addEventListener('click', function () {
      var box = b.closest('.votes'); var msg = box.parentNode.querySelector('.vote-msg') || document.getElementById('vote-msg');
      var pressed = b.getAttribute('aria-pressed') === 'true';
      post('/api/vote', { repo: box.dataset.repo, kind: box.dataset.kind, target: box.dataset.target, value: pressed ? 0 : +b.dataset.vote })
        .then(function (r) {
          if (r.ok === false) { say(msg, r.message, true); return; }
          box.querySelector('[data-vote="1"] span').textContent = r.up; box.querySelector('[data-vote="-1"] span').textContent = r.down;
          box.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
          if (!pressed) b.setAttribute('aria-pressed', 'true');
          say(msg, r.message);
          if (r.status === 'removed' || r.status === 'kept') setTimeout(function () { location.reload(); }, 1200);
        }).catch(function (e) { if (/Sign in/i.test(e.message)) location.href = '/signin?back=' + encodeURIComponent(location.pathname); else say(msg, e.message, true); });
    });
  });
  // Feature vote page (opened from an app's New badge)
  document.querySelectorAll('[data-fvote]').forEach(function (b) {
    b.addEventListener('click', function () {
      var msg = document.getElementById('fv-msg');
      post('/api/feature-vote', { app: b.dataset.app, feature: b.dataset.feature, value: +b.dataset.fvote }).then(function (r) {
        say(msg, r.ok ? (r.status === 'kept' ? 'Thanks. 3 thumbs up: it stays for good.' : r.status === 'removed' ? 'Thanks. 3 thumbs down: it is switched off.' : 'Thanks. Your vote counts.') : r.message);
        try { if (window.opener) window.opener.postMessage({ bwVoted: true }, '*'); } catch (_) {}
      }).catch(function (e) { say(msg, e.message, true); });
    });
  });
  // New repo
  var nr = document.getElementById('new-repo');
  if (nr) nr.addEventListener('submit', function (e) {
    e.preventDefault(); var msg = document.getElementById('repo-msg');
    post('/api/repos', { owner: nr.owner.value, name: nr.repo.value.trim(), description: nr.description.value }).then(function (r) { location.href = '/' + r.name; }).catch(fail(msg));
  });
  // Careers (tech roles need a GitHub or Branchwell profile and their own website)
  var f = document.getElementById('cr-form');
  if (f) {
    var kind = f.kind, techBox = document.getElementById('cr-tech');
    var sync = function () { var on = kind && kind.value === 'tech'; if (techBox) techBox.hidden = !on; if (f.github) f.github.required = on; if (f.homepage) f.homepage.required = on; };
    if (kind) { kind.addEventListener('change', sync); sync(); }
    var url = function (v) { v = (v || '').trim(); if (v && !/^https?:\/\//i.test(v)) v = 'https://' + v; return v; };
    f.addEventListener('submit', function (e) {
      e.preventDefault(); var m = document.getElementById('cr-msg'); var nm = f.name.value.trim(), em = f.email.value.trim(), msg = f.request.value.trim();
      var k = kind ? kind.value : '', gh = '', hp = '';
      if (!nm || !em || !msg) { m.textContent = 'Please fill in your name, email and message.'; return; }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em)) { m.textContent = 'Please check your email address.'; return; }
      if (kind && !k) { m.textContent = 'Please choose what kind of work.'; return; }
      if (k === 'tech') {
        gh = url(f.github.value); hp = url(f.homepage.value);
        if (!/^https?:\/\/(www\.)?(github\.com|branchwell\.ai)\/[A-Za-z0-9_.-]+/i.test(gh)) { m.textContent = 'Tech roles need your GitHub or Branchwell profile link.'; return; }
        if (!/^https?:\/\/[^\s\/]+\.[^\s\/]{2,}/i.test(hp) || /^https?:\/\/(www\.)?(github\.com|branchwell\.ai)(\/|$)/i.test(hp)) { m.textContent = 'Tech roles need a link to your own website too.'; return; }
      }
      var t = 'Name: ' + nm + '\nEmail: ' + em + (k ? '\nKind of work: ' + (k === 'tech' ? 'Tech' : 'Everything else') : '') + (gh ? '\nGitHub/Branchwell: ' + gh : '') + (hp ? '\nWebsite: ' + hp : '') + '\n\n' + msg;
      var b = f.querySelector('button'); b.disabled = true; m.textContent = 'Sending…';
      fetch('/api/request', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ request: t, name: nm, email: em, message: msg, kind: k, github: gh, homepage: hp, site: location.hostname, website: f.website.value }) })
        .then(function (r) { if (!r.ok) throw 0; f.reset(); sync(); m.textContent = 'Thanks. We got your request.'; })
        .catch(function () { m.textContent = 'That didn’t go through. Please try again in a minute.'; })
        .then(function () { b.disabled = false; });
    });
  }
})();
