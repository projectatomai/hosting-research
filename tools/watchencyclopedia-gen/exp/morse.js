WE.mount('morse', function (S) {
  var C = S.C, ctx = S.ctx, M = { A: '.-', B: '-...', C: '-.-.', D: '-..', E: '.', F: '..-.', G: '--.', H: '....', I: '..', J: '.---', K: '-.-', L: '.-..', M: '--', N: '-.', O: '---', P: '.--.', Q: '--.-', R: '.-.', S: '...', T: '-', U: '..-', V: '...-', W: '.--', X: '-..-', Y: '-.--', Z: '--..', 0: '-----', 1: '.----', 2: '..---', 3: '...--', 4: '....-', 5: '.....', 6: '-....', 7: '--...', 8: '---..', 9: '----.' };
  var inp = S.input('Type a message', 'SOS HELLO', function () { stop(); }, 24), wpm = S.slider('Speed', 5, 25, 12, 1, function (v) { return v + ' words a minute'; }, function () { stop(); });
  var t0 = -1, osc = []; function stop() { t0 = -1; osc.forEach(function (o) { try { o.stop(); } catch (e) { } }); osc = []; }
  function plan() { var u = 1.2 / wpm.v, t = 0, out = [], chars = inp.v.toUpperCase().split(''); chars.forEach(function (ch, ci) { if (ch === ' ') { t += 4 * u; return; } var code = M[ch]; if (!code) return; code.split('').forEach(function (s, si) { var d = (s === '.' ? 1 : 3) * u; out.push({ ci: ci, si: si, t: t, d: d }); t += d + u; }); t += 2 * u; }); return { ev: out, end: t }; }
  S.button('Play', function () { stop(); var p = plan(); p.ev.forEach(function (e) { var o = S.tone(620, e.d, 'sine', .14, e.t + .05); if (o) osc.push(o); }); t0 = S.t + .05; });
  S.button('Stop', stop);
  S.loop(function () {
    var w = S.W, h = S.H, sm = S.small(), chars = inp.v.toUpperCase().split(''), p = plan(), now = t0 < 0 ? -1 : S.t - t0; if (now > p.end) { t0 = -1; now = -1; }
    S.clear(); var pad = sm ? 10 : 24, tot = 0; chars.forEach(function (ch) { var cd = M[ch]; if (ch === ' ') tot += 4; else if (cd) { cd.split('').forEach(function (s) { tot += s === '.' ? 2 : 4; }); tot += 1.4; } }); var U = Math.max(sm ? 5 : 7, Math.min(sm ? 12 : 22, (w - 2 * pad) * (sm ? 3.2 : 1.6) / Math.max(tot, 1))), x = pad, lh = U * 7.5, y = Math.max(46, h * .2), active = {};
    p.ev.forEach(function (e) { if (now >= e.t && now < e.t + e.d) active[e.ci + '_' + e.si] = 1; });
    chars.forEach(function (ch, ci) { var code = M[ch]; if (ch === ' ') { x += U * 4; return; } if (!code) return; var cw = 0; code.split('').forEach(function (s) { cw += (s === '.' ? 1 : 3) * U + U; }); cw -= U; var bw = Math.max(cw, U * 2.4); if (x + bw > w - pad) { x = pad; y += lh; }
      var lit = false, cx = x; code.split('').forEach(function (s, si) { var on = active[ci + '_' + si], ww = (s === '.' ? 1 : 3) * U; if (on) lit = true; S.rr(cx, y + U * 2.2, ww, U, U / 2, on ? C.ink : C.acc); cx += ww + U; });
      S.txt(ch, x + cw / 2, y, lit ? C.ink : C.mut, U * 2.2, 'center', 700); x += bw + U * 2.4; });
    if (!chars.some(function (c) { return M[c]; })) S.txt('Type letters or numbers below.', w / 2, h / 2, C.mut, 14, 'center');
    if (now >= 0) { var any = Object.keys(active).length > 0; S.dot(w - 70, 22, 9, any ? C.yellow : '#2a2f38'); if (any) S.ring(w - 70, 22, 14, 'rgba(240,210,100,.4)', 2); }
    S.say('Morse code spells every letter with short and long signals, called dots and dashes. A dash lasts as long as three dots. Common letters get short codes: <b>E is a single dot</b>, T is a single dash. Press Play to hear your message.');
  });
});
