/* Live money widget v1: the U.S. debt ticking up, Bitcoin ticking live with a one-year graph, and what a dollar
   still buys, side by side. Markup: <div data-money-live></div> (optional data-money-live-api="/api/money-live").
   Numbers come from our own /api/money-live (functions/money-live.js), which reads public records. */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var whole = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 });
  var cents = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', minimumFractionDigits: 2, maximumFractionDigits: 2 });
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function short(n) {
    var a = Math.abs(n);
    if (a >= 1e12) return '$' + (n / 1e12).toFixed(a >= 1e13 ? 0 : 1) + 'T';
    if (a >= 1e9) return '$' + (n / 1e9).toFixed(0) + 'B';
    if (a >= 1e3) return '$' + (n / 1e3).toFixed(0) + 'K';
    return '$' + n.toFixed(0);
  }
  function svg(tag, attrs) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); return e; }

  // Line chart. pts = [[label, value], ...]. Returns {node, add(label, value)}.
  function chart(pts, color, fmtY, fmtX) {
    var W = 300, H = 120, L = 4, R = 4, T = 14, B = 16;
    var s = svg('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'ml-svg', role: 'img', 'aria-hidden': 'true' });
    var area = svg('path', { style: 'fill:' + color + ';fill-opacity:.12;stroke:none' });
    var line = svg('path', { style: 'fill:none;stroke:' + color, 'stroke-width': '2', 'stroke-linejoin': 'round', 'stroke-linecap': 'round' });
    var dot = svg('circle', { r: '3.2', style: 'fill:' + color });
    var hi = svg('text', { x: L, y: 10 }), lo = svg('text', { x: W / 2, y: H - 3, 'text-anchor': 'middle' });
    var x0 = svg('text', { x: L, y: H - 3 }), x1 = svg('text', { x: W - R, y: H - 3, 'text-anchor': 'end' });
    s.appendChild(svg('line', { x1: L, x2: W - R, y1: H - B, y2: H - B, class: 'ml-axis' }));
    [area, line, dot, hi, lo, x0, x1].forEach(function (n) { s.appendChild(n); });
    function draw() {
      if (pts.length < 2) return;
      var min = Infinity, max = -Infinity;
      pts.forEach(function (p) { if (p[1] < min) min = p[1]; if (p[1] > max) max = p[1]; });
      var pad = (max - min) * 0.06 || 1, y0 = min - pad, y1 = max + pad;
      var X = function (i) { return L + (W - L - R) * i / (pts.length - 1); };
      var Y = function (v) { return T + (H - T - B) * (1 - (v - y0) / (y1 - y0)); };
      var d = pts.map(function (p, i) { return (i ? 'L' : 'M') + X(i).toFixed(1) + ' ' + Y(p[1]).toFixed(1); }).join('');
      line.setAttribute('d', d);
      area.setAttribute('d', d + 'L' + X(pts.length - 1).toFixed(1) + ' ' + (H - B) + 'L' + L + ' ' + (H - B) + 'Z');
      dot.setAttribute('cx', X(pts.length - 1)); dot.setAttribute('cy', Y(pts[pts.length - 1][1]));
      hi.textContent = 'High ' + fmtY(max); lo.textContent = 'Low ' + fmtY(min);
      x0.textContent = fmtX(pts[0][0]); x1.textContent = fmtX(pts[pts.length - 1][0]);
    }
    draw();
    return { node: s, set: function (label, v) {
      var last = pts[pts.length - 1];
      if (last && last[0] === label) last[1] = v; else pts.push([label, v]);
      draw();
    } };
  }

  function card(kind, title, live) {
    var c = el('div', 'ml-card ' + kind);
    var k = el('div', 'ml-k'); if (live) k.appendChild(el('span', 'ml-live')); k.appendChild(document.createTextNode(title));
    var big = el('div', 'ml-big ml-wait', '…'), sub = el('div', 'ml-sub'), foot = el('div', 'ml-foot');
    c.appendChild(k); c.appendChild(big); c.appendChild(sub);
    return { c: c, big: big, sub: sub, foot: foot };
  }

  function mount(root) {
    if (root.__ml) return; root.__ml = 1;
    root.classList.add('money-live');
    root.setAttribute('aria-label', 'The U.S. debt, Bitcoin and the dollar, live');
    var api = root.getAttribute('data-money-live-api') || '/api/money-live';
    var debt = card('debt', 'U.S. debt, live', true);
    var btc = card('btc', 'Bitcoin, live', true);
    var usd = card('usd', 'What a dollar buys', false);
    [debt, btc, usd].forEach(function (x) { root.appendChild(x.c); });

    fetch(api, { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (data) {
      // U.S. debt: last official count, then grown second by second at the past year's pace.
      if (data.debt) {
        var D = data.debt, anchor = Date.parse(D.date + 'T23:59:59-05:00');
        debt.big.classList.remove('ml-wait');
        debt.sub.textContent = 'Growing about ' + whole.format(D.perSec) + ' every second, ' + short(D.perSec * 86400) + ' a day.';
        var dc = chart(D.series.map(function (p) { return [p[0], p[1]]; }), 'var(--ml-red)', short, function (s) { return s.slice(0, 4); });
        debt.c.appendChild(dc.node);
        debt.foot.textContent = 'Official count ' + D.date + ', ticking at the past year’s pace.';
        debt.c.appendChild(debt.foot);
        var tick = function () { debt.big.textContent = whole.format(D.amount + D.perSec * (Date.now() - anchor) / 1000); };
        tick(); setInterval(tick, reduce ? 1000 : 100);
      } else { debt.big.textContent = 'Not available right now'; }

      // Bitcoin: live price every few seconds on top of a one-year daily graph.
      var bc = null, shown = 0;
      if (data.btcHistory && data.btcHistory.length > 1) {
        bc = chart(data.btcHistory.slice(), 'var(--ml-gold)', short, function (s) { return s.slice(0, 7); });
        btc.c.appendChild(bc.node);
        var first = data.btcHistory[0][1];
        btc.foot.textContent = 'Past year, one point a day. Bitcoin swings a lot, up and down.';
        btc.c.appendChild(btc.foot);
        btc.first = first;
      }
      function showBtc(p) {
        if (!p || !p.price) return;
        var from = shown || p.price, to = p.price, t0 = performance.now();
        btc.big.classList.remove('ml-wait', 'up', 'down');
        if (shown && to !== shown) { void btc.big.offsetWidth; btc.big.classList.add(to > shown ? 'up' : 'down'); }
        shown = to;
        var step = function (t) {
          var k = reduce ? 1 : Math.min(1, (t - t0) / 900);
          btc.big.textContent = cents.format(from + (to - from) * k);
          if (k < 1) requestAnimationFrame(step);
        };
        requestAnimationFrame(step);
        if (btc.first) {
          var ch = (to / btc.first - 1) * 100;
          btc.sub.textContent = (ch >= 0 ? 'Up ' : 'Down ') + Math.abs(ch).toFixed(0) + '% over the past year. Only 21 million will ever exist.';
        } else { btc.sub.textContent = 'Only 21 million will ever exist.'; }
        if (bc) bc.set(new Date().toISOString().slice(0, 10), to);
      }
      showBtc(data.btc);
      if (!data.btc) btc.big.textContent = 'Not available right now';
      setInterval(function () {
        if (document.hidden) return;
        fetch(api + '?btc', { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (d) { showBtc(d.btc); }).catch(function () {});
      }, 5000);

      // The dollar: what one 1913 dollar buys today, and its slide over time.
      if (data.cpi && data.cpi.length > 1) {
        var base = data.cpi[0][1], now = data.cpi[data.cpi.length - 1][1];
        var y1971 = data.cpi.filter(function (p) { return p[0] === 1971; })[0];
        usd.big.classList.remove('ml-wait');
        usd.big.textContent = Math.round(base / now * 100) + '¢';
        usd.sub.textContent = 'A dollar from 1913 buys about ' + Math.round(base / now * 100) + ' cents of goods today.' +
          (y1971 ? ' Since 1971, when the dollar stopped being tied to gold, it has lost ' + Math.round((1 - y1971[1] / now) * 100) + '% of what it buys.' : '');
        var yearly = [];
        for (var i = 1; i < data.cpi.length; i++) {
          var a = data.cpi[i - 1], b = data.cpi[i];
          for (var y = a[0]; y < b[0]; y++) yearly.push([String(y), base / (a[1] + (b[1] - a[1]) * (y - a[0]) / (b[0] - a[0])) * 100]);
        }
        yearly.push([String(data.cpi[data.cpi.length - 1][0]), base / now * 100]);
        var uc = chart(yearly, 'var(--ml-green)',
          function (v) { return Math.round(v) + '¢'; }, function (s) { return s; });
        usd.c.appendChild(uc.node);
        usd.foot.textContent = 'What one 1913 dollar buys, in today’s cents. Prices through ' + (data.cpiLabel || 'last year') + '.';
        usd.c.appendChild(usd.foot);
      } else { usd.big.textContent = 'Not available right now'; }
    }).catch(function () {
      [debt, btc, usd].forEach(function (x) { x.big.textContent = 'Not available right now'; });
    });
  }

  function init() { Array.prototype.forEach.call(document.querySelectorAll('[data-money-live]'), mount); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
