WE.mount('moon-phases', function (S) {
  var C = S.C, ctx = S.ctx, e = .9, grab = false, NAMES = ['New Moon', 'Waxing crescent', 'First quarter', 'Waxing gibbous', 'Full Moon', 'Waning gibbous', 'Last quarter', 'Waning crescent'];
  var play = S.toggle('Orbit', true), spd = S.slider('Speed', 1, 10, 3, 1, function (v) { return v + ' days a second'; });
  var G = function () { var sm = S.small(), w = S.W, h = S.H; return sm ? { ex: w / 2, ey: h * .3, R: Math.min(w * .3, h * .2), vx: w / 2, vy: h * .76, vr: Math.min(w, h) * .15 } : { ex: w * .34, ey: h / 2, R: Math.min(w * .2, h * .34), vx: w * .78, vy: h * .46, vr: Math.min(w * .13, h * .26) }; };
  S.pointer({ down: function (x, y) { grab = true; set(x, y); }, move: function (x, y, d) { if (d && grab) set(x, y); }, up: function () { grab = false; } });
  function set(x, y) { var g = G(); e = (Math.atan2(-(y - g.ey), x - g.ex) - Math.PI + S.TAU * 2) % S.TAU; }
  function moon(x, y, r, p) { S.dot(x, y, r, '#1a1f2b'); var k = Math.cos(p * S.TAU), s = p < .5 ? 1 : -1; ctx.beginPath(); ctx.arc(x, y, r, -Math.PI / 2, Math.PI / 2, s < 0); ctx.ellipse(x, y, Math.abs(k) * r, r, 0, Math.PI / 2, -Math.PI / 2, (k > 0) === (s > 0)); ctx.fillStyle = '#f2e7c4'; ctx.fill(); }
  S.loop(function (dt) {
    if (play.v && !grab) e = (e + dt * spd.v / 29.53 * S.TAU) % S.TAU;
    S.clear(); var g = G(), p = e / S.TAU, mx = g.ex + g.R * Math.cos(Math.PI + e), my = g.ey - g.R * Math.sin(Math.PI + e);
    for (var i = -3; i <= 3; i++) S.arrow(8, g.ey + i * g.R * .3, 8 + Math.min(46, S.W * .06), g.ey + i * g.R * .3, 'rgba(240,210,100,.7)', 1.5);
    S.txt('Sunlight', 10, g.ey - g.R * .9 - 22, C.yellow, 12);
    S.ring(g.ex, g.ey, g.R, 'rgba(255,255,255,.14)', 1);
    // Earth: lit half faces the Sun (left)
    var er = g.R * .2; S.dot(g.ex, g.ey, er, '#16283f'); ctx.beginPath(); ctx.arc(g.ex, g.ey, er, Math.PI / 2, -Math.PI / 2); ctx.fillStyle = C.blue; ctx.fill(); S.txt('Earth', g.ex, g.ey + er + 13, C.mut, 12, 'center');
    var mr = g.R * .11; S.dot(mx, my, mr, '#2a2f3a'); ctx.beginPath(); ctx.arc(mx, my, mr, Math.PI / 2, -Math.PI / 2); ctx.fillStyle = '#f2e7c4'; ctx.fill(); S.ring(mx, my, mr + 5, grab ? C.acc : 'rgba(213,163,90,.5)', 1.5);
    ctx.setLineDash([4, 5]); S.ln(g.ex, g.ey, mx, my, 'rgba(255,255,255,.3)', 1); ctx.setLineDash([]);
    moon(g.vx, g.vy, g.vr, p); S.txt('Seen from Earth', g.vx, g.vy - g.vr - 18, C.mut, 12.5, 'center');
    var nm = NAMES[Math.round(p * 8) % 8]; S.txt(nm, g.vx, g.vy + g.vr + 22, C.ink, S.small() ? 17 : 21, 'center', 700); S.txt('Day ' + (p * 29.53).toFixed(1) + ' of 29.5', g.vx, g.vy + g.vr + 46, C.mut, 13, 'center');
    S.say('<b>' + nm + '</b> &nbsp;The Sun always lights half of the Moon. ' + (Math.round((1 - Math.cos(e)) / 2 * 100)) + '% of the side facing us is lit right now. Drag the Moon around its orbit.');
  });
});
