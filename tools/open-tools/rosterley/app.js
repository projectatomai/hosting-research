// Rosterley: week planner, days off any time, time clock and timesheets. Data stays in this browser. Public domain.
(async function () {
  const { h } = K;
  const store = await K.store('rosterley', {
    people: [], // {id,name,role,max}
    shifts: [], // {id,personId|'',date,start,end,role,note}
    off: [], // {id,personId,date,note,at}
    punches: [], // {id,personId,in,out}
  });
  const S = store.data;
  let week = K.weekStart(K.isoDate());
  const person = (id) => S.people.find((p) => p.id === id);
  const len = (s) => { let m = K.mins(s.end) - K.mins(s.start); if (m <= 0) m += 1440; return m / 60; };
  const days = () => [0, 1, 2, 3, 4, 5, 6].map((i) => K.addDays(week, i));
  const hrs = (n) => (Math.round(n * 100) / 100).toLocaleString() + ' h';
  const isOff = (pid, date) => S.off.some((o) => o.personId === pid && o.date === date);
  const planned = (pid, wk = week) => S.shifts.filter((s) => s.personId === pid && s.date >= wk && s.date <= K.addDays(wk, 6)).reduce((a, s) => a + len(s), 0);

  function weekBar(main, title) {
    const label = K.niceDate(week) + ' to ' + K.niceDate(K.addDays(week, 6));
    main.append(K.bar(h('button', { type: 'button', class: 'pill', 'aria-label': 'Previous week', onclick: () => { week = K.addDays(week, -7); render(); } }, '‹'),
      h('h1', { class: 'ot-h', style: { margin: 0, textAlign: 'center', minWidth: '230px' } }, title + ': ' + label),
      h('button', { type: 'button', class: 'pill', 'aria-label': 'Next week', onclick: () => { week = K.addDays(week, 7); render(); } }, '›'),
      h('button', { type: 'button', class: 'pill ghost', onclick: () => { week = K.weekStart(K.isoDate()); render(); } }, 'This week')));
  }

  // ----- week planner -----
  function plan(main) {
    weekBar(main, 'Week');
    main.append(K.bar(h('span', { class: 'grow' }),
      h('button', { type: 'button', class: 'pill', onclick: copyLast }, 'Copy last week'),
      h('button', { type: 'button', class: 'pill primary', onclick: () => editShift(null, '', K.isoDate() >= week && K.isoDate() <= K.addDays(week, 6) ? K.isoDate() : week) }, '+ New shift')));
    if (!S.people.length) { main.append(h('p', { class: 'ot-empty' }, 'Add your team on the Team tab first.')); return; }
    const D = days();
    const t = h('table', { class: 'ot-table sh-grid' });
    t.append(h('thead', null, h('tr', null, h('th', null, 'Person'), D.map((d) => h('th', { class: d === K.isoDate() ? 'today' : null }, K.niceDate(d))), h('th', { class: 'r' }, 'Hours'))));
    const tb = h('tbody');
    const rows = [...S.people.map((p) => ({ id: p.id, name: p.name, role: p.role, max: +p.max || 39 })), { id: '', name: 'Open shifts', role: 'Anyone can take these' }];
    rows.forEach((r) => {
      const tr = h('tr', null, h('th', { scope: 'row' }, h('strong', null, r.name), h('br'), h('span', { class: 'mut' }, r.role || '')));
      D.forEach((d) => {
        const cell = h('td', { class: 'sh-cell' + (r.id && isOff(r.id, d) ? ' off' : '') });
        if (r.id && isOff(r.id, d)) cell.append(h('span', { class: 'tag' }, 'Day off'));
        S.shifts.filter((s) => s.personId === r.id && s.date === d).sort((a, b) => a.start.localeCompare(b.start)).forEach((s) =>
          cell.append(h('button', { type: 'button', class: 'sh-shift' + (r.id ? '' : ' open'), onclick: () => editShift(s) }, K.time12(s.start) + ' to ' + K.time12(s.end), s.role ? h('span', null, s.role) : null)));
        cell.append(h('button', { type: 'button', class: 'sh-add', 'aria-label': 'Add shift for ' + r.name + ' on ' + K.niceDate(d), onclick: () => editShift(null, r.id, d) }, '+'));
        tr.append(cell);
      });
      if (r.id) { const p = planned(r.id); tr.append(h('td', { class: 'r' }, hrs(p), p > r.max ? h('div', null, h('span', { class: 'tag bad' }, 'Over ' + r.max)) : null)); }
      else tr.append(h('td'));
      tb.append(tr);
    });
    t.append(tb);
    main.append(h('div', { class: 'ot-tablewrap' }, t));
  }
  function editShift(s, personId, date) {
    const isNew = !s;
    s = s ? { ...s } : { id: K.uid(), personId: personId || '', date, start: '09:00', end: '15:00', role: personId ? (person(personId) || {}).role || '' : '', note: '' };
    const f = h('div', null,
      K.field('Who', K.select([['', 'Open shift (anyone can take it)'], ...S.people.map((p) => [p.id, p.name])], s.personId, { name: 'personId' })),
      h('div', { class: 'ot-row' }, K.field('Day', K.input({ type: 'date', name: 'date', value: s.date })), K.field('Starts', K.input({ type: 'time', name: 'start', value: s.start })), K.field('Ends', K.input({ type: 'time', name: 'end', value: s.end }))),
      K.field('Role or station', K.input({ name: 'role', value: s.role, placeholder: 'Counter, kitchen, crew' })),
      K.field('Note', K.input({ name: 'note', value: s.note })));
    const btns = [{ label: 'Cancel' }];
    if (!isNew) btns.push({ label: 'Delete', danger: true, onclick: () => { S.shifts = S.shifts.filter((x) => x.id !== s.id); store.save(); render(); } });
    btns.push({ label: 'Save', primary: true, onclick: () => {
      const v = K.read(f);
      if (v.personId && isOff(v.personId, v.date)) { K.toast(person(v.personId).name + ' has that day off'); return false; }
      Object.assign(s, v);
      const i = S.shifts.findIndex((x) => x.id === s.id); if (i >= 0) S.shifts[i] = s; else S.shifts.push(s);
      store.save(); render();
      if (s.personId) { const p = person(s.personId); const tot = planned(s.personId, K.weekStart(s.date)); if (tot > (+p.max || 39)) K.toast(p.name + ' is at ' + hrs(tot) + ' this week'); else K.toast('Saved'); } else K.toast('Saved');
    } });
    K.dialog(isNew ? 'New shift' : 'Edit shift', f, btns);
  }
  function copyLast() {
    const from = K.addDays(week, -7);
    const src = S.shifts.filter((s) => s.date >= from && s.date <= K.addDays(from, 6));
    if (!src.length) { K.toast('Last week has no shifts'); return; }
    let n = 0, opened = 0;
    src.forEach((s) => {
      const date = K.addDays(s.date, 7);
      if (S.shifts.some((x) => x.personId === s.personId && x.date === date && x.start === s.start)) return;
      const off = s.personId && isOff(s.personId, date);
      S.shifts.push({ ...s, id: K.uid(), date, personId: off ? '' : s.personId }); n++; if (off) opened++;
    });
    store.save(); render(); K.toast(n + ' shifts copied' + (opened ? ', ' + opened + ' opened for days off' : ''));
  }

  // ----- days off -----
  function daysoff(main) {
    main.append(h('h1', { class: 'ot-h' }, 'Days off'), h('p', { class: 'mut', style: { maxWidth: '680px' } }, 'Anyone can take a day off whenever they need it. No approval step. If they had a shift that day, it becomes an open shift for someone else to take.'));
    const f = h('div', { class: 'ot-card', style: { maxWidth: '620px', marginBottom: '16px' } },
      h('div', { class: 'ot-row' }, K.field('Who', K.select(S.people.map((p) => [p.id, p.name]), '', { name: 'personId' })), K.field('Day', K.input({ type: 'date', name: 'date', value: K.isoDate() }))),
      K.field('Note (optional)', K.input({ name: 'note' })),
      h('button', { type: 'button', class: 'pill primary', disabled: !S.people.length, onclick: () => {
        const v = K.read(f); if (!v.personId || !v.date) return;
        if (isOff(v.personId, v.date)) { K.toast('Already marked'); return; }
        S.off.push({ id: K.uid(), ...v, at: new Date().toISOString() });
        let opened = 0; S.shifts.forEach((s) => { if (s.personId === v.personId && s.date === v.date) { s.personId = ''; s.note = (s.note ? s.note + '. ' : '') + 'Opened for ' + person(v.personId).name + "'s day off"; opened++; } });
        store.save(); render(); K.toast(opened ? 'Day off saved. ' + opened + ' shift opened up.' : 'Day off saved');
      } }, 'Take the day off'));
    main.append(f);
    const list = S.off.filter((o) => o.date >= K.addDays(K.isoDate(), -30)).sort((a, b) => a.date.localeCompare(b.date));
    main.append(K.table(['Day', 'Who', 'Note', ''], list.map((o) => [K.longDate(o.date), (person(o.personId) || { name: '?' }).name, o.note || '',
      h('button', { type: 'button', class: 'pill ghost', onclick: () => { S.off = S.off.filter((x) => x.id !== o.id); store.save(); render(); K.toast('Removed. Open shifts stay open.'); } }, 'Remove')]), { empty: 'No days off in the last 30 days or ahead.' }));
  }

  // ----- time clock -----
  function clock(main) {
    const open = (pid) => S.punches.find((p) => p.personId === pid && !p.out);
    main.append(h('h1', { class: 'ot-h' }, 'Time clock'), h('p', { class: 'mut' }, new Date().toLocaleString([], { weekday: 'long', hour: 'numeric', minute: '2-digit' }) + '. Tap your name to clock in or out.'));
    if (!S.people.length) { main.append(h('p', { class: 'ot-empty' }, 'Add your team on the Team tab first.')); return; }
    main.append(h('div', { class: 'sh-clock' }, S.people.map((p) => {
      const o = open(p.id);
      return h('button', { type: 'button', class: 'sh-punch' + (o ? ' in' : ''), onclick: () => {
        const now = new Date().toISOString();
        if (o) { o.out = now; K.toast(p.name + ' clocked out after ' + hrs((new Date(o.out) - new Date(o.in)) / 36e5)); }
        else { S.punches.push({ id: K.uid(), personId: p.id, in: now, out: '' }); K.toast(p.name + ' clocked in'); }
        store.save(); render();
      } }, h('strong', null, p.name), h('span', null, o ? 'In since ' + new Date(o.in).toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }) + ' · tap to clock out' : 'Tap to clock in'));
    })));
  }

  // ----- timesheet -----
  function timesheet(main) {
    weekBar(main, 'Hours');
    const D = days();
    const dayHours = (pid, d) => S.punches.filter((p) => p.personId === pid && p.in.slice(0, 10) === d && p.out).reduce((a, p) => a + (new Date(p.out) - new Date(p.in)) / 36e5, 0);
    const rows = S.people.map((p) => { const per = D.map((d) => dayHours(p.id, d)); return { p, per, tot: per.reduce((a, b) => a + b, 0) }; });
    main.append(K.bar(h('span', { class: 'grow' }),
      h('button', { type: 'button', class: 'pill', onclick: () => editPunch() }, '+ Fix or add hours'),
      h('button', { type: 'button', class: 'pill primary', onclick: () => K.download('timesheet-' + week + '.csv', K.csv([['name', ...D, 'total hours'], ...rows.map((r) => [r.p.name, ...r.per.map((x) => x.toFixed(2)), r.tot.toFixed(2)])]), 'text/csv') }, 'Save timesheet for pay')));
    main.append(K.table(['Person', ...D.map(K.niceDate), 'Total'], rows.map((r) => [r.p.name, ...r.per.map((x) => (x ? hrs(x) : '')),
      h('span', null, hrs(r.tot), r.tot > (+r.p.max || 39) ? h('span', { class: 'tag bad', style: { marginLeft: '6px' } }, 'Over') : null)]), { right: [1, 2, 3, 4, 5, 6, 7, 8], empty: 'Add your team on the Team tab first.' }));
    const recent = S.punches.filter((p) => p.in.slice(0, 10) >= week && p.in.slice(0, 10) <= K.addDays(week, 6)).sort((a, b) => b.in.localeCompare(a.in));
    if (recent.length) main.append(h('h3', null, 'Clock records this week'), K.table(['Who', 'In', 'Out', 'Hours'], recent.map((p) => [(person(p.personId) || { name: '?' }).name,
      new Date(p.in).toLocaleString([], { weekday: 'short', hour: 'numeric', minute: '2-digit' }), p.out ? new Date(p.out).toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }) : h('span', { class: 'tag acc' }, 'Still in'),
      p.out ? hrs((new Date(p.out) - new Date(p.in)) / 36e5) : '']), { right: [3], onRow: (i) => editPunch(recent[i]) }));
  }
  function editPunch(pu) {
    const isNew = !pu;
    const local = (iso) => { if (!iso) return ''; const d = new Date(iso); return K.isoDate(d) + 'T' + K.pad(d.getHours()) + ':' + K.pad(d.getMinutes()); };
    pu = pu ? { ...pu } : { id: K.uid(), personId: (S.people[0] || {}).id, in: '', out: '' };
    const f = h('div', null, K.field('Who', K.select(S.people.map((p) => [p.id, p.name]), pu.personId, { name: 'personId' })),
      h('div', { class: 'ot-row' }, K.field('Clocked in', K.input({ type: 'datetime-local', name: 'in', value: local(pu.in) })), K.field('Clocked out', K.input({ type: 'datetime-local', name: 'out', value: local(pu.out) }))));
    const btns = [{ label: 'Cancel' }];
    if (!isNew) btns.push({ label: 'Delete', danger: true, onclick: () => { S.punches = S.punches.filter((x) => x.id !== pu.id); store.save(); render(); } });
    btns.push({ label: 'Save', primary: true, onclick: () => {
      const v = K.read(f); if (!v.in) { K.toast('Add a clock-in time'); return false; }
      const i0 = new Date(v.in).toISOString(), o0 = v.out ? new Date(v.out).toISOString() : '';
      if (o0 && o0 <= i0) { K.toast('Clock out must be after clock in'); return false; }
      Object.assign(pu, { personId: v.personId, in: i0, out: o0 });
      const i = S.punches.findIndex((x) => x.id === pu.id); if (i >= 0) S.punches[i] = pu; else S.punches.push(pu);
      store.save(); render(); K.toast('Saved');
    } });
    K.dialog(isNew ? 'Add hours' : 'Fix hours', f, btns);
  }

  // ----- team -----
  function team(main) {
    main.append(K.bar(h('h1', { class: 'ot-h', style: { margin: 0 } }, 'Team'), h('span', { class: 'grow' }), h('button', { type: 'button', class: 'pill primary', onclick: () => editPerson() }, '+ Add a person')));
    main.append(K.table(['Name', 'Role', 'Most hours a week', 'Planned this week'], S.people.map((p) => [p.name, p.role || '', String(+p.max || 39), hrs(planned(p.id, K.weekStart(K.isoDate())))]),
      { right: [2, 3], onRow: (i) => editPerson(S.people[i]), empty: 'No one yet. Add the people on your team.' }));
  }
  function editPerson(p) {
    const isNew = !p; p = p ? { ...p } : { id: K.uid(), name: '', role: '', max: 39 };
    const f = h('div', null, K.field('Name', K.input({ name: 'name', value: p.name })), K.field('Role', K.input({ name: 'role', value: p.role })),
      K.field('Most hours a week', K.input({ type: 'number', name: 'max', min: 1, max: 39, value: p.max }), 'Part-time means up to 39 hours a week.'));
    const btns = [{ label: 'Cancel' }];
    if (!isNew) btns.push({ label: 'Remove', danger: true, onclick: async () => {
      if (!(await K.confirm('Remove ' + p.name + '?', 'Their future shifts become open shifts. Past hours stay on record.', 'Remove'))) return false;
      S.people = S.people.filter((x) => x.id !== p.id); S.shifts.forEach((s) => { if (s.personId === p.id && s.date >= K.isoDate()) s.personId = ''; }); store.save(); render();
    } });
    btns.push({ label: 'Save', primary: true, onclick: () => {
      const v = K.read(f); if (!v.name.trim()) { K.toast('Add a name'); return false; }
      Object.assign(p, v, { name: v.name.trim(), max: Math.min(39, Math.max(1, +v.max || 39)) });
      const i = S.people.findIndex((x) => x.id === p.id); if (i >= 0) S.people[i] = p; else S.people.push(p);
      store.save(); render(); K.toast('Saved');
    } });
    K.dialog(isNew ? 'Add a person' : 'Edit ' + p.name, f, btns);
  }

  const shell = K.shell({ name: 'Rosterley', exportName: 'rosterley', store, tabs: [{ id: 'plan', label: 'Week' }, { id: 'clock', label: 'Time clock' }, { id: 'daysoff', label: 'Days off' }, { id: 'timesheet', label: 'Hours' }, { id: 'team', label: 'Team' }],
    onTab: (id, main) => ({ plan, clock, daysoff, timesheet, team })[id](main) });
  function render() { shell.go(shell.current); }
})();
