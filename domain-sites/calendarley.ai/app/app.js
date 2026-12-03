// Calendarley: a calm calendar with booking pages. Data stays in this browser. Public domain.
(async function () {
  const { h } = K;
  const COLORS = [['#3b6fb6', 'Blue'], ['#1f7a3d', 'Green'], ['#b0452b', 'Rust'], ['#7a4fb3', 'Violet'], ['#9a6200', 'Amber'], ['#555', 'Gray']];
  const store = await K.store('calendarley', {
    events: [], // {id,title,date,start,end,allDay,color,notes,where,repeat:'none|daily|weekly|monthly'}
    booking: { name: '', email: '', intro: '', buffer: 10, days: 30, services: [{ id: 'a', name: 'Visit', mins: 30 }],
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
      h('button', { type: 'button', class: 'pill', onclick: exportIcs }, 'Save as calendar file'),
      h('button', { type: 'button', class: 'pill', onclick: importIcs }, 'Open calendar file'),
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

  // ----- calendar files (.ics) -----
  const icsEsc = (s) => String(s || '').replace(/\\/g, '\\\\').replace(/\n/g, '\\n').replace(/,/g, '\\,').replace(/;/g, '\\;');
  function icsEvent(ev) {
    const d = ev.date.replace(/-/g, '');
    const lines = ['BEGIN:VEVENT', 'UID:' + ev.id + '@calendarley', 'DTSTAMP:' + new Date().toISOString().replace(/[-:]/g, '').slice(0, 15) + 'Z', 'SUMMARY:' + icsEsc(ev.title)];
    if (ev.allDay || !ev.start) { lines.push('DTSTART;VALUE=DATE:' + d, 'DTEND;VALUE=DATE:' + K.addDays(ev.date, 1).replace(/-/g, '')); }
    else { lines.push('DTSTART:' + d + 'T' + ev.start.replace(':', '') + '00', 'DTEND:' + d + 'T' + (ev.end || ev.start).replace(':', '') + '00'); }
    const rr = { daily: 'FREQ=DAILY', weekdays: 'FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR', weekly: 'FREQ=WEEKLY', monthly: 'FREQ=MONTHLY', yearly: 'FREQ=YEARLY' }[ev.repeat];
    if (rr) lines.push('RRULE:' + rr + (ev.until ? ';UNTIL=' + ev.until.replace(/-/g, '') : ''));
    if (ev.where) lines.push('LOCATION:' + icsEsc(ev.where));
    if (ev.notes) lines.push('DESCRIPTION:' + icsEsc(ev.notes));
    lines.push('END:VEVENT');
    return lines.join('\r\n');
  }
  const icsWrap = (body) => 'BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//Calendarley//EN\r\n' + body + '\r\nEND:VCALENDAR\r\n';
  K.icsFor = (evs) => icsWrap(evs.map(icsEvent).join('\r\n'));
  function exportIcs() { K.download('calendarley-' + K.isoDate() + '.ics', K.icsFor(S.events), 'text/calendar'); }
  async function importIcs() {
    const f = await K.pickFile('.ics,text/calendar'); if (!f) return;
    const text = f.text.replace(/\r?\n[ \t]/g, '');
    const blocks = text.split('BEGIN:VEVENT').slice(1).map((b) => b.split('END:VEVENT')[0]);
    let n = 0;
    for (const b of blocks) {
      const get = (k) => { const m = b.match(new RegExp('^' + k + '(;[^:\\n]*)?:(.*)$', 'm')); return m ? m[2].trim() : ''; };
      const ds = get('DTSTART'); if (!ds) continue;
      const de = get('DTEND');
      const un = (s) => s.replace(/\\n/g, '\n').replace(/\\([,;\\])/g, '$1');
      const date = ds.slice(0, 4) + '-' + ds.slice(4, 6) + '-' + ds.slice(6, 8);
      const allDay = ds.length === 8;
      const t = (s) => s && s.length >= 13 ? s.slice(9, 11) + ':' + s.slice(11, 13) : '';
      const rr = get('RRULE');
      const repeat = /FREQ=DAILY/.test(rr) ? 'daily' : /BYDAY=MO,TU,WE,TH,FR/.test(rr) ? 'weekdays' : /FREQ=WEEKLY/.test(rr) ? 'weekly' : /FREQ=MONTHLY/.test(rr) ? 'monthly' : /FREQ=YEARLY/.test(rr) ? 'yearly' : 'none';
      const uid = get('UID') || K.uid();
      if (S.events.some((e) => e.importId === uid || e.id + '@calendarley' === uid)) continue;
      S.events.push({ id: K.uid(), importId: uid, title: un(get('SUMMARY')) || 'Event', date, allDay, start: allDay ? '' : t(ds), end: allDay ? '' : t(de), color: COLORS[0][0], where: un(get('LOCATION')), notes: un(get('DESCRIPTION')), repeat });
      n++;
    }
    store.save(); render(); K.toast(n + ' events added');
  }

  // ----- booking page setup -----
  const b64 = (obj) => btoa(unescape(encodeURIComponent(JSON.stringify(obj)))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  const unb64 = (s) => JSON.parse(decodeURIComponent(escape(atob(s.replace(/-/g, '+').replace(/_/g, '/')))));
  function bookingLink() {
    const B = S.booking;
    const busy = [];
    for (let i = 0; i <= B.days; i++) {
      const d = K.addDays(K.isoDate(), i);
      eventsOn(d).forEach((e) => busy.push(e.allDay || !e.start ? [d] : [d, e.start, e.end || e.start]));
    }
    const payload = { n: B.name, e: B.email, i: B.intro, b: +B.buffer || 0, d: +B.days || 30, s: B.services.map((s) => [s.name, +s.mins]), h: B.hours, busy, made: K.isoDate() };
    return location.origin + '/book/#' + b64(payload);
  }
  function booking(main) {
    const B = S.booking;
    main.append(h('h1', { class: 'ot-h' }, 'Booking page'),
      h('p', { class: 'mut', style: { maxWidth: '680px' } }, 'Share a link where people pick an open time. They send you a request, and you add it here with one click. The link carries your open hours and busy times, so make a fresh link after big changes.'));
    const days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
    const form = h('div', { class: 'ot-card' },
      h('div', { class: 'ot-row' },
        K.field('Your name or your organization', K.input({ value: B.name, oninput: (e) => { B.name = e.target.value; store.save(); } })),
        K.field('Email for requests', K.input({ type: 'email', value: B.email, oninput: (e) => { B.email = e.target.value; store.save(); } }))),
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
      h('p', { class: 'mut' }, 'Make the link, then copy it into an email, a text or your website.'),
      h('div', { class: 'ot-bar' },
        h('button', { type: 'button', class: 'pill primary', onclick: () => {
          if (!B.email) { K.toast('Add an email for requests first'); return; }
          const link = bookingLink(); const box = K.$('#lnk', out); box.value = link; box.hidden = false;
          navigator.clipboard && navigator.clipboard.writeText(link).then(() => K.toast('Link copied'), () => K.toast('Link ready'));
        } }, 'Make and copy link'),
        h('button', { type: 'button', class: 'pill', onclick: () => { if (!B.email) { K.toast('Add an email for requests first'); return; } window.open(bookingLink(), '_blank'); } }, 'Preview')),
      h('textarea', { id: 'lnk', class: 'ot-in', readonly: true, hidden: true, rows: 3, 'aria-label': 'Booking link' }));
    main.append(out);
    const req = h('div', { class: 'ot-card', style: { marginTop: '14px' } },
      h('h3', { style: { marginTop: 0 } }, 'Add a request'),
      h('p', { class: 'mut' }, 'When someone books, their email holds a request code. Paste it here.'),
      h('textarea', { class: 'ot-in', rows: 3, id: 'code', placeholder: 'Paste the request code', 'aria-label': 'Request code' }),
      h('div', { class: 'ot-bar', style: { marginTop: '10px' } }, h('button', { type: 'button', class: 'pill primary', onclick: () => {
        const raw = K.$('#code', req).value.trim().replace(/^.*?REQ-/s, '').split(/\s/)[0];
        let r; try { r = unb64(raw); } catch { K.toast('That code could not be read'); return; }
        if (!r || !r.d || !r.t) { K.toast('That code could not be read'); return; }
        const clash = eventsOn(r.d).some((e) => !e.allDay && e.start && e.start < K.hhmm(K.mins(r.t) + r.m) && (e.end || e.start) > r.t);
        const ev = { id: K.uid(), title: r.s + ' with ' + r.n, date: r.d, start: r.t, end: K.hhmm(K.mins(r.t) + r.m), allDay: false, color: COLORS[1][0], where: '', notes: [r.e, r.p, r.note].filter(Boolean).join('\n'), repeat: 'none' };
        S.events.push(ev); S.requests.unshift({ at: new Date().toISOString(), ...r }); store.save();
        K.$('#code', req).value = '';
        K.toast(clash ? 'Added. It overlaps something else that day.' : 'Added to your calendar');
        selected = r.d; view = r.d.slice(0, 7); render();
      } }, 'Add to calendar')));
    main.append(req);
    if (S.requests.length) main.append(h('h3', null, 'Recent requests'), K.table(['When', 'Who', 'What'], S.requests.slice(0, 20).map((r) => [K.niceDate(r.d) + ', ' + K.time12(r.t), r.n + (r.e ? ' (' + r.e + ')' : ''), r.s])));
  }

  const shell = K.shell({ name: 'Calendarley', exportName: 'calendarley', store, tabs: [{ id: 'month', label: 'Month' }, { id: 'agenda', label: 'Agenda' }, { id: 'booking', label: 'Booking page' }],
    onTab: (id, main) => ({ month, agenda, booking })[id](main) });
  function render() { shell.go(shell.current); }
})();
