// Faithwell groups: list, post and vote. No accounts. One vote per group per person.
(() => {
  'use strict';
  const list = document.getElementById('groups');
  const form = document.getElementById('add-group');
  const msg = document.getElementById('add-msg');
  const find = document.getElementById('find');
  let all = [];
  const key = 'faithwell-device';
  let device = '';
  try { device = localStorage.getItem(key) || ''; } catch (e) {}
  if (!device) {
    const b = crypto.getRandomValues(new Uint8Array(18));
    device = btoa(String.fromCharCode(...b)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
    try { localStorage.setItem(key, device); } catch (e) {}
  }
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };

  function render() {
    const q = (find.value || '').trim().toLowerCase();
    const rows = all.filter((g) => !q || [g.name, g.area, g.place, g.meets, g.about].join(' ').toLowerCase().includes(q));
    list.replaceChildren();
    if (!rows.length) {
      list.append(el('p', 'empty', all.length ? 'No groups match that search yet. Why not start one?' : 'No groups listed yet. Be the first: add yours below.'));
      return;
    }
    for (const g of rows) {
      const card = el('article', 'grp');
      const main = el('div', 'grp-main');
      main.append(el('h3', '', g.name), el('p', 'grp-where', g.area + ' · ' + g.place), el('p', 'grp-when', g.meets));
      if (g.about) main.append(el('p', 'grp-about', g.about));
      const votes = el('div', 'grp-votes');
      const up = el('button', 'vote', '▲ ' + g.up); up.type = 'button'; up.setAttribute('aria-label', 'Upvote ' + g.name);
      const down = el('button', 'vote', '▼ ' + g.down); down.type = 'button'; down.setAttribute('aria-label', 'Downvote ' + g.name);
      const note = el('span', 'vote-note', '');
      const cast = async (dir) => {
        up.disabled = down.disabled = true;
        try {
          const r = await fetch('/api/groups/' + g.id + '/vote', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ dir, device }) });
          const j = await r.json();
          if (!r.ok) { note.textContent = j.error || 'Could not vote.'; return; }
          g.up = j.up; g.down = j.down;
          if (j.removed) all = all.filter((x) => x.id !== g.id);
          all.sort((a, b) => (b.up - b.down) - (a.up - a.down) || b.created - a.created);
          render();
        } catch (e) { note.textContent = 'Could not vote. Please try again.'; }
      };
      up.addEventListener('click', () => cast(1));
      down.addEventListener('click', () => cast(-1));
      votes.append(up, down, note);
      card.append(main, votes);
      list.append(card);
    }
  }

  async function load() {
    try {
      const r = await fetch('/api/groups');
      const j = await r.json();
      all = j.groups || [];
    } catch (e) { all = []; }
    render();
  }

  find.addEventListener('input', render);
  form.addEventListener('submit', async (ev) => {
    ev.preventDefault();
    const data = Object.fromEntries(new FormData(form).entries());
    msg.textContent = 'Adding…';
    try {
      const r = await fetch('/api/groups', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(data) });
      const j = await r.json();
      if (!r.ok) { msg.textContent = j.error || 'Could not add your group.'; return; }
      msg.textContent = 'Your group is up. God bless your gathering!';
      form.reset();
      load();
    } catch (e) { msg.textContent = 'Could not add your group. Please try again.'; }
  });
  load();
})();
