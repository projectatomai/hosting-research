WE.mount('galton', function (S) {
  var C = S.C, ctx = S.ctx, balls = [], bins = [], total = 0, acc = 0;
  var rows = S.slider('Rows of pegs', 2, 16, 10, 1, null, reset), bias = S.slider('Chance of bouncing right', 10, 90, 50, 5, function (v) { return v + '%'; }, reset), rate = S.slider('Balls a second', 1, 200, 30, 1);
  S.button('Empty it', reset);
  function reset() { balls = []; bins = []; for (var i = 0; i <= rows.v; i++) bins.push(0); total = 0; }
  reset();
  function binom(n, k, p) { var c = 1; for (var i = 0; i < k; i++) c = c * (n - i) / (i + 1); return c * Math.pow(p, k) * Math.pow(1 - p, n - k); }
  S.loop(function (dt) {
    var w = S.W, h = S.H, n = rows.v, p = bias.v / 100, top = h * .06, ph = h * .5, gap = Math.min(w * .9 / (n + 2), ph / n), cx = w / 2, by = top + n * gap + gap * .5, bh = h - by - 26;
    acc += dt * rate.v; while (acc >= 1) { acc--; balls.push({ r: 0, k: 0, f: 0, nx: Math.random() < p ? 1 : 0 }); }
    S.clear();
    for (var r = 0; r < n; r++) for (var k = 0; k <= r; k++) S.dot(cx + (k - r / 2) * gap, top + (r + .5) * gap, Math.max(1.5, gap * .09), C.mut);
    var sp = Math.max(3, rate.v / 6);
    for (var i = balls.length - 1; i >= 0; i--) {
      var b = balls[i]; b.f += dt * sp;
      while (b.f >= 1 && b.r < n) { b.f -= 1; b.k += b.nx; b.r++; b.nx = Math.random() < p ? 1 : 0; }
      if (b.r >= n) { bins[b.k]++; total++; balls.splice(i, 1); continue; }
      var x1 = cx + (b.k - b.r / 2) * gap, x2 = cx + (b.k + b.nx - (b.r + 1) / 2) * gap, y = top + (b.r + b.f) * gap + gap * .1 - Math.sin(b.f * Math.PI) * gap * .22; if (b.r === 0 && b.f < 0) continue;
      S.dot(x1 + (x2 - x1) * b.f, y, Math.max(2, gap * .13), C.acc);
    }
    var mx = Math.max.apply(null, bins.concat([1])), pm = 0; for (k = 0; k <= n; k++) pm = Math.max(pm, binom(n, k, p)); var scale = Math.max(mx, total * pm);
    for (k = 0; k <= n; k++) { var x = cx + (k - n / 2) * gap, hh = bins[k] / scale * bh; S.rr(x - gap * .42, by + bh - hh, gap * .84, hh, 2, 'rgba(213,163,90,.75)'); if (gap > 26) S.txt(bins[k], x, by + bh + 12, C.mut, 10.5, 'center'); }
    if (total > 0) { ctx.beginPath(); for (k = 0; k <= n; k++) ctx.lineTo(cx + (k - n / 2) * gap, by + bh - binom(n, k, p) * total / scale * bh); ctx.strokeStyle = C.blue; ctx.lineWidth = 2; ctx.stroke(); for (k = 0; k <= n; k++) S.dot(cx + (k - n / 2) * gap, by + bh - binom(n, k, p) * total / scale * bh, 3, C.blue); }
    S.txt(total.toLocaleString('en-US') + ' balls', 14, 18, C.ink, 15, 'left', 700); S.txt('Blue line: what the math predicts', 14, 40, C.blue, 12);
    S.say('Every ball bounces left or right at each peg, by pure chance. No one can say where a single ball will land. Yet the pile always grows into the same <b>bell shape</b>, because there are many more paths to the middle than to the edges.');
  });
});
