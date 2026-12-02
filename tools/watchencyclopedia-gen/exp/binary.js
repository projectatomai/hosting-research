WE.mount('binary', function (S) {
  var C = S.C, ctx = S.ctx, v = 42, acc = 0, G = {};
  var cnt = S.toggle('Count up', false); S.button('Add 1', function () { v = (v + 1) % 256; }); S.button('Double it', function () { v = (v * 2) % 256; }); S.button('Clear', function () { v = 0; cnt.set(false); });
  S.pointer({ scroll: true, down: function (x, y) { if (y < G.y0 - 30 || y > G.y0 + G.bh + 10) return; var i = Math.floor((x - G.x0) / G.bw); if (i >= 0 && i < 8) { v ^= 1 << (7 - i); cnt.set(false); S.tone(300 + (7 - i) * 60, .08, 'triangle', .06); } } });
  S.loop(function (dt) {
    if (cnt.v) { acc += dt * 4; while (acc >= 1) { acc--; v = (v + 1) % 256; } }
    var w = S.W, h = S.H, sm = S.small(), bw = Math.min((w - 24) / 8, 110), bh = Math.min(bw * 1.25, h * .3), x0 = (w - bw * 8) / 2, y0 = h * .2; G.x0 = x0; G.bw = bw; G.y0 = y0; G.bh = bh;
    S.clear(); var parts = [];
    for (var i = 0; i < 8; i++) { var bit = (v >> (7 - i)) & 1, pv = 1 << (7 - i), x = x0 + i * bw; if (bit) parts.push(pv);
      S.txt(pv, x + bw / 2, y0 - 16, bit ? C.acc : C.dim, sm ? 12 : 15, 'center', 700);
      S.rr(x + 4, y0, bw - 8, bh, 10, bit ? C.acc : '#1b2028', bit ? null : C.dim); S.txt(bit, x + bw / 2, y0 + bh / 2 + 2, bit ? '#1a1206' : C.dim, Math.min(bw * .5, 54), 'center', 700); }
    var ty = y0 + bh + (sm ? 34 : 48);
    S.txt(parts.length ? parts.join(' + ') + ' =' : 'Nothing switched on =', w / 2, ty, C.mut, sm ? 12.5 : 15, 'center'); S.txt(v, w / 2, ty + (sm ? 40 : 56), C.ink, sm ? 44 : 64, 'center', 700);
    var ch = v >= 33 && v <= 126 ? String.fromCharCode(v) : v === 32 ? 'space' : null, by = ty + (sm ? 92 : 126), cw = Math.min(w * .3, 200), items = [['As a letter', ch || 'none'], ['In base 16', (v < 16 ? '0' : '') + v.toString(16).toUpperCase()], ['As a shade', '']];
    items.forEach(function (it, k) { var cx = w / 2 + (k - 1) * cw; S.txt(it[0], cx, by, C.mut, 11.5, 'center'); if (k === 2) S.rr(cx - 22, by + 12, 44, 26, 6, 'rgb(' + v + ',' + v + ',' + v + ')', C.dim); else S.txt(it[1], cx, by + 26, k === 0 && !ch ? C.dim : C.ink, sm ? 17 : 22, 'center', 700); });
    S.say('<b>Tap the switches.</b> Each one is a bit: off is 0, on is 1. Each place is worth twice the one to its right. Eight bits make a byte, which can hold any number from 0 to 255. Inside a computer, that one byte can stand for a number, a letter or a shade of gray. It all depends on how the program reads it.');
  });
});
