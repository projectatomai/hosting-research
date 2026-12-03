// Calendarley: a calm calendar with booking pages. Data stays in this browser. Public domain.
(async function () {
  const { h } = K;
  const COLORS = [['#3b6fb6', 'Blue'], ['#1f7a3d', 'Green'], ['#b0452b', 'Rust'], ['#7a4fb3', 'Violet'], ['#9a6200', 'Amber'], ['#555', 'Gray']];
  const store = await K.store('calendarley', {
    events: [], // {id,title,date,start,end,allDay,color,notes,where,repeat:'none|daily|weekly|monthly'}
    booking: { name: '', inbox: null, intro: '', buffer: 10, days: 30, services: [{ id: 'a', name: 'Visit', mins: 30 }],
      hours: { 1: [['09:00', '17:00']], 2: [['09:00', '17:00']], 3: [['09:00', '17:00']], 4: [['09:00', '17:00']], 5: [['09:00', '17:00']] } },
    requests: [],
  });
  const S = store.data;
  let view = K.isoDate().slice(0, 7); // YYYY-MM shown in month view
  let selected = K.isoDate();

  // ----- repeat expansion -----
  function occursOn(ev, date) {
    if (ev.date === date) return true;
    if (!ev.repeat || ev.repeat === 'none' || date < ev.date) return false;
    if (ev.until && date > ev.until) return false;
    const a = K.parseDate(ev.date), b = K.parseDate(date);
    if (ev.repeat === 'daily') return true;
    if (ev.repeat === 'weekdays') return b.getDay() > 0 && b.getDay() < 6;
    if (ev.repeat === 'weekly') return a.getDay() === b.getDay();
    if (ev.repeat === 'monthly') return a.getDate() === b.getDate();
    if (ev.repeat === 'yearly') return a.getDate() === b.getDate() && a.getMonth() === b.getMonth();
    return false;
  }
  const eventsOn = (date) => S.events.filter((e) => occursOn(e, date) && !(e.skip || []).includes(date))
    .sort((x, y) => (x.allDay ? '' : x.start || '').localeCompare(y.allDay ? '' : y.start || ''));

  // ----- event editor -----
  function editEvent(ev, date, occurrence) {
    const isNew = !ev;
    ev = ev ? { ...ev } : { id: K.uid(), title: '', date: date || selected, start: '09:00', end: '10:00', allDay: false, color: COLORS[0][0], notes: '', where: '', repeat: 'none' };
    const f = h('div', null,
      K.field('Title', K.input({ name: 'title', value: ev.title, required: true, placeholder: 'What is it?' })),
      h('div', { class: 'ot-row' },
        K.field('Date', K.input({ type: 'date', name: 'date', value: ev.date })),
        K.field('Starts', K.input({ type: 'time', name: 'start', value: ev.start || '' })),
        K.field('Ends', K.input({ type: 'time', name: 'end', value: ev.end || '' }))),
      h('label', { class: 'ot-field', style: { flexDirection: 'row', gap: '8px', alignItems: 'center' } }, h('input', { type: 'checkbox', name: 'allDay', checked: ev.allDay }), 'All day'),
      h('div', { class: 'ot-row' },
        K.field('Repeats', K.select([['none', 'Does not repeat'], ['daily', 'Every day'], ['weekdays', 'Every weekday'], ['weekly', 'Every week'], ['monthly', 'Every month'], ['yearly', 'Every year']], ev.repeat, { name: 'repeat' })),
        K.field('Until (optional)', K.input({ type: 'date', name: 'until', value: ev.until || '' })),
        K.field('Color', K.select(COLORS, ev.color, { name: 'color' }))),
      K.field('Where', K.input({ name: 'where', value: ev.where || '' })),
      K.field('Notes', h('textarea', { name: 'notes' }, ev.notes || '')));
    const btns = [{ label: 'Cancel' }];
    if (!isNew) {
      if (occurrence && ev.repeat && ev.repeat !== 'none' && occurrence !== ev.date) btns.push({ label: 'Skip this day', onclick: () => {
        const real = S.events.find((e) => e.id === ev.id); real.skip = [...(real.skip || []), occurrence]; store.save(); render(); K.toast('Skipped');
      } });
      btns.push({ label: 'Delete', danger: true, onclick: async () => {
        if (!(await K.confirm('Delete this event?', ev.repeat !== 'none' ? 'Every repeat of it will be removed.' : 'It will be removed from your calendar.'))) return false;
        S.events = S.events.filter((e) => e.id !== ev.id); store.save(); render();
      } });
    }
    btns.push({ label: 'Save', primary: true, onclick: () => {
      const v = K.read(f);
      if (!v.title.trim()) { K.toast('Add a title'); return false; }
      if (!v.allDay && v.start && v.end && v.end <= v.start) { K.toast('End time must be after the start'); return false; }
      Object.assign(ev, v, { title: v.title.trim() });
      const i = S.events.findIndex((e) => e.id === ev.id);
      if (i >= 0) S.events[i] = ev; else S.events.push(ev);
      selected = ev.date; view = ev.date.slice(0, 7); store.save(); render(); K.toast('Saved');
    } });
    K.dialog(isNew ? 'New event' : 'Edit event', f, btns);
  }

  function chip(ev, date) {
    return h('button', { type: 'button', class: 'cal-chip', style: { '--c': ev.color }, onclick: (e) => { e.stopPropagation(); editEvent(S.events.find((x) => x.id === ev.id), null, date); } },
      ev.allDay ? '' : h('span', { class: 'mut' }, K.time12(ev.start) + ' '), ev.title);
  }

  // ----- month view -----
  function month(main) {
    const [y, m] = view.split('-').map(Number);
    const first = new Date(y, m - 1, 1);
    const label = first.toLocaleDateString(undefined, { month: 'long', year: 'numeric' });
    const shift = (n) => { const d = new Date(y, m - 1 + n, 1); view = K.isoDate(d).slice(0, 7); render(); };
    main.append(K.bar(
      h('button', { type: 'button', class: 'pill', onclick: () => shift(-1), 'aria-label': 'Previous month' }, '‹'),
      h('h1', { class: 'ot-h', style: { margin: 0, minWidth: '190px', textAlign: 'center' } }, label),
      h('button', { type: 'button', class: 'pill', onclick: () => shift(1), 'aria-label': 'Next month' }, '›'),
      h('button', { type: 'button', class: 'pill ghost', onclick: () => { view = K.isoDate().slice(0, 7); selected = K.isoDate(); render(); } }, 'Today'),
      h('span', { class: 'grow' }),
      h('button', { type: 'button', class: 'pill primary', onclick: () => editEvent(null, selected) }, '+ New event')));
    const grid = h('div', { class: 'cal-grid', role: 'grid', 'aria-label': label });
    const names = [0, 1, 2, 3, 4, 5, 6].map((i) => new Date(2023, 0, 1 + i).toLocaleDateString(undefined, { weekday: 'short' }));
    names.forEach((n) => grid.append(h('div', { class: 'cal-head', role: 'columnheader' }, n)));
    const start = K.addDays(K.isoDate(first), -first.getDay());
    const today = K.isoDate();
    for (let i = 0; i < 42; i++) {
      const d = K.addDays(start, i);
      if (i === 35 && d.slice(0, 7) !== view) break;
      const evs = eventsOn(d);
      const cell = h('div', { class: 'cal-cell' + (d.slice(0, 7) !== view ? ' out' : '') + (d === today ? ' today' : '') + (d === selected ? ' sel' : ''),
        role: 'gridcell', tabindex: '0', 'aria-label': K.longDate(d) + (evs.length ? ', ' + evs.length + ' events' : ''),
        onclick: () => { selected = d; render(); }, ondblclick: () => editEvent(null, d),
        onkeydown: (e) => { if (e.key === 'Enter') { selected = d; render(); } } },
        h('span', { class: 'cal-num' }, String(K.parseDate(d).getDate())),
        evs.slice(0, 3).map((ev) => chip(ev, d)),
        evs.length > 3 ? h('span', { class: 'mut cal-more' }, '+' + (evs.length - 3) + ' more') : null);
      grid.append(cell);
    }
    const side = h('aside', { class: 'cal-side ot-card' }, h('h2', { class: 'ot-h', style: { fontSize: '19px' } }, K.longDate(selected)));
    const list = eventsOn(selected);
    if (!list.length) side.append(h('p', { class: 'mut' }, 'Nothing planned.'));
    list.forEach((ev) => side.append(h('button', { type: 'button', class: 'cal-item', style: { '--c': ev.color }, onclick: () => editEvent(S.events.find((x) => x.id === ev.id), null, selected) },
      h('strong', null, ev.title), h('span', { class: 'mut' }, ev.allDay ? 'All day' : K.time12(ev.start) + (ev.end ? ' to ' + K.time12(ev.end) : '')),
      ev.where ? h('span', { class: 'mut' }, ev.where) : null)));
    side.append(h('button', { type: 'button', class: 'pill', style: { marginTop: '10px' }, onclick: () => editEvent(null, selected) }, '+ Add to this day'));
    main.append(h('div', { class: 'cal-wrap' }, grid, side));
  }

  // ----- agenda -----
  function agenda(main) {
    main.append(K.bar(h('h1', { class: 'ot-h', style: { margin: 0 } }, 'Next 60 days'), h('span', { class: 'grow' }),
      h('button', { type: 'button', class: 'pill primary', onclick: () => editEvent(null, K.isoDate()) }, '+ New event')));
    let any = false;
    for (let i = 0; i < 60; i++) {
      const d = K.addDays(K.isoDate(), i); const evs = eventsOn(d);
      if (!evs.length) continue; any = true;
      main.append(h('h3', null, i === 0 ? 'Today' : i === 1 ? 'Tomorrow' : K.longDate(d)));
      evs.forEach((ev) => main.append(h('button', { type: 'button', class: 'cal-item', style: { '--c': ev.color }, onclick: () => editEvent(S.events.find((x) => x.id === ev.id), null, d) },
        h('strong', null, ev.title), h('span', { class: 'mut' }, (ev.allDay ? 'All day' : K.time12(ev.start) + (ev.end ? ' to ' + K.time12(ev.end) : '')) + (ev.where ? ' · ' + ev.where : '')))));
    }
    if (!any) main.append(h('p', { class: 'ot-empty' }, 'Nothing in the next 60 days.'));
  }

  // Calendarley is its own private calendar: it never connects to, syncs with or imports from any outside calendar.

  // ----- booking page setup -----
  // Requests come back to Calendarley's own inbox, sealed so only this browser can open them. Nothing goes out by email.
  const b64 = (obj) => btoa(unescape(encodeURIComponent(JSON.stringify(obj)))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  const api = async (path, body) => {
    const r = await fetch('/api/' + path, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(j.error || 'The inbox did not answer');
    return j;
  };
  async function ensureInbox() {
    const B = S.booking;
    if (!B.inbox) { const keys = await Seal.newKeys(); B.inbox = { id: Seal.randomId(), key: Seal.randomId(32), pub: keys.pub, priv: keys.priv }; await store.saveNow(); }
    await api('inbox', { id: B.inbox.id, key: B.inbox.key });
    return B.inbox;
  }
  async function bookingLink() {
    const B = S.booking; const box = await ensureInbox();
    const busy = [];
    for (let i = 0; i <= B.days; i++) {
      const d = K.addDays(K.isoDate(), i);
      eventsOn(d).forEach((e) => busy.push(e.allDay || !e.start ? [d] : [d, e.start, e.end || e.start]));
    }
    const payload = { n: B.name, x: box.id, k: box.pub, i: B.intro, b: +B.buffer || 0, d: +B.days || 30, s: B.services.map((s) => [s.name, +s.mins]), h: B.hours, busy, made: K.isoDate() };
    return location.origin + '/book/#' + b64(payload);
  }
  function booking(main) {
    const B = S.booking;
    main.append(h('h1', { class: 'ot-h' }, 'Booking page'),
      h('p', { class: 'mut', style: { maxWidth: '680px' } }, 'Share a link where people pick an open time. Their request lands in your Requests tab, sealed so only you can read it. You accept or decline, and they see your answer on their booking page. The link carries your open hours and busy times, so make a fresh link after big changes.'));
    const days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
    const form = h('div', { class: 'ot-card' },
      K.field('Your name or your organization', K.input({ value: B.name, oninput: (e) => { B.name = e.target.value; store.save(); } })),
      K.field('A short welcome line', K.input({ value: B.intro, placeholder: 'Pick a time that works for you.', oninput: (e) => { B.intro = e.target.value; store.save(); } })),
      h('div', { class: 'ot-row' },
        K.field('Minutes between visits', K.input({ type: 'number', min: 0, value: B.buffer, oninput: (e) => { B.buffer = e.target.value; store.save(); } })),
        K.field('Days ahead people can book', K.input({ type: 'number', min: 1, max: 90, value: B.days, oninput: (e) => { B.days = Math.min(90, Math.max(1, +e.target.value || 30)); store.save(); } }))),
      h('h3', null, 'What people can book'),
      h('div', { id: 'svc' }),
      h('button', { type: 'button', class: 'pill', onclick: () => { B.services.push({ id: K.uid(), name: '', mins: 30 }); store.save(); drawSvc(); } }, '+ Add a type'),
      h('h3', null, 'Open hours'),
      h('div', { id: 'hrs' }));
    main.append(form);
    function drawSvc() {
      const box = K.clear(K.$('#svc', form));
      B.services.forEach((s, i) => box.append(h('div', { class: 'ot-bar' },
        K.input({ class: 'ot-in', style: { flex: '2' }, value: s.name, placeholder: 'Name, like Checkup', 'aria-label': 'Type name', oninput: (e) => { s.name = e.target.value; store.save(); } }),
        K.select([[15, '15 min'], [20, '20 min'], [30, '30 min'], [45, '45 min'], [60, '1 hour'], [90, '1.5 hours'], [120, '2 hours'], [180, '3 hours'], [240, '4 hours']], s.mins, { class: 'ot-in', style: { flex: '1' }, 'aria-label': 'Length', onchange: (e) => { s.mins = +e.target.value; store.save(); } }),
        B.services.length > 1 ? h('button', { type: 'button', class: 'pill danger', onclick: () => { B.services.splice(i, 1); store.save(); drawSvc(); } }, 'Remove') : null)));
    }
    function drawHrs() {
      const box = K.clear(K.$('#hrs', form));
      days.forEach((name, d) => {
        const on = !!(B.hours[d] && B.hours[d].length);
        const r = on ? B.hours[d][0] : ['09:00', '17:00'];
        box.append(h('div', { class: 'ot-bar' },
          h('label', { style: { minWidth: '130px', display: 'flex', gap: '8px', alignItems: 'center' } },
            h('input', { type: 'checkbox', checked: on, onchange: (e) => { if (e.target.checked) B.hours[d] = [r]; else delete B.hours[d]; store.save(); drawHrs(); } }), name),
          on ? K.input({ type: 'time', class: 'ot-in', style: { width: '130px' }, value: r[0], 'aria-label': name + ' opens', onchange: (e) => { B.hours[d][0][0] = e.target.value; store.save(); } }) : h('span', { class: 'mut' }, 'Closed'),
          on ? h('span', { class: 'mut' }, 'to') : null,
          on ? K.input({ type: 'time', class: 'ot-in', style: { width: '130px' }, value: r[1], 'aria-label': name + ' closes', onchange: (e) => { B.hours[d][0][1] = e.target.value; store.save(); } }) : null));
      });
    }
    drawSvc(); drawHrs();
    const out = h('div', { class: 'ot-card', style: { marginTop: '14px' } },
      h('h3', { style: { marginTop: 0 } }, 'Your link'),
      h('p', { class: 'mut' }, 'Make the link, then share it wherever people find you.'),
      h('div', { class: 'ot-bar' },
        h('button', { type: 'button', class: 'pill primary', onclick: async () => {
          let link; try { link = await bookingLink(); } catch (e) { K.toast(e.message); return; }
          const box = K.$('#lnk', out); box.value = link; box.hidden = false;
          navigator.clipboard && navigator.clipboard.writeText(link).then(() => K.toast('Link copied'), () => K.toast('Link ready'));
        } }, 'Make and copy link'),
        h('button', { type: 'button', class: 'pill', onclick: async () => { const w = window.open('', '_blank'); try { w.location = await bookingLink(); } catch (e) { w.close(); K.toast(e.message); } } }, 'Preview')),
      h('textarea', { id: 'lnk', class: 'ot-in', readonly: true, hidden: true, rows: 3, 'aria-label': 'Booking link' }));
    main.append(out);
    if (B.inbox) main.append(h('p', { class: 'mut', style: { marginTop: '14px' } }, 'Your inbox key lives only in this browser. Export your data to keep a copy; without it, sealed requests cannot be opened.'));
  }

  // ----- requests inbox -----
  let waiting = 0;
  async function loadRequests() {
    const B = S.booking; if (!B.inbox) return [];
    const j = await api('requests', { inbox: B.inbox.id, key: B.inbox.key });
    const list = [];
    for (const r of j.requests) { try { list.push({ ...r, body: await Seal.open(r.blob, B.inbox.priv) }); } catch { list.push({ ...r, body: null }); } }
    waiting = list.filter((r) => r.status === 'waiting' && r.body).length;
    return list;
  }
  function requests(main) {
    main.append(K.bar(h('h1', { class: 'ot-h', style: { margin: 0 } }, 'Requests'), h('span', { class: 'grow' }), h('button', { type: 'button', class: 'pill', onclick: render }, 'Check now')));
    if (!S.booking.inbox) { main.append(h('p', { class: 'ot-empty' }, 'Make a booking link on the Booking page first. Requests show up here.')); return; }
    const box = h('div', null, h('p', { class: 'mut' }, 'Opening your inbox...')); main.append(box);
    loadRequests().then((list) => {
      K.clear(box);
      const open = list.filter((r) => r.status === 'waiting');
      if (!open.length) box.append(h('p', { class: 'ot-empty' }, 'No waiting requests.'));
      open.forEach((r) => {
        const q = r.body;
        if (!q) { box.append(h('div', { class: 'ot-card cal-req' }, h('p', { class: 'mut' }, 'A request this browser cannot open (it was made for another copy of your calendar).'), h('button', { type: 'button', class: 'pill ghost', onclick: async () => { await api('remove', { inbox: S.booking.inbox.id, key: S.booking.inbox.key, id: r.id }); render(); } }, 'Remove'))); return; }
        const end = K.hhmm(K.mins(q.t) + q.m);
        const clash = eventsOn(q.d).some((e) => !e.allDay && e.start && e.start < end && (e.end || e.start) > q.t);
        const note = K.input({ class: 'ot-in', placeholder: 'Note for them (optional)', 'aria-label': 'Note for them' });
        box.append(h('div', { class: 'ot-card cal-req' },
          h('div', null, h('strong', null, q.s + ' with ' + q.n), h('div', null, K.longDate(q.d) + ', ' + K.time12(q.t) + ' to ' + K.time12(end)),
            q.c ? h('div', { class: 'mut' }, 'Reach them: ' + q.c) : null, q.note ? h('div', { class: 'mut' }, '"' + q.note + '"') : null,
            clash ? h('span', { class: 'tag warn' }, 'Overlaps something on your calendar') : null),
          note,
          h('div', { class: 'ot-bar', style: { margin: 0 } },
            h('button', { type: 'button', class: 'pill', onclick: async () => {
              try { await api('answer', { inbox: S.booking.inbox.id, key: S.booking.inbox.key, id: r.id, status: 'declined', note: note.value }); K.toast('Declined. They will see it.'); render(); } catch (e) { K.toast(e.message); }
            } }, 'Decline'),
            h('button', { type: 'button', class: 'pill primary', onclick: async () => {
              try {
                await api('answer', { inbox: S.booking.inbox.id, key: S.booking.inbox.key, id: r.id, status: 'confirmed', note: note.value });
                S.events.push({ id: K.uid(), title: q.s + ' with ' + q.n, date: q.d, start: q.t, end, allDay: false, color: COLORS[1][0], where: '', notes: [q.c, q.note].filter(Boolean).join('\n'), repeat: 'none', fromRequest: r.id });
                store.save(); K.toast('Accepted and added to your calendar'); render();
              } catch (e) { K.toast(e.message); }
            } }, 'Accept'))));
      });
      const done = list.filter((r) => r.status !== 'waiting' && r.body);
      if (done.length) box.append(h('h3', null, 'Answered'), K.table(['When', 'Who', 'What', 'Answer'], done.slice(0, 30).map((r) => [K.niceDate(r.body.d) + ', ' + K.time12(r.body.t), r.body.n, r.body.s,
        h('span', { class: 'tag ' + (r.status === 'confirmed' ? 'good' : 'bad') }, r.status === 'confirmed' ? 'Accepted' : 'Declined')])));
    }).catch((e) => { K.clear(box).append(h('p', { class: 'ot-empty' }, 'Could not reach your inbox: ' + e.message)); });
  }

  const shell = K.shell({ name: 'Calendarley', exportName: 'calendarley', store, tabs: [{ id: 'month', label: 'Month' }, { id: 'agenda', label: 'Agenda' }, { id: 'requests', label: 'Requests' }, { id: 'booking', label: 'Booking page' }],
    onTab: (id, main) => ({ month, agenda, requests, booking })[id](main) });
  // a gentle note on the month view when requests are waiting
  if (S.booking.inbox) loadRequests().then(() => { if (waiting && shell.current === 'month') { const m = K.$('#main'); m.prepend(h('div', { class: 'ot-card cal-banner' }, h('span', null, waiting + (waiting === 1 ? ' booking request is' : ' booking requests are') + ' waiting.'), h('button', { type: 'button', class: 'pill primary', onclick: () => shell.go('requests') }, 'See requests'))); } }).catch(() => {});
  function render() { shell.go(shell.current); }
})();
