// Calendarley booking page: everything it needs is in the link. Public domain.
(function () {
  const { h } = K;
  const main = K.$('#main');
  let P;
  try { P = JSON.parse(decodeURIComponent(escape(atob(location.hash.slice(1).replace(/-/g, '+').replace(/_/g, '/'))))); } catch { P = null; }
  if (!P || !P.s || !P.h || !P.x || !P.k) {
    main.append(h('h1', { class: 'ot-h' }, 'This booking link is not complete'), h('p', { class: 'mut' }, 'Ask the person who sent it for a fresh link.'));
    return;
  }
  const b64 = (obj) => btoa(unescape(encodeURIComponent(JSON.stringify(obj)))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  let svc = 0, day = null, time = null;
  const today = K.isoDate();
  const last = K.addDays(P.made || today, P.d || 30);

  function slots(d) {
    const wd = K.parseDate(d).getDay();
    const ranges = P.h[wd] || [];
    const len = P.s[svc][1];
    const buf = P.b || 0;
    const busy = (P.busy || []).filter((x) => x[0] === d);
    if (busy.some((x) => x.length === 1)) return [];
    const now = new Date(); const nowMins = d === today ? now.getHours() * 60 + now.getMinutes() + 30 : -1;
    const out = [];
    for (const [a, b] of ranges) {
      for (let t = K.mins(a); t + len <= K.mins(b); t += 15) {
        if (t < nowMins) continue;
        const clash = busy.some((x) => t < K.mins(x[2]) + buf && t + len + buf > K.mins(x[1]));
        if (!clash) out.push(K.hhmm(t));
      }
    }
    return out;
  }

  function draw() {
    K.clear(main);
    main.append(h('h1', { class: 'ot-h' }, 'Book with ' + (P.n || 'us')), P.i ? h('p', { class: 'mut' }, P.i) : null);
    if (P.s.length > 1) {
      main.append(h('h3', null, 'What would you like?'), h('div', { class: 'ot-bar' }, P.s.map((s, i) =>
        h('button', { type: 'button', class: 'pill' + (i === svc ? ' primary' : ''), onclick: () => { svc = i; time = null; draw(); } }, s[0] + ' · ' + (s[1] >= 60 ? (s[1] / 60) + ' h' : s[1] + ' min')))));
    } else main.append(h('p', null, h('strong', null, P.s[0][0]), h('span', { class: 'mut' }, ' · ' + P.s[0][1] + ' minutes')));
    main.append(h('h3', null, 'Pick a day'));
    const days = h('div', { class: 'bk-days' });
    let shown = 0;
    for (let d = today; d <= last && shown < 45; d = K.addDays(d, 1)) {
      const n = slots(d).length; if (!n) continue; shown++;
      if (!day) day = d;
      days.append(h('button', { type: 'button', class: 'bk-day' + (d === day ? ' on' : ''), onclick: () => { day = d; time = null; draw(); } },
        h('span', null, K.parseDate(d).toLocaleDateString(undefined, { weekday: 'short' })), h('strong', null, String(K.parseDate(d).getDate())),
        h('span', null, K.parseDate(d).toLocaleDateString(undefined, { month: 'short' }))));
    }
    if (!shown) { main.append(h('p', { class: 'ot-empty' }, 'No open times right now. Ask for a fresh link.')); return; }
    main.append(days);
    main.append(h('h3', null, 'Pick a time on ' + K.longDate(day)), h('div', { class: 'ot-bar' }, slots(day).map((t) =>
      h('button', { type: 'button', class: 'pill' + (t === time ? ' primary' : ''), onclick: () => { time = t; draw(); K.$('#bk-name') && K.$('#bk-name').focus(); } }, K.time12(t)))));
    if (!time) return;
    const f = h('div', { class: 'ot-card', style: { maxWidth: '560px' } },
      h('p', null, h('strong', null, P.s[svc][0] + ', ' + K.longDate(day) + ' at ' + K.time12(time))),
      K.field('Your name', K.input({ name: 'n', id: 'bk-name', required: true })),
      K.field('How can they reach you? (optional)', K.input({ name: 'c' })),
      K.field('Anything we should know? (optional)', h('textarea', { name: 'note' })),
      h('button', { type: 'button', class: 'pill primary big', onclick: async (ev) => {
        const v = K.read(f);
        if (!v.n.trim()) { K.toast('Add your name'); return; }
        const req = { n: v.n.trim().slice(0, 80), c: v.c.trim().slice(0, 120), note: v.note.trim().slice(0, 600), s: P.s[svc][0], m: P.s[svc][1], d: day, t: time };
        ev.target.disabled = true; ev.target.textContent = 'Sending…';
        try { await send(req); } catch (e) { ev.target.disabled = false; ev.target.textContent = 'Request this time'; K.toast(e.message || 'Could not send. Try again.'); }
      } }, 'Request this time'),
      h('input', { name: 'website', tabindex: '-1', autocomplete: 'off', 'aria-hidden': 'true', style: { position: 'absolute', left: '-9999px' } }));
    main.append(f);
  }

  // Requests go only to Calendarley's own inbox, sealed so only the calendar owner can read them.
  const MINE = 'calendarley-sent-' + P.x;
  const mine = () => { try { return JSON.parse(localStorage.getItem(MINE) || '[]'); } catch { return []; } };
  const keep = (list) => { try { localStorage.setItem(MINE, JSON.stringify(list.slice(0, 20))); } catch {} };

  async function send(req) {
    const blob = await Seal.seal(req, P.k);
    const hp = K.$('input[name=website]');
    const r = await fetch('/api/request', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ inbox: P.x, blob, website: hp ? hp.value : '' }) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok || !j.id) throw new Error(j.error || 'Could not send. Try again.');
    keep([{ id: j.id, s: req.s, d: req.d, t: req.t, at: Date.now() }, ...mine()]);
    sent();
  }

  const LABEL = { waiting: 'Waiting for an answer', confirmed: 'Confirmed', declined: 'Not available', gone: 'No longer listed' };
  async function sent() {
    K.clear(main);
    main.append(h('h1', { class: 'ot-h' }, 'Your requests'), h('p', { class: 'mut' }, 'Keep this page open or come back to this link. Answers show up here.'));
    const list = h('div');
    main.append(list, h('div', { class: 'ot-bar' }, h('button', { type: 'button', class: 'pill', onclick: () => { time = null; draw(); } }, 'Request another time')));
    async function refresh() {
      K.clear(list);
      for (const m of mine()) {
        let st = { status: 'waiting' };
        try { st = await (await fetch('/api/status?id=' + encodeURIComponent(m.id))).json(); } catch {}
        list.append(h('div', { class: 'ot-card' },
          h('p', null, h('strong', null, m.s + ', ' + K.longDate(m.d) + ' at ' + K.time12(m.t))),
          h('p', null, h('span', { class: 'tag ' + (st.status === 'confirmed' ? 'good' : st.status === 'declined' ? 'bad' : '') }, LABEL[st.status] || st.status)),
          st.note ? h('p', { class: 'mut' }, st.note) : null));
      }
    }
    await refresh();
    clearInterval(sent.timer);
    sent.timer = setInterval(() => { if (document.visibilityState === 'visible' && main.contains(list)) refresh(); else if (!main.contains(list)) clearInterval(sent.timer); }, 20000);
  }

  if (mine().length && !location.search.includes('new')) { sent(); return; }
  draw();
})();
