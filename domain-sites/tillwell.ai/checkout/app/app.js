// Tillwell Checkout: counter and checkout. Data stays in this browser. Public domain.
(async function () {
  const { h } = K;
  const METHODS = [['cash', 'Cash'], ['card', 'Card'], ['bitcoin', 'Bitcoin'], ['gold', 'Gold']];
  const store = await K.store('checkout', {
    shop: '', taxRate: 0, float: 100,
    items: [], // {id,name,price,cat,code,taxable}
    sales: [], // {id,at,day,lines:[{id,name,price,qty,taxable}],sub,tax,total,method,given,change,refunded}
    closes: [], // {day,expected,counted,at}
  });
  const S = store.data;
  if (store.fresh && !S.items.length) {
    S.items = [['Coffee', 3, 'Drinks'], ['Tea', 2.5, 'Drinks'], ['Bread loaf', 6, 'Bakery'], ['Apples, per lb', 2.25, 'Produce'], ['Eggs, dozen', 5, 'Dairy'], ['Milk, half gallon', 4, 'Dairy']]
      .map(([name, price, cat]) => ({ id: K.uid(), name, price, cat, code: '', taxable: false }));
    store.save();
  }
  let cart = []; // {id,name,price,qty,taxable}
  let catFilter = 'All', query = '';

  const totals = (lines) => {
    const sub = K.round2(lines.reduce((a, l) => a + l.price * l.qty, 0));
    const tax = K.round2(lines.reduce((a, l) => a + (l.taxable ? l.price * l.qty * (+S.taxRate || 0) / 100 : 0), 0));
    return { sub, tax, total: K.round2(sub + tax) };
  };
  const today = () => K.isoDate();
  const methodName = (m) => (METHODS.find((x) => x[0] === m) || [m, m])[1];

  // ----- counter -----
  function counter(main) {
    const cats = ['All', ...new Set(S.items.map((i) => i.cat).filter(Boolean))];
    const left = h('section', { class: 'tw-left' });
    const search = K.input({ class: 'ot-in', placeholder: 'Search or scan a code, then press Enter', value: query, 'aria-label': 'Search or scan',
      oninput: (e) => { query = e.target.value; drawTiles(); },
      onkeydown: (e) => {
        if (e.key !== 'Enter') return;
        const q = query.trim().toLowerCase(); if (!q) return;
        const hit = S.items.find((i) => i.code && i.code.toLowerCase() === q) || filtered()[0];
        if (hit) { add(hit); query = ''; e.target.value = ''; drawTiles(); } else K.toast('No item matches');
      } });
    left.append(search, h('div', { class: 'ot-bar', style: { margin: '10px 0' } }, cats.map((c) => h('button', { type: 'button', class: 'pill' + (c === catFilter ? ' primary' : ''), onclick: () => { catFilter = c; render(); } }, c))));
    const tiles = h('div', { class: 'tw-tiles' });
    left.append(tiles);
    const filtered = () => S.items.filter((i) => (catFilter === 'All' || i.cat === catFilter) && (!query || (i.name + ' ' + (i.code || '')).toLowerCase().includes(query.toLowerCase())));
    function drawTiles() {
      K.clear(tiles);
      const list = filtered();
      if (!S.items.length) tiles.append(h('p', { class: 'ot-empty' }, 'Add what you sell on the Items tab.'));
      list.forEach((i) => tiles.append(h('button', { type: 'button', class: 'tw-tile', onclick: () => add(i) }, h('strong', null, i.name), h('span', null, K.money(i.price)))));
      tiles.append(h('button', { type: 'button', class: 'tw-tile ghost', onclick: customLine }, h('strong', null, 'Other amount'), h('span', null, 'Type a price')));
    }
    drawTiles();
    const right = h('section', { class: 'tw-cart ot-card', 'aria-label': 'Current sale' });
    main.append(h('div', { class: 'tw-wrap' }, left, right));
    drawCart(right);
    setTimeout(() => search.focus(), 30);
  }
  function add(i) {
    const line = cart.find((l) => l.id === i.id && l.price === i.price);
    if (line) line.qty++; else cart.push({ id: i.id, name: i.name, price: +i.price, qty: 1, taxable: !!i.taxable });
    drawCart();
  }
  function customLine() {
    const f = h('div', null, K.field('What is it?', K.input({ name: 'name', value: 'Other' })), K.field('Price', K.input({ name: 'price', inputmode: 'decimal', placeholder: '0.00' })),
      h('label', { class: 'ot-field', style: { flexDirection: 'row', gap: '8px', alignItems: 'center' } }, h('input', { type: 'checkbox', name: 'taxable' }), 'Add tax'));
    K.dialog('Other amount', f, [{ label: 'Cancel' }, { label: 'Add', primary: true, onclick: () => {
      const v = K.read(f); const p = K.num(v.price); if (p <= 0) { K.toast('Type a price'); return false; }
      cart.push({ id: 'x' + K.uid(), name: v.name || 'Other', price: p, qty: 1, taxable: v.taxable }); drawCart();
    } }]);
  }
  function drawCart(box) {
    box = box || K.$('.tw-cart'); if (!box) return;
    K.clear(box);
    box.append(h('h2', { class: 'ot-h', style: { fontSize: '19px' } }, 'Sale'));
    if (!cart.length) box.append(h('p', { class: 'mut' }, 'Tap an item to start.'));
    cart.forEach((l, idx) => box.append(h('div', { class: 'tw-line' },
      h('div', { class: 'tw-name' }, h('strong', null, l.name), h('span', { class: 'mut' }, K.money(l.price) + ' each')),
      h('div', { class: 'tw-qty' },
        h('button', { type: 'button', class: 'pill', 'aria-label': 'One less ' + l.name, onclick: () => { l.qty--; if (l.qty <= 0) cart.splice(idx, 1); drawCart(); } }, '−'),
        h('span', { 'aria-label': 'Quantity' }, String(l.qty)),
        h('button', { type: 'button', class: 'pill', 'aria-label': 'One more ' + l.name, onclick: () => { l.qty++; drawCart(); } }, '+')),
      h('strong', { class: 'r' }, K.money(l.price * l.qty)))));
    const t = totals(cart);
    box.append(h('div', { class: 'tw-tot' },
      h('div', null, h('span', null, 'Subtotal'), h('span', null, K.money(t.sub))),
      +S.taxRate ? h('div', null, h('span', null, 'Tax ' + S.taxRate + '%'), h('span', null, K.money(t.tax))) : null,
      h('div', { class: 'big' }, h('span', null, 'Total'), h('span', null, K.money(t.total)))));
    box.append(h('div', { class: 'tw-pay' }, METHODS.map(([m, label]) => h('button', { type: 'button', class: 'pill big' + (m === 'cash' ? ' primary' : ''), disabled: !cart.length, onclick: () => pay(m) }, label))));
    if (cart.length) box.append(h('button', { type: 'button', class: 'pill ghost danger', style: { marginTop: '8px' }, onclick: () => { cart = []; drawCart(); } }, 'Clear sale'));
  }
  function pay(method) {
    const t = totals(cart);
    if (method !== 'cash') return finish(method, t.total, 0);
    const given = K.input({ inputmode: 'decimal', value: t.total.toFixed(2), 'aria-label': 'Cash given' });
    const change = h('p', { class: 'tw-change' }, 'Change due: ' + K.money(0));
    const upd = () => { change.textContent = 'Change due: ' + K.money(Math.max(0, K.num(given.value) - t.total)); };
    given.addEventListener('input', upd);
    const quick = [t.total, Math.ceil(t.total), Math.ceil(t.total / 5) * 5, Math.ceil(t.total / 10) * 10, Math.ceil(t.total / 20) * 20, 50, 100]
      .filter((v, i, a) => v >= t.total && a.indexOf(v) === i).slice(0, 5);
    const f = h('div', null, h('p', { class: 'tw-change' }, 'Total ' + K.money(t.total)), K.field('Cash given', given),
      h('div', { class: 'ot-bar' }, quick.map((q) => h('button', { type: 'button', class: 'pill', onclick: () => { given.value = q.toFixed(2); upd(); } }, K.money(q)))), change);
    K.dialog('Cash', f, [{ label: 'Cancel' }, { label: 'Done', primary: true, onclick: () => {
      const g = K.num(given.value); if (g + 0.001 < t.total) { K.toast('Not enough cash yet'); return false; }
      finish('cash', g, K.round2(g - t.total));
    } }]);
  }
  function finish(method, given, change) {
    const t = totals(cart);
    const sale = { id: K.uid(), at: new Date().toISOString(), day: today(), lines: cart.map((l) => ({ ...l })), ...t, method, given, change, refunded: false };
    S.sales.push(sale); store.save(); cart = [];
    receipt(sale, true);
    render();
  }
  function receipt(sale, fresh) {
    const body = h('div', { class: 'tw-receipt' },
      S.shop ? h('p', null, h('strong', null, S.shop)) : null,
      h('p', { class: 'mut' }, new Date(sale.at).toLocaleString()),
      sale.lines.map((l) => h('div', { class: 'tw-rl' }, h('span', null, l.qty + ' × ' + l.name), h('span', null, K.money(l.price * l.qty)))),
      h('hr'),
      h('div', { class: 'tw-rl' }, h('span', null, 'Subtotal'), h('span', null, K.money(sale.sub))),
      sale.tax ? h('div', { class: 'tw-rl' }, h('span', null, 'Tax'), h('span', null, K.money(sale.tax))) : null,
      h('div', { class: 'tw-rl big' }, h('span', null, 'Total'), h('span', null, K.money(sale.total))),
      h('div', { class: 'tw-rl' }, h('span', null, 'Paid by ' + methodName(sale.method)), h('span', null, sale.method === 'cash' ? K.money(sale.given) : '')),
      sale.change ? h('div', { class: 'tw-rl big' }, h('span', null, 'Change'), h('span', null, K.money(sale.change))) : null,
      sale.refunded ? h('p', null, h('span', { class: 'tag bad' }, 'Refunded')) : null,
      h('p', { class: 'mut', style: { marginTop: '12px' } }, 'No paper receipt. This screen is the receipt.'));
    const btns = [];
    if (!fresh && !sale.refunded) btns.push({ label: 'Refund', danger: true, onclick: async () => {
      if (!(await K.confirm('Refund this sale?', 'It stays on record, marked refunded, and comes off the day totals.', 'Refund'))) return false;
      sale.refunded = true; sale.refundedAt = new Date().toISOString(); store.save(); render(); K.toast('Refunded');
    } });
    btns.push({ label: fresh ? 'Next customer' : 'Close', primary: true });
    K.dialog(fresh ? 'Thank you' : 'Receipt', body, btns);
  }

  // ----- items -----
  function items(main) {
    main.append(K.bar(h('h1', { class: 'ot-h', style: { margin: 0 } }, 'Items'), h('span', { class: 'grow' }),
      h('button', { type: 'button', class: 'pill', onclick: importItems }, 'Bring in a spreadsheet file'),
      h('button', { type: 'button', class: 'pill', onclick: () => K.download('tillwell-items.csv', K.csv([['name', 'price', 'category', 'code', 'taxable'], ...S.items.map((i) => [i.name, i.price, i.cat, i.code, i.taxable ? 'yes' : 'no'])]), 'text/csv') }, 'Save items file'),
      h('button', { type: 'button', class: 'pill primary', onclick: () => editItem() }, '+ New item')));
    main.append(h('div', { class: 'ot-card', style: { marginBottom: '14px' } }, h('div', { class: 'ot-row' },
      K.field('Shop name (shows on the receipt)', K.input({ value: S.shop, oninput: (e) => { S.shop = e.target.value; store.save(); } })),
      K.field('Tax rate, percent', K.input({ inputmode: 'decimal', value: S.taxRate, oninput: (e) => { S.taxRate = K.num(e.target.value); store.save(); } })),
      K.field('Starting cash in the drawer', K.input({ inputmode: 'decimal', value: S.float, oninput: (e) => { S.float = K.num(e.target.value); store.save(); } })))));
    const list = [...S.items].sort((a, b) => (a.cat || '').localeCompare(b.cat || '') || a.name.localeCompare(b.name));
    main.append(K.table(['Item', 'Category', 'Code', 'Tax', 'Price'], list.map((i) => [i.name, i.cat || '', i.code || '', i.taxable ? 'Yes' : 'No', K.money(i.price)]),
      { right: [4], onRow: (r) => editItem(list[r]), empty: 'No items yet.' }));
  }
  function editItem(it) {
    const isNew = !it; it = it ? { ...it } : { id: K.uid(), name: '', price: '', cat: '', code: '', taxable: false };
    const f = h('div', null, K.field('Name', K.input({ name: 'name', value: it.name })),
      h('div', { class: 'ot-row' }, K.field('Price', K.input({ name: 'price', inputmode: 'decimal', value: it.price })), K.field('Category', K.input({ name: 'cat', value: it.cat, list: 'tw-cats' }))),
      h('datalist', { id: 'tw-cats' }, [...new Set(S.items.map((i) => i.cat).filter(Boolean))].map((c) => h('option', { value: c }))),
      K.field('Code (for scanning, optional)', K.input({ name: 'code', value: it.code })),
      h('label', { class: 'ot-field', style: { flexDirection: 'row', gap: '8px', alignItems: 'center' } }, h('input', { type: 'checkbox', name: 'taxable', checked: it.taxable }), 'Add tax to this item'));
    const btns = [{ label: 'Cancel' }];
    if (!isNew) btns.push({ label: 'Delete', danger: true, onclick: async () => { if (!(await K.confirm('Delete this item?', 'Past sales keep their record.'))) return false; S.items = S.items.filter((x) => x.id !== it.id); store.save(); render(); } });
    btns.push({ label: 'Save', primary: true, onclick: () => {
      const v = K.read(f); if (!v.name.trim()) { K.toast('Add a name'); return false; }
      Object.assign(it, v, { name: v.name.trim(), price: K.round2(K.num(v.price)) });
      const i = S.items.findIndex((x) => x.id === it.id); if (i >= 0) S.items[i] = it; else S.items.push(it);
      store.save(); render(); K.toast('Saved');
    } });
    K.dialog(isNew ? 'New item' : 'Edit item', f, btns);
  }
  async function importItems() {
    const f = await K.pickFile('.csv,text/csv'); if (!f) return;
    const rows = K.csvObjects(f.text); let n = 0;
    rows.forEach((r) => { const name = r.name || r.item; if (!name) return;
      const ex = S.items.find((i) => i.name.toLowerCase() === name.toLowerCase());
      const v = { name, price: K.round2(K.num(r.price)), cat: r.category || r.cat || '', code: r.code || r.sku || r.barcode || '', taxable: /^(y|yes|true|1)$/i.test(r.taxable || '') };
      if (ex) Object.assign(ex, v); else S.items.push({ id: K.uid(), ...v }); n++; });
    store.save(); render(); K.toast(n + ' items brought in');
  }

  // ----- sales -----
  let salesDay = today();
  function sales(main) {
    const list = S.sales.filter((s) => s.day === salesDay).reverse();
    main.append(K.bar(h('h1', { class: 'ot-h', style: { margin: 0 } }, 'Sales'), K.input({ type: 'date', class: 'ot-in', style: { width: 'auto' }, value: salesDay, 'aria-label': 'Day', onchange: (e) => { salesDay = e.target.value; render(); } })));
    main.append(K.table(['Time', 'Items', 'Paid by', 'Total'], list.map((s) => [new Date(s.at).toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }),
      s.lines.map((l) => l.qty + ' × ' + l.name).join(', '), h('span', null, methodName(s.method), s.refunded ? h('span', { class: 'tag bad', style: { marginLeft: '6px' } }, 'Refunded') : null), K.money(s.total)]),
      { right: [3], onRow: (r) => receipt(list[r]), empty: 'No sales on this day.' }));
  }

  // ----- day close -----
  function close(main) {
    const day = salesDay;
    const list = S.sales.filter((s) => s.day === day && !s.refunded);
    const by = Object.fromEntries(METHODS.map(([m]) => [m, 0]));
    list.forEach((s) => { by[s.method] = (by[s.method] || 0) + s.total; });
    const total = list.reduce((a, s) => a + s.total, 0), tax = list.reduce((a, s) => a + s.tax, 0);
    const expected = K.round2((+S.float || 0) + by.cash);
    main.append(K.bar(h('h1', { class: 'ot-h', style: { margin: 0 } }, 'Close the day'), K.input({ type: 'date', class: 'ot-in', style: { width: 'auto' }, value: day, 'aria-label': 'Day', onchange: (e) => { salesDay = e.target.value; render(); } })));
    main.append(h('div', { class: 'ot-stats' }, K.stat('Sales', String(list.length)), K.stat('Total taken', K.money(total)), K.stat('Tax collected', K.money(tax)), ...METHODS.map(([m, l]) => K.stat(l, K.money(by[m] || 0)))));
    const items = {};
    list.forEach((s) => s.lines.forEach((l) => { const k = l.name; items[k] = items[k] || { qty: 0, amt: 0 }; items[k].qty += l.qty; items[k].amt += l.price * l.qty; }));
    const rows = Object.entries(items).sort((a, b) => b[1].amt - a[1].amt);
    main.append(h('h3', null, 'By item'), K.table(['Item', 'Sold', 'Amount'], rows.map(([n, v]) => [n, String(v.qty), K.money(v.amt)]), { right: [1, 2], empty: 'No sales on this day.' }));
    const counted = K.input({ inputmode: 'decimal', placeholder: '0.00' });
    const diff = h('p', { class: 'mut' });
    const upd = () => { const d = K.round2(K.num(counted.value) - expected); diff.textContent = counted.value ? (d === 0 ? 'The drawer matches.' : (d > 0 ? 'Over by ' : 'Short by ') + K.money(Math.abs(d))) : ''; };
    counted.addEventListener('input', upd);
    const prev = S.closes.find((c) => c.day === day);
    main.append(h('h3', null, 'Count the cash drawer'), h('div', { class: 'ot-card' },
      h('p', null, 'Expected in the drawer: ', h('strong', null, K.money(expected)), h('span', { class: 'mut' }, ' (starting cash ' + K.money(+S.float || 0) + ' plus cash sales)')),
      K.field('Cash counted', counted), diff,
      prev ? h('p', { class: 'mut' }, 'Closed before: counted ' + K.money(prev.counted) + ' at ' + new Date(prev.at).toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' })) : null,
      h('div', { class: 'ot-bar' },
        h('button', { type: 'button', class: 'pill primary', onclick: () => {
          if (!counted.value) { K.toast('Type the cash counted'); return; }
          S.closes = S.closes.filter((c) => c.day !== day); S.closes.push({ day, expected, counted: K.num(counted.value), at: new Date().toISOString() }); store.save(); K.toast('Day closed'); render();
        } }, 'Close the day'),
        h('button', { type: 'button', class: 'pill', onclick: () => K.download('tillwell-' + day + '.csv', K.csv([['time', 'items', 'method', 'subtotal', 'tax', 'total', 'refunded'],
          ...S.sales.filter((s) => s.day === day).map((s) => [s.at, s.lines.map((l) => l.qty + ' x ' + l.name).join('; '), s.method, s.sub, s.tax, s.total, s.refunded ? 'yes' : 'no'])]), 'text/csv') }, 'Save the day file'))));
  }

  const shell = K.shell({ name: 'Tillwell Checkout', exportName: 'tillwell-checkout', store, tabs: [{ id: 'counter', label: 'Counter' }, { id: 'items', label: 'Items' }, { id: 'sales', label: 'Sales' }, { id: 'close', label: 'Close the day' }],
    onTab: (id, main) => ({ counter, items, sales, close })[id](main) });
  function render() { shell.go(shell.current); }
})();
