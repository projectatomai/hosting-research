// Calendarley booking page: everything it needs is in the link. Public domain.
(function () {
  const { h } = K;
  const main = K.$('#main');
  let P;
  try { P = JSON.parse(decodeURIComponent(escape(atob(location.hash.slice(1).replace(/-/g, '+').replace(/_/g, '/'))))); } catch { P = null; }
  if (!P || !P.s || !P.h) {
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
      K.field('Your email', K.input({ name: 'e', type: 'email', required: true })),
      K.field('Phone (optional)', K.input({ name: 'p', type: 'tel' })),
      K.field('Anything we should know? (optional)', h('textarea', { name: 'note' })),
      h('button', { type: 'button', class: 'pill primary big', onclick: () => {
        const v = K.read(f);
        if (!v.n.trim() || !/.+@.+\..+/.test(v.e)) { K.toast('Add your name and email'); return; }
        const req = { n: v.n.trim(), e: v.e.trim(), p: v.p.trim(), note: v.note.trim(), s: P.s[svc][0], m: P.s[svc][1], d: day, t: time };
        done(req);
      } }, 'Request this time'));
    main.append(f);
  }

  function done(req) {
    const code = 'REQ-' + b64(req);
    const when = K.longDate(req.d) + ' at ' + K.time12(req.t);
    const body = 'Hello,\n\nI would like to book ' + req.s + ' on ' + when + '.\n\n' + req.n + (req.p ? '\n' + req.p : '') + (req.note ? '\n\n' + req.note : '') + '\n\nRequest code (paste it into Calendarley):\n' + code + '\n';
    const mail = 'mailto:' + encodeURIComponent(P.e) + '?subject=' + encodeURIComponent('Booking request: ' + req.s + ', ' + when) + '&body=' + encodeURIComponent(body);
    K.clear(main);
    main.append(h('h1', { class: 'ot-h' }, 'One more step'),
      h('p', null, 'Send your request so ' + (P.n || 'we') + ' can confirm ' + req.s + ' on ' + when + '.'),
      h('div', { class: 'ot-bar' },
        h('a', { class: 'pill primary big', href: mail }, 'Send my request'),
        h('button', { type: 'button', class: 'pill', onclick: () => K.download('booking.ics', 'BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//Calendarley//EN\r\nBEGIN:VEVENT\r\nUID:' + K.uid() + '@calendarley\r\nDTSTAMP:' + new Date().toISOString().replace(/[-:]/g, '').slice(0, 15) + 'Z\r\nSUMMARY:' + req.s + ' with ' + (P.n || '').replace(/[,;]/g, ' ') + '\r\nDTSTART:' + req.d.replace(/-/g, '') + 'T' + req.t.replace(':', '') + '00\r\nDTEND:' + req.d.replace(/-/g, '') + 'T' + K.hhmm(K.mins(req.t) + req.m).replace(':', '') + '00\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n', 'text/calendar') }, 'Add to my calendar')),
      h('p', { class: 'mut' }, 'If your email does not open, copy this and email it to ' + P.e + ':'),
      h('textarea', { class: 'ot-in', rows: 6, readonly: true, 'aria-label': 'Request to copy' }, body));
  }
  draw();
})();
