// Tillwell Store Builder: build a store website and download it as one file. Data stays in this browser. Public domain.
(async function () {
  const { h } = K;
  const store = await K.store('store-builder', {
    name: 'My Store', tagline: 'Good things, made with care.', color: '#c2410c', email: '', note: 'We will email you to arrange payment and delivery.',
    products: [], // {id,name,price,desc,photo}
  });
  const S = store.data;
  const esc = (s) => String(s || '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);

  // ----- the store file -----
  function build() {
    const items = S.products.map((p) => ({ id: p.id, name: p.name, price: +p.price || 0, desc: p.desc || '', photo: p.photo || '' }));
    const data = JSON.stringify({ email: S.email, note: S.note, name: S.name, items }).replace(/</g, '\\u003c');
    const c = /^#[0-9a-f]{6}$/i.test(S.color) ? S.color : '#c2410c';
    return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(S.name)}</title><meta name="description" content="${esc(S.tagline)}">
<style>*{box-sizing:border-box}:root{--a:${c};--bg:#fbfaf7;--fg:#1c1b19;--mut:#5f5b54;--card:#fff;--line:#e7e3db}
@media (prefers-color-scheme:dark){:root{--bg:#121211;--fg:#f2efe9;--mut:#aaa59b;--card:#1b1b19;--line:#2c2b28}}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.55 system-ui,sans-serif}.w{max-width:1080px;margin:0 auto;padding:0 20px}
header{display:flex;align-items:center;justify-content:space-between;padding:20px 0}header b{font-size:22px}
.hero{padding:40px 0 28px}h1{font-size:clamp(34px,6vw,56px);line-height:1.08;margin:0 0 10px}.hero p{color:var(--mut);font-size:20px;margin:0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:16px;padding:10px 0 50px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;display:flex;flex-direction:column}
.card img{width:100%;aspect-ratio:1;object-fit:cover;display:block;background:var(--line)}.card .ph{width:100%;aspect-ratio:1;background:color-mix(in srgb,var(--a) 14%,var(--card))}
.card div{padding:14px 16px 16px;display:flex;flex-direction:column;gap:6px;flex:1}.card h2{font-size:18px;margin:0}.card p{margin:0;color:var(--mut);font-size:15px;flex:1}
.price{font-weight:700}button{font:inherit;font-weight:600;border-radius:999px;padding:10px 18px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}
button.p{background:var(--a);border-color:var(--a);color:#fff}button:focus-visible,input:focus,textarea:focus{outline:2px solid var(--a);outline-offset:1px}
#cartbtn{position:relative}#count{display:inline-block;min-width:22px;padding:0 6px;margin-left:6px;border-radius:999px;background:var(--a);color:#fff;font-size:14px}
dialog{border:1px solid var(--line);border-radius:18px;background:var(--card);color:var(--fg);width:min(520px,calc(100vw - 32px));padding:22px}dialog::backdrop{background:rgba(0,0,0,.45)}
.line{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:8px 0;border-bottom:1px solid var(--line)}.line button{padding:2px 10px}
label{display:flex;flex-direction:column;gap:4px;font-size:14px;color:var(--mut);margin:10px 0}input,textarea{font:inherit;color:var(--fg);background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:9px 11px}
.row{display:flex;gap:8px;justify-content:flex-end;margin-top:14px;flex-wrap:wrap}.tot{font-size:20px;font-weight:700;text-align:right;margin:10px 0}
footer{border-top:1px solid var(--line);padding:24px 0 40px;color:var(--mut);font-size:14px}</style></head><body><div class="w">
<header><b>${esc(S.name)}</b><button id="cartbtn" type="button">Cart<span id="count">0</span></button></header>
<section class="hero"><h1>${esc(S.name)}</h1><p>${esc(S.tagline)}</p></section><section class="grid" id="grid"></section>
<footer>${esc(S.name)}</footer></div>
<dialog id="cart"><h2 style="margin:0 0 10px">Your cart</h2><div id="lines"></div><div class="tot" id="tot"></div>
<form id="f"><label>Name<input name="n" required></label><label>Email<input name="e" type="email" required></label><label>Phone<input name="p" type="tel"></label><label>Delivery address or pickup note<textarea name="a" rows="2"></textarea></label>
<p style="color:var(--mut);font-size:15px">${esc(S.note)}</p><div class="row"><button type="button" id="close">Keep shopping</button><button class="p" type="submit">Send my order</button></div></form></dialog>
<script>(function(){var D=${data};var cart={};try{cart=JSON.parse(localStorage.getItem('cart:'+D.name)||'{}')}catch(e){}
function m(n){return '$'+n.toFixed(2)}function save(){try{localStorage.setItem('cart:'+D.name,JSON.stringify(cart))}catch(e){}draw()}
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
var g=document.getElementById('grid');D.items.forEach(function(it){var c=el('article','card');if(it.photo){var i=el('img');i.src=it.photo;i.alt=it.name;c.appendChild(i)}else c.appendChild(el('div','ph'));
var b=el('div');b.appendChild(el('h2',null,it.name));b.appendChild(el('p',null,it.desc));b.appendChild(el('span','price',m(it.price)));var a=el('button','p','Add to cart');a.type='button';a.onclick=function(){cart[it.id]=(cart[it.id]||0)+1;save();a.textContent='Added';setTimeout(function(){a.textContent='Add to cart'},900)};b.appendChild(a);c.appendChild(b);g.appendChild(c)});
var dlg=document.getElementById('cart');function total(){return D.items.reduce(function(s,it){return s+(cart[it.id]||0)*it.price},0)}
function draw(){var n=0;for(var k in cart)n+=cart[k];document.getElementById('count').textContent=n;var L=document.getElementById('lines');L.innerHTML='';
D.items.forEach(function(it){var q=cart[it.id];if(!q)return;var r=el('div','line');r.appendChild(el('span',null,q+' x '+it.name));var s=el('span');var mi=el('button',null,'-');mi.type='button';mi.setAttribute('aria-label','One less');mi.onclick=function(){cart[it.id]--;if(!cart[it.id])delete cart[it.id];save()};
var pl=el('button',null,'+');pl.type='button';pl.setAttribute('aria-label','One more');pl.onclick=function(){cart[it.id]++;save()};s.appendChild(mi);s.appendChild(document.createTextNode(' '+m(q*it.price)+' '));s.appendChild(pl);r.appendChild(s);L.appendChild(r)});
if(!n)L.appendChild(el('p',null,'Your cart is empty.'));document.getElementById('tot').textContent=n?'Total '+m(total()):''}
document.getElementById('cartbtn').onclick=function(){draw();dlg.showModal()};document.getElementById('close').onclick=function(){dlg.close()};
document.getElementById('f').onsubmit=function(ev){ev.preventDefault();if(!total()){alert('Your cart is empty.');return}var f=ev.target;var lines=D.items.filter(function(it){return cart[it.id]}).map(function(it){return cart[it.id]+' x '+it.name+'  '+m(cart[it.id]*it.price)});
var body='New order for '+D.name+'\\n\\n'+lines.join('\\n')+'\\n\\nTotal '+m(total())+'\\n\\n'+f.n.value+'\\n'+f.e.value+(f.p.value?'\\n'+f.p.value:'')+(f.a.value?'\\n\\n'+f.a.value:'');
location.href='mailto:'+encodeURIComponent(D.email)+'?subject='+encodeURIComponent('Order from '+f.n.value)+'&body='+encodeURIComponent(body);cart={};save();dlg.close()};draw()})();</script></body></html>
`;
  }

  // ----- builder -----
  function builder(main) {
    const left = h('section', { class: 'sw-left' });
    const frame = h('iframe', { class: 'sw-frame', title: 'Store preview', sandbox: 'allow-scripts allow-same-origin allow-modals' });
    let t = null;
    const refresh = () => { clearTimeout(t); t = setTimeout(() => { frame.srcdoc = build(); }, 250); };
    const bind = (k) => (e) => { S[k] = e.target.value; store.save(); refresh(); };
    left.append(h('div', { class: 'ot-card' },
      K.field('Store name', K.input({ value: S.name, oninput: bind('name') })),
      K.field('One line about your store', K.input({ value: S.tagline, oninput: bind('tagline') })),
      h('div', { class: 'ot-row' }, K.field('Color', K.input({ type: 'color', value: S.color, oninput: bind('color'), style: { height: '42px', padding: '4px' } })),
        K.field('Email where orders go', K.input({ type: 'email', value: S.email, oninput: bind('email') }))),
      K.field('Note shown at checkout', K.input({ value: S.note, oninput: bind('note') }))));
    left.append(K.bar(h('h2', { class: 'ot-h', style: { margin: '14px 0 0', fontSize: '19px' } }, 'Products'), h('span', { class: 'grow' }), h('button', { type: 'button', class: 'pill', style: { marginTop: '14px' }, onclick: () => editProduct() }, '+ Add product')));
    const list = h('div', { class: 'sw-list' });
    if (!S.products.length) list.append(h('p', { class: 'ot-empty' }, 'Add your first product.'));
    S.products.forEach((p, i) => list.append(h('div', { class: 'sw-prod' },
      p.photo ? h('img', { src: p.photo, alt: '' }) : h('span', { class: 'sw-ph' }),
      h('button', { type: 'button', class: 'sw-name', onclick: () => editProduct(p) }, h('strong', null, p.name), h('span', { class: 'mut' }, K.money(+p.price || 0))),
      h('span', { class: 'sw-move' },
        h('button', { type: 'button', class: 'pill ghost', 'aria-label': 'Move up', disabled: i === 0, onclick: () => { S.products.splice(i - 1, 0, S.products.splice(i, 1)[0]); store.save(); render(); } }, '↑'),
        h('button', { type: 'button', class: 'pill ghost', 'aria-label': 'Move down', disabled: i === S.products.length - 1, onclick: () => { S.products.splice(i + 1, 0, S.products.splice(i, 1)[0]); store.save(); render(); } }, '↓')))));
    left.append(list);
    left.append(h('div', { class: 'ot-card', style: { marginTop: '14px' } }, h('h3', { style: { marginTop: 0 } }, 'Put it online'),
      h('p', { class: 'mut' }, 'Download one file, named index.html, and upload it to any web host. Orders arrive at your email.'),
      h('button', { type: 'button', class: 'pill primary', onclick: () => {
        if (!S.email) { K.toast('Add the email where orders go'); return; }
        if (!S.products.length) { K.toast('Add at least one product'); return; }
        K.download('index.html', build(), 'text/html'); K.toast('Store file saved');
      } }, 'Download my store')));
    const right = h('section', { class: 'sw-right' }, h('div', { class: 'ot-bar' },
      h('button', { type: 'button', class: 'pill', onclick: () => { frame.classList.remove('phone'); } }, 'Computer'),
      h('button', { type: 'button', class: 'pill', onclick: () => { frame.classList.add('phone'); } }, 'Phone')), frame);
    main.append(h('div', { class: 'sw-wrap' }, left, right));
    frame.srcdoc = build();
  }
  function editProduct(p) {
    const isNew = !p; p = p ? { ...p } : { id: K.uid(), name: '', price: '', desc: '', photo: '' };
    const prev = h('div', { class: 'sw-photo' }, p.photo ? h('img', { src: p.photo, alt: '' }) : h('span', { class: 'mut' }, 'No photo yet'));
    const file = h('input', { type: 'file', accept: 'image/*', onchange: async (e) => { const f = e.target.files[0]; if (!f) return; p.photo = await K.photo(f, 800); K.clear(prev).append(h('img', { src: p.photo, alt: '' })); } });
    const f = h('div', null, K.field('Name', K.input({ name: 'name', value: p.name })), K.field('Price', K.input({ name: 'price', inputmode: 'decimal', value: p.price })),
      K.field('Short description', h('textarea', { name: 'desc' }, p.desc)), prev, K.field('Photo', file));
    const btns = [{ label: 'Cancel' }];
    if (!isNew) btns.push({ label: 'Delete', danger: true, onclick: () => { S.products = S.products.filter((x) => x.id !== p.id); store.save(); render(); } });
    btns.push({ label: 'Save', primary: true, onclick: () => {
      const v = K.read(f); if (!v.name.trim()) { K.toast('Add a name'); return false; }
      Object.assign(p, { name: v.name.trim(), price: K.round2(K.num(v.price)), desc: v.desc.trim() });
      const i = S.products.findIndex((x) => x.id === p.id); if (i >= 0) S.products[i] = p; else S.products.push(p);
      store.save(); render();
    } });
    K.dialog(isNew ? 'Add product' : 'Edit product', f, btns);
  }

  const shell = K.shell({ name: 'Tillwell Store Builder', exportName: 'tillwell-store-builder', store, tabs: [{ id: 'build', label: 'Build my store' }], onTab: (id, main) => builder(main) });
  function render() { shell.go(shell.current); }
})();
