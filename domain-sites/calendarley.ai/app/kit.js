// Open tools kit: shared by every open tool (Calendarley, Tillwell, Stockley, Rosterley, Bookley, Crewwell, Storewell).
// Everything stays in this browser (IndexedDB). Export and import plain JSON any time. Public domain (Unlicense).
(function () {
  'use strict';
  const K = {};
  // append() skips empty parts, so optional pieces (cond ? node : null) never show up as the word null
  const nativeAppend = Element.prototype.append;
  Element.prototype.append = function (...parts) { return nativeAppend.apply(this, parts.filter((x) => x != null && x !== false)); };

  // ---------- tiny DOM helper ----------
  K.h = function h(tag, attrs, ...kids) {
    const el = document.createElement(tag);
    if (attrs) for (const [k, v] of Object.entries(attrs)) {
      if (v == null || v === false) continue;
      if (k === 'class') el.className = v;
      else if (k === 'style' && typeof v === 'object') Object.assign(el.style, v);
      else if (k.startsWith('on') && typeof v === 'function') el.addEventListener(k.slice(2), v);
      else if (k === 'html') el.innerHTML = v;
      else if (v === true) el.setAttribute(k, '');
      else el.setAttribute(k, v);
    }
    for (const kid of kids.flat(Infinity)) {
      if (kid == null || kid === false) continue;
      el.append(kid.nodeType ? kid : document.createTextNode(String(kid)));
    }
    return el;
  };
  K.$ = (sel, root = document) => root.querySelector(sel);
  K.uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
  K.clear = (el) => { while (el.firstChild) el.firstChild.remove(); return el; };

  // ---------- numbers, money, dates ----------
  K.num = (v) => { const n = parseFloat(String(v).replace(/[^0-9.\-]/g, '')); return isFinite(n) ? n : 0; };
  K.round2 = (n) => Math.round((n + Number.EPSILON) * 100) / 100;
  K.money = (n) => (n < 0 ? '-' : '') + '$' + Math.abs(K.round2(n)).toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  K.pad = (n) => String(n).padStart(2, '0');
  K.isoDate = (d = new Date()) => d.getFullYear() + '-' + K.pad(d.getMonth() + 1) + '-' + K.pad(d.getDate());
  K.parseDate = (s) => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
  K.addDays = (s, n) => { const d = K.parseDate(s); d.setDate(d.getDate() + n); return K.isoDate(d); };
  K.niceDate = (s) => K.parseDate(s).toLocaleDateString(undefined, { weekday: 'short', month: 'short', day: 'numeric' });
  K.longDate = (s) => K.parseDate(s).toLocaleDateString(undefined, { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' });
  K.time12 = (t) => { if (!t) return ''; let [h, m] = t.split(':').map(Number); const ap = h >= 12 ? 'pm' : 'am'; h = h % 12 || 12; return h + (m ? ':' + K.pad(m) : '') + ap; };
  K.mins = (t) => { const [h, m] = t.split(':').map(Number); return h * 60 + m; };
  K.hhmm = (mins) => K.pad(Math.floor(mins / 60) % 24) + ':' + K.pad(mins % 60);
  K.weekStart = (s) => { const d = K.parseDate(s); d.setDate(d.getDate() - d.getDay()); return K.isoDate(d); };

  // ---------- storage (IndexedDB, one record per tool) ----------
  function idb() {
    return new Promise((res, rej) => {
      const r = indexedDB.open('open-tools', 1);
      r.onupgradeneeded = () => r.result.createObjectStore('state');
      r.onsuccess = () => res(r.result);
      r.onerror = () => rej(r.error);
    });
  }
  async function idbGet(key) {
    try { const db = await idb(); return await new Promise((res) => { const q = db.transaction('state').objectStore('state').get(key); q.onsuccess = () => res(q.result); q.onerror = () => res(undefined); }); }
    catch { try { return JSON.parse(localStorage.getItem('ot:' + key)); } catch { return undefined; } }
  }
  async function idbSet(key, val) {
    try { const db = await idb(); await new Promise((res, rej) => { const t = db.transaction('state', 'readwrite'); t.objectStore('state').put(val, key); t.oncomplete = res; t.onerror = () => rej(t.error); }); }
    catch { try { localStorage.setItem('ot:' + key, JSON.stringify(val)); } catch { K.toast('Could not save. Export your data to keep it.'); } }
  }

  // K.store(key, defaults) -> { data, save(), replace(obj) }
  K.store = async function (key, defaults) {
    const saved = await idbGet(key);
    const s = { key, data: Object.assign(structuredClone(defaults), saved || {}) };
    let timer = null;
    s.save = () => { clearTimeout(timer); timer = setTimeout(() => idbSet(key, s.data), 150); };
    s.saveNow = () => idbSet(key, s.data);
    s.replace = (obj) => { s.data = Object.assign(structuredClone(defaults), obj); s.saveNow(); };
    s.fresh = !saved;
    return s;
  };

  // ---------- files ----------
  K.download = (name, text, type = 'application/json') => {
    const a = K.h('a', { href: URL.createObjectURL(new Blob([text], { type })), download: name });
    document.body.append(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  };
  K.pickFile = (accept) => new Promise((res) => {
    const i = K.h('input', { type: 'file', accept, style: { display: 'none' } });
    i.onchange = () => { const f = i.files[0]; i.remove(); if (!f) return res(null); const r = new FileReader(); r.onload = () => res({ name: f.name, text: r.result }); r.readAsText(f); };
    document.body.append(i); i.click();
  });
  K.csv = (rows) => rows.map((r) => r.map((c) => { const s = c == null ? '' : String(c); return /[",\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; }).join(',')).join('\n');
  K.parseCsv = (text) => {
    const rows = []; let row = [], cell = '', q = false;
    for (let i = 0; i < text.length; i++) {
      const c = text[i];
      if (q) { if (c === '"') { if (text[i + 1] === '"') { cell += '"'; i++; } else q = false; } else cell += c; }
      else if (c === '"') q = true;
      else if (c === ',') { row.push(cell); cell = ''; }
      else if (c === '\n' || c === '\r') { if (c === '\r' && text[i + 1] === '\n') i++; row.push(cell); rows.push(row); row = []; cell = ''; }
      else cell += c;
    }
    if (cell !== '' || row.length) { row.push(cell); rows.push(row); }
    return rows.filter((r) => r.some((c) => c.trim() !== ''));
  };
  // CSV rows -> objects keyed by lower-case header
  K.csvObjects = (text) => { const rows = K.parseCsv(text); if (!rows.length) return []; const head = rows[0].map((h) => h.trim().toLowerCase()); return rows.slice(1).map((r) => Object.fromEntries(head.map((h, i) => [h, (r[i] || '').trim()]))); };

  // ---------- UI pieces ----------
  K.toast = (msg) => {
    let t = K.$('#ot-toast');
    if (!t) { t = K.h('div', { id: 'ot-toast', role: 'status', 'aria-live': 'polite' }); document.body.append(t); }
    t.textContent = msg; t.classList.add('on'); clearTimeout(t._t); t._t = setTimeout(() => t.classList.remove('on'), 2600);
  };
  // K.dialog(title, bodyNode, buttons:[{label, primary, danger, onclick -> false keeps open}])
  K.dialog = (title, body, buttons = [{ label: 'Close' }]) => {
    const d = K.h('dialog', { class: 'ot-dialog' });
    const close = () => { d.close(); d.remove(); };
    d.append(K.h('h2', null, title), body, K.h('div', { class: 'ot-actions' }, buttons.map((b) => K.h('button', {
      type: 'button', class: 'pill' + (b.primary ? ' primary' : '') + (b.danger ? ' danger' : ''),
      onclick: async () => { if (b.onclick && (await b.onclick(d)) === false) return; close(); },
    }, b.label))));
    d.addEventListener('cancel', (e) => { e.preventDefault(); close(); });
    document.body.append(d); d.showModal();
    const first = d.querySelector('input,select,textarea'); if (first) first.focus();
    return d;
  };
  K.confirm = (title, text, label = 'Delete') => new Promise((res) => {
    K.dialog(title, K.h('p', null, text), [{ label: 'Cancel', onclick: () => res(false) }, { label, danger: true, onclick: () => res(true) }]);
  });
  // form field: K.field('Name', input)
  K.field = (label, input, hint) => K.h('label', { class: 'ot-field' }, K.h('span', null, label), input, hint ? K.h('small', null, hint) : null);
  K.input = (attrs) => K.h('input', Object.assign({ type: 'text' }, attrs));
  K.select = (options, value, attrs) => K.h('select', attrs, options.map((o) => {
    const [v, l] = Array.isArray(o) ? o : [o, o];
    return K.h('option', { value: v, selected: String(v) === String(value) }, l);
  }));
  // read a form of named inputs into an object
  K.read = (root) => { const o = {}; root.querySelectorAll('[name]').forEach((el) => { o[el.name] = el.type === 'checkbox' ? el.checked : el.value; }); return o; };

  // app shell: K.shell({ name, tabs:[{id,label}], onTab, store, exportName })
  K.shell = (cfg) => {
    const main = K.h('main', { class: 'ot-main', id: 'main' });
    const tabs = K.h('nav', { class: 'ot-tabs', 'aria-label': 'Sections' });
    let current = null;
    const go = (id) => {
      current = id; location.hash = id;
      tabs.querySelectorAll('button').forEach((b) => b.setAttribute('aria-current', b.dataset.id === id ? 'page' : 'false'));
      K.clear(main); cfg.onTab(id, main); main.focus({ preventScroll: true });
    };
    cfg.tabs.forEach((t) => tabs.append(K.h('button', { type: 'button', 'data-id': t.id, onclick: () => go(t.id) }, t.label)));
    const menu = K.h('div', { class: 'ot-menu' },
      K.h('button', { type: 'button', class: 'pill ghost', onclick: () => K.download(cfg.exportName + '-' + K.isoDate() + '.json', JSON.stringify(cfg.store.data, null, 1)) }, 'Export'),
      K.h('button', { type: 'button', class: 'pill ghost', onclick: async () => {
        const f = await K.pickFile('.json,application/json'); if (!f) return;
        try { const obj = JSON.parse(f.text); if (!(await K.confirm('Replace your data?', 'This replaces everything in this browser with the file you picked.', 'Replace'))) return; cfg.store.replace(obj); K.toast('Imported'); go(current); }
        catch { K.toast('That file could not be read.'); }
      } }, 'Import'));
    const top = K.h('header', { class: 'ot-top' },
      K.h('a', { class: 'ot-brand', href: document.documentElement.dataset.home || '/' }, K.h('span', { class: 'ot-dot', 'aria-hidden': 'true' }), cfg.name), tabs, menu);
    document.body.append(top, main, K.h('p', { class: 'ot-foot' }, 'Your data stays in this browser. Export it any time to keep a copy or move it.'));
    const want = location.hash.slice(1);
    go(cfg.tabs.some((t) => t.id === want) ? want : cfg.tabs[0].id);
    return { go, get current() { return current; } };
  };

  // simple table: K.table(['A','B'], rows:[[cells...]], {onRow(i)})
  K.table = (head, rows, opts = {}) => {
    if (!rows.length) return K.h('p', { class: 'ot-empty' }, opts.empty || 'Nothing here yet.');
    return K.h('div', { class: 'ot-tablewrap' }, K.h('table', { class: 'ot-table' },
      K.h('thead', null, K.h('tr', null, head.map((c, i) => K.h('th', { class: opts.right && opts.right.includes(i) ? 'r' : null }, c)))),
      K.h('tbody', null, rows.map((r, ri) => K.h('tr', { class: opts.onRow ? 'click' : null, tabindex: opts.onRow ? '0' : null,
        onclick: opts.onRow ? () => opts.onRow(ri) : null, onkeydown: opts.onRow ? (e) => { if (e.key === 'Enter') opts.onRow(ri); } : null },
        r.map((c, i) => K.h('td', { class: opts.right && opts.right.includes(i) ? 'r' : null }, c)))))));
  };
  K.stat = (label, value) => K.h('div', { class: 'ot-stat' }, K.h('span', null, label), K.h('strong', null, value));
  K.bar = (...kids) => K.h('div', { class: 'ot-bar' }, kids);

  // downscale an image file to a JPEG data URL (for photos kept in the browser)
  K.photo = (file, max = 900) => new Promise((res) => {
    const img = new Image(); const url = URL.createObjectURL(file);
    img.onload = () => { const s = Math.min(1, max / Math.max(img.width, img.height)); const c = document.createElement('canvas'); c.width = Math.round(img.width * s); c.height = Math.round(img.height * s); c.getContext('2d').drawImage(img, 0, 0, c.width, c.height); URL.revokeObjectURL(url); res(c.toDataURL('image/jpeg', 0.8)); };
    img.onerror = () => res(null); img.src = url;
  });

  window.K = K;
})();
