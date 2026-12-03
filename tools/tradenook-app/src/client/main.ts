// Tradenook market: the whole website in one small TypeScript app. Open source (Unlicense).
import qrcode from 'qrcode-generator';
import { api, ApiError, type Config, type Listing, type Me, type PublicUser, type Trade, type Trust } from './api.ts';
import { createBioLock, getBioLock, bioLockSupported } from './biolock.ts';
import * as wallet from './wallet.ts';

const app = document.getElementById('app')!;
const nav = document.getElementById('mnav')!;
let me: Me | null = null;
let config: Config | null = null;

// ---------- helpers ----------
const esc = (s: unknown): string => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]!);
const sats = (n: number): string => `${Math.round(n).toLocaleString('en-US')} sats`;
const btcOf = (n: number): string => `${(n / 1e8).toFixed(8).replace(/0+$/, '').replace(/\.$/, '')} test BTC`;
const when = (t: number): string => new Date(t).toLocaleDateString(undefined, { month: 'short', day: 'numeric', year: 'numeric' });
const go = (h: string): void => { location.hash = h; };
const $ = <T extends HTMLElement = HTMLElement>(sel: string, root: ParentNode = app): T => root.querySelector(sel) as T;
const MODE: Record<string, string> = { local: 'Local pickup', ship: 'Ships (small item)', consign: 'At a nook' };
const STATUS: Record<string, string> = {
  awaiting_payment: 'Waiting for payment', paid: 'Paid', shipped: 'Shipped', received: 'Received, needs ratings',
  rating: 'Waiting for the other rating', complete: 'Complete', cancelled: 'Cancelled',
};
const stars = (n: number): string => '★★★★★'.slice(0, Math.round(n)) + '☆☆☆☆☆'.slice(0, 5 - Math.round(n));

function trustBadge(t: Trust, compact = false): string {
  const label = t.count ? `${t.score.toFixed(1)} honesty · ${t.count} rating${t.count === 1 ? '' : 's'}` : 'New, no ratings yet';
  return `<span class="tier tier-${t.tier.toLowerCase()}">${t.tier}</span>${compact ? '' : ` <span class="mut">${label}</span>`}`;
}
function photo(id: string, idx = 0, alt = ''): string {
  return `<img src="/api/photo/${esc(id)}/${idx}" alt="${esc(alt)}" loading="lazy">`;
}
function qrSvg(text: string, cell = 4): string {
  const q = qrcode(0, 'M');
  q.addData(text);
  q.make();
  return q.createSvgTag({ cellSize: cell, margin: 2, scalable: true });
}
function flash(msg: string, kind: 'ok' | 'err' = 'err'): void {
  const el = document.getElementById('flash')!;
  el.textContent = msg;
  el.className = 'flash show ' + kind;
  clearTimeout((el as any)._t);
  (el as any)._t = setTimeout(() => (el.className = 'flash'), 6000);
}
async function busy(btn: HTMLButtonElement | null, fn: () => Promise<void>): Promise<void> {
  const label = btn?.textContent;
  if (btn) { btn.disabled = true; btn.textContent = 'Working…'; }
  try { await fn(); } catch (e) {
    const msg = e instanceof Error ? e.message : String(e);
    flash(/NotAllowedError|cancel|timed out/i.test(msg) ? 'The BioLock key step was cancelled. Try again when you’re ready.' : msg);
  } finally { if (btn && btn.isConnected) { btn.disabled = false; btn.textContent = label!; } }
}
function on(sel: string, ev: string, fn: (e: Event, el: HTMLElement) => void): void {
  app.querySelectorAll<HTMLElement>(sel).forEach((el) => el.addEventListener(ev, (e) => fn(e, el)));
}

async function loadMe(): Promise<void> {
  try { me = await api<Me>('/me'); } catch (e) { if (e instanceof ApiError && e.status === 401) me = null; else throw e; }
  renderNav();
}
function renderNav(): void {
  const owed = me?.owedRatings.length ? `<span class="dot-n">${me.owedRatings.length}</span>` : '';
  nav.innerHTML = `<a href="#/">Browse</a><a href="#/sell">List an item</a>` +
    (me ? `<a href="#/trades">Trades${owed}</a><a href="#/wallet">Wallet</a><a href="#/me">${esc(me.user.name)}</a>` : `<a href="#/signin" class="pill-s">Sign in</a>`);
}
function needSignIn(): boolean {
  if (me) return false;
  sessionStorage.setItem('tn_after', location.hash);
  go('#/signin');
  return true;
}
function needWallet(): boolean {
  if (!me || me.user.walletAddress) return false;
  sessionStorage.setItem('tn_after', location.hash);
  go('#/wallet');
  flash('Set up your wallet first. It’s where you pay and get paid.', 'ok');
  return true;
}

// ---------- views ----------
async function viewBrowse(params: URLSearchParams): Promise<void> {
  const q = params.get('q') || '', mode = params.get('mode') || '', category = params.get('category') || '';
  const cats = config!.categories.map((c) => `<option${c === category ? ' selected' : ''}>${esc(c)}</option>`).join('');
  app.innerHTML = `
  <section class="mhead"><div>
    <h1>Trade with your neighbors.</h1>
    <p class="lede">No price tags. Make one honest offer in Bitcoin. The first offer the seller will take gets it, with no haggling.</p>
  </div><a class="pill" href="#/sell">List an item</a></section>
  <form class="filters" id="f">
    <input name="q" type="search" placeholder="Search items or towns" value="${esc(q)}" aria-label="Search">
    <select name="mode" aria-label="How it trades"><option value="">Any way</option>${Object.entries(MODE).map(([k, v]) => `<option value="${k}"${k === mode ? ' selected' : ''}>${v}</option>`).join('')}</select>
    <select name="category" aria-label="Category"><option value="">All kinds</option>${cats}</select>
    <button class="pill">Search</button>
  </form>
  <div id="grid" class="grid"><p class="mut">Loading…</p></div>
  ${rulesBox()}`;
  $('#f').addEventListener('submit', (e) => {
    e.preventDefault();
    const fd = new FormData(e.target as HTMLFormElement);
    const p = new URLSearchParams();
    for (const [k, v] of fd) if (v) p.set(k, String(v));
    go('#/?' + p.toString());
  });
  const p = new URLSearchParams({ q, mode, category });
  const { listings } = await api<{ listings: Listing[] }>('/listings?' + p.toString());
  $('#grid').innerHTML = listings.length ? listings.map(card).join('') : `<div class="empty"><h3>Nothing here yet.</h3><p>Be the first in your neighborhood. Listing takes a minute.</p><a class="pill" href="#/sell">List an item</a></div>`;
}
function card(l: Listing): string {
  return `<a class="card" href="#/item/${esc(l.id)}"><div class="ph">${photo(l.id, 0, l.title)}</div><div class="cb">
    <h3>${esc(l.title)}</h3>
    <p class="mut">${esc(MODE[l.mode])}${l.mode !== 'ship' && l.city ? ' · ' + esc(l.city) : ''}</p>
    ${l.seller ? `<p class="sl">${esc(l.seller.name)} ${trustBadge(l.seller.trust, true)}</p>` : ''}
  </div></a>`;
}
function rulesBox(): string {
  return `<section class="rules"><h2>How the market works</h2><div class="rgrid">
    <div><h3>One offer, no haggling</h3><p>Nothing has a price tag. You offer what it’s worth to you, once. The first offer that meets the seller’s private minimum takes the item.</p></div>
    <div><h3>Paid in Bitcoin</h3><p>Every trade is paid in Bitcoin, straight to the seller’s wallet. We check the payment on the network. While we test, it uses test coins with no value.</p></div>
    <div><h3>Every trade is rated</h3><p>Both people rate each other for honesty after every trade, and every rating is public. You rate your last trade before you make your next offer.</p></div>
    <div><h3>Trust pays</h3><p>Ratings build your tier: Explorer, Builder, then Guide. At a nook, consignment starts at a 50-50 split and the seller’s share rises to 55% and then 60% as their tier goes up.</p></div>
    <div><h3>Local first</h3><p>Meet a neighbor, or leave it at a nook on consignment. Small items can ship, in one of three standard boxes with a printed label.</p></div>
    <div><h3>Say thanks</h3><p>Got more than you hoped for? After rating, a slider lets the buyer send the seller any extra amount, up to the full trade.</p></div>
  </div><p class="mut small">Open rating data: <a href="/api/ratings.json">every rating</a>. Open source code, free to copy.</p></section>`;
}

async function viewItem(id: string): Promise<void> {
  const d = await api<{ listing: Listing; seller: PublicUser; myOffer?: { sats: number; status: string }; tradeId?: string; mine?: boolean; floorSats?: number; declinedOffers?: number }>(`/listings/${id}`);
  const l = d.listing;
  const thumbs = Array.from({ length: l.photos }, (_, i) => `<button class="th" data-i="${i}" aria-label="Photo ${i + 1}">${photo(l.id, i)}</button>`).join('');
  let action = '';
  if (d.tradeId) action = `<a class="pill" href="#/trade/${esc(d.tradeId)}">Go to your trade</a>`;
  else if (d.mine) {
    action = `<div class="box"><h3>Your item</h3>
      <p>${l.status === 'open' ? 'Waiting for an offer.' : 'Status: ' + esc(l.status)}</p>
      <p class="mut">Private minimum: ${d.floorSats ? sats(d.floorSats) : 'none (the first offer takes it)'}. Offers below it: ${d.declinedOffers || 0}.</p>
      ${l.status === 'open' ? '<button class="pill ghost" id="wd">Take it down</button>' : ''}</div>`;
  } else if (d.myOffer) {
    action = `<div class="box"><h3>Your offer: ${sats(d.myOffer.sats)}</h3><p>${d.myOffer.status === 'won' ? 'Your offer took it.' : 'It was below what the seller will take. Each person gets one offer per item.'}</p></div>`;
  } else if (l.status === 'open') {
    action = `<form class="box" id="offer"><h3>Make your one offer</h3>
      <p class="mut">Offer what it’s worth to you, in sats (1 test BTC = 100,000,000 sats). If it meets the seller’s private minimum, it’s yours right away. You get one offer, and there’s no haggling.</p>
      <label class="fld"><span>Your offer (sats)</span><input name="sats" inputmode="numeric" pattern="[0-9,]*" required placeholder="50,000"></label>
      <p class="mut small" id="oc"></p>
      <button class="pill">Make my offer</button></form>`;
  } else action = `<div class="box"><p>Someone’s offer already took this item.</p></div>`;
  const how = l.mode === 'ship'
    ? `<p><b>Ships.</b> ${esc(l.boxLabel)}. After you pay, you add your address and the seller prints a label.</p>`
    : l.mode === 'consign'
      ? `<p><b>At a nook, on consignment.</b> Pick it up at the ${esc(l.city)} nook after you pay. Your payment is split between the seller and the nook in one transaction.</p>`
      : `<p><b>Local pickup</b> in ${esc(l.city)}. After you pay, you and the seller set a time and a public place to meet.</p>`;
  app.innerHTML = `<p class="crumbs"><a href="#/">← Browse</a></p>
  <div class="item">
    <div class="gal"><div class="big" id="big">${photo(l.id, 0, l.title)}</div>${l.photos > 1 ? `<div class="ths">${thumbs}</div>` : ''}</div>
    <div class="info">
      <p class="kick">${esc(l.category)} · ${esc(l.condition)}</p>
      <h1>${esc(l.title)}</h1>
      <p class="desc">${esc(l.description).replace(/\n/g, '<br>')}</p>
      ${how}
      <a class="seller" href="#/u/${esc(d.seller.id)}"><b>${esc(d.seller.name)}</b> ${trustBadge(d.seller.trust)}</a>
      ${action}
    </div>
  </div>`;
  on('.th', 'click', (_e, el) => { $('#big').innerHTML = photo(l.id, Number(el.dataset.i), l.title); });
  const wd = $<HTMLButtonElement>('#wd');
  if (wd) wd.addEventListener('click', () => busy(wd, async () => { await api(`/listings/${l.id}/withdraw`, {}); flash('Taken down.', 'ok'); route(); }));
  const f = $<HTMLFormElement>('#offer');
  if (f) {
    const inp = f.querySelector('input')!;
    inp.addEventListener('input', () => { const n = Number(inp.value.replace(/[^0-9]/g, '')); $('#oc').textContent = n ? btcOf(n) : ''; });
    f.addEventListener('submit', (e) => {
      e.preventDefault();
      if (needSignIn() || needWallet()) return;
      const n = Number(inp.value.replace(/[^0-9]/g, ''));
      const btn = f.querySelector('button')!;
      busy(btn, async () => {
        const r = await api<{ won: boolean; tradeId?: string; message?: string }>(`/listings/${l.id}/offer`, { sats: n });
        if (r.won) { flash('Your offer took it! Next, pay the seller.', 'ok'); go('#/trade/' + r.tradeId); }
        else { flash(r.message || 'Not accepted.'); route(); }
      });
    });
  }
}

function resizePhoto(file: File): Promise<string> {
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.onload = () => {
      const max = 1200;
      const s = Math.min(1, max / Math.max(img.width, img.height));
      const c = document.createElement('canvas');
      c.width = Math.round(img.width * s); c.height = Math.round(img.height * s);
      c.getContext('2d')!.drawImage(img, 0, 0, c.width, c.height);
      let q = 0.82, out = c.toDataURL('image/jpeg', q);
      while (out.length > 560_000 && q > 0.4) { q -= 0.1; out = c.toDataURL('image/jpeg', q); }
      URL.revokeObjectURL(img.src);
      resolve(out);
    };
    img.onerror = () => reject(new Error('We couldn’t read that photo. Try a JPEG or PNG.'));
    img.src = URL.createObjectURL(file);
  });
}

async function viewSell(): Promise<void> {
  if (needSignIn() || needWallet()) return;
  const c = config!;
  const split = me!.trust.sellerPct;
  app.innerHTML = `<p class="crumbs"><a href="#/">← Browse</a></p>
  <h1>List an item</h1>
  <p class="lede">No price tag. Buyers make one offer each, and the first one that meets your private minimum takes it.</p>
  <form id="sell" class="form">
    <div class="fld"><span>Photos (1 to 4)</span><div class="photos" id="pv"></div><input type="file" id="pf" accept="image/*" multiple></div>
    <label class="fld"><span>What is it?</span><input name="title" maxlength="80" required placeholder="Brass desk lamp"></label>
    <label class="fld"><span>Describe it honestly, flaws included</span><textarea name="description" rows="4" maxlength="2000" required placeholder="Works well. Small dent on the base. Bulb included."></textarea></label>
    <div class="row2">
      <label class="fld"><span>Kind</span><select name="category" required><option value="">Pick one</option>${c.categories.map((x) => `<option>${esc(x)}</option>`).join('')}</select></label>
      <label class="fld"><span>Condition</span><select name="condition" required><option value="">Pick one</option>${c.conditions.map((x) => `<option>${esc(x)}</option>`).join('')}</select></label>
    </div>
    <fieldset class="fld modes"><legend>How will it trade?</legend>
      <label><input type="radio" name="mode" value="local" checked><b>Local pickup</b><span>Meet the buyer in a public place.</span></label>
      <label><input type="radio" name="mode" value="consign"><b>Consign at a nook</b><span>Leave it at your local nook. You keep ${split}% of the offer and the nook keeps ${100 - split}%. Your share rises as your trust tier goes up.</span></label>
      <label><input type="radio" name="mode" value="ship"><b>Ship it (small items only)</b><span>Fits one of our three standard boxes. You print the label here.</span></label>
    </fieldset>
    <label class="fld" id="boxf" hidden><span>Which box does it fit?</span><select name="box">${Object.entries(c.boxes).map(([k, v]) => `<option value="${k}">${esc(v)}</option>`).join('')}</select></label>
    <label class="fld" id="cityf"><span>Town or neighborhood</span><input name="city" maxlength="60" value="${esc(me!.user.city)}" placeholder="Ballard, Seattle"></label>
    <label class="fld"><span>Private minimum in sats (optional, never shown)</span><input name="floorSats" inputmode="numeric" placeholder="Leave blank to take the first offer"></label>
    <button class="pill">List it</button>
  </form>`;
  const photos: string[] = [];
  const pv = $('#pv');
  const drawPhotos = (): void => {
    pv.innerHTML = photos.map((p, i) => `<div class="pp"><img src="${p}" alt=""><button type="button" data-i="${i}" aria-label="Remove photo">×</button></div>`).join('');
    pv.querySelectorAll<HTMLButtonElement>('button').forEach((b) => b.addEventListener('click', () => { photos.splice(Number(b.dataset.i), 1); drawPhotos(); }));
  };
  $<HTMLInputElement>('#pf').addEventListener('change', async (e) => {
    const files = Array.from((e.target as HTMLInputElement).files || []);
    for (const f of files) { if (photos.length >= 4) break; try { photos.push(await resizePhoto(f)); } catch (err) { flash((err as Error).message); } }
    (e.target as HTMLInputElement).value = '';
    drawPhotos();
  });
  const form = $<HTMLFormElement>('#sell');
  form.addEventListener('change', () => {
    const mode = (form.elements.namedItem('mode') as RadioNodeList).value;
    $('#boxf').hidden = mode !== 'ship';
    $('#cityf').hidden = mode === 'ship';
  });
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const fd = Object.fromEntries(new FormData(form)) as Record<string, string>;
    busy(form.querySelector('button.pill'), async () => {
      const r = await api<{ id: string }>('/listings', { ...fd, floorSats: fd.floorSats ? Number(fd.floorSats.replace(/[^0-9]/g, '')) : '', photos });
      flash('Listed! Neighbors can make offers now.', 'ok');
      go('#/item/' + r.id);
    });
  });
}

async function viewSignIn(): Promise<void> {
  if (me) { go('#/me'); return; }
  const ok = bioLockSupported();
  app.innerHTML = `<div class="auth">
    <h1>Sign in with BioLock</h1>
    <p class="lede">Your face, fingerprint or screen lock is your key. No passwords, no email, nothing to remember.</p>
    ${ok ? '' : '<p class="warn">This browser doesn’t support BioLock keys. Try a recent Chrome, Safari, Edge or Firefox.</p>'}
    <div class="two">
      <div class="box"><h3>I’m new here</h3>
        <form id="reg"><label class="fld"><span>Name neighbors will see</span><input name="name" maxlength="40" required placeholder="Sam R."></label><button class="pill">Set up BioLock</button></form></div>
      <div class="box"><h3>I’ve been here before</h3><p class="mut">Use the BioLock key you made on Tradenook.</p><button class="pill" id="login">Sign in</button></div>
    </div></div>`;
  const after = (): void => { const h = sessionStorage.getItem('tn_after'); sessionStorage.removeItem('tn_after'); go(h && h !== '#/signin' ? h : '#/'); };
  $('#reg').addEventListener('submit', (e) => {
    e.preventDefault();
    const name = (new FormData(e.target as HTMLFormElement).get('name') as string).trim();
    busy((e.target as HTMLFormElement).querySelector('button'), async () => {
      const s = await api<{ cid: string; options: any }>('/auth/register/start', { name });
      const cred = await createBioLock(s.options);
      await api('/auth/register/finish', { cid: s.cid, ...cred });
      await loadMe();
      flash(`Welcome, ${name}! Next, set up your wallet.`, 'ok');
      go('#/wallet');
    });
  });
  const lb = $<HTMLButtonElement>('#login');
  lb.addEventListener('click', () => busy(lb, async () => {
    const s = await api<{ cid: string; options: any }>('/auth/login/start', {});
    const r = await getBioLock(s.options);
    await api('/auth/login/finish', { cid: s.cid, ...r.body });
    await loadMe();
    flash('Signed in.', 'ok');
    after();
  }));
}

async function viewWallet(): Promise<void> {
  if (needSignIn()) return;
  const u = me!.user;
  if (!u.walletAddress) {
    app.innerHTML = `<h1>Your wallet</h1>
    <p class="lede">Every trade is paid in Bitcoin. While we test, the market runs on Bitcoin signet: test coins with no value.</p>
    <div class="two">
      <div class="box"><h3>Create a wallet for me</h3><p>We make a wallet right here in your browser and lock its backup with your BioLock. We store only the locked box and can never open it. No recovery words to write down.</p><button class="pill" id="mk">Create my wallet</button></div>
      <form class="box" id="own"><h3>Use my own wallet</h3><p>Paste a receiving address from a wallet you already use. For testing, it must be a signet address starting with tb1.</p><label class="fld"><span>Your address</span><input name="address" required placeholder="tb1q…" autocomplete="off" spellcheck="false"></label><button class="pill ghost">Use this address</button></form>
    </div>`;
    const mk = $<HTMLButtonElement>('#mk');
    mk.addEventListener('click', () => busy(mk, async () => {
      const r = await wallet.createWallet();
      await api('/wallet', { kind: 'mine', address: r.address });
      await loadMe();
      flash(r.where === 'biolock' ? 'Your wallet is ready and locked with your BioLock.' : 'Your wallet is ready. This browser can’t lock it with BioLock, so it lives on this device only.', 'ok');
      const h = sessionStorage.getItem('tn_after'); sessionStorage.removeItem('tn_after');
      if (h) go(h); else route();
    }));
    $('#own').addEventListener('submit', (e) => {
      e.preventDefault();
      const address = (new FormData(e.target as HTMLFormElement).get('address') as string).trim();
      busy((e.target as HTMLFormElement).querySelector('button'), async () => {
        if (!wallet.validAddress(address)) throw new Error('That address doesn’t check out. Use a signet address starting with tb1.');
        await api('/wallet', { kind: 'own', address });
        await loadMe();
        flash('Saved. Buyers will pay this address.', 'ok');
        const h = sessionStorage.getItem('tn_after'); sessionStorage.removeItem('tn_after');
        if (h) go(h); else route();
      });
    });
    return;
  }
  const mine = u.walletKind === 'mine';
  app.innerHTML = `<h1>Your wallet</h1>
  <p class="warn">Test mode: Bitcoin signet. These coins have no value.</p>
  <div class="two">
    <div class="box"><h3>Balance</h3><p class="bal" id="bal">Checking…</p>
      <p class="mut small">Need test coins? Get free ones from a <a href="https://signetfaucet.com" target="_blank" rel="noopener">signet faucet</a>.</p></div>
    <div class="box"><h3>Receive</h3><div class="qr">${qrSvg('bitcoin:' + u.walletAddress)}</div><p class="addr">${esc(u.walletAddress)}</p><button class="pill ghost" id="cp">Copy address</button></div>
  </div>
  ${mine ? `<form class="box" id="send"><h3>Send</h3><p class="mut">Your BioLock unlocks the wallet for each payment.</p>
    <div class="row2"><label class="fld"><span>To address</span><input name="to" required placeholder="tb1q…" spellcheck="false"></label>
    <label class="fld"><span>Amount (sats)</span><input name="sats" inputmode="numeric" required></label></div><button class="pill">Send</button></form>`
    : `<div class="box"><p>This is your own wallet. Send from the wallet app you use.</p></div>`}
  <details class="box"><summary>Change wallet</summary><p class="mut">Switch to a new address. Trades waiting for payment move to the new address too.${mine ? ' Move your coins out first.' : ''}</p><button class="pill ghost" id="chg">Set up a different wallet</button></details>`;
  wallet.balance(u.walletAddress).then((b) => { $('#bal').innerHTML = `${sats(b.confirmed)}${b.pending ? `<span class="mut small"> + ${sats(b.pending)} arriving</span>` : ''}`; }).catch(() => { $('#bal').textContent = 'Couldn’t reach the network.'; });
  $('#cp').addEventListener('click', () => { navigator.clipboard?.writeText(u.walletAddress); flash('Address copied.', 'ok'); });
  $('#chg').addEventListener('click', () => { me!.user.walletAddress = ''; wallet.lock(); viewWallet(); });
  const send = $<HTMLFormElement>('#send');
  if (send) send.addEventListener('submit', (e) => {
    e.preventDefault();
    const fd = new FormData(send);
    const to = String(fd.get('to')).trim(), n = Number(String(fd.get('sats')).replace(/[^0-9]/g, ''));
    busy(send.querySelector('button'), async () => {
      if (!wallet.validAddress(to)) throw new Error('That address doesn’t check out.');
      const txid = await wallet.pay(u.walletAddress, [{ address: to, sats: n }]);
      flash('Sent. Transaction ' + txid.slice(0, 12) + '…', 'ok');
      viewWallet();
    });
  });
}

async function viewTrades(): Promise<void> {
  if (needSignIn()) return;
  const { trades } = await api<{ trades: { id: string; listingId: string; title: string; sats: number; status: string; role: string; updated: number }[] }>('/trades');
  app.innerHTML = `<h1>Your trades</h1>${trades.length ? `<div class="list">${trades.map((t) => `<a class="li" href="#/trade/${esc(t.id)}"><div class="lph">${photo(t.listingId, 0)}</div><div><b>${esc(t.title)}</b><p class="mut">${t.role === 'buyer' ? 'You’re buying' : 'You’re selling'} · ${sats(t.sats)}</p></div><span class="st st-${esc(t.status)}">${esc(STATUS[t.status] || t.status)}</span></a>`).join('')}</div>` : '<div class="empty"><h3>No trades yet.</h3><p>Find something you like and make an offer.</p><a class="pill" href="#/">Browse</a></div>'}`;
}

async function viewTrade(id: string): Promise<void> {
  if (needSignIn()) return;
  const d = await api<{ trade: Trade; listing: Listing; buyer: PublicUser; seller: PublicUser; ratings: { from_id: string; honest: number; described: number; note: string; role: string }[]; box: string }>(`/trades/${id}`);
  const t = d.trade, l = d.listing, isBuyer = t.role === 'buyer';
  const other = isBuyer ? d.seller : d.buyer;
  const myRating = d.ratings.find((r) => r.from_id === me!.user.id);
  const theirRating = d.ratings.find((r) => r.from_id !== me!.user.id);
  const outputs = [{ address: t.sellerAddress, sats: t.sellerSats }, ...(t.nookSats > 0 ? [{ address: t.nookAddress, sats: t.nookSats }] : [])];
  const steps = ['awaiting_payment', 'paid', ...(t.mode === 'ship' ? ['shipped'] : []), 'received', 'complete'];
  const at = t.status === 'rating' ? steps.indexOf('received') : steps.indexOf(t.status);
  const stepper = t.status === 'cancelled' ? '' : `<ol class="steps">${steps.map((s, i) => `<li class="${i < at || t.status === 'complete' ? 'done' : i === at ? 'now' : ''}">${{ awaiting_payment: 'Pay', paid: 'Paid', shipped: 'Shipped', received: 'Received', complete: 'Rated' }[s]}</li>`).join('')}</ol>`;

  let next = '';
  if (t.status === 'cancelled') next = '<div class="box"><p>This trade was cancelled before payment.</p></div>';
  else if (t.status === 'awaiting_payment') {
    if (isBuyer) {
      const shipForm = t.mode === 'ship' ? `<form class="fld" id="shipto"><span>Ship to (only the seller sees this)</span><textarea name="shipTo" rows="4" required placeholder="Name&#10;Street&#10;City, State ZIP">${esc(t.shipTo)}</textarea><button class="pill ghost">${t.shipTo ? 'Update address' : 'Save address'}</button></form>` : '';
      next = `<div class="box"><h3>Pay ${sats(t.sats)}</h3>
        ${t.nookSats ? `<p>This is a consignment trade, so one payment goes to two places: <b>${sats(t.sellerSats)}</b> to the seller (${t.sellerPct}%) and <b>${sats(t.nookSats)}</b> to the nook.</p>` : `<p>Paid straight to ${esc(d.seller.name)}’s wallet.</p>`}
        ${shipForm}
        ${me!.user.walletKind === 'mine' ? '<button class="pill" id="paynow">Pay from my wallet</button>' : ''}
        <details><summary>Pay from another wallet</summary>
          ${outputs.map((o) => `<p class="addr">${sats(o.sats)} → ${esc(o.address)}</p>`).join('')}
          <div class="qr sm">${qrSvg(`bitcoin:${t.sellerAddress}?amount=${(t.sellerSats / 1e8).toFixed(8)}`, 3)}</div>
          <form id="txf"><label class="fld"><span>Transaction ID after you pay</span><input name="txid" required pattern="[0-9a-fA-F]{64}" spellcheck="false"></label><button class="pill ghost">I paid</button></form>
        </details>
        <button class="link" id="cancel">Cancel this trade</button></div>`;
    } else next = `<div class="box"><h3>Waiting for ${esc(d.buyer.name)} to pay ${sats(t.sats)}</h3><p class="mut">You’ll get ${sats(t.sellerSats)} at ${esc(t.sellerAddress)}.</p><button class="link" id="cancel">Cancel this trade</button></div>`;
  } else if (t.status === 'paid' || t.status === 'shipped') {
    const paid = `<p class="mut small">Payment: <a href="https://mempool.space/signet/tx/${esc(t.txid)}" target="_blank" rel="noopener">${esc(t.txid.slice(0, 16))}…</a></p>`;
    if (t.mode === 'ship') {
      if (!isBuyer && t.status === 'paid') next = `<div class="box"><h3>Pack and ship</h3><p>Box: <b>${esc(d.box)}</b>.</p><a class="pill" href="#/label/${esc(t.id)}">Print the shipping label</a>
        <form id="shipped"><label class="fld"><span>Carrier tracking number (optional)</span><input name="tracking" maxlength="60"></label><button class="pill ghost">Mark as shipped</button></form>${paid}</div>`;
      else if (!isBuyer) next = `<div class="box"><h3>Shipped</h3><p>Tracking: ${esc(t.tracking || 'none given')}. Waiting for ${esc(d.buyer.name)} to confirm it arrived.</p>${paid}</div>`;
      else next = `<div class="box"><h3>${t.status === 'shipped' ? 'On its way' : 'Paid. The seller is packing it.'}</h3>${t.tracking ? `<p>Tracking: ${esc(t.tracking)}</p>` : ''}<button class="pill" id="recv">It arrived</button>${paid}</div>`;
    } else {
      const where = t.mode === 'consign' ? `Pick it up at the ${esc(l.city)} nook.` : `Set a time and a public place in ${esc(l.city)} to meet.`;
      next = isBuyer ? `<div class="box"><h3>Paid. ${where}</h3><p>Once it’s in your hands and it’s as described, tap below.</p><button class="pill" id="recv">I have it</button>${paid}</div>`
        : `<div class="box"><h3>Paid. ${t.mode === 'consign' ? 'The nook will hand it over.' : 'Meet the buyer to hand it over.'}</h3><p class="mut">${esc(d.buyer.name)} confirms when they have it, then you both rate.</p>${paid}</div>`;
    }
  } else if (t.status === 'received' || t.status === 'rating' || t.status === 'complete') {
    if (!myRating) next = `<form class="box" id="rate"><h3>Rate ${esc(other.name)}</h3><p class="mut">Ratings are public and every trade needs one from both sides.</p>
      <div class="fld"><span>How honest were they?</span>${starInput('honest')}</div>
      <div class="fld"><span>${isBuyer ? 'Was the item as described?' : 'Did they do what they said (pay, show up, be fair)?'}</span>${starInput('described')}</div>
      <label class="fld"><span>A few words (optional, public)</span><textarea name="note" rows="2" maxlength="500"></textarea></label><button class="pill">Post my rating</button></form>`;
    else next = `<div class="box"><h3>${t.status === 'complete' ? 'Trade complete' : `Waiting for ${esc(other.name)}’s rating`}</h3><p>You gave ${stars(myRating.honest)} for honesty.</p>${theirRating ? `<p>${esc(other.name)} gave you ${stars(theirRating.honest)}.</p>` : ''}</div>`;
    if (isBuyer && myRating && !t.thanksTxid) next += `<form class="box" id="thanks"><h3>Got more than you hoped for?</h3><p class="mut">Send ${esc(d.seller.name)} any extra amount, up to the full trade. It’s optional, and it goes straight to them.</p>
      <input type="range" name="pct" min="0" max="100" value="0" step="1" aria-label="Extra amount"><p class="bal" id="tv">0 sats</p>
      ${me!.user.walletKind === 'mine' ? '<button class="pill" id="thx">Send extra</button>' : `<p class="addr">${esc(t.sellerAddress)}</p><label class="fld"><span>Transaction ID after you send</span><input name="txid" pattern="[0-9a-fA-F]{64}"></label><button class="pill" id="thx">I sent it</button>`}</form>`;
    if (t.thanksTxid) next += `<div class="box"><p>${isBuyer ? 'You' : esc(d.buyer.name)} sent ${sats(t.thanksSats)} extra. Thank you!</p></div>`;
  }

  app.innerHTML = `<p class="crumbs"><a href="#/trades">← Your trades</a></p>
  <div class="trade"><div class="tph">${photo(l.id, 0, l.title)}</div><div>
    <p class="kick">${esc(MODE[t.mode])} · ${esc(STATUS[t.status] || t.status)}</p>
    <h1>${esc(l.title)}</h1>
    <p>${isBuyer ? 'You’re buying from' : 'You’re selling to'} <a href="#/u/${esc(other.id)}">${esc(other.name)}</a> ${trustBadge(other.trust)}</p>
    <p class="big">${sats(t.sats)} <span class="mut small">${btcOf(t.sats)}</span></p>
  </div></div>${stepper}${next}`;

  const post = (path: string, body: unknown, msg: string) => async () => { await api(`/trades/${t.id}/${path}`, body); flash(msg, 'ok'); await loadMe(); route(); };
  const btn = (id: string) => $<HTMLButtonElement>('#' + id);
  if (btn('cancel')) btn('cancel').addEventListener('click', () => busy(btn('cancel'), post('cancel', {}, 'Trade cancelled. The item is open for offers again.')));
  if (btn('paynow')) btn('paynow').addEventListener('click', () => busy(btn('paynow'), async () => {
    if (t.mode === 'ship' && !t.shipTo) throw new Error('Add your shipping address first.');
    const txid = await wallet.pay(me!.user.walletAddress, outputs);
    await new Promise((r) => setTimeout(r, 1500));
    await api(`/trades/${t.id}/paid`, { txid });
    flash('Paid! The seller has been told.', 'ok');
    route();
  }));
  const shipto = $<HTMLFormElement>('#shipto');
  if (shipto) shipto.addEventListener('submit', (e) => { e.preventDefault(); busy(shipto.querySelector('button'), post('ship-to', { shipTo: new FormData(shipto).get('shipTo') }, 'Address saved.')); });
  const txf = $<HTMLFormElement>('#txf');
  if (txf) txf.addEventListener('submit', (e) => { e.preventDefault(); busy(txf.querySelector('button'), post('paid', { txid: String(new FormData(txf).get('txid')).trim() }, 'Payment found. Thank you!')); });
  const shipped = $<HTMLFormElement>('#shipped');
  if (shipped) shipped.addEventListener('submit', (e) => { e.preventDefault(); busy(shipped.querySelector('button'), post('shipped', { tracking: new FormData(shipped).get('tracking') }, 'Marked as shipped.')); });
  if (btn('recv')) btn('recv').addEventListener('click', () => busy(btn('recv'), post('received', {}, 'Great. Now rate the trade.')));
  const rate = $<HTMLFormElement>('#rate');
  if (rate) rate.addEventListener('submit', (e) => {
    e.preventDefault();
    const fd = new FormData(rate);
    busy(rate.querySelector('button.pill'), post('rate', { honest: Number(fd.get('honest')), described: Number(fd.get('described')), note: fd.get('note') }, 'Rating posted. Thank you!'));
  });
  const thanks = $<HTMLFormElement>('#thanks');
  if (thanks) {
    const range = thanks.querySelector('input[type=range]') as HTMLInputElement;
    const amount = (): number => Math.floor((t.sats * Number(range.value)) / 100);
    range.addEventListener('input', () => { $('#tv').textContent = `${sats(amount())} (${range.value}% of the trade)`; });
    thanks.addEventListener('submit', (e) => {
      e.preventDefault();
      busy(btn('thx'), async () => {
        const n = amount();
        if (n < 1) throw new Error('Slide to choose an amount first.');
        let txid = String(new FormData(thanks).get('txid') || '').trim();
        if (me!.user.walletKind === 'mine') { txid = await wallet.pay(me!.user.walletAddress, [{ address: t.sellerAddress, sats: n }]); await new Promise((r) => setTimeout(r, 1500)); }
        await api(`/trades/${t.id}/thanks`, { sats: n, txid });
        flash('Sent. That’s kind of you.', 'ok');
        route();
      });
    });
  }
}
function starInput(name: string): string {
  return `<div class="stars">${[5, 4, 3, 2, 1].map((n) => `<input type="radio" id="${name}${n}" name="${name}" value="${n}" required><label for="${name}${n}" title="${n} star${n > 1 ? 's' : ''}">★</label>`).join('')}</div>`;
}

async function viewLabel(id: string): Promise<void> {
  if (needSignIn()) return;
  const d = await api<{ trade: Trade; listing: Listing; buyer: PublicUser; seller: PublicUser; box: string }>(`/trades/${id}`);
  const t = d.trade;
  if (t.role !== 'seller' || t.mode !== 'ship') { app.innerHTML = '<p>Only the seller of a shipped item can print its label.</p>'; return; }
  let from = '';
  try { from = localStorage.getItem('tn_return') || ''; } catch { /* ignore */ }
  const link = `${location.origin}/market/#/trade/${t.id}`;
  app.innerHTML = `<div class="noprint"><p class="crumbs"><a href="#/trade/${esc(t.id)}">← Back to the trade</a></p>
    <h1>Shipping label</h1>
    <p class="lede">Print on a 4 × 6 in label or plain paper, tape it to the box, and buy postage at your carrier. Pack it in the <b>${esc(d.box)}</b>.</p>
    <ol class="pack"><li>Wrap the item and fill gaps so nothing moves.</li><li>Use the standard box size above, so every Tradenook package stacks the same.</li><li>Tape every seam, then stick this label on the biggest side.</li><li>Mark it shipped on the trade page, with the tracking number if you have one.</li></ol>
    <label class="fld"><span>Your return address (saved only on this device)</span><textarea id="from" rows="3" placeholder="Your name&#10;Street&#10;City, State ZIP">${esc(from)}</textarea></label>
    <button class="pill" id="pr">Print label</button></div>
  <div class="label" id="lbl">
    <div class="lf"><small>FROM</small><pre id="lfrom">${esc(from || d.seller.name)}</pre></div>
    <div class="lt"><small>SHIP TO</small><pre>${esc(t.shipTo)}</pre></div>
    <div class="lb"><div><small>TRADENOOK TRADE</small><b>${esc(t.id)}</b><small>Box ${esc(d.listing.box)} · ${esc(d.listing.title.slice(0, 40))}</small></div><div class="lq">${qrSvg(link, 3)}</div></div>
  </div>`;
  const fromEl = $<HTMLTextAreaElement>('#from');
  fromEl.addEventListener('input', () => { $('#lfrom').textContent = fromEl.value || d.seller.name; try { localStorage.setItem('tn_return', fromEl.value); } catch { /* ignore */ } });
  $('#pr').addEventListener('click', () => window.print());
}

async function viewMe(): Promise<void> {
  if (needSignIn()) return;
  await loadMe();
  const u = me!.user, t = me!.trust;
  const { listings } = await api<{ listings: Listing[] }>(`/listings?seller=${u.id}`);
  const nextTier = t.tier === 'Explorer' ? 'Builder needs 5 ratings averaging 4.3 or better.' : t.tier === 'Builder' ? 'Guide needs 20 ratings averaging 4.6 or better.' : 'You’re at the top tier.';
  app.innerHTML = `<h1>Hi, ${esc(u.name)}</h1>
  ${me!.owedRatings.length ? `<p class="warn">You have a trade to rate. Rate it before your next offer. <a href="#/trade/${esc(me!.owedRatings[0])}">Rate it now</a></p>` : ''}
  <div class="two">
    <div class="box"><h3>Your trust</h3><p class="bigtier">${trustBadge(t)}</p><p>Consignment split at a nook: <b>you keep ${t.sellerPct}%</b>.</p><p class="mut small">${nextTier}</p><a href="#/u/${esc(u.id)}">See your public profile</a></div>
    <form class="box" id="prof"><h3>Profile</h3><label class="fld"><span>Name</span><input name="name" value="${esc(u.name)}" maxlength="40" required></label><label class="fld"><span>Town or neighborhood</span><input name="city" value="${esc(u.city)}" maxlength="60"></label><button class="pill ghost">Save</button></form>
  </div>
  <h2>Your items</h2>
  <div class="grid">${listings.length ? listings.map(card).join('') : '<p class="mut">Nothing listed yet. <a href="#/sell">List an item</a></p>'}</div>
  <p><button class="pill ghost" id="out">Sign out</button></p>`;
  const prof = $<HTMLFormElement>('#prof');
  prof.addEventListener('submit', (e) => { e.preventDefault(); busy(prof.querySelector('button'), async () => { await api('/me', Object.fromEntries(new FormData(prof))); await loadMe(); flash('Saved.', 'ok'); }); });
  const out = $<HTMLButtonElement>('#out');
  out.addEventListener('click', () => busy(out, async () => { await api('/auth/logout', {}); wallet.lock(); me = null; renderNav(); go('#/'); }));
}

async function viewUser(id: string): Promise<void> {
  const d = await api<{ user: PublicUser; ratings: { role: string; honest: number; described: number; note: string; created: number; from_name: string; from_id: string }[]; completedTrades: number }>(`/users/${id}`);
  const { listings } = await api<{ listings: Listing[] }>(`/listings?seller=${id}`);
  const open = listings.filter((l) => l.status === 'open');
  app.innerHTML = `<p class="crumbs"><a href="#/">← Browse</a></p>
  <h1>${esc(d.user.name)}</h1>
  <p>${trustBadge(d.user.trust)}</p>
  <p class="mut">${d.user.city ? esc(d.user.city) + ' · ' : ''}Joined ${when(d.user.created)} · ${d.completedTrades} completed trade${d.completedTrades === 1 ? '' : 's'}</p>
  <h2>Every rating</h2>
  ${d.ratings.length ? `<div class="ratings">${d.ratings.map((r) => `<div class="rt"><p><span class="stars-s">${stars(r.honest)}</span> honesty · ${stars(r.described)} ${r.role === 'buyer' ? 'as described' : 'did what they said'}</p>${r.note ? `<p>“${esc(r.note)}”</p>` : ''}<p class="mut small">From <a href="#/u/${esc(r.from_id)}">${esc(r.from_name || 'a neighbor')}</a>, as the ${r.role}, ${when(r.created)}</p></div>`).join('')}</div>` : '<p class="mut">No ratings yet.</p>'}
  <h2>Open items</h2><div class="grid">${open.length ? open.map(card).join('') : '<p class="mut">Nothing open right now.</p>'}</div>`;
}

// ---------- router ----------
async function route(): Promise<void> {
  const h = location.hash.replace(/^#/, '') || '/';
  const [path, qs] = h.split('?');
  const parts = path.split('/').filter(Boolean);
  document.body.classList.toggle('printing-label', parts[0] === 'label');
  try {
    if (!config) config = await api<Config>('/config');
    switch (parts[0]) {
      case undefined: await viewBrowse(new URLSearchParams(qs)); break;
      case 'item': await viewItem(parts[1]); break;
      case 'sell': await viewSell(); break;
      case 'signin': await viewSignIn(); break;
      case 'wallet': await viewWallet(); break;
      case 'trades': await viewTrades(); break;
      case 'trade': await viewTrade(parts[1]); break;
      case 'label': await viewLabel(parts[1]); break;
      case 'me': await viewMe(); break;
      case 'u': await viewUser(parts[1]); break;
      default: app.innerHTML = '<h1>Not found</h1><p><a href="#/">Browse the market</a></p>';
    }
  } catch (e) {
    if (e instanceof ApiError && e.status === 401) { me = null; renderNav(); needSignIn(); return; }
    app.innerHTML = `<div class="empty"><h3>That didn’t load.</h3><p>${esc((e as Error).message)}</p><a class="pill" href="#/">Back to browsing</a></div>`;
  }
  window.scrollTo(0, 0);
}

window.addEventListener('hashchange', route);
loadMe().catch(() => renderNav()).finally(route);
