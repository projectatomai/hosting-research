WE.mount('quartz', function (S) {
  var C = S.C, ctx = S.ctx;
  var stage = S.slider('Divide by two, this many times', 0, 15, 0, 1, function (v) { return v + (v === 1 ? ' time' : ' times'); });
  S.button('Hear this stage', function () { var f = 32768 / Math.pow(2, stage.v); if (f <= 4096) S.tone(f, .9, 'square', .04); });
  function dial(x, y, r, ang, title, sub) {
    S.dot(x, y, r, '#151920'); S.ring(x, y, r, C.dim, 2);
    for (var i = 0; i < 60; i++) { var a = i * S.TAU / 60, b = i % 5 === 0; S.ln(x + r * (b ? .82 : .9) * Math.sin(a), y - r * (b ? .82 : .9) * Math.cos(a), x + r * .95 * Math.sin(a), y - r * .95 * Math.cos(a), b ? C.ink : C.dim, b ? 2 : 1); }
    S.ln(x - r * .15 * Math.sin(ang), y + r * .15 * Math.cos(ang), x + r * .86 * Math.sin(ang), y - r * .86 * Math.cos(ang), C.acc, 2.5); S.dot(x, y, 4, C.acc);
    S.txt(title, x, y + r + 18, C.ink, 14, 'center', 650); S.txt(sub, x, y + r + 36, C.mut, 12.5, 'center');
  }
  S.loop(function (dt, t) {
    S.clear(); var w = S.W, h = S.H, r = Math.min(w * .14, h * .15), y = h * .2;
    dial(w * .27, y, r, Math.floor(t * 8) / 8 * S.TAU / 60, 'Mechanical', '8 small steps a second');
    dial(w * .73, y, r, Math.floor(t) * S.TAU / 60, 'Quartz', '1 step a second');
    // divider chain
    var n = stage.v, f = 32768 / Math.pow(2, n), x0 = w * .06, x1 = w * .94, by = h * .72, bw = (x1 - x0) / 16;
    for (var i = 0; i <= 15; i++) { var on = i <= n, hh = h * .13 * (1 - i / 22); S.rr(x0 + i * bw + 2, by - hh, bw - 4, hh, 4, i === n ? C.acc : on ? 'rgba(213,163,90,.35)' : C.grid); if (!S.small() || i % 3 === 0 || i === 15) S.txt(i === 0 ? '32,768' : i === 15 ? '1' : String(32768 / Math.pow(2, i)), x0 + i * bw + bw / 2, by + 13, i === n ? C.ink : C.mut, S.small() ? 9 : 10.5, 'center'); }
    S.txt('Each box is a tiny circuit that halves the beat', x0, by - h * .13 - 12, C.mut, 12.5);
    // waveform for this stage (drawn slowed so you can see it)
    var wy = h * .9, amp = h * .045, vis = Math.max(.6, 12 / Math.pow(1.45, n)); ctx.beginPath();
    for (var x = x0; x <= x1; x += 2) { var ph = ((x - x0) / (x1 - x0) * vis * 6 - t * vis * 1.2) % 1; if (ph < 0) ph += 1; ctx.lineTo(x, wy + (ph < .5 ? -amp : amp)); }
    ctx.strokeStyle = C.blue; ctx.lineWidth = 2; ctx.stroke();
    S.say('After <b>' + n + '</b> ' + (n === 1 ? 'halving' : 'halvings') + ' the signal beats <b>' + f.toLocaleString() + ' times a second</b>.' + (n === 15 ? ' Exactly one pulse a second: that pulse moves the hand.' : n === 0 ? ' This is the raw crystal, far too fast to see or hear. Slide to divide it down.' : f > 4096 ? ' Still too high to hear comfortably.' : ' Press Hear this stage.'));
  });
});
