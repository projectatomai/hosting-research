// Tillwell Work Orders: estimates, job board, photos, sign-off and bills for crews. Data stays in this browser. Public domain.
(async function () {
  const { h } = K;
  const STATUS = ['Estimate', 'Scheduled', 'In progress', 'Done', 'Paid'];
  const TAG = { Estimate: 'acc', Scheduled: '', 'In progress': 'warn', Done: 'good', Paid: 'good' };
  const store = await K.store('work-orders', { org: '', phone: '', taxRate: 0, crews: ['Crew 1'], next: 1001, people: [], jobs: [] });
  const S = store.data;
  let openJob = null;
  const person = (id) => S.people.find((p) => p.id === id) || { name: 'No one yet' };
  const sums = (j) => {
    const labor = j.lines.filter((l) => l.kind === 'labor').reduce((a, l) => a + l.qty * l.price, 0);
    const mat = j.lines.filter((l) => l.kind !== 'labor').reduce((a, l) => a + l.qty * l.price, 0);
    const tax = K.round2(mat * (+j.taxRate || 0) / 100);
    return { labor: K.round2(labor), mat: K.round2(mat), tax, total: K.round2(labor + mat + tax) };
  };

  // ----- board -----
  function board(main) {
    if (openJob) return job(main);
    main.append(K.bar(h('h1', { class: 'ot-h', style: { margin: 0 } }, 'Jobs'), h('span', { class: 'grow' }), h('button', { type: 'button', class: 'pill primary', onclick: newJob }, '+ New estimate')));
    const cols = h('div', { class: 'cw-board' });
    STATUS.forEach((st) => {
      const list = S.jobs.filter((j) => j.status === st).sort((a, b) => (a.date || '9999').localeCompare(b.date || '9999'));
      cols.append(h('section', { class: 'cw-col', 'aria-label': st }, h('h2', null, st, h('span', { class: 'mut' }, ' ' + list.length)),
        list.map((j) => h('button', { type: 'button', class: 'cw-card', onclick: () => { openJob = j.id; render(); } },
          h('strong', null, j.title || 'Job ' + j.num), h('span', null, person(j.customerId).name),
          h('span', { class: 'mut' }, (j.date ? K.niceDate(j.date) + (j.start ? ' ' + K.time12(j.start) : '') + ' · ' : '') + K.money(sums(j).total))))));
    });
    main.append(cols);
  }
  function newJob() {
    if (!S.people.length) return editPerson(null, (p) => newJob());
    const f = h('div', null, K.field('For', K.select([...S.people.map((p) => [p.id, p.name]), ['__new', '+ Someone new']], S.people[S.people.length - 1].id, { name: 'customerId' })),
      K.field('What is the job?', K.input({ name: 'title', placeholder: 'Replace back porch boards' })));
    K.dialog('New estimate', f, [{ label: 'Cancel' }, { label: 'Start', primary: true, onclick: () => {
      const v = K.read(f);
      if (v.customerId === '__new') { setTimeout(() => editPerson(null, () => newJob()), 50); return; }
      const p = person(v.customerId);
      const j = { id: K.uid(), num: S.next++, customerId: v.customerId, title: v.title.trim() || 'New job', address: p.address || '', status: 'Estimate', date: '', start: '', crew: S.crews[0] || '', lines: [], taxRate: +S.taxRate || 0, notes: '', photos: [], signature: null, created: new Date().toISOString() };
      S.jobs.push(j); store.save(); openJob = j.id; shell.go('board');
    } }]);
  }

  // ----- one job -----
  function job(main) {
    const j = S.jobs.find((x) => x.id === openJob); if (!j) { openJob = null; return board(main); }
    const save = () => store.save();
    main.append(K.bar(h('button', { type: 'button', class: 'pill', onclick: () => { openJob = null; render(); } }, '‹ All jobs'), h('span', { class: 'grow' }),
      h('button', { type: 'button', class: 'pill', onclick: () => paper(j, j.status === 'Estimate' ? 'Estimate' : 'Bill') }, j.status === 'Estimate' ? 'Show estimate' : 'Show bill'),
      h('button', { type: 'button', class: 'pill danger', onclick: async () => { if (!(await K.confirm('Delete this job?', 'Its photos and signature go with it.'))) return; S.jobs = S.jobs.filter((x) => x.id !== j.id); openJob = null; save(); render(); } }, 'Delete')));
    main.append(h('h1', { class: 'ot-h' }, j.title, h('span', { class: 'mut', style: { fontWeight: 400 } }, ' · Job ' + j.num)));
    main.append(h('div', { class: 'ot-bar cw-steps' }, STATUS.map((st) => h('button', { type: 'button', class: 'pill' + (st === j.status ? ' primary' : ''), onclick: () => {
      if (st === 'Paid' && j.status !== 'Paid') return markPaid(j);
      j.status = st; save(); render();
    } }, st))));
    const info = h('div', { class: 'ot-card' },
      h('div', { class: 'ot-row' },
        K.field('For', K.select(S.people.map((p) => [p.id, p.name]), j.customerId, { onchange: (e) => { j.customerId = e.target.value; save(); } })),
        K.field('Job name', K.input({ value: j.title, onchange: (e) => { j.title = e.target.value; save(); render(); } }))),
      K.field('Address', K.input({ value: j.address, onchange: (e) => { j.address = e.target.value; save(); } })),
      h('div', { class: 'ot-row' },
        K.field('Day', K.input({ type: 'date', value: j.date, onchange: (e) => { j.date = e.target.value; if (j.date && j.status === 'Estimate') j.status = 'Scheduled'; save(); render(); } })),
        K.field('Start', K.input({ type: 'time', value: j.start, onchange: (e) => { j.start = e.target.value; save(); } })),
        K.field('Crew', K.select(S.crews, j.crew, { onchange: (e) => { j.crew = e.target.value; save(); } }))),
      K.field('Notes for the crew', h('textarea', { onchange: (e) => { j.notes = e.target.value; save(); } }, j.notes)));
    main.append(info);
    // lines
    main.append(h('h3', null, 'Labor and materials'));
    const linesBox = h('div', { class: 'ot-card' });
    main.append(linesBox);
    function drawLines() {
      K.clear(linesBox);
      const tot = h('div', { class: 'cw-tot' });
      const upd = () => {
        K.clear(tot); const t = sums(j);
        tot.append(h('span', null, 'Labor ' + K.money(t.labor)), h('span', null, 'Materials ' + K.money(t.mat)), t.tax ? h('span', null, 'Tax ' + K.money(t.tax)) : null, h('strong', null, 'Total ' + K.money(t.total)));
        save();
      };
      j.lines.forEach((l, i) => {
        const amt = h('strong', { class: 'r' }, K.money(l.qty * l.price));
        const set = (k, v) => { l[k] = v; amt.textContent = K.money(l.qty * l.price); upd(); };
        linesBox.append(h('div', { class: 'cw-line' },
          K.input({ class: 'ot-in', value: l.desc, placeholder: 'What', 'aria-label': 'What', oninput: (e) => { l.desc = e.target.value; save(); } }),
          K.select([['labor', 'Labor'], ['material', 'Material']], l.kind, { class: 'ot-in', 'aria-label': 'Kind', onchange: (e) => set('kind', e.target.value) }),
          K.input({ class: 'ot-in', value: l.qty, inputmode: 'decimal', 'aria-label': 'Hours or amount', title: 'Hours or how many', oninput: (e) => set('qty', K.num(e.target.value)) }),
          K.input({ class: 'ot-in', value: l.price, inputmode: 'decimal', 'aria-label': 'Price each', oninput: (e) => set('price', K.num(e.target.value)) }),
          amt,
          h('button', { type: 'button', class: 'pill ghost', 'aria-label': 'Remove line', onclick: () => { j.lines.splice(i, 1); save(); drawLines(); } }, '×')));
      });
      linesBox.append(h('div', { class: 'ot-bar', style: { marginTop: '8px' } },
        h('button', { type: 'button', class: 'pill', onclick: () => { j.lines.push({ desc: '', kind: 'labor', qty: 1, price: 0 }); save(); drawLines(); linesBox.querySelectorAll('.cw-line input')[(j.lines.length - 1) * 3].focus(); } }, '+ Labor'),
        h('button', { type: 'button', class: 'pill', onclick: () => { j.lines.push({ desc: '', kind: 'material', qty: 1, price: 0 }); save(); drawLines(); linesBox.querySelectorAll('.cw-line input')[(j.lines.length - 1) * 3].focus(); } }, '+ Material'),
        h('span', { class: 'grow' }), h('label', { class: 'mut', style: { display: 'flex', gap: '6px', alignItems: 'center' } }, 'Tax on materials %',
          K.input({ class: 'ot-in', style: { width: '80px' }, value: j.taxRate, inputmode: 'decimal', oninput: (e) => { j.taxRate = K.num(e.target.value); upd(); } }))));
      linesBox.append(tot); upd();
    }
    drawLines();
    // photos
    main.append(h('h3', null, 'Photos'));
    const ph = h('div', { class: 'cw-photos' });
    j.photos.forEach((p) => ph.append(h('figure', null, h('img', { src: p.data, alt: p.label + ' photo' }), h('figcaption', null, p.label + ' · ' + new Date(p.at).toLocaleDateString(),
      h('button', { type: 'button', class: 'pill ghost', 'aria-label': 'Remove photo', onclick: () => { j.photos = j.photos.filter((x) => x.id !== p.id); save(); render(); } }, '×')))));
    ['Before', 'During', 'After'].forEach((label) => {
      const inp = h('input', { type: 'file', accept: 'image/*', capture: 'environment', multiple: true, style: { display: 'none' }, onchange: async (e) => {
        for (const file of e.target.files) { const data = await K.photo(file); if (data) j.photos.push({ id: K.uid(), data, label, at: new Date().toISOString() }); }
        save(); render();
      } });
      ph.append(h('label', { class: 'cw-addphoto' }, inp, '+ ' + label));
    });
    main.append(ph);
    // signature
    main.append(h('h3', null, 'Sign-off'));
    if (j.signature) main.append(h('div', { class: 'ot-card' }, h('img', { src: j.signature.data, alt: 'Signature', class: 'cw-sigimg' }),
      h('p', { class: 'mut' }, 'Signed by ' + j.signature.name + ', ' + new Date(j.signature.at).toLocaleString()),
      h('button', { type: 'button', class: 'pill ghost', onclick: () => { j.signature = null; save(); render(); } }, 'Clear signature')));
    else main.append(h('button', { type: 'button', class: 'pill primary', onclick: () => sign(j) }, 'Get a signature'));
  }
  function sign(j) {
    const c = h('canvas', { class: 'cw-sig', width: 520, height: 180, 'aria-label': 'Sign here with a finger or mouse' });
    const ctx = c.getContext('2d'); let draw = false, inked = false;
    ctx.lineWidth = 2.5; ctx.lineCap = 'round'; ctx.strokeStyle = '#111';
    const pt = (e) => { const r = c.getBoundingClientRect(); return [(e.clientX - r.left) * c.width / r.width, (e.clientY - r.top) * c.height / r.height]; };
    c.addEventListener('pointerdown', (e) => { draw = true; c.setPointerCapture(e.pointerId); ctx.beginPath(); ctx.moveTo(...pt(e)); });
    c.addEventListener('pointermove', (e) => { if (!draw) return; ctx.lineTo(...pt(e)); ctx.stroke(); inked = true; });
    c.addEventListener('pointerup', () => { draw = false; });
    const name = K.input({ value: person(j.customerId).name });
    const f = h('div', null, h('p', null, 'I agree the work on ' + j.title + ' is ' + (j.status === 'Estimate' ? 'OK to start' : 'done') + '. Total ' + K.money(sums(j).total) + '.'), c, K.field('Name', name));
    K.dialog('Sign here', f, [{ label: 'Cancel' }, { label: 'Clear', onclick: () => { ctx.clearRect(0, 0, c.width, c.height); inked = false; return false; } },
      { label: 'Save signature', primary: true, onclick: () => { if (!inked) { K.toast('Sign in the box first'); return false; } j.signature = { data: c.toDataURL('image/png'), name: name.value, at: new Date().toISOString() }; store.save(); render(); } }]);
  }
  function markPaid(j) {
    const f = h('div', null, h('p', null, 'Total ' + K.money(sums(j).total)), K.field('Paid by', K.select(['Card', 'Cash', 'Bitcoin', 'Gold', 'Check', 'Bank transfer'], 'Card', { name: 'method' })));
    K.dialog('Mark paid', f, [{ label: 'Cancel' }, { label: 'Paid', primary: true, onclick: () => { j.status = 'Paid'; j.paidAt = new Date().toISOString(); j.method = K.read(f).method; store.save(); render(); K.toast('Marked paid'); } }]);
  }
  function paper(j, kind) {
    const p = person(j.customerId); const t = sums(j);
    const doc = h('div', { class: 'cw-paper' },
      h('div', { class: 'cw-ph' }, h('div', null, h('h2', null, S.org || 'Our crew'), S.phone ? h('div', null, S.phone) : null),
        h('div', { class: 'r' }, h('h2', null, kind + ' ' + j.num), h('div', null, new Date().toLocaleDateString()))),
      h('p', null, h('strong', null, p.name), h('br'), j.address || p.address || ''),
      h('p', null, h('strong', null, j.title), j.date ? ' · ' + K.longDate(j.date) : ''),
      K.table(['What', 'Kind', 'Qty', 'Each', 'Amount'], j.lines.map((l) => [l.desc, l.kind === 'labor' ? 'Labor' : 'Material', String(l.qty), K.money(l.price), K.money(l.qty * l.price)]), { right: [2, 3, 4], empty: 'No lines yet.' }),
      h('div', { class: 'cw-tot' }, h('span', null, 'Labor ' + K.money(t.labor)), h('span', null, 'Materials ' + K.money(t.mat)), t.tax ? h('span', null, 'Tax ' + K.money(t.tax)) : null, h('strong', null, 'Total ' + K.money(t.total))),
      j.status === 'Paid' ? h('p', null, h('span', { class: 'tag good' }, 'Paid' + (j.method ? ' by ' + j.method : '') + (j.paidAt ? ', ' + new Date(j.paidAt).toLocaleDateString() : ''))) : null,
      j.signature ? h('div', null, h('img', { src: j.signature.data, alt: 'Signature', class: 'cw-sigimg' }), h('p', { class: 'mut' }, 'Signed by ' + j.signature.name)) : null);
    const d = K.dialog(kind, doc, [{ label: 'Print', onclick: () => { document.body.classList.add('cw-printing'); window.print(); document.body.classList.remove('cw-printing'); return false; } }, { label: 'Close', primary: true }]);
    d.classList.add('cw-paperdlg');
  }

  // ----- schedule -----
  function schedule(main) {
    main.append(h('h1', { class: 'ot-h' }, 'Next two weeks'));
    let any = false;
    for (let i = 0; i < 14; i++) {
      const d = K.addDays(K.isoDate(), i);
      const list = S.jobs.filter((j) => j.date === d && j.status !== 'Paid').sort((a, b) => (a.crew || '').localeCompare(b.crew || '') || (a.start || '').localeCompare(b.start || ''));
      if (!list.length) continue; any = true;
      main.append(h('h3', null, i === 0 ? 'Today' : i === 1 ? 'Tomorrow' : K.longDate(d)),
        K.table(['Crew', 'Time', 'Job', 'For', 'Where', 'Status'], list.map((j) => [j.crew || '', K.time12(j.start), j.title, person(j.customerId).name, j.address || '', h('span', { class: 'tag ' + TAG[j.status] }, j.status)]),
          { onRow: (r) => { openJob = list[r].id; shell.go('board'); } }));
    }
    if (!any) main.append(h('p', { class: 'ot-empty' }, 'No jobs on the schedule in the next two weeks.'));
  }

  // ----- people -----
  function people(main) {
    main.append(K.bar(h('h1', { class: 'ot-h', style: { margin: 0 } }, 'People we serve'), h('span', { class: 'grow' }), h('button', { type: 'button', class: 'pill primary', onclick: () => editPerson() }, '+ Add someone')));
    main.append(K.table(['Name', 'Phone', 'Email', 'Address', 'Jobs'], S.people.map((p) => [p.name, p.phone || '', p.email || '', p.address || '', String(S.jobs.filter((j) => j.customerId === p.id).length)]),
      { right: [4], onRow: (i) => editPerson(S.people[i]), empty: 'No one yet.' }));
  }
  function editPerson(p, after) {
    const isNew = !p; p = p ? { ...p } : { id: K.uid(), name: '', phone: '', email: '', address: '' };
    const f = h('div', null, K.field('Name', K.input({ name: 'name', value: p.name })),
      h('div', { class: 'ot-row' }, K.field('Phone', K.input({ name: 'phone', type: 'tel', value: p.phone })), K.field('Email', K.input({ name: 'email', type: 'email', value: p.email }))),
      K.field('Address', K.input({ name: 'address', value: p.address })));
    K.dialog(isNew ? 'Add someone' : 'Edit ' + p.name, f, [{ label: 'Cancel' }, { label: 'Save', primary: true, onclick: () => {
      const v = K.read(f); if (!v.name.trim()) { K.toast('Add a name'); return false; }
      Object.assign(p, v, { name: v.name.trim() });
      const i = S.people.findIndex((x) => x.id === p.id); if (i >= 0) S.people[i] = p; else S.people.push(p);
      store.save(); if (after) setTimeout(() => after(p), 50); else render();
    } }]);
  }

  // ----- settings -----
  function settings(main) {
    main.append(h('h1', { class: 'ot-h' }, 'Settings'), h('div', { class: 'ot-card', style: { maxWidth: '620px' } },
      K.field('Organization name (shows on estimates and bills)', K.input({ value: S.org, oninput: (e) => { S.org = e.target.value; store.save(); } })),
      K.field('Phone', K.input({ value: S.phone, oninput: (e) => { S.phone = e.target.value; store.save(); } })),
      K.field('Tax on materials, percent', K.input({ value: S.taxRate, inputmode: 'decimal', oninput: (e) => { S.taxRate = K.num(e.target.value); store.save(); } })),
      K.field('Crews, one per line', h('textarea', { oninput: (e) => { S.crews = e.target.value.split('\n').map((x) => x.trim()).filter(Boolean); store.save(); } }, S.crews.join('\n')))));
  }

  const shell = K.shell({ name: 'Tillwell Work Orders', exportName: 'tillwell-work-orders', store, tabs: [{ id: 'board', label: 'Jobs' }, { id: 'schedule', label: 'Schedule' }, { id: 'people', label: 'People' }, { id: 'settings', label: 'Settings' }],
    onTab: (id, main) => { if (id !== 'board') openJob = null; ({ board, schedule, people, settings })[id](main); } });
  function render() { shell.go(shell.current); }
})();
