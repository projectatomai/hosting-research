(() => {
  const $ = (s) => document.querySelector(s);
  const esc = (t) => String(t || '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const card = (b) => `<a class="bk" href="/book/?id=${b.id}"><span class="cv"></span><b>${esc(b.title)}</b><span>${esc(b.author)}</span></a>`;
  fetch('/api/stats').then((r) => r.json()).then((s) => {
    const el = $('#lib-stat'); if (!el || !s.books) return;
    el.textContent = `${s.books.toLocaleString()} books in the catalog. ${s.copied.toLocaleString()} copied into our library so far, and more every minute.`;
  }).catch(() => {});
  const f = $('#lib-form');
  if (f) f.addEventListener('submit', async (e) => {
    e.preventDefault();
    const q = $('#lib-q').value.trim(); if (!q) return;
    const out = $('#lib-results'); out.innerHTML = '<p class="stat">Searching...</p>';
    history.replaceState(null, '', '/?q=' + encodeURIComponent(q));
    try {
      const r = await fetch('/api/search?q=' + encodeURIComponent(q)).then((r) => r.json());
      out.innerHTML = r.results && r.results.length ? `<p class="stat">${r.results.length} books found</p><div class="books">${r.results.map(card).join('')}</div>` : '<p class="stat">No books found. Try fewer words.</p>';
    } catch (err) { out.innerHTML = '<p class="stat">Search is not ready yet. Please try again soon.</p>'; }
  });
  const q0 = new URLSearchParams(location.search).get('q');
  if (q0 && f) { $('#lib-q').value = q0; f.requestSubmit(); }
  const bk = $('#book');
  if (bk) {
    const id = (new URLSearchParams(location.search).get('id') || '').replace(/\D/g, '');
    fetch('/api/book/' + id).then((r) => r.ok ? r.json() : Promise.reject()).then((b) => {
      document.title = b.title + ' | Bookley';
      bk.innerHTML = `<span class="eyebrow">${esc(b.subject || 'Book')}</span><h1 class="sm">${esc(b.title)}</h1><p class="lede">${esc(b.author || 'Unknown author')}</p>
        <div class="btns"><a class="btn" href="/read/?id=${b.id}">Read it now</a><a class="btn ghost" href="/api/book/${b.id}.epub?download">Download the book file</a></div>
        <p class="stat" style="margin-top:18px">Public domain in the USA. Free to read, copy and share.</p>`;
    }).catch(() => { bk.innerHTML = '<h1 class="sm">Book not found</h1><p class="lede"><a href="/">Back to the library</a></p>'; });
  }
})();