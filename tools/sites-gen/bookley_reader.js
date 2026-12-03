// Bookley reader: opens an EPUB in the browser with no add-ons. Public domain (Unlicense).
// An EPUB is a zip of web pages. We unzip it here (DecompressionStream), read its table of contents,
// and show one chapter at a time in a sandboxed frame. Your place is saved in this browser only.
(() => {
  const $ = (s) => document.querySelector(s);
  const id = (new URLSearchParams(location.search).get('id') || '').replace(/\D/g, '');
  const view = $('#rd-frame'), title = $('#rd-title'), msg = $('#rd-msg'), pos = $('#rd-pos');
  if (!id) { msg.textContent = 'Pick a book from the library first.'; return; }
  const KEY = 'bookley:place:' + id;
  let files = {}, spine = [], at = 0, size = +(localStorage.getItem('bookley:size') || 19), dark = matchMedia('(prefers-color-scheme: dark)').matches;
  const urls = {};

  async function unzip(buf) {
    const dv = new DataView(buf), u8 = new Uint8Array(buf), out = {};
    let e = buf.byteLength - 22;
    while (e >= 0 && dv.getUint32(e, true) !== 0x06054b50) e--;
    if (e < 0) throw new Error('not a zip');
    const n = dv.getUint16(e + 10, true); let p = dv.getUint32(e + 16, true);
    const dec = new TextDecoder();
    for (let i = 0; i < n; i++) {
      const method = dv.getUint16(p + 10, true), csize = dv.getUint32(p + 20, true);
      const nl = dv.getUint16(p + 28, true), xl = dv.getUint16(p + 30, true), cl = dv.getUint16(p + 32, true), off = dv.getUint32(p + 42, true);
      const name = dec.decode(u8.subarray(p + 46, p + 46 + nl));
      p += 46 + nl + xl + cl;
      const start = off + 30 + dv.getUint16(off + 26, true) + dv.getUint16(off + 28, true);
      const raw = u8.subarray(start, start + csize);
      out[name] = { method, raw };
    }
    return out;
  }
  async function bytes(name) {
    const f = files[name]; if (!f) return null;
    if (f.data) return f.data;
    if (f.method === 0) f.data = f.raw;
    else f.data = new Uint8Array(await new Response(new Blob([f.raw]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());
    return f.data;
  }
  const text = async (name) => { const b = await bytes(name); return b ? new TextDecoder().decode(b) : null; };
  function resolve(base, href) {
    const parts = (base.includes('/') ? base.slice(0, base.lastIndexOf('/') + 1) : '') .split('/').filter(Boolean);
    for (const seg of decodeURIComponent(href.split('#')[0]).split('/')) { if (seg === '..') parts.pop(); else if (seg && seg !== '.') parts.push(seg); }
    return parts.join('/');
  }
  const MIME = { css: 'text/css', jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png', gif: 'image/gif', svg: 'image/svg+xml', webp: 'image/webp' };
  async function blobUrl(name) {
    if (urls[name]) return urls[name];
    const b = await bytes(name); if (!b) return '';
    const ext = name.split('.').pop().toLowerCase();
    return (urls[name] = URL.createObjectURL(new Blob([b], { type: MIME[ext] || 'application/octet-stream' })));
  }

  async function show(i) {
    at = Math.max(0, Math.min(spine.length - 1, i));
    localStorage.setItem(KEY, String(at));
    const name = spine[at];
    const doc = new DOMParser().parseFromString(await text(name), 'application/xhtml+xml');
    const d = doc.querySelector('parsererror') ? new DOMParser().parseFromString(await text(name), 'text/html') : doc;
    for (const el of d.querySelectorAll('script, iframe, object, embed, form')) el.remove();
    for (const el of d.querySelectorAll('img[src], image')) {
      const attr = el.hasAttribute('src') ? 'src' : (el.hasAttribute('href') ? 'href' : 'xlink:href');
      const v = el.getAttribute(attr) || el.getAttributeNS('http://www.w3.org/1999/xlink', 'href');
      if (v && !/^(data|https?):/.test(v)) el.setAttribute(attr === 'xlink:href' ? 'href' : attr, await blobUrl(resolve(name, v)));
    }
    let css = '';
    for (const el of d.querySelectorAll('link[rel~="stylesheet"][href]')) { css += (await text(resolve(name, el.getAttribute('href')))) || ''; el.remove(); }
    css = css.replace(/@import[^;]+;/g, '').replace(/url\([^)]*\)/g, 'none');
    const bg = dark ? '#16140f' : '#fbf8f1', fg = dark ? '#ece6d8' : '#1d1a14';
    const body = d.body ? d.body.innerHTML : d.documentElement.innerHTML;
    view.srcdoc = `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style><style>html{background:${bg}}body{color:${fg};background:${bg};max-width:40em;margin:0 auto;padding:28px 22px 80px;font:${size}px/1.65 Georgia,serif}img,svg{max-width:100%;height:auto}a{color:inherit}pre{white-space:pre-wrap}</style></head><body>${body}</body></html>`;
    pos.textContent = `Part ${at + 1} of ${spine.length}`;
    $('#rd-prev').disabled = at === 0; $('#rd-next').disabled = at === spine.length - 1;
    scrollTo(0, 0);
  }

  async function open() {
    msg.textContent = 'Opening the book...';
    const meta = await fetch('/api/book/' + id).then((r) => r.ok ? r.json() : null).catch(() => null);
    if (meta) { title.textContent = meta.title + (meta.author ? ' by ' + meta.author : ''); document.title = meta.title + ' | Bookley'; }
    const r = await fetch('/api/book/' + id + '.epub');
    if (!r.ok) { msg.textContent = 'This book is not available right now.'; return; }
    files = await unzip(await r.arrayBuffer());
    const cont = await text('META-INF/container.xml');
    const opfPath = cont.match(/full-path="([^"]+)"/)[1];
    const opf = new DOMParser().parseFromString(await text(opfPath), 'application/xml');
    const items = {};
    for (const it of opf.getElementsByTagName('item')) items[it.getAttribute('id')] = resolve(opfPath, it.getAttribute('href'));
    spine = [...opf.getElementsByTagName('itemref')].map((r) => items[r.getAttribute('idref')]).filter((n) => n && files[n]);
    if (!spine.length) { msg.textContent = 'This book could not be opened.'; return; }
    msg.textContent = '';
    $('#rd-bar').hidden = false;
    $('#rd-dl').href = '/api/book/' + id + '.epub?download';
    show(+(localStorage.getItem(KEY) || 0));
  }
  $('#rd-prev').onclick = () => show(at - 1);
  $('#rd-next').onclick = () => show(at + 1);
  $('#rd-smaller').onclick = () => { size = Math.max(14, size - 1); localStorage.setItem('bookley:size', size); show(at); };
  $('#rd-bigger').onclick = () => { size = Math.min(30, size + 1); localStorage.setItem('bookley:size', size); show(at); };
  $('#rd-theme').onclick = () => { dark = !dark; show(at); };
  view.addEventListener('load', () => { try { view.style.height = view.contentDocument.documentElement.scrollHeight + 40 + 'px'; } catch (e) {} });
  addEventListener('keydown', (e) => { if (e.key === 'ArrowRight') show(at + 1); if (e.key === 'ArrowLeft') show(at - 1); });
  open().catch(() => { msg.textContent = 'This book could not be opened.'; });
})();
