// Tillwell Books: simple double-entry books for many organizations. Data stays in this browser. Public domain.
(async function () {
  const { h } = K;
  const TYPES = [['asset', 'What we own'], ['liability', 'What we owe'], ['equity', 'Owner money'], ['income', 'Money in'], ['expense', 'Money out']];
  const START = [['Bank', 'asset'], ['Cash', 'asset'], ['Money owed to us', 'asset'], ['Equipment', 'asset'], ['Credit card', 'liability'], ['Loans', 'liability'], ['Taxes owed', 'liability'],
    ['Owner money in', 'equity'], ['Sales', 'income'], ['Services', 'income'], ['Gifts and grants', 'income'], ['Other income', 'income'],
    ['Supplies', 'expense'], ['Stock bought', 'expense'], ['Rent', 'expense'], ['Pay', 'expense'], ['Utilities', 'expense'], ['Repairs', 'expense'], ['Fuel and travel', 'expense'], ['Taxes and fees', 'expense'], ['Other costs', 'expense'], ['To sort', 'expense']];
  const newOrg = (name) => {
    const accounts = START.map(([n, t]) => ({ id: K.uid(), name: n, type: t }));
    return { id: K.uid(), name, accounts, entries: [], rules: [] };
  };
  const store = await K.store('books', { orgs: [], cur: '' });
  const S = store.data;
  if (!S.orgs.length) { S.orgs.push(newOrg('My organization')); S.cur = S.orgs[0].id; store.save(); }
  const O = () => S.orgs.find((o) => o.id === S.cur) || S.orgs[0];
  const acct = (id) => O().accounts.find((a) => a.id === id) || { name: '?', type: 'expense' };
  const byName = (n) => O().accounts.find((a) => a.name === n);
  const toSort = () => byName('To sort') || (O().accounts.push({ id: K.uid(), name: 'To sort', type: 'expense' }), byName('To sort'));
  let period = 'year', ym = K.isoDate().slice(0, 7), yr = K.isoDate().slice(0, 4), q = '';
  const inPeriod = (d) => period === 'all' ? true : period === 'year' ? d.slice(0, 4) === yr : d.slice(0, 7) === ym;
  const sign = (t) => (t === 'asset' || t === 'expense' ? 1 : -1);
  function balances(filter = () => true) {
    const b = {}; O().accounts.forEach((a) => { b[a.id] = 0; });
    O().entries.filter((e) => filter(e.date)).forEach((e) => { b[e.debit] = (b[e.debit] || 0) + e.amount; b[e.credit] = (b[e.credit] || 0) - e.amount; });
    O().accounts.forEach((a) => { b[a.id] = K.round2(b[a.id] * sign(a.type)); });
    return b;
  }

  function orgBar(main, title) {
    main.append(K.bar(h('h1', { class: 'ot-h', style: { margin: 0 } }, title), h('span', { class: 'grow' }),
      K.select(S.orgs.map((o) => [o.id, o.name]), S.cur, { class: 'ot-in', style: { width: 'auto' }, 'aria-label': 'Organization', onchange: (e) => { S.cur = e.target.value; store.save(); render(); } }),
      h('button', { type: 'button', class: 'pill', onclick: editOrg }, 'Organizations')));
  }
  function periodBar(main) {
    const years = [...new Set([yr, K.isoDate().slice(0, 4), ...O().entries.map((e) => e.date.slice(0, 4))])].sort().reverse();
    main.append(K.bar(K.select([['month', 'One month'], ['year', 'One year'], ['all', 'All time']], period, { class: 'ot-in', style: { width: 'auto' }, 'aria-label': 'Period', onchange: (e) => { period = e.target.value; render(); } }),
      period === 'month' ? K.input({ type: 'month', class: 'ot-in', style: { width: 'auto' }, value: ym, 'aria-label': 'Month', onchange: (e) => { ym = e.target.value; render(); } }) : null,
      period === 'year' ? K.select(years, yr, { class: 'ot-in', style: { width: 'auto' }, 'aria-label': 'Year', onchange: (e) => { yr = e.target.value; render(); } }) : null));
  }

  // ----- overview / reports -----
  function reports(main) {
    orgBar(main, 'Reports');
    periodBar(main);
    const b = balances(inPeriod);
    const all = balances((d) => period === 'all' ? true : d <= (period === 'year' ? yr + '-12-31' : ym + '-31'));
    const inc = O().accounts.filter((a) => a.type === 'income'), exp = O().accounts.filter((a) => a.type === 'expense');
    const ti = inc.reduce((s, a) => s + b[a.id], 0), te = exp.reduce((s, a) => s + b[a.id], 0);
    const unsorted = O().entries.filter((e) => e.debit === toSort().id || e.credit === toSort().id).length;
    main.append(h('div', { class: 'ot-stats' }, K.stat('Money in', K.money(ti)), K.stat('Money out', K.money(te)), K.stat(ti - te >= 0 ? 'Profit' : 'Loss', K.money(Math.abs(ti - te))), K.stat('Lines to sort', String(unsorted))));
    const rows = (list, bal) => list.filter((a) => Math.abs(bal[a.id]) > 0.004).map((a) => [a.name, K.money(bal[a.id])]);
    const two = h('div', { class: 'bk-two' });
    two.append(h('div', null, h('h3', null, 'Money in and out'),
      K.table(['Money in', ''], [...rows(inc, b), [h('strong', null, 'Total in'), h('strong', null, K.money(ti))]], { right: [1] }),
      h('div', { style: { height: '12px' } }),
      K.table(['Money out', ''], [...rows(exp, b), [h('strong', null, 'Total out'), h('strong', null, K.money(te))]], { right: [1] })));
    const as = O().accounts.filter((a) => a.type === 'asset'), li = O().accounts.filter((a) => a.type === 'liability'), eq = O().accounts.filter((a) => a.type === 'equity');
    const ta = as.reduce((s, a) => s + all[a.id], 0), tl = li.reduce((s, a) => s + all[a.id], 0), teq = eq.reduce((s, a) => s + all[a.id], 0);
    const kept = K.round2(ta - tl - teq);
    two.append(h('div', null, h('h3', null, 'What we own and owe' + (period === 'all' ? '' : ', at the end of this period')),
      K.table(['What we own', ''], [...rows(as, all), [h('strong', null, 'Total'), h('strong', null, K.money(ta))]], { right: [1] }),
      h('div', { style: { height: '12px' } }),
      K.table(['What we owe and owner money', ''], [...rows(li, all), ...rows(eq, all), ['Profit kept', K.money(kept)], [h('strong', null, 'Total'), h('strong', null, K.money(tl + teq + kept))]], { right: [1] })));
    main.append(two);
    main.append(K.bar(h('button', { type: 'button', class: 'pill', onclick: () => {
      K.download(O().name.replace(/\W+/g, '-') + '-report.csv', K.csv([['section', 'account', 'amount'], ...inc.map((a) => ['money in', a.name, b[a.id]]), ...exp.map((a) => ['money out', a.name, b[a.id]]), ['', 'profit', K.round2(ti - te)],
        ...as.map((a) => ['own', a.name, all[a.id]]), ...li.map((a) => ['owe', a.name, all[a.id]]), ...eq.map((a) => ['owner', a.name, all[a.id]])]), 'text/csv');
    } }, 'Save report file'), h('button', { type: 'button', class: 'pill', onclick: () => window.print() }, 'Print')));
  }

  // ----- ledger -----
  function ledger(main) {
    orgBar(main, 'Every line');
    periodBar(main);
    main.append(K.bar(K.input({ class: 'ot-in', style: { maxWidth: '300px' }, placeholder: 'Find a line', value: q, 'aria-label': 'Find a line', oninput: (e) => { q = e.target.value; draw(); } }), h('span', { class: 'grow' }),
      h('button', { type: 'button', class: 'pill', onclick: importBank }, 'Bring in a bank file'),
      h('button', { type: 'button', class: 'pill', onclick: () => K.download(O().name.replace(/\W+/g, '-') + '-lines.csv', K.csv([['date', 'description', 'amount', 'to', 'from'], ...O().entries.map((e) => [e.date, e.desc, e.amount, acct(e.debit).name, acct(e.credit).name])]), 'text/csv') }, 'Save lines file'),
      h('button', { type: 'button', class: 'pill primary', onclick: () => editEntry() }, '+ New line')));
    const box = h('div'); main.append(box);
    function draw() {
      K.clear(box);
      const list = O().entries.filter((e) => inPeriod(e.date) && (!q || (e.desc + ' ' + acct(e.debit).name + ' ' + acct(e.credit).name).toLowerCase().includes(q.toLowerCase()))).sort((a, b) => b.date.localeCompare(a.date));
      box.append(K.table(['Date', 'What', 'From', 'To', 'Amount'], list.map((e) => [K.niceDate(e.date), e.desc, acct(e.credit).name, acct(e.debit).name, K.money(e.amount)]),
        { right: [4], onRow: (i) => editEntry(list[i]), empty: 'No lines in this period.' }));
    }
    draw();
  }
  function editEntry(e) {
    const isNew = !e;
    const A = O().accounts;
    const bank = byName('Bank') || A[0];
    e = e ? { ...e } : { id: K.uid(), date: K.isoDate(), desc: '', amount: '', debit: (byName('Supplies') || A[0]).id, credit: bank.id };
    let kind = isNew ? 'out' : (acct(e.debit).type === 'expense' && acct(e.credit).type === 'asset' ? 'out' : acct(e.credit).type === 'income' && acct(e.debit).type === 'asset' ? 'in' : 'other');
    const f = h('div');
    const opts = (types) => A.filter((a) => types.includes(a.type)).map((a) => [a.id, a.name]);
    function draw() {
      K.clear(f);
      f.append(h('div', { class: 'ot-bar' }, [['out', 'Money out'], ['in', 'Money in'], ['other', 'Move between accounts']].map(([k, l]) =>
        h('button', { type: 'button', class: 'pill' + (k === kind ? ' primary' : ''), onclick: () => { Object.assign(e, K.read(f)); kind = k;
          if (k === 'in') { e.debit = bank.id; e.credit = (byName('Sales') || A[0]).id; } if (k === 'out') { e.credit = bank.id; e.debit = (byName('Supplies') || A[0]).id; } draw(); } }, l))),
        h('div', { class: 'ot-row' }, K.field('Date', K.input({ type: 'date', name: 'date', value: e.date })), K.field('Amount', K.input({ name: 'amount', inputmode: 'decimal', value: e.amount }))),
        K.field('What was it?', K.input({ name: 'desc', value: e.desc })),
        h('div', { class: 'ot-row' },
          K.field(kind === 'in' ? 'What kind of money in' : 'Paid from', K.select(kind === 'in' ? opts(['income', 'equity', 'liability', 'asset']) : kind === 'out' ? opts(['asset', 'liability']) : opts(['asset', 'liability', 'equity', 'income', 'expense']), e.credit, { name: 'credit' })),
          K.field(kind === 'out' ? 'What kind of cost' : 'Into', K.select(kind === 'out' ? opts(['expense', 'asset', 'liability']) : kind === 'in' ? opts(['asset']) : opts(['asset', 'liability', 'equity', 'income', 'expense']), e.debit, { name: 'debit' }))));
    }
    draw();
    const btns = [{ label: 'Cancel' }];
    if (!isNew) btns.push({ label: 'Delete', danger: true, onclick: () => { O().entries = O().entries.filter((x) => x.id !== e.id); store.save(); render(); } });
    btns.push({ label: 'Save', primary: true, onclick: () => {
      const v = K.read(f); const amt = K.round2(Math.abs(K.num(v.amount)));
      if (!amt) { K.toast('Type an amount'); return false; }
      if (v.debit === v.credit) { K.toast('Pick two different accounts'); return false; }
      Object.assign(e, v, { amount: amt, desc: v.desc.trim() || '(no note)' });
      const i = O().entries.findIndex((x) => x.id === e.id); if (i >= 0) O().entries[i] = e; else O().entries.push(e);
      store.save(); render(); K.toast('Saved');
    } });
    K.dialog(isNew ? 'New line' : 'Edit line', f, btns);
  }
  async function importBank() {
    const f = await K.pickFile('.csv,text/csv'); if (!f) return;
    const rows = K.csvObjects(f.text);
    if (!rows.length) { K.toast('That file has no lines'); return; }
    const key = (r, names) => Object.keys(r).find((k) => names.some((n) => k.includes(n)));
    const r0 = rows[0];
    const kd = key(r0, ['date']), kdesc = key(r0, ['description', 'memo', 'payee', 'name', 'details']), ka = key(r0, ['amount']), kdb = key(r0, ['debit', 'withdrawal', 'money out']), kcr = key(r0, ['credit', 'deposit', 'money in']);
    if (!kd || (!ka && !kdb && !kcr)) { K.toast('Need a date column and an amount column'); return; }
    const bankId = (byName('Bank') || O().accounts[0]).id;
    let n = 0, sorted = 0, dup = 0;
    rows.forEach((r) => {
      let amt = ka ? K.num(r[ka]) : K.num(r[kcr] || 0) - K.num(r[kdb] || 0);
      if (!amt) return;
      const d = new Date(r[kd]); if (isNaN(d)) return;
      const date = K.isoDate(d), desc = (r[kdesc] || '').trim() || 'Bank line';
      if (O().entries.some((e) => e.date === date && e.desc === desc && e.amount === K.round2(Math.abs(amt)))) { dup++; return; }
      const rule = O().rules.find((x) => desc.toLowerCase().includes(x.match.toLowerCase()));
      const other = rule ? rule.account : toSort().id; if (rule) sorted++;
      O().entries.push(amt > 0 ? { id: K.uid(), date, desc, amount: K.round2(amt), debit: bankId, credit: other, bank: true } : { id: K.uid(), date, desc, amount: K.round2(-amt), debit: other, credit: bankId, bank: true });
      n++;
    });
    store.save(); render(); K.toast(n + ' lines in, ' + sorted + ' sorted by rules' + (dup ? ', ' + dup + ' already here' : ''));
  }

  // ----- sort -----
  function sort(main) {
    orgBar(main, 'Sort bank lines');
    const ts = toSort().id;
    const list = O().entries.filter((e) => e.debit === ts || e.credit === ts).sort((a, b) => a.date.localeCompare(b.date));
    main.append(h('p', { class: 'mut' }, 'Pick what each line was. Tick "Always" and every future line with the same words sorts itself.'));
    if (!list.length) { main.append(h('p', { class: 'ot-empty' }, 'Nothing to sort.')); }
    const choices = (isIn) => O().accounts.filter((a) => a.id !== ts && (isIn ? ['income', 'equity', 'liability', 'asset'] : ['expense', 'asset', 'liability', 'equity']).includes(a.type)).map((a) => [a.id, a.name]);
    list.slice(0, 60).forEach((e) => {
      const isIn = e.credit === ts;
      const sel = K.select([['', 'Pick one'], ...choices(isIn)], '', { class: 'ot-in', 'aria-label': 'What was it' });
      const always = K.input({ type: 'checkbox' });
      const word = K.input({ class: 'ot-in', value: e.desc.split(/\s+/).slice(0, 2).join(' '), 'aria-label': 'Words to match', style: { maxWidth: '180px' } });
      main.append(h('div', { class: 'ot-card bk-sort' },
        h('div', null, h('strong', null, e.desc), h('div', { class: 'mut' }, K.niceDate(e.date) + ' · ' + (isIn ? 'money in ' : 'money out ') + K.money(e.amount))),
        sel, h('label', { class: 'bk-always' }, always, 'Always, for lines with', word),
        h('button', { type: 'button', class: 'pill primary', onclick: () => {
          if (!sel.value) { K.toast('Pick one first'); return; }
          if (isIn) e.credit = sel.value; else e.debit = sel.value;
          let more = 0;
          if (always.checked && word.value.trim()) {
            O().rules.push({ id: K.uid(), match: word.value.trim(), account: sel.value });
            O().entries.forEach((x) => { if (x.id === e.id || !x.desc.toLowerCase().includes(word.value.trim().toLowerCase())) return;
              if (x.credit === ts && x.debit !== ts && isIn) { x.credit = sel.value; more++; } else if (x.debit === ts && !isIn) { x.debit = sel.value; more++; } });
          }
          store.save(); render(); K.toast(more ? 'Sorted, plus ' + more + ' like it' : 'Sorted');
        } }, 'Save')));
    });
    if (O().rules.length) main.append(h('h3', null, 'Rules'), K.table(['When a line has', 'Sort it as', ''], O().rules.map((r) => [r.match, acct(r.account).name,
      h('button', { type: 'button', class: 'pill ghost', onclick: () => { O().rules = O().rules.filter((x) => x.id !== r.id); store.save(); render(); } }, 'Remove')])));
  }

  // ----- accounts -----
  function accounts(main) {
    orgBar(main, 'Accounts');
    const b = balances();
    main.append(K.bar(h('span', { class: 'grow' }), h('button', { type: 'button', class: 'pill primary', onclick: () => editAcct() }, '+ New account')));
    TYPES.forEach(([t, label]) => {
      const list = O().accounts.filter((a) => a.type === t);
      main.append(h('h3', null, label), K.table(['Account', 'Balance, all time'], list.map((a) => [a.name, K.money(b[a.id])]), { right: [1], onRow: (i) => editAcct(list[i]) }));
    });
  }
  function editAcct(a) {
    const isNew = !a; a = a ? { ...a } : { id: K.uid(), name: '', type: 'expense' };
    const f = h('div', null, K.field('Name', K.input({ name: 'name', value: a.name })), K.field('Kind', K.select(TYPES, a.type, { name: 'type' })));
    const btns = [{ label: 'Cancel' }];
    const used = O().entries.some((e) => e.debit === a.id || e.credit === a.id);
    if (!isNew && !used && a.name !== 'To sort') btns.push({ label: 'Delete', danger: true, onclick: () => { O().accounts = O().accounts.filter((x) => x.id !== a.id); store.save(); render(); } });
    btns.push({ label: 'Save', primary: true, onclick: () => {
      const v = K.read(f); if (!v.name.trim()) { K.toast('Add a name'); return false; }
      Object.assign(a, v, { name: v.name.trim() });
      const i = O().accounts.findIndex((x) => x.id === a.id); if (i >= 0) O().accounts[i] = a; else O().accounts.push(a);
      store.save(); render();
    } });
    K.dialog(isNew ? 'New account' : 'Edit account', f, btns);
  }
  function editOrg() {
    const f = h('div', null, h('p', { class: 'mut' }, 'Keep separate books for each organization.'),
      ...S.orgs.map((o) => h('div', { class: 'ot-bar' }, K.input({ class: 'ot-in', value: o.name, 'data-id': o.id, 'aria-label': 'Organization name' }),
        S.orgs.length > 1 ? h('button', { type: 'button', class: 'pill danger', onclick: async () => {
          if (!(await K.confirm('Delete ' + o.name + '?', 'All of its books are removed from this browser. Export first if you want a copy.'))) return;
          S.orgs = S.orgs.filter((x) => x.id !== o.id); if (S.cur === o.id) S.cur = S.orgs[0].id; store.save(); document.querySelector('.ot-dialog').remove(); render();
        } }, 'Delete') : null)),
      K.field('Add an organization', K.input({ name: 'new', placeholder: 'Name' })));
    K.dialog('Organizations', f, [{ label: 'Cancel' }, { label: 'Save', primary: true, onclick: () => {
      f.querySelectorAll('input[data-id]').forEach((i) => { const o = S.orgs.find((x) => x.id === i.dataset.id); if (o && i.value.trim()) o.name = i.value.trim(); });
      const nw = f.querySelector('input[name=new]').value.trim();
      if (nw) { const o = newOrg(nw); S.orgs.push(o); S.cur = o.id; }
      store.save(); render();
    } }]);
  }

  const shell = K.shell({ name: 'Tillwell Books', exportName: 'tillwell-books', store, tabs: [{ id: 'reports', label: 'Reports' }, { id: 'ledger', label: 'Every line' }, { id: 'sort', label: 'Sort' }, { id: 'accounts', label: 'Accounts' }],
    onTab: (id, main) => ({ reports, ledger, sort, accounts })[id](main) });
  function render() { shell.go(shell.current); }
})();
