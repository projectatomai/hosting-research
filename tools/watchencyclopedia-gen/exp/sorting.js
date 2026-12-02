WE.mount('sorting', function (S) {
  var C = S.C, ctx = S.ctx, arr = [], ops = [], oi = 0, cmp = 0, mov = 0, hi = [], acc = 0, sorted = false, N = 60;
  var algo = S.select('Method', [['bubble', 'Bubble'], ['select', 'Selection'], ['insert', 'Insertion'], ['merge', 'Merge'], ['quick', 'Quick']], 'quick', shuffle);
  var size = S.slider('Bars', 10, 200, 60, 10, null, shuffle), spd = S.slider('Speed', 1, 100, 30, 1);
  S.button('Shuffle and sort again', shuffle);
  var SAY = { bubble: '<b>Bubble sort</b> walks the row over and over, swapping any two neighbors that are in the wrong order. Simple, and very slow on long rows.', select: '<b>Selection sort</b> scans the whole unsorted part for the smallest bar and moves it to the front. Then it does the same for the rest.', insert: '<b>Insertion sort</b> takes one bar at a time and slides it back into its place among the bars already sorted, the way most people sort a hand of cards.', merge: '<b>Merge sort</b> splits the row into halves, sorts each half, then zips the two sorted halves together. It stays fast however long the row gets.', quick: '<b>Quick sort</b> picks one bar, throws everything smaller to its left and everything larger to its right, then does the same on each side.' };
  function plan(a, kind) {
    var o = [], n = a.length, i, j;
    function c(x, y) { o.push([0, x, y]); return a[x] - a[y]; } function sw(x, y) { if (x === y) return; var t = a[x]; a[x] = a[y]; a[y] = t; o.push([1, x, y]); } function put(x, v) { a[x] = v; o.push([2, x, v]); }
    if (kind === 'bubble') { for (i = n - 1; i > 0; i--) { var any = false; for (j = 0; j < i; j++) if (c(j, j + 1) > 0) { sw(j, j + 1); any = true; } if (!any) break; } }
    else if (kind === 'select') { for (i = 0; i < n - 1; i++) { var m = i; for (j = i + 1; j < n; j++) if (c(j, m) < 0) m = j; sw(i, m); } }
    else if (kind === 'insert') { for (i = 1; i < n; i++) for (j = i; j > 0 && c(j - 1, j) > 0; j--) sw(j - 1, j); }
    else if (kind === 'merge') { (function ms(l, r) { if (r - l < 1) return; var mid = (l + r) >> 1; ms(l, mid); ms(mid + 1, r); var t = [], p = l, q = mid + 1; while (p <= mid && q <= r) { if (c(p, q) <= 0) t.push(a[p++]); else t.push(a[q++]); } while (p <= mid) t.push(a[p++]); while (q <= r) t.push(a[q++]); for (var k = 0; k < t.length; k++) put(l + k, t[k]); })(0, n - 1); }
    else { (function qs(l, r) { if (l >= r) return; var mid = (l + r) >> 1; sw(mid, r); var s = l; for (var k = l; k < r; k++) if (c(k, r) < 0) { sw(k, s); s++; } sw(s, r); qs(l, s - 1); qs(s + 1, r); })(0, n - 1); }
    return o;
  }
  function shuffle() { N = size.v; arr = []; for (var i = 0; i < N; i++) arr.push(i + 1); for (i = N - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = arr[i]; arr[i] = arr[j]; arr[j] = t; } ops = plan(arr.slice(), algo.v); oi = 0; cmp = 0; mov = 0; hi = []; sorted = false; acc = 0; }
  shuffle();
  S.loop(function (dt) {
    acc += dt * spd.v * spd.v * .12 * Math.max(1, N / 30); var beep = false;
    while (acc >= 1 && oi < ops.length) { acc--; var o = ops[oi++]; if (o[0] === 0) { cmp++; hi = [o[1], o[2], 0]; } else if (o[0] === 1) { var t = arr[o[1]]; arr[o[1]] = arr[o[2]]; arr[o[2]] = t; mov++; hi = [o[1], o[2], 1]; } else { arr[o[1]] = o[2]; mov++; hi = [o[1], -1, 1]; } }
    if (oi >= ops.length) { sorted = true; hi = []; acc = 0; }
    var w = S.W, h = S.H, x0 = 12, bw = (w - 24) / N, top = 48, bh = h - top - 8; S.clear();
    for (var i = 0; i < N; i++) { var v = arr[i] / N, col = sorted ? C.green : (i === hi[0] || i === hi[1]) ? (hi[2] ? C.red : C.ink) : 'hsl(' + (35 + v * 170) + ',55%,' + (48 + v * 12) + '%)'; ctx.fillStyle = col; ctx.fillRect(x0 + i * bw, top + bh * (1 - v), Math.max(1, bw - (bw > 4 ? 1 : 0)), bh * v); }
    S.txt(cmp.toLocaleString('en-US') + ' comparisons', 14, 18, C.ink, 14, 'left', 700); S.txt(mov.toLocaleString('en-US') + ' moves', 14, 38, C.mut, 12.5);
    if (sorted) S.txt('Sorted', w - 54, 18, C.green, 14, 'right', 700);
    S.say(SAY[algo.v] + ' Try all five on the same number of bars and compare the counts.');
  });
});
