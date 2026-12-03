// Paywell team app. Open source, public domain. TEST MODE: real accounts, ratings, reviews, scores and a real
// Bitcoin wallet on the signet test network (test coins have no value). Daily bonuses are worked out and shown;
// no real money moves until licensed payroll and custody partners are in place.
(function () {
'use strict';
const $ = (s, r) => (r || document).querySelector(s);
const esc = (t) => String(t == null ? '' : t).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const usd = (cents) => (cents < 0 ? '−' : '') + '$' + (Math.abs(cents) / 100).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const usdSats = (sats) => price ? usd(Math.round(sats / 1e8 * price * 100)) : (sats.toLocaleString() + ' sats');
const stars = (n) => '<span class="stars" aria-label="' + n + ' of 5 stars">' + '★'.repeat(n) + '<span style="opacity:.25">' + '★'.repeat(5 - n) + '</span></span>';
const b64u = (buf) => { const b = new Uint8Array(buf); let s = ''; for (let i = 0; i < b.length; i++) s += String.fromCharCode(b[i]); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); };
const unb64u = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((s.length + 3) % 4)), (c) => c.charCodeAt(0));
const enc = new TextEncoder();
const dayName = (d) => new Date(d + 'T12:00:00Z').toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' });
const when = (t) => new Date(t).toLocaleString('en-US', { month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' });

const GIFS = [{ id: 'party', e: '🎉', word: 'Woohoo!', a: 'pop', bg: '#ffd166,#ef476f' }, { id: 'dog', e: '🐶', word: 'Good boy!', a: 'wag', bg: '#a0e7e5,#4cc9f0' }, { id: 'fire', e: '🔥', word: 'On fire', a: 'pulse', bg: '#ffb347,#ff5e62' }, { id: 'clap', e: '👏', word: 'Bravo', a: 'shake', bg: '#b8f2a5,#2ec4b6' }, { id: 'coffee', e: '☕', word: 'Coffee time', a: 'float', bg: '#f6d6ad,#c08552' }, { id: 'taco', e: '🌮', word: 'Taco Tuesday', a: 'spin', bg: '#ffe66d,#ff9f1c' }, { id: 'cat', e: '🐱', word: 'Mood', a: 'wag', bg: '#e0c3fc,#8ec5fc' }, { id: 'rocket', e: '🚀', word: 'Let’s go', a: 'launch', bg: '#a1c4fd,#5e60ce' }, { id: 'heart', e: '💚', word: 'Thank you', a: 'pulse', bg: '#c1f7d5,#2d6a4f' }];
const gifHtml = (g) => { const c = g.bg.split(','); return '<span class="gif a-' + g.a + '" style="background:linear-gradient(135deg,' + c[0] + ',' + c[1] + ')"><span class="ge">' + g.e + '</span><span class="gw">' + g.word + '</span></span>'; };
const COLORS = ['#2d6a4f', '#c2185b', '#e76f51', '#5e60ce', '#0077b6', '#b5838d', '#6a994e', '#bc6c25'];
const colorFor = (id) => COLORS[[...String(id)].reduce((a, c) => a + c.charCodeAt(0), 0) % COLORS.length];

let S = null;          // summary from the server
let price = 0;         // USD per BTC
let wallet = null;     // { w, words } in memory only, after BioLock key unlock
let chainState = null; // last wallet sync
let cur = 'home', curCh = 'general', chatTimer = null, lastMsg = 0, chatMsgs = [];
let lastCred = null;   // credential id used this session (for the vault)

// ---------- API ----------
async function api(path, body) {
  const r = await fetch(path, body === undefined ? { credentials: 'same-origin' } : { method: 'POST', credentials: 'same-origin', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) { const e = new Error(j.error || 'Something went wrong. Try again.'); e.status = r.status; throw e; }
  return j;
}
async function loadPrice() { try { const j = await api('/api/chain/price'); price = j.usd || 0; } catch (e) {} }

// ---------- BioLock keys (WebAuthn) with the PRF extension for the wallet lock ----------
let PRF_IN = null;
async function prfIn() { if (!PRF_IN) PRF_IN = new Uint8Array(await crypto.subtle.digest('SHA-256', enc.encode('paywell-wallet-vault-v1'))); return PRF_IN; }
const bioLockOk = () => !!(window.PublicKeyCredential && navigator.credentials && navigator.credentials.create);

async function createBioLock(name) {
  const { challenge, rpId, barred } = await api('/api/app/challenge', {});
  const cred = await navigator.credentials.create({ publicKey: {
    // A device that holds the key of someone barred after 3 strikes can't make a new account (for one year).
    excludeCredentials: (barred || []).map((id) => ({ type: 'public-key', id: unb64u(id) })),
    challenge: unb64u(challenge), rp: { id: rpId, name: 'Paywell' },
    user: { id: crypto.getRandomValues(new Uint8Array(16)), name: name + ' (Paywell)', displayName: name },
    pubKeyCredParams: [{ type: 'public-key', alg: -7 }, { type: 'public-key', alg: -257 }],
    authenticatorSelection: { residentKey: 'required', requireResidentKey: true, userVerification: 'required' },
    attestation: 'none', timeout: 120000,
    extensions: { prf: { eval: { first: await prfIn() } } },
  } });
  const ext = cred.getClientExtensionResults ? cred.getClientExtensionResults() : {};
  return {
    payload: { id: cred.id, clientDataJSON: b64u(cred.response.clientDataJSON), attestationObject: b64u(cred.response.attestationObject) },
    prf: ext.prf && ext.prf.results && ext.prf.results.first ? new Uint8Array(ext.prf.results.first) : null,
    prfOn: !!(ext.prf && ext.prf.enabled),
  };
}
async function getBioLock(allowId) {
  const { challenge, rpId } = await api('/api/app/challenge', {});
  const pk = { challenge: unb64u(challenge), rpId, userVerification: 'required', timeout: 120000, extensions: { prf: { eval: { first: await prfIn() } } } };
  if (allowId) pk.allowCredentials = [{ type: 'public-key', id: unb64u(allowId) }];
  const cred = await navigator.credentials.get({ publicKey: pk });
  const ext = cred.getClientExtensionResults ? cred.getClientExtensionResults() : {};
  lastCred = cred.id;
  return {
    payload: { id: cred.id, clientDataJSON: b64u(cred.response.clientDataJSON), authenticatorData: b64u(cred.response.authenticatorData), signature: b64u(cred.response.signature) },
    prf: ext.prf && ext.prf.results && ext.prf.results.first ? new Uint8Array(ext.prf.results.first) : null,
  };
}
function bioLockError(e) {
  if (e && e.name === 'NotAllowedError') return 'The BioLock key step was cancelled or timed out. Try again.';
  if (e && e.name === 'InvalidStateError') return 'This device belongs to someone who left a Paywell team after 3 strikes. They can join a Paywell team again one year after leaving.';
  return (e && e.message) || 'Something went wrong. Try again.';
}

// ---------- Wallet lock: AES-GCM key from the BioLock key's PRF secret (HKDF), same as everywhere else in Paywell ----------
async function hkdf(prf, salt, info) {
  const k = await crypto.subtle.importKey('raw', prf, 'HKDF', false, ['deriveBits']);
  return new Uint8Array(await crypto.subtle.deriveBits({ name: 'HKDF', hash: 'SHA-256', salt: salt.length ? salt : new Uint8Array(32), info: enc.encode(info) }, k, 256));
}
async function vaultSave(credId, prf, words) {
  const salt = crypto.getRandomValues(new Uint8Array(16)), iv = crypto.getRandomValues(new Uint8Array(12));
  const key = await crypto.subtle.importKey('raw', await hkdf(prf, salt, 'paywell-vault-key'), 'AES-GCM', false, ['encrypt']);
  const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv, additionalData: enc.encode(credId) }, key, enc.encode(words)));
  const box = new Uint8Array(12 + ct.length); box.set(iv); box.set(ct, 12);
  await api('/api/vault/save', { cred: credId, auth: b64u(await hkdf(prf, new Uint8Array(0), 'paywell-vault-auth')), blob: b64u(box), salt: b64u(salt) });
}
async function vaultOpen(credId, prf) {
  const j = await api('/api/vault/get', { cred: credId, auth: b64u(await hkdf(prf, new Uint8Array(0), 'paywell-vault-auth')) });
  const box = unb64u(j.blob);
  const key = await crypto.subtle.importKey('raw', await hkdf(prf, unb64u(j.salt), 'paywell-vault-key'), 'AES-GCM', false, ['decrypt']);
  return new TextDecoder().decode(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: box.slice(0, 12), additionalData: enc.encode(credId) }, key, box.slice(12)));
}
async function unlockWallet(cred) {
  if (!cred.prf) throw new Error('This browser’s BioLock keys can’t open a locked wallet yet. Try Chrome or Safari, or use your own wallet.');
  const words = await vaultOpen(cred.payload.id, cred.prf);
  wallet = { w: PWW.open(words) };
  return wallet;
}

// ---------- Screens ----------
const panel = () => $('#panel');
function setTab(t) {
  cur = t;
  document.querySelectorAll('.tabs button').forEach((b) => b.setAttribute('aria-current', b.dataset.tab === t ? 'page' : 'false'));
  if (chatTimer) { clearInterval(chatTimer); chatTimer = null; }
  render();
}
function shell(signedIn) {
  $('#app').classList.toggle('out', !signedIn);
}

function gate(msg) {
  shell(false);
  const setup = (location.hash.match(/setup=([A-Za-z0-9_-]+)/) || [])[1];
  if (setup) return setupScreen(setup);
  panel().innerHTML = '<div class="signin"><h2>Paywell team app</h2><p class="small">Sign in with your face, fingerprint or screen lock. No username or password.</p>' +
    (msg ? '<p class="err" role="alert">' + esc(msg) + '</p>' : '') +
    (bioLockOk() ? '<button class="btn" type="button" data-act="signin">Sign in with BioLock</button>' : '<p class="note">This browser doesn’t support BioLock keys. Try a recent Chrome, Safari, Edge or Firefox.</p>') +
    '<div class="or"><span>or</span></div>' +
    '<form class="fm" id="startteam"><h3>Start a test team</h3><p class="small">Try everything for real: BioLock sign-in, ratings, peer reviews, scores, tiers, team chat and a Bitcoin wallet on the test network. Test coins have no value and no real money moves.</p>' +
    '<label for="sname">Your first name</label><input id="sname" required maxlength="40" autocomplete="given-name">' +
    '<label for="steam">Team name</label><input id="steam" required maxlength="60" placeholder="e.g. Maple Street Bakery">' +
    '<button class="btn o" type="submit">Set up BioLock and team</button></form>' +
    '<p class="small">Joining a team? Open the setup link your team sent you.</p></div>';
}
async function setupScreen(token) {
  panel().innerHTML = '<div class="signin"><p class="small">Checking your setup link…</p></div>';
  try {
    const s = await api('/api/app/setup', { token });
    panel().innerHTML = '<div class="signin"><h2>Welcome, ' + esc(s.name) + '</h2><p class="small">You’ve been added to <b>' + esc(s.team) + '</b>. Set up BioLock on this device and your face, fingerprint or screen lock becomes your sign-in.</p>' +
      '<p class="err" id="serr" role="alert"></p><button class="btn" type="button" data-act="join" data-token="' + esc(token) + '" data-name="' + esc(s.name) + '">Set up BioLock</button></div>';
  } catch (e) {
    history.replaceState(null, '', '/app/');
    gate(e.message);
  }
}

function payoutScreen(note) {
  panel().innerHTML = '<form class="fm signin wide" id="payoutf"><h2>Where should your Bitcoin go?</h2><p class="small">Your daily Bitcoin bonus needs a wallet. You can change this any time.</p>' +
    (note ? '<p class="err" role="alert">' + esc(note) + '</p>' : '') +
    '<label class="choice"><input type="radio" name="pm" value="paywell" checked><span><b>Create a wallet for me</b><span class="small">Easiest. Made right here with your account, and your BioLock locks its backup. Nothing to write down.</span></span></label>' +
    '<label class="choice"><input type="radio" name="pm" value="own"><span><b>Use my own wallet</b><span class="small">Paste the address of a wallet you already have. Bonuses go straight there.</span></span></label>' +
    '<div id="ownbox" hidden><label for="oaddr">Your Bitcoin wallet address</label><input id="oaddr" autocomplete="off" spellcheck="false" placeholder="tb1… while in test mode"></div>' +
    '<button class="btn" type="submit">Continue</button></form>';
}

function tierChip(t) { return '<span class="pill">' + esc(S.tiers[t].name) + '</span>'; }
function scoreBar(n) { return '<div class="bar" role="img" aria-label="Score ' + n + ' of 100"><i style="width:' + n + '%"></i></div>'; }

const day10 = (t) => new Date(t).toLocaleDateString('en-US', { month: 'long', day: 'numeric', year: 'numeric' });
function strikeList(list) {
  return list.map((k) => '<div class="row"><div class="l"><b>' + (k.status === 'counted' ? 'Strike' : k.status === 'pending' ? 'Waiting for a teammate to confirm' : 'Turned down, doesn’t count') + '</b><span>“' + esc(k.reason) + '”</span><span>From ' + esc(k.by_name) + (k.confirmed_name ? (k.status === 'counted' ? ', confirmed by ' : ', turned down by ') + esc(k.confirmed_name) : '') + ' · ' + when(k.created) + '</span></div></div>').join('');
}
function hoursTile() {
  const cur = (S.hours || []).find((h) => h.week === S.week);
  const past = (S.hours || []).filter((h) => h.week !== S.week).slice(0, 6);
  return '<form class="tile fm" id="hoursf"><h3>Your hours this week</h3><p>Just the number. You get ' + usd(S.hourlyCents) + ' for every hour, no questions asked. Your taxes are paid out of it for you, and the rest is mailed to you in cash on payday.</p>' +
    '<label for="hrs">Hours worked since Monday</label><input id="hrs" type="number" inputmode="numeric" min="0" max="' + S.maxWeekHours + '" step="1" value="' + (cur ? cur.hours : '') + '" placeholder="0"><p class="calc" id="hpay">' + (cur ? cur.hours + ' hours × ' + usd(S.hourlyCents) + ' = <b>' + usd(cur.hours * S.hourlyCents) + '</b>' : '') + '</p><button class="btn" type="submit">' + (cur ? 'Update hours' : 'Save hours') + '</button>' +
    (past.length ? '<div style="margin-top:12px">' + past.map((h) => '<div class="row"><div class="l"><b>Week of ' + dayName(h.week) + '</b><span>' + h.hours + ' hours</span></div><div class="r"><b>' + usd(h.hours * S.hourlyCents) + '</b></div></div>').join('') + '</div>' : '') + '</form>';
}
const views = {
  separated() {
    const x = S.separated, counted = S.strikes.filter((k) => k.status === 'counted');
    return '<div class="pg"><div><h2>You’re no longer on ' + esc(S.org.name) + '</h2><p class="small">You reached ' + S.strikesOut + ' strikes, so you left the team on ' + day10(x.at) + '.</p></div>' +
      '<div class="tile"><h3>Your final pay</h3><p>Everything you earned, wages and bonuses, is paid in full and on time, as the law requires. It was due on ' + day10(x.finalPayDue) + ' and is mailed to you in cash, with a pay record.</p></div>' +
      '<div class="tile"><h3>Your strikes</h3>' + strikeList(counted) + '</div>' +
      '<div class="tile"><h3>Coming back</h3><p>You can join this team, or any team that uses Paywell, again after ' + day10(x.rehireAfter) + '.</p></div>' +
      '<p><button class="btn o" data-act="signout">Sign out</button></p></div>';
  },
  home() {
    const s = S.score;
    const paidTo = S.me.payout === 'own' ? 'your own wallet' : 'your Paywell wallet';
    return '<div class="pg"><div><h2>Hi, ' + esc(S.me.name) + '</h2><p class="small">' + esc(S.org.name) + ' · ' + esc(S.me.tierName) + ' (' + S.me.shares + ' bonus share' + (S.me.shares === 1 ? '' : 's') + ')</p></div>' +
      hoursTile() +
      '<div class="g2"><div class="tile"><h3>Today’s Bitcoin bonus</h3><div class="usd big">' + usd(S.todayCents) + '</div><p>Paid automatically every day to ' + paidTo + '. Test mode: worked out for real, no money moves.</p></div>' +
      '<div class="tile"><h3>Your score: ' + s.score + '</h3>' + scoreBar(s.score) + '<p>Customers ' + (s.customerN ? s.customerAvg + ' ★ (' + s.customerN + ')' : 'no ratings yet') + ' · 60%<br>Teammates ' + (s.peerN ? s.peerAvg + ' ★ (' + s.peerN + ')' : 'no reviews yet') + ' · 40%' + (!s.customerN && !s.peerN ? '<br>Everyone starts at 70 until reviews come in.' : '') + '</p></div></div>' +
      '<div class="tile"><h3>How today’s bonus is worked out</h3><p class="calc">Score ' + s.score + ' × ' + S.me.shares + ' share' + (S.me.shares === 1 ? '' : 's') + ' (' + esc(S.me.tierName) + ') × ' + usd(S.org.shareCents) + ' per share = <b>' + usd(S.todayCents) + '</b></p><p>Your hourly pay is separate: $100 for every hour you report, taxes included. Reviews never lower it.</p></div>' +
      '<div class="tile"><h3>Daily bonuses</h3>' + (S.days.length ? S.days.map((d) => '<div class="row"><div class="l"><b>' + dayName(d.day) + '</b><span>Score ' + d.score + ' · ' + esc(S.tiers[d.tier].name) + '</span></div><div class="r"><b>' + usd(d.cents) + '</b><div class="small">test</div></div></div>').join('') : '<p>Your first daily bonus shows here tomorrow.</p>') + '</div>' +
      (S.strikes.length ? '<div class="tile"><h3>Your strikes: ' + S.strikes.filter((k) => k.status === 'counted').length + ' of ' + S.strikesOut + '</h3><p>At ' + S.strikesOut + ' strikes you leave the team and can’t join any Paywell team for a year. <a href="/how-it-works/#strikes">How strikes work</a></p>' + strikeList(S.strikes) + '</div>' : '') +
      '<div class="acts"><button class="btn" data-go="take">Get paid</button><button class="btn o" data-go="checkin">Daily check-in</button><button class="btn o" data-go="wallet">Wallet</button></div></div>';
  },
  checkin() {
    const mates = S.team.filter((m) => m.id !== S.me.id);
    return '<div class="pg"><div><h2>Daily check-in</h2><p class="small">Rate each teammate you worked with today, 1 to 5 stars, on teamwork, care and reliability. One review per teammate per day. They see the stars and your note, never who wrote it. Only your own team can see reviews.</p></div>' +
      (mates.length ? mates.map((m) => {
        const done = S.reviewedToday.includes(m.id);
        return '<form class="tile peer" data-person="' + esc(m.id) + '"><div class="row"><div class="l"><b>' + esc(m.name) + '</b><span>' + esc(S.tiers[m.tier].name) + '</span></div><div class="r">' + (done ? '<span class="pill">Reviewed today ✓</span>' : '') + '</div></div>' +
          (done ? '' : '<div class="starpick" role="radiogroup" aria-label="Stars for ' + esc(m.name) + '">' + [1, 2, 3, 4, 5].map((n) => '<label><input type="radio" name="st" value="' + n + '" required><span>' + n + '★</span></label>').join('') + '</div><input name="note" maxlength="500" placeholder="A kind, honest note (optional)"><button class="btn" type="submit">Send review</button><p class="small res" role="status"></p>') + '</form>';
      }).join('') : '<div class="tile"><p>No teammates yet. ' + (S.me.admin ? 'Add people in the Team tab.' : 'Your team will add people soon.') + '</p></div>') + '</div>';
  },
  ratings() {
    const r = S.ratings, p = S.peers;
    return '<div class="pg"><div><h2>Your ratings and reviews</h2><p class="small">Customer ratings (60% of your score) and teammate reviews (40%), from the last four weeks. Customers’ contact details stay private.</p></div>' +
      '<form class="tile fm" id="visitf"><h3>Ask a customer to rate a visit</h3><p>Makes a one-time rating link for a visit you just did. In a real shop the kiosk at the counter opens it by itself.</p><label for="vsvc">What was the visit?</label><input id="vsvc" maxlength="60" placeholder="e.g. Haircut"><button class="btn" type="submit">Make rating link</button><div id="vout"></div></form>' +
      '<div class="tile"><h3>From customers</h3>' + (r.length ? r.map((x) => '<div class="row"><div class="l">' + stars(x.stars) + '<b>' + esc(x.brand) + '</b><span>' + when(x.created) + (x.note ? ' · “' + esc(x.note) + '”' : '') + '</span></div><div class="r"><span class="pill ' + (x.status === 'counted' ? '' : 'hold') + '">' + (x.status === 'counted' ? 'Counted' : 'Being checked') + '</span></div></div>').join('') : '<p>No customer ratings yet. Make a rating link above to try it.</p>') + '</div>' +
      '<div class="tile"><h3>From teammates</h3>' + (p.length ? p.map((x) => '<div class="row"><div class="l">' + stars(x.stars) + '<span>' + dayName(x.day) + (x.note ? ' · “' + esc(x.note) + '”' : '') + '</span></div></div>').join('') : '<p>No teammate reviews yet.</p>') + '</div>' +
      '<div class="tile"><h3>Fair rules</h3><p>1 and 2 star customer ratings are checked before they count. Ratings about prices, scheduling or company rules don’t count. You can dispute any rating within 14 days, and it has no effect while it’s reviewed. Reviews never lower your wage. <a href="/how-it-works/#disputes">How disputes work</a></p></div></div>';
  },
  take() {
    const need = S.me.payout === 'paywell' && !wallet;
    return '<div class="pg"><div><h2>Get paid</h2><p class="small">Show this to the customer. They scan it, or tap it on Android, and pay from any Bitcoin wallet. Shown in dollars. No tip screen, ever.</p></div>' +
      (need ? '<div class="tile"><p>Unlock your wallet first so we know where the payment goes.</p><button class="btn" data-act="unlock">Unlock wallet with BioLock</button></div>' :
      '<form class="tile fm" id="takef"><label for="tamt">Amount (dollars)</label><input id="tamt" inputmode="decimal" placeholder="25.00"><label for="tfor">For</label><input id="tfor" maxlength="60" placeholder="e.g. Dog grooming"><button class="btn" type="submit">Show payment code</button></form>') +
      '<div id="tbox"></div></div>';
  },
  wallet() {
    const own = S.me.payout === 'own';
    let h = '<div class="pg"><div class="tile"><h3>Where your daily bonus goes</h3><div class="row"><div class="l">' + (own ? '<b>Your own wallet</b><span class="mono">' + esc(S.me.payoutAddr) + '</span>' : '<b>Your Paywell wallet</b><span>Made with your account. Your BioLock locks its backup; we can’t open it.</span>') + '</div><div class="r"><button class="btn o sm" data-act="payout">Change</button></div></div></div>';
    if (!own || wallet) {
      if (!wallet) h += '<div class="tile"><h3>Wallet</h3><p>Locked. Your BioLock opens it.</p><button class="btn" data-act="unlock">Unlock wallet with BioLock</button><p class="err" id="werr" role="alert"></p></div>';
      else {
        const st = chainState;
        h += '<div class="tile"><h3>Wallet balance</h3><div class="usd big">' + (st ? usdSats(st.balance) : '…') + '</div><p>' + (st ? st.balance.toLocaleString() + ' sats on the test network' + (price ? ' · ' + usd(Math.round(price * 100)) + ' per BTC' : '') : 'Checking the network…') + '</p></div>' +
          '<div class="acts"><button class="btn" data-act="receive">Receive</button><button class="btn o" data-act="send">Send</button><button class="btn o" data-act="refresh">Refresh</button></div><div id="wbox"></div>' +
          '<div class="tile"><h3>Activity</h3>' + (st && st.history.length ? st.history.slice(0, 30).map((t) => '<div class="row"><div class="l"><b>' + (t.delta >= 0 ? 'Received' : 'Sent') + '</b><span>' + (t.time ? when(t.time) : 'Just now') + (t.confirmed ? '' : ' · pending') + '</span></div><div class="r"><b>' + (t.delta >= 0 ? '+' : '−') + usdSats(Math.abs(t.delta)) + '</b></div></div>').join('') : '<p>Nothing yet. Get free test coins from a signet faucet, then send them to your Receive address.</p><p><a class="btn o sm" href="https://signetfaucet.com/" rel="noopener" target="_blank">Get free test coins</a></p>') + '</div>';
      }
    }
    h += '<div class="note">Test network only: test coins have no value. Trading between Bitcoin and dollars goes through a licensed exchange partner and opens with live mode.</div></div>';
    return h;
  },
  chat() {
    const ch = [['general', 'Hellos, news and everyday stuff'], ['shout-outs', 'Great days and high fives'], ['random', 'Anything goes (keep it kind)']];
    return '<div class="chat"><aside class="chs" aria-label="Channels">' + ch.map((c) => '<button class="ch" data-ch="' + c[0] + '"' + (c[0] === curCh ? ' aria-current="true"' : '') + '><span>#</span>' + c[0] + '</button>').join('') + '</aside>' +
      '<section class="room"><header class="roomh"><b>#' + curCh + '</b><span>' + ch.find((c) => c[0] === curCh)[1] + '</span></header><div class="msgs" id="msgs" role="log" aria-live="polite"><p class="small">Loading…</p></div>' +
      '<div class="gifs" id="gifs" hidden>' + GIFS.map((g) => '<button type="button" data-gif="' + g.id + '" aria-label="' + esc(g.word) + '">' + gifHtml(g) + '</button>').join('') + '</div>' +
      '<form class="compose" id="say"><button type="button" class="gifbtn" data-act="gifs" aria-label="Stickers">GIF</button><input id="sayin" maxlength="1000" placeholder="Message #' + curCh + '" autocomplete="off"><button class="btn send" type="submit">Send</button></form></section></div>';
  },
  team() {
    let h = '<div class="pg"><div><h2>' + esc(S.org.name) + '</h2><p class="small">Three tiers: Explorer (1 share), Builder (1½), Guide (2). Tiers are reviewed every three months.</p></div><div class="tile">' +
      S.team.map((m) => { const k = (S.teamStrikes.find((x) => x.person === m.id) || {}).n || 0; return '<div class="row"><div class="l"><b>' + esc(m.name) + (m.id === S.me.id ? ' (you)' : '') + '</b><span>' + esc(S.tiers[m.tier].name) + (k ? ' · ' + k + ' of ' + S.strikesOut + ' strikes' : '') + '</span></div><div class="r">' +
        (m.id !== S.me.id ? '<button class="btn o sm" data-act="strike" data-person="' + esc(m.id) + '" data-name="' + esc(m.name) + '">Strike</button> ' : '') +
        (S.me.admin && m.id !== S.me.id ? '<select data-tier="' + esc(m.id) + '" aria-label="Tier for ' + esc(m.name) + '">' + [1, 2, 3].map((t) => '<option value="' + t + '"' + (t === m.tier ? ' selected' : '') + '>' + S.tiers[t].name + '</option>').join('') + '</select>' : tierChip(m.tier)) + '</div></div>'; }).join('') + '</div><div id="strikebox"></div>';
    if (S.toConfirm.length) h += '<div class="tile"><h3>Strikes waiting for you</h3><p>A strike counts only when a second teammate agrees. Read the reason. Confirm it if it’s fair, or turn it down if it isn’t.</p>' + S.toConfirm.map((k) => '<div class="row"><div class="l"><b>' + esc(k.person_name) + '</b><span>“' + esc(k.reason) + '”</span><span>From ' + esc(k.by_name) + ' · ' + when(k.created) + '</span></div><div class="r"><button class="btn sm" data-act="kconfirm" data-id="' + esc(k.id) + '">Confirm</button> <button class="btn o sm" data-act="kdecline" data-id="' + esc(k.id) + '">Turn down</button></div></div>').join('') + '</div>';
    h += '<div class="tile"><h3>Builder standard: three strikes</h3><p>We manage ourselves, so anyone on the team can give a strike, with a written reason the person will read. It counts when a second teammate confirms it. At ' + S.strikesOut + ' strikes, the person leaves the team right away, gets their final pay in full and on time, and can’t join any Paywell team for a year. <a href="/how-it-works/#strikes">The full rules</a></p></div>';
    if (S.me.admin) h += '<form class="tile fm" id="invitef"><h3>Add a teammate</h3><p>Makes a one-time setup link (good for 24 hours). Send it only to them, by text or email. Opening it lets them set up BioLock and join.</p><label for="iname">Their first name</label><input id="iname" required maxlength="40"><label class="small"><input type="checkbox" id="inotthem"> This is someone else (not a past teammate with the same name)</label><label for="itier">Tier</label><select id="itier"><option value="1">Explorer</option><option value="2">Builder</option><option value="3">Guide</option></select><button class="btn" type="submit">Make setup link</button><div id="iout"></div></form>';
    return h + '</div>';
  },
  security() {
    return '<div class="pg"><div><h2>Security</h2></div><div class="tile">' +
      '<div class="check"><i>✓</i><div><b>BioLock sign-in</b><div class="small">Your face, fingerprint or screen lock is your sign-in. No username, no password, nothing to steal or forget.</div></div></div>' +
      '<div class="check"><i>✓</i><div><b>Wallet locked by your BioLock</b><div class="small">Your wallet’s backup is locked on your device before it reaches us. We store it but can’t open it. Nothing to write down.</div></div></div>' +
      '<div class="check"><i>✓</i><div><b>Confirm before money moves</b><div class="small">Sending, and changing where your bonus goes, always asks for your BioLock again.</div></div></div>' +
      '<div class="check"><i>✓</i><div><b>Reviews stay in your team</b><div class="small">Only signed-in members of your own team can see your team’s ratings and reviews.</div></div></div>' +
      '</div><p><button class="btn o" data-act="signout">Sign out</button></p><div class="note">We will never ask for a setup link or recovery words, by phone, text, email or in person. Anyone who asks is trying to steal from you.</div></div>';
  },
};

function render() {
  if (!S) return;
  shell(true);
  if (S.separated) { panel().innerHTML = views.separated(); return; }
  panel().innerHTML = views[cur] ? views[cur]() : views.home();
  if (cur === 'chat') { lastMsg = 0; chatMsgs = []; pollChat(); chatTimer = setInterval(pollChat, 4000); }
  if (cur === 'wallet' && wallet && !chainState) refreshWallet();
}

async function refresh() { S = await api('/api/app/me'); render(); }

// ---------- Chat ----------
function msgHtml(m) {
  const g = (m.body.match(/^:gif:([a-z]+):$/) || [])[1];
  const gif = g && GIFS.find((x) => x.id === g);
  return '<div class="msg"><span class="av" style="background:' + colorFor(m.person) + '">' + esc(m.name[0] || '?') + '</span><div class="mb"><div class="mh"><b>' + esc(m.name) + '</b><span>' + when(m.created) + '</span></div>' + (gif ? gifHtml(gif) : '<p>' + esc(m.body) + '</p>') + '</div></div>';
}
async function pollChat(body) {
  try {
    const j = body ? await api('/api/app/chat?c=' + curCh + '&since=' + lastMsg, { channel: curCh, body }) : await api('/api/app/chat?c=' + curCh + '&since=' + lastMsg);
    if (j.messages.length) { chatMsgs = chatMsgs.concat(j.messages); lastMsg = j.messages[j.messages.length - 1].id; }
    const box = $('#msgs'); if (!box) return;
    const atEnd = box.scrollHeight - box.scrollTop - box.clientHeight < 60;
    box.innerHTML = chatMsgs.length ? chatMsgs.map(msgHtml).join('') : '<p class="small">No messages yet. Say hello! 👋</p>';
    if (atEnd || body || j.messages.length) box.scrollTop = box.scrollHeight;
  } catch (e) { if (e.status === 401) { S = null; gate(); } }
}

// ---------- Wallet actions ----------
async function refreshWallet() {
  if (!wallet) return;
  try { chainState = await PWW.sync(wallet.w); }
  catch (e) { chainState = chainState || { balance: 0, history: [], utxos: [], nextReceive: 0, nextChange: 0 }; }
  if (cur === 'wallet') render();
}
function receiveBox() {
  const a = wallet.w.address(chainState ? chainState.nextReceive : 0);
  $('#wbox').innerHTML = '<div class="tile center"><h3>Your receive address</h3><div class="qrbox">' + PWW.qrSvg('bitcoin:' + a) + '</div><p class="mono">' + esc(a) + '</p><button class="btn o sm" data-copy="' + esc(a) + '">Copy address</button></div>';
}
function sendBox() {
  $('#wbox').innerHTML = '<form class="tile fm" id="sendf"><h3>Send Bitcoin</h3><label for="sto">To address</label><input id="sto" autocomplete="off" spellcheck="false" placeholder="tb1…"><label for="samt">Amount (dollars)</label><input id="samt" inputmode="decimal" placeholder="5.00"><p class="small" id="sout"></p><button class="btn" type="submit">Review and confirm with BioLock</button><p class="err" role="alert" id="serr"></p><p class="small">Bitcoin payments can’t be undone. Check the address and amount.</p></form>';
}

// ---------- Events ----------
document.addEventListener('click', async (e) => {
  const t = e.target.closest('button, a');
  if (!t) return;
  if (t.dataset.tab) { setTab(t.dataset.tab); return; }
  if (t.dataset.go) { setTab(t.dataset.go); return; }
  if (t.dataset.ch) { curCh = t.dataset.ch; render(); return; }
  if (t.dataset.copy) { try { await navigator.clipboard.writeText(t.dataset.copy); t.textContent = 'Copied ✓'; } catch (x) {} return; }
  if (t.dataset.gif) { $('#gifs').hidden = true; pollChat(':gif:' + t.dataset.gif + ':'); return; }
  const act = t.dataset.act;
  if (!act) return;
  try {
    if (act === 'gifs') { const g = $('#gifs'); g.hidden = !g.hidden; return; }
    if (act === 'signin') {
      t.disabled = true; t.textContent = 'Waiting for your BioLock…';
      const c = await getBioLock();
      await api('/api/app/login', { credential: c.payload });
      S = await api('/api/app/me');
      if (S.me.payout === 'paywell' && c.prf) { try { await unlockWallet(c); } catch (x) {} }
      cur = 'home'; render(); loadPrice(); return;
    }
    if (act === 'join') {
      t.disabled = true; t.textContent = 'Waiting for your BioLock…';
      const c = await createBioLock(t.dataset.name);
      await api('/api/app/register', { credential: c.payload, setup: t.dataset.token });
      history.replaceState(null, '', '/app/');
      await afterSignup(c);
      return;
    }
    if (act === 'unlock') {
      const c = await getBioLock();
      await unlockWallet(c);
      chainState = null; render(); refreshWallet(); return;
    }
    if (act === 'refresh') { chainState = null; render(); refreshWallet(); return; }
    if (act === 'receive') { if (chainState) receiveBox(); return; }
    if (act === 'send') { sendBox(); return; }
    if (act === 'payout') { payoutScreen(); return; }
    if (act === 'strike') {
      $('#strikebox').innerHTML = '<form class="tile fm" id="strikef" data-person="' + esc(t.dataset.person) + '"><h3>Give ' + esc(t.dataset.name) + ' a strike</h3><p>Say plainly what happened and when. ' + esc(t.dataset.name) + ' will read it, along with your name. It counts once another teammate confirms it.</p><label for="kreason">What happened</label><textarea id="kreason" required minlength="20" maxlength="1000" rows="3"></textarea><button class="btn" type="submit">Give strike</button></form>';
      $('#kreason').focus(); return;
    }
    if (act === 'kconfirm' || act === 'kdecline') {
      t.disabled = true;
      const j = await api('/api/app/strike/' + (act === 'kconfirm' ? 'confirm' : 'decline'), { id: t.dataset.id });
      await refresh();
      if (j.separated) alertBox('That was their third strike. They have left the team, and their final pay goes out on time.');
      return;
    }
    if (act === 'signout') { await api('/api/app/logout', {}); S = null; wallet = null; chainState = null; gate(); return; }
  } catch (x) {
    const msg = bioLockError(x);
    const where = $('#werr') || $('#serr');
    if (S && !where) { alertBox(msg); } else if (where) where.textContent = msg; else gate(msg);
  }
});
function alertBox(msg) { const p = document.createElement('p'); p.className = 'err'; p.setAttribute('role', 'alert'); p.textContent = msg; panel().prepend(p); }

async function afterSignup(c) {
  S = await api('/api/app/me');
  lastCred = c.payload.id;
  window._signupCred = c;
  payoutScreen();
}

document.addEventListener('change', async (e) => {
  if (e.target.name === 'pm') { const b = $('#ownbox'); if (b) b.hidden = e.target.value !== 'own'; }
  if (e.target.dataset && e.target.dataset.tier) {
    try { await api('/api/app/tier', { person: e.target.dataset.tier, tier: Number(e.target.value) }); await refresh(); } catch (x) { alertBox(x.message); }
  }
});
document.addEventListener('input', (e) => {
  if (e.target.id === 'samt') { const v = parseFloat(e.target.value) || 0; $('#sout').textContent = v && price ? Math.round(v / price * 1e8).toLocaleString() + ' sats' : ''; }
});

document.addEventListener('submit', async (e) => {
  const f = e.target; e.preventDefault();
  const btn = f.querySelector('button[type=submit]');
  const fail = (msg) => { let p = f.querySelector('.err'); if (!p) { p = document.createElement('p'); p.className = 'err'; p.setAttribute('role', 'alert'); f.appendChild(p); } p.textContent = msg; if (btn) btn.disabled = false; };
  try {
    if (btn) btn.disabled = true;
    if (f.id === 'startteam') {
      const name = $('#sname').value.trim(), team = $('#steam').value.trim();
      if (!name || !team) return fail('Add your first name and a team name.');
      const c = await createBioLock(name);
      await api('/api/app/register', { credential: c.payload, name, team });
      await afterSignup(c);
      return;
    }
    if (f.id === 'payoutf') {
      const mode = f.querySelector('input[name=pm]:checked').value;
      if (mode === 'own') {
        const addr = $('#oaddr').value.trim();
        if (!PWW.validAddress(addr)) return fail('That doesn’t look like a test-network Bitcoin address (they start with tb1).');
        const c = await getBioLock();
        await api('/api/app/payout', { mode: 'own', addr, credential: c.payload });
      } else {
        // Make the wallet here, lock its backup with the BioLock key and store the locked copy with us.
        let c = window._signupCred && window._signupCred.prf ? window._signupCred : null;
        if (!c) c = await getBioLock();
        if (!c.prf) return fail('This browser’s BioLock keys can’t lock a wallet backup yet. Choose “Use my own wallet”, or try Chrome or Safari.');
        let words = null;
        try { words = await vaultOpen(c.payload.id, c.prf); } catch (x) { words = PWW.newWords(); await vaultSave(c.payload.id, c.prf, words); }
        wallet = { w: PWW.open(words) };
        const body = { mode: 'paywell', walletAddr: wallet.w.address(0) };
        if (S.me.payout === 'own') { const c2 = await getBioLock(c.payload.id); body.credential = c2.payload; }
        await api('/api/app/payout', body);
      }
      window._signupCred = null;
      S = await api('/api/app/me'); cur = mode === 'own' ? 'home' : 'wallet'; chainState = null; render(); loadPrice();
      return;
    }
    if (f.classList.contains('peer')) {
      const st = f.querySelector('input[name=st]:checked');
      if (!st) return fail('Pick 1 to 5 stars.');
      await api('/api/app/peer', { person: f.dataset.person, stars: Number(st.value), note: f.note.value });
      S = await api('/api/app/me'); render(); return;
    }
    if (f.id === 'visitf') {
      const j = await api('/api/app/visit', { service: $('#vsvc').value });
      $('#vout').innerHTML = '<div class="center"><div class="qrbox">' + PWW.qrSvg(j.url) + '</div><p class="mono small">' + esc(j.url) + '</p><p><button class="btn o sm" type="button" data-copy="' + esc(j.url) + '">Copy link</button> <a class="btn o sm" href="' + esc(j.url) + '" target="_blank" rel="noopener">Open it as the customer</a></p><p class="small">Works once, for 14 days. Refresh this tab after rating to see it count.</p></div>';
      btn.disabled = false; return;
    }
    if (f.id === 'takef') {
      const dollars = parseFloat($('#tamt').value) || 0;
      if (!price) await loadPrice();
      const addr = S.me.payout === 'own' ? S.me.payoutAddr : wallet.w.address(chainState ? chainState.nextReceive : 0);
      const visit = await api('/api/app/visit', { service: $('#tfor').value || 'Payment' });
      const btcAmt = dollars && price ? (dollars / price).toFixed(8).replace(/0+$/, '').replace(/\.$/, '') : '';
      const bip21 = 'bitcoin:' + addr + (btcAmt ? '?amount=' + btcAmt : '') + ($('#tfor').value ? (btcAmt ? '&' : '?') + 'label=' + encodeURIComponent($('#tfor').value) : '');
      const link = 'https://paywell.site/pay/?u=' + encodeURIComponent(bip21) + '&r=' + encodeURIComponent(visit.url);
      $('#tbox').innerHTML = '<div class="tile center"><h3>' + (dollars ? usd(Math.round(dollars * 100)) : 'Any amount') + '</h3><div class="qrbox">' + PWW.qrSvg(link) + '</div><p>Ask them to scan this with their phone camera. It opens the payment, then asks them to rate the visit. No tip.</p>' +
        ('NDEFReader' in window ? '<button class="btn o sm" type="button" id="nfcw" data-link="' + esc(link) + '">Write to an NFC tag</button> ' : '') + '<button class="btn o sm" type="button" data-copy="' + esc(link) + '">Copy link</button><p class="small" id="nfcmsg"></p></div>';
      btn.disabled = false; return;
    }
    if (f.id === 'sendf') {
      const to = $('#sto').value.trim(), dollars = parseFloat($('#samt').value) || 0;
      if (!price) await loadPrice();
      if (!dollars || !price) return fail('Enter an amount in dollars.');
      const sats = Math.round(dollars / price * 1e8);
      const fees = await api('/api/chain/fees').catch(() => ({}));
      const rate = Math.max(1, Math.ceil(fees['3'] || 2));
      if (!chainState) chainState = await PWW.sync(wallet.w);
      const tx = PWW.buildPayment(wallet.w, chainState, to, sats, rate);
      if (!confirm('Send ' + usd(Math.round(dollars * 100)) + ' (' + sats.toLocaleString() + ' test sats) plus a network fee of about ' + usdSats(tx.fee) + '? You’ll confirm with your BioLock next.')) { btn.disabled = false; return; }
      await getBioLock(lastCred || undefined); // a fresh face, fingerprint or screen-lock check before money moves
      const r = await fetch('/api/chain/tx', { method: 'POST', body: tx.hex }).then((x) => x.json());
      if (r.error) return fail('The network didn’t take it: ' + r.error);
      $('#wbox').innerHTML = '<div class="tile center"><div class="big-ok">✓</div><h3>Sent</h3><p class="mono small">' + esc(r.txid) + '</p></div>';
      setTimeout(refreshWallet, 3000); return;
    }
    if (f.id === 'hoursf') {
      await api('/api/app/hours', { hours: Number($('#hrs').value || 0) });
      await refresh(); return;
    }
    if (f.id === 'strikef') {
      const reason = $('#kreason').value.trim();
      if (reason.length < 20) return fail('Write the reason in a full sentence or two. They will read it.');
      const j = await api('/api/app/strike', { person: f.dataset.person, reason });
      await refresh();
      alertBox(j.separated ? 'That was their third strike. They have left the team, and their final pay goes out on time.' : j.counted ? 'Strike given. It counts now.' : 'Strike given. It counts once another teammate confirms it.');
      return;
    }
    if (f.id === 'invitef') {
      const j = await api('/api/app/invite', { name: $('#iname').value, tier: Number($('#itier').value), notThem: $('#inotthem').checked });
      $('#iout').innerHTML = '<p class="mono small">' + esc(j.url) + '</p><p><button class="btn o sm" type="button" data-copy="' + esc(j.url) + '">Copy setup link</button></p><p class="small">Good for 24 hours, works once.</p>';
      btn.disabled = false; await refresh(); return;
    }
    if (f.id === 'say') {
      const v = $('#sayin').value.trim(); if (!v) { btn.disabled = false; return; }
      $('#sayin').value = ''; await pollChat(v); btn.disabled = false; $('#sayin').focus(); return;
    }
  } catch (x) { fail(bioLockError(x)); }
});
document.addEventListener('click', async (e) => {
  const b = e.target.closest('#nfcw'); if (!b) return;
  try { const w = new NDEFReader(); await w.write({ records: [{ recordType: 'url', data: b.dataset.link }] }); $('#nfcmsg').textContent = 'Written. Customers can tap that tag with their phone to pay.'; }
  catch (x) { $('#nfcmsg').textContent = 'Couldn’t write the tag: ' + (x.message || x); }
});

// ---------- Start ----------
(async () => {
  loadPrice();
  if (/setup=/.test(location.hash)) { gate(); return; }
  try { S = await api('/api/app/me'); render(); }
  catch (e) { gate(e.status === 401 ? '' : e.message); }
})();
window.addEventListener('hashchange', () => { if (/setup=/.test(location.hash)) gate(); });
})();
