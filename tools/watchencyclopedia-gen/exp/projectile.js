WE.mount('projectile', function (S) {
  var C = S.C, ctx = S.ctx, shots = [], last = null;
  var ang = S.slider('Angle', 5, 85, 45, 1, function (v) { return v + '°'; }), spd = S.slider('Speed', 5, 50, 30, 1, function (v) { return v + ' m/s'; }), air = S.toggle('Air', false), grav = S.select('World', [['1.62', 'Moon'], ['3.71', 'Mars'], ['9.81', 'Earth']], '9.81');
  S.button('Launch', function () { var a = ang.v * Math.PI / 180; shots.push({ x: 0, y: 0, vx: spd.v * Math.cos(a), vy: spd.v * Math.sin(a), g: +grav.v, k: air.v ? .012 : 0, tr: [[0, 0]], top: 0, t: 0, done: false, lab: ang.v + '°' }); if (shots.length > 7) shots.shift(); });
  shots.push({ x: 0, y: 0, vx: 30 * Math.cos(1.05), vy: 30 * Math.sin(1.05), g: 9.81, k: 0, tr: [[0, 0]], top: 0, t: 0, done: false, lab: '60°' });
  S.button('Clear', function () { shots = []; last = null; });
  S.loop(function (dt) {
    S.clear(); var w = S.W, h = S.H, gy = h * .86, x0 = 30, maxR = Math.max(60, 50 * 50 / (+grav.v) * 1.05), sc = (w - 60) / maxR; if (+grav.v < 9) sc = (w - 60) / Math.max(260, spd.v * spd.v / (+grav.v) * 1.05);
    shots.forEach(function (s) { if (s.done) return; for (var i = 0; i < 6; i++) { var st = dt * 2.2 / 6, sp = Math.hypot(s.vx, s.vy); s.vx -= s.k * sp * s.vx * st; s.vy -= (s.g + s.k * sp * s.vy) * st; s.x += s.vx * st; s.y += s.vy * st; s.t += st; s.top = Math.max(s.top, s.y); if (s.y <= 0 && s.t > 0.05) { s.y = 0; s.done = true; last = s; break; } } s.tr.push([s.x, s.y]); });
    S.ln(0, gy, w, gy, C.dim, 2); for (var m = 0; m * sc < w; m += (sc > 2 ? 50 : sc > .5 ? 100 : 500)) { S.ln(x0 + m * sc, gy, x0 + m * sc, gy + 6, C.dim, 1); S.txt(m + ' m', x0 + m * sc, gy + 18, C.mut, 11, 'center'); }
    var a = ang.v * Math.PI / 180; ctx.save(); ctx.translate(x0, gy); ctx.rotate(-a); S.rr(0, -6, 38, 12, 3, C.mut); ctx.restore(); S.dot(x0, gy, 9, C.dim);
    shots.forEach(function (s, i) { ctx.beginPath(); s.tr.forEach(function (p) { ctx.lineTo(x0 + p[0] * sc, gy - p[1] * sc); }); ctx.strokeStyle = [C.acc, C.blue, C.green, C.pink, C.violet, C.teal, C.yellow][i % 7]; ctx.lineWidth = 2; ctx.stroke(); var p = s.tr[s.tr.length - 1]; S.dot(x0 + p[0] * sc, gy - p[1] * sc, 5, C.ink); if (s.done) S.txt(s.lab, x0 + p[0] * sc, gy - 12, C.mut, 11, 'center'); });
    S.say(last ? 'Landed <b>' + last.x.toFixed(0) + ' m</b> away after ' + last.t.toFixed(1) + ' seconds, reaching ' + last.top.toFixed(0) + ' m high. ' + (last.k ? 'With air, the path is no longer a clean arch and the best angle drops below 45°.' : 'With no air, 45° always goes farthest, and angles the same distance either side of 45° land in the same place.') : 'Set an angle and a speed, then launch. Leave the old paths on screen to compare.');
  });
});
