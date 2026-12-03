// Foldwell card designer. Pick a pop-up, write your words, choose colors, then preview it opening,
// save it in this browser, or download a free print-cut-fold template. No account, nothing sent anywhere.
(function () {
  'use strict';
  var root = document.getElementById('designer');
  if (!root) return;
  var $ = function (s) { return root.querySelector(s); };
  var KEY = 'foldwell-design-v1';
  var POPS = {
    heart: { name: 'Heart', d: 'M0 -20C-20 -60 -80 -40 -70 10C-60 50 -20 70 0 100C20 70 60 50 70 10C80 -40 20 -60 0 -20Z' },
    cake: { name: 'Cake', d: 'M-80 100V30H80V100ZM-60 30V-20H60V30ZM-40 -20V-50M0 -20V-60M40 -20V-50' },
    flowers: { name: 'Flowers', d: 'M-50 100V10M0 100V-20M50 100V20M-50 10m-24 0a24 24 0 1 0 48 0a24 24 0 1 0 -48 0M0 -20m-28 0a28 28 0 1 0 56 0a28 28 0 1 0 -56 0M50 20m-22 0a22 22 0 1 0 44 0a22 22 0 1 0 -44 0' },
    star: { name: 'Star', d: 'M0 -70L20 -15L78 -15L32 18L50 75L0 40L-50 75L-32 18L-78 -15L-20 -15Z' },
    tree: { name: 'Tree', d: 'M0 -80L60 0H30L75 60H-75L-30 0H-60ZM-12 60H12V100H-12Z' },
    house: { name: 'House', d: 'M-80 100V10L0 -60L80 10V100ZM-20 100V50H20V100Z' },
    balloon: { name: 'Balloons', d: 'M-40 -10m-30 0a30 38 0 1 0 60 0a30 38 0 1 0 -60 0M30 -30m-32 0a32 40 0 1 0 64 0a32 40 0 1 0 -64 0M-40 28L-10 100M30 10L-10 100' }
  };
  var OCC = {
    birthday: ['Happy birthday!', 'Wishing you a wonderful year ahead.'],
    thanks: ['Thank you', 'You made a real difference. Thank you.'],
    love: ['For you', 'Every day is better with you in it.'],
    congrats: ['Congratulations!', 'You did it. We are so proud of you.'],
    sympathy: ['Thinking of you', 'Sending love and comfort your way.'],
    holiday: ['Happy holidays', 'Warm wishes for a joyful season.'],
    hello: ['Hello!', 'Just thinking of you and wanted to say hi.']
  };
  var FONTS = { classic: 'Georgia, "Times New Roman", serif', clean: 'system-ui, sans-serif', hand: '"Comic Sans MS", "Segoe Print", cursive', bold: 'Impact, "Arial Black", sans-serif' };
  var state = { occasion: 'birthday', pop: 'cake', front: OCC.birthday[0], inside: OCC.birthday[1], card: '#fdf6e9', ink: '#2b2b2b', popc: '#e2574c', font: 'classic', open: false };
  try { var saved = JSON.parse(localStorage.getItem(KEY) || 'null'); if (saved && POPS[saved.pop]) state = Object.assign(state, saved, { open: false }); } catch (e) {}

  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  function lines(txt, max) {
    var words = String(txt).split(/\s+/), out = [], cur = '';
    words.forEach(function (w) { if ((cur + ' ' + w).trim().length > max) { if (cur) out.push(cur); cur = w; } else cur = (cur + ' ' + w).trim(); });
    if (cur) out.push(cur);
    return out.slice(0, 5);
  }
  function text(txt, x, y, size, max, color) {
    return lines(txt, max).map(function (l, i) {
      return '<text x="' + x + '" y="' + (y + i * size * 1.25) + '" font-size="' + size + '" text-anchor="middle" fill="' + color + '" font-family=\'' + FONTS[state.font] + '\'>' + esc(l) + '</text>';
    }).join('');
  }
  function frontSVG() {
    var p = POPS[state.pop];
    return '<svg viewBox="0 0 300 400" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Card front"><rect width="300" height="400" rx="8" fill="' + state.card + '" stroke="rgba(0,0,0,.15)"/>' +
      '<g transform="translate(150 150) scale(.75)"><path d="' + p.d + '" fill="' + state.popc + '" stroke="' + state.ink + '" stroke-width="3" fill-rule="evenodd"/></g>' +
      text(state.front, 150, 300, 28, 16, state.ink) + '</svg>';
  }
  function insideSVG() {
    var p = POPS[state.pop];
    var lift = state.open ? 1 : 0.15;
    return '<svg viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Card inside with the pop-up standing"><rect width="600" height="400" rx="8" fill="' + state.card + '" stroke="rgba(0,0,0,.15)"/>' +
      '<path d="M300 0V400" stroke="rgba(0,0,0,.12)" stroke-width="2"/>' +
      '<ellipse cx="300" cy="300" rx="120" ry="14" fill="rgba(0,0,0,.08)"/>' +
      '<g style="transition:transform .6s" transform="translate(300 ' + (300 - 110 * lift) + ') scale(' + (0.4 + 0.8 * lift) + ' ' + lift + ')"><path d="' + p.d + '" transform="translate(0 -100)" fill="' + state.popc + '" stroke="' + state.ink + '" stroke-width="3" fill-rule="evenodd"/></g>' +
      text(state.inside, 300, 345, 20, 34, state.ink) + '</svg>';
  }
  function render() {
    $('#df-front').innerHTML = frontSVG();
    $('#df-inside').innerHTML = insideSVG();
    $('#df-toggle').textContent = state.open ? 'Close the card' : 'Open the card';
    $('#df-inside').setAttribute('data-open', state.open ? '1' : '0');
  }
  // controls
  var pops = $('#df-pops');
  Object.keys(POPS).forEach(function (k) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'df-pop'; b.dataset.pop = k; b.setAttribute('aria-pressed', k === state.pop);
    b.innerHTML = '<svg viewBox="-100 -100 200 220" aria-hidden="true"><path d="' + POPS[k].d + '" fill="currentColor" fill-rule="evenodd"/></svg><span>' + POPS[k].name + '</span>';
    b.addEventListener('click', function () { state.pop = k; pops.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x.dataset.pop === k); }); render(); });
    pops.appendChild(b);
  });
  var occ = $('#df-occ');
  occ.value = state.occasion;
  occ.addEventListener('change', function () { state.occasion = occ.value; state.front = OCC[occ.value][0]; state.inside = OCC[occ.value][1]; $('#df-fronttxt').value = state.front; $('#df-insidetxt').value = state.inside; render(); });
  [['#df-fronttxt', 'front'], ['#df-insidetxt', 'inside'], ['#df-card', 'card'], ['#df-ink', 'ink'], ['#df-popc', 'popc'], ['#df-font', 'font']].forEach(function (p) {
    var el = $(p[0]); el.value = state[p[1]];
    el.addEventListener('input', function () { state[p[1]] = el.value; render(); });
  });
  $('#df-toggle').addEventListener('click', function () { state.open = !state.open; render(); });
  $('#df-save').addEventListener('click', function () {
    try { localStorage.setItem(KEY, JSON.stringify(state)); $('#df-msg').textContent = 'Saved in this browser. Come back anytime to keep working on it.'; }
    catch (e) { $('#df-msg').textContent = 'This browser would not let us save. Your design is still on screen.'; }
  });
  $('#df-print').addEventListener('click', function () {
    var p = POPS[state.pop];
    // Letter-size template, units in tenths of a millimeter-ish px. Solid = cut, dashed = fold.
    var svg = '<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="850" viewBox="0 0 1100 850"><rect width="1100" height="850" fill="#fff"/>' +
      '<text x="40" y="40" font-family="sans-serif" font-size="18" fill="#444">Foldwell print-and-fold template. Solid lines: cut. Dashed lines: fold. Glue the tabs of the pop-up to the inside, one each side of the center fold.</text>' +
      '<g transform="translate(40 70)"><rect width="600" height="400" fill="' + state.card + '" stroke="#000"/><path d="M300 0V400" stroke="#000" stroke-dasharray="8 6"/>' +
      '<g transform="translate(300 0)">' + frontSVG().replace(/^<svg[^>]*>/, '').replace('</svg>', '') + '</g>' +
      '<text x="150" y="215" font-family="sans-serif" font-size="14" text-anchor="middle" fill="#888">(back of card)</text></g>' +
      '<g transform="translate(40 500)"><rect width="600" height="300" fill="' + state.card + '" stroke="#000"/><path d="M300 0V300" stroke="#000" stroke-dasharray="8 6"/>' +
      text(state.inside, 300, 250, 20, 34, state.ink) + '<text x="300" y="30" font-family="sans-serif" font-size="14" text-anchor="middle" fill="#888">inside (print on the back of the card above)</text></g>' +
      '<g transform="translate(860 330)"><path d="' + p.d + '" fill="' + state.popc + '" stroke="#000" stroke-width="2" fill-rule="evenodd"/>' +
      '<path d="M-90 100H-10V130H-90ZM10 100H90V130H10Z" fill="#eee" stroke="#000"/><path d="M-90 100H90" stroke="#000" stroke-dasharray="8 6"/><path d="M0 -100V130" stroke="#000" stroke-dasharray="8 6"/>' +
      '<text x="0" y="160" font-family="sans-serif" font-size="14" text-anchor="middle" fill="#888">pop-up: fold in half on the center line, fold tabs back</text></g></svg>';
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([svg], { type: 'image/svg+xml' }));
    a.download = 'foldwell-card-template.svg';
    document.body.appendChild(a); a.click(); a.remove();
    $('#df-msg').textContent = 'Template downloaded. Print it on card stock, cut the solid lines and fold the dashed ones.';
  });
  render();
})();
