// Tillwell Stock: stock, use-by dates and order lists. Data stays in this browser. Public domain.
(async function () {
  const { h } = K;
  const store = await K.store('stock', {
    org: '',
    items: [], // {id,name,sku,unit,place,supplier,onHand,min,orderQty,cost}
    batches: [], // {id,itemId,qty,exp,lot,at}  (left over amounts, oldest used first)
    log: [], // {id,itemId,type,qty,note,at}
  });
  const S = store.data;
  const TYPES = { receive: 'Received', sell: 'Sold', waste: 'Wasted', count: 'Counted', fix: 'Fixed' };
  let query = '';
  const item = (id) => S.items.find((i) => i.id === id);
  const fmtQty = (n) => (Math.round(n * 100) / 100).toLocaleString();
  const status = (i) => (i.onHand <= 0 ? ['Out', 'bad'] : i.onHand <= (+i.min || 0) ? ['Low', 'warn'] : ['OK', 'good']);

  // take qty from oldest batches first
  function useBatches(itemId, qty) {
    const list = S.batches.filter((b) => b.itemId === itemId).sort((a, b) => (a.exp || '9999').localeCompare(b.exp || '9999') || a.at.localeCompare(b.at));
    for (const b of list) { if (qty <= 0) break; const take = Math.min(b.qty, qty); b.qty -= take; qty -= take; }
    S.batches = S.batches.filter((b) => b.qty > 0.0001);
  }
  function move(it, type, qty, extra = {}) {
    qty = K.num(qty);
    if (type === 'receive') { it.onHand += qty; if (extra.exp || extra.lot) S.batches.push({ id: K.uid(), itemId: it.id, qty, exp: extra.exp || '', lot: extra.lot || '', at: new Date().toISOString() }); }
    else if (type === 'sell' || type === 'waste') { it.onHand -= qty; useBatches(it.id, qty); }
    else if (type === 'count') { const before = it.onHand; it.onHand = qty; if (qty < before) useBatches(it.id, before - qty); extra.note = (extra.note ? extra.note + '. ' : '') + 'Was ' + fmtQty(before); }
    S.log.push({ id: K.uid(), itemId: it.id, type, qty, note: extra.note || '', at: new Date().toISOString() });
    store.save();
  }

  // ----- stock list -----
  function stock(main) {
    const low = S.items.filter((i) => i.onHand <= (+i.min || 0)).length;
    const soon = S.batches.filter((b) => b.exp && b.exp <= K.addDays(K.isoDate(), 7)).length;
    const value = S.items.reduce((a, i) => a + Math.max(0, i.onHand) * (+i.cost || 0), 0);
    main.append(h('div', { class: 'ot-stats' }, K.stat('Items', String(S.items.length)), K.stat('Low or out', String(low)), K.stat('Use within 7 days', String(soon)), K.stat('Stock value at cost', K.money(value))));
    main.append(K.bar(K.input({ class: 'ot-in', style: { maxWidth: '320px' }, placeholder: 'Find an item', value: query, 'aria-label': 'Find an item', oninput: (e) => { query = e.target.value; drawTable(); } }),
      h('span', { class: 'grow' }),
      h('button', { type: 'button', class: 'pill', onclick: importItems }, 'Bring in a spreadsheet file'),
      h('button', { type: 'button', class: 'pill', onclick: () => K.download('stockley-' + K.isoDate() + '.csv', K.csv([['name', 'sku', 'unit', 'place', 'supplier', 'on hand', 'min', 'order qty', 'cost'], ...S.items.map((i) => [i.name, i.sku, i.unit, i.place, i.supplier, i.onHand, i.min, i.orderQty, i.cost])]), 'text/csv') }, 'Save stock file'),
      h('button', { type: 'button', class: 'pill primary', onclick: () => editItem() }, '+ New item')));
    const box = h('div'); main.append(box);
    function drawTable() {
      K.clear(box);
      const list = S.items.filter((i) => !query || (i.name + ' ' + (i.sku || '') + ' ' + (i.place || '')).toLowerCase().includes(query.toLowerCase())).sort((a, b) => a.name.localeCompare(b.name));
      box.append(K.table(['Item', 'Place', 'On hand', 'Min', 'Status', ''], list.map((i) => {
        const [st, cls] = status(i);
        return [h('span', null, h('strong', null, i.name), i.sku ? h('span', { class: 'mut' }, ' ' + i.sku) : null), i.place || '',
          fmtQty(i.onHand) + ' ' + (i.unit || ''), fmtQty(+i.min || 0), h('span', { class: 'tag ' + cls }, st),
          h('span', { class: 'sk-act' }, h('button', { type: 'button', class: 'pill', onclick: (e) => { e.stopPropagation(); change(i, 'receive'); } }, 'In'),
            h('button', { type: 'button', class: 'pill', onclick: (e) => { e.stopPropagation(); change(i, 'sell'); } }, 'Out'),
            h('button', { type: 'button', class: 'pill', onclick: (e) => { e.stopPropagation(); change(i, 'count'); } }, 'Count'))];
      }), { right: [2, 3], onRow: (r) => editItem(list[r]), empty: 'No items yet. Add one, or bring in a spreadsheet file with a name column.' }));
    }
    drawTable();
  }
  function change(it, type) {
    const labels = { receive: 'Received', sell: 'Sold or used', count: 'Counted on the shelf' };
    const kind = K.select(type === 'receive' ? [['receive', 'Received']] : type === 'count' ? [['count', 'Counted']] : [['sell', 'Sold or used'], ['waste', 'Wasted or spoiled']], type, { name: 'type' });
    const f = h('div', null, h('p', null, h('strong', null, it.name), h('span', { class: 'mut' }, ' · on hand ' + fmtQty(it.onHand) + ' ' + (it.unit || ''))),
      type === 'sell' ? K.field('What happened', kind) : h('input', { type: 'hidden', name: 'type', value: type }),
      K.field(type === 'count' ? 'How many are there now?' : 'How many?', K.input({ name: 'qty', inputmode: 'decimal', value: type === 'receive' ? (it.orderQty || '') : '' })),
      type === 'receive' ? h('div', { class: 'ot-row' }, K.field('Use by (optional)', K.input({ type: 'date', name: 'exp' })), K.field('Lot (optional)', K.input({ name: 'lot' }))) : null,
      K.field('Note (optional)', K.input({ name: 'note' })));
    K.dialog(labels[type] || 'Change', f, [{ label: 'Cancel' }, { label: 'Save', primary: true, onclick: () => {
      const v = K.read(f); if (v.qty === '' || K.num(v.qty) < 0) { K.toast('Type an amount'); return false; }
      move(it, v.type, v.qty, v); render(); K.toast('Saved');
    } }]);
  }
  function editItem(it) {
    const isNew = !it; it = it ? { ...it } : { id: K.uid(), name: '', sku: '', unit: 'each', place: '', supplier: '', onHand: 0, min: 0, orderQty: 0, cost: 0 };
    const f = h('div', null, K.field('Name', K.input({ name: 'name', value: it.name })),
      h('div', { class: 'ot-row' }, K.field('Code or SKU', K.input({ name: 'sku', value: it.sku })), K.field('Unit', K.input({ name: 'unit', value: it.unit, list: 'sk-units' }))),
      h('datalist', { id: 'sk-units' }, ['each', 'lb', 'kg', 'case', 'box', 'bag', 'gallon', 'liter', 'gram', 'pot', 'flat'].map((u) => h('option', { value: u }))),
      h('div', { class: 'ot-row' }, K.field('Place', K.input({ name: 'place', value: it.place, placeholder: 'Shelf, cooler, aisle' })), K.field('Where we get it', K.input({ name: 'supplier', value: it.supplier }))),
      h('div', { class: 'ot-row' }, isNew ? K.field('On hand now', K.input({ name: 'onHand', inputmode: 'decimal', value: it.onHand })) : null,
        K.field('Reorder when at or below', K.input({ name: 'min', inputmode: 'decimal', value: it.min })), K.field('Usual order amount', K.input({ name: 'orderQty', inputmode: 'decimal', value: it.orderQty })),
        K.field('Cost per unit', K.input({ name: 'cost', inputmode: 'decimal', value: it.cost }))));
    const hist = S.log.filter((l) => l.itemId === it.id).slice(-8).reverse();
    if (!isNew && hist.length) f.append(h('h3', null, 'Recent changes'), K.table(['When', 'What', 'Amount'], hist.map((l) => [new Date(l.at).toLocaleDateString(), TYPES[l.type], fmtQty(l.qty)]), { right: [2] }));
    const btns = [{ label: 'Cancel' }];
    if (!isNew) btns.push({ label: 'Delete', danger: true, onclick: async () => { if (!(await K.confirm('Delete this item?', 'Its history goes with it.'))) return false; S.items = S.items.filter((x) => x.id !== it.id); S.batches = S.batches.filter((b) => b.itemId !== it.id); store.save(); render(); } });
    btns.push({ label: 'Save', primary: true, onclick: () => {
      const v = K.read(f); if (!v.name.trim()) { K.toast('Add a name'); return false; }
      ['min', 'orderQty', 'cost'].forEach((k) => { v[k] = K.num(v[k]); });
      if (isNew) v.onHand = K.num(v.onHand);
      Object.assign(it, v, { name: v.name.trim() });
      const i = S.items.findIndex((x) => x.id === it.id); if (i >= 0) S.items[i] = it; else S.items.push(it);
      store.save(); render(); K.toast('Saved');
    } });
    K.dialog(isNew ? 'New item' : 'Edit item', f, btns);
  }
  async function importItems() {
    const f = await K.pickFile('.csv,text/csv'); if (!f) return;
    let n = 0;
    K.csvObjects(f.text).forEach((r) => {
      const name = r.name || r.item || r.product; if (!name) return;
      const v = { name, sku: r.sku || r.code || '', unit: r.unit || 'each', place: r.place || r.location || '', supplier: r.supplier || r.vendor || '', min: K.num(r.min || r['reorder point'] || 0), orderQty: K.num(r['order qty'] || r.order || 0), cost: K.num(r.cost || 0) };
      const ex = S.items.find((i) => i.name.toLowerCase() === name.toLowerCase());
      const on = r['on hand'] ?? r.qty ?? r.quantity;
      if (ex) { Object.assign(ex, v); if (on !== undefined && on !== '') ex.onHand = K.num(on); }
      else S.items.push({ id: K.uid(), ...v, onHand: K.num(on || 0) });
      n++;
    });
    store.save(); render(); K.toast(n + ' items brought in');
  }

  // ----- log -----
  function log(main) {
    main.append(h('h1', { class: 'ot-h' }, 'Every change'));
    const list = S.log.slice(-300).reverse();
    main.append(K.table(['When', 'Item', 'What', 'Amount', 'Note'], list.map((l) => [new Date(l.at).toLocaleString([], { month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' }),
      (item(l.itemId) || { name: 'Deleted item' }).name, TYPES[l.type], fmtQty(l.qty), l.note]), { right: [3], empty: 'No changes yet.' }));
  }

  // ----- use by -----
  function useby(main) {
    main.append(h('h1', { class: 'ot-h' }, 'Use by'), h('p', { class: 'mut' }, 'Batches with a use-by date, soonest first. Oldest stock is used first when you log sales or waste.'));
    const t = K.isoDate();
    const list = S.batches.filter((b) => b.exp && item(b.itemId)).sort((a, b) => a.exp.localeCompare(b.exp));
    main.append(K.table(['Use by', 'Item', 'Lot', 'Left', ''], list.map((b) => {
      const it = item(b.itemId); const days = Math.round((K.parseDate(b.exp) - K.parseDate(t)) / 864e5);
      return [K.niceDate(b.exp), it.name, b.lot || '', fmtQty(b.qty) + ' ' + (it.unit || ''),
        h('span', { class: 'tag ' + (days < 0 ? 'bad' : days <= 7 ? 'warn' : 'good') }, days < 0 ? 'Past date' : days === 0 ? 'Today' : days + ' days')];
    }), { right: [3], onRow: (r) => { const b = list[r]; const it = item(b.itemId);
      K.dialog('Batch of ' + it.name, h('p', null, fmtQty(b.qty) + ' ' + (it.unit || '') + ' left, use by ' + K.longDate(b.exp) + '.'), [{ label: 'Close' },
        { label: 'Mark wasted', danger: true, onclick: () => { it.onHand -= b.qty; S.log.push({ id: K.uid(), itemId: it.id, type: 'waste', qty: b.qty, note: 'Past use-by date', at: new Date().toISOString() }); S.batches = S.batches.filter((x) => x.id !== b.id); store.save(); render(); } }]); },
      empty: 'No dated batches. Add a use-by date when you receive stock.' }));
  }

  // ----- order list -----
  function order(main) {
    const list = S.items.filter((i) => i.onHand <= (+i.min || 0)).sort((a, b) => (a.supplier || '').localeCompare(b.supplier || '') || a.name.localeCompare(b.name));
    const qty = (i) => K.num(i.orderQty) || Math.max(1, Math.ceil((+i.min || 0) * 2 - i.onHand));
    main.append(K.bar(h('h1', { class: 'ot-h', style: { margin: 0 } }, 'Order list'), h('span', { class: 'grow' }),
      h('button', { type: 'button', class: 'pill', onclick: () => window.print() }, 'Print'),
      h('button', { type: 'button', class: 'pill primary', onclick: () => K.download('order-' + K.isoDate() + '.csv', K.csv([['where we get it', 'item', 'code', 'order', 'unit', 'cost each', 'total'], ...list.map((i) => [i.supplier, i.name, i.sku, qty(i), i.unit, i.cost, K.round2(qty(i) * (+i.cost || 0))])]), 'text/csv') }, 'Save order file')));
    main.append(h('p', { class: 'mut' }, 'Everything at or below its reorder point on ' + K.longDate(K.isoDate()) + '.'));
    const total = list.reduce((a, i) => a + qty(i) * (+i.cost || 0), 0);
    main.append(K.table(['Where we get it', 'Item', 'On hand', 'Order', 'Cost'], list.map((i) => [i.supplier || '', i.name, fmtQty(i.onHand), fmtQty(qty(i)) + ' ' + (i.unit || ''), K.money(qty(i) * (+i.cost || 0))]),
      { right: [2, 3, 4], empty: 'Nothing to order. Everything is above its reorder point.' }));
    if (list.length) main.append(h('p', { class: 'r' }, h('strong', null, 'Order total at cost: ' + K.money(total))));
  }

  const shell = K.shell({ name: 'Tillwell Stock', exportName: 'tillwell-stock', store, tabs: [{ id: 'stock', label: 'Stock' }, { id: 'useby', label: 'Use by' }, { id: 'order', label: 'Order list' }, { id: 'log', label: 'Every change' }],
    onTab: (id, main) => ({ stock, useby, order, log })[id](main) });
  function render() { shell.go(shell.current); }
})();
