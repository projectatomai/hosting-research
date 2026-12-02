WE.mount('complications', function (S) {
  var C = S.C, ctx = S.ctx, T = Date.now(), ch = 0, running = false, SYN = 29.530588853, REF = Date.UTC(2000, 0, 6, 18, 14);
  var date = S.toggle('Date', true), day = S.toggle('Day', false), moon = S.toggle('Moon phase', true), gmt = S.toggle('Second time zone', false), chr = S.toggle('Stopwatch', false);
  var bS = S.button('Start', function () { if (!chr.v) chr.set(true); running = !running; bS.textContent = running ? 'Stop' : 'Start'; });
  S.button('Reset', function () { ch = 0; running = false; bS.textContent = 'Start'; });
  var spd = S.slider('Time speed', 0, 100, 0, 1, function (v) { var m = Math.pow(10, v / 20); return m < 1.5 ? 'Real time' : m < 3600 ? Math.round(m / 60) < 1 ? Math.round(m) + ' seconds a second' : Math.round(m / 60) + ' minutes a second' : m < 86400 ? (m / 3600).toFixed(1) + ' hours a second' : (m / 86400).toFixed(1) + ' days a second'; });
  function hand(x, y, a, len, w, col, tail) { S.ln(x - (tail || 0) * Math.sin(a), y + (tail || 0) * Math.cos(a), x + len * Math.sin(a), y - len * Math.cos(a), col, w); }
  function drawMoon(x, y, r, p) {
    S.dot(x, y, r, '#1a2233'); var k = Math.cos(p * S.TAU), s = p < .5 ? 1 : -1; ctx.beginPath(); ctx.arc(x, y, r, -Math.PI / 2, Math.PI / 2, s < 0); ctx.ellipse(x, y, Math.abs(k) * r, r, 0, Math.PI / 2, -Math.PI / 2, (k > 0) === (s > 0)); ctx.fillStyle = '#f0e2b4'; ctx.fill(); S.ring(x, y, r, C.dim, 1);
  }
  S.loop(function (dt) {
    T += dt * 1000 * Math.pow(10, spd.v / 20); if (running) ch += dt;
    var d = new Date(T), w = S.W, h = S.H, x = w / 2, y = h / 2, r = Math.min(w, h) * .44;
    S.clear(); ctx.lineCap = 'round';
    S.dot(x, y, r, '#161a22'); S.ring(x, y, r, '#8d8676', 5);
    if (gmt.v) for (var g = 0; g < 24; g += 2) { var ga = g * S.TAU / 24; S.txt(String(g || 24), x + r * .93 * Math.sin(ga), y - r * .93 * Math.cos(ga), C.red, r * .055, 'center', 650); }
    for (var i = 0; i < 60; i++) { var a = i * S.TAU / 60, b = i % 5 === 0, o = gmt.v ? .86 : .93; S.ln(x + r * (b ? o - .1 : o - .04) * Math.sin(a), y - r * (b ? o - .1 : o - .04) * Math.cos(a), x + r * o * Math.sin(a), y - r * o * Math.cos(a), b ? C.ink : C.dim, b ? 3 : 1); }
    var fs = r * .085;
    if (day.v) { S.rr(x - r * .16, y - r * .52, r * .32, r * .13, 4, '#f1ece2'); S.txt(['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT'][d.getDay()], x, y - r * .455, '#14161a', fs, 'center', 700); }
    if (date.v) { S.rr(x + r * .44, y - r * .075, r * .2, r * .15, 4, '#f1ece2'); S.txt(String(d.getDate()), x + r * .54, y, '#14161a', fs, 'center', 700); }
    var age = (((T - REF) / 864e5) % SYN + SYN) % SYN;
    if (moon.v) drawMoon(x, y + r * .46, r * .15, age / SYN);
    if (chr.v) { var sx = x - r * .46, sr = r * .17; S.ring(sx, y, sr, C.dim, 1); for (var m = 0; m < 30; m += 5) { var ma = m * S.TAU / 30; S.ln(sx + sr * .8 * Math.sin(ma), y - sr * .8 * Math.cos(ma), sx + sr * Math.sin(ma), y - sr * Math.cos(ma), C.mut, 1); } hand(sx, y, (ch / 60 % 30) * S.TAU / 30, sr * .8, 2, C.blue); S.txt('30 min', sx, y + sr + 10, C.mut, r * .05, 'center'); }
    var sec = d.getSeconds() + d.getMilliseconds() / 1000, min = d.getMinutes() + sec / 60, hr = d.getHours() % 12 + min / 60;
    if (gmt.v) { var ua = (d.getUTCHours() + d.getUTCMinutes() / 60) * S.TAU / 24; hand(x, y, ua, r * .8, 2.5, C.red); var tx = x + r * .8 * Math.sin(ua), ty = y - r * .8 * Math.cos(ua); S.dot(tx, ty, 5, C.red); }
    hand(x, y, hr * S.TAU / 12, r * .5, 8, C.ink, r * .08); hand(x, y, min * S.TAU / 60, r * .76, 5, C.ink, r * .08);
    if (chr.v) hand(x, y, (ch % 60) * S.TAU / 60, r * .84, 2, C.blue, r * .16); else hand(x, y, Math.floor(sec * 8) / 8 * S.TAU / 60, r * .84, 1.6, C.acc, r * .16);
    S.dot(x, y, 6, C.ink); S.dot(x, y, 2.5, C.acc);
    var names = ['new moon', 'waxing crescent', 'first quarter', 'waxing gibbous', 'full moon', 'waning gibbous', 'last quarter', 'waning crescent'];
    S.say(d.toLocaleDateString(undefined, { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' }) + '. ' + (moon.v ? 'Moon: <b>' + names[Math.round(age / SYN * 8) % 8] + '</b>, ' + age.toFixed(1) + ' days old. ' : '') + (gmt.v ? 'The red hand circles once a day and shows <b>UTC</b> on the 24 hour ring. ' : '') + (chr.v ? 'Stopwatch: <b>' + Math.floor(ch / 60) + ':' + ('0' + (ch % 60).toFixed(1)).slice(-4) + '</b>.' : ''));
  });
});
