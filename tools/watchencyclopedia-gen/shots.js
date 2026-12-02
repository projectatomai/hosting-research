// Card pictures: screenshots every entry's stage (and the three framed apps) into the site's thumb/ folder.
//   node shots.js [slug ...]      (serves the built site itself; run build.py first, and again after)
const { chromium } = require('playwright'); const http = require('http'); const fs = require('fs'); const path = require('path'); const { execFileSync } = require('child_process');
const SITE = path.resolve(__dirname, '../../domain-sites/watchencyclopedia.org');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.png': 'image/png', '.json': 'application/json', '.glb': 'model/gltf-binary', '.txt': 'text/plain' };
const srv = http.createServer((q, r) => { let p = decodeURIComponent(q.url.split('?')[0]); if (p.endsWith('/')) p += 'index.html'; const f = path.join(SITE, p); if (!f.startsWith(SITE) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
(async () => {
  await new Promise(ok => srv.listen(8791, ok));
  const only = process.argv.slice(2).filter(a => !a.startsWith('--')), review = process.argv.includes('--review');
  const slugs = fs.readdirSync(path.join(SITE, 'exp')).map(f => f.replace('.js', ''));
  const pages = { movement: 'how-watches-work', quartz: 'movements', complications: 'complications', 'watch-styles': 'styles', materials: 'materials', 'watch-history': 'history', 'water-resistance': 'care' };
  const b = await chromium.launch(); const out = review ? process.env.OUT || '/tmp/we-review' : path.join(SITE, 'thumb'); fs.mkdirSync(out, { recursive: true });
  const errs = [];
  for (const s of slugs) {
    if (only.length && !only.includes(s)) continue;
    const pg = await b.newPage({ viewport: review ? { width: +(process.env.VW || 1180), height: 900 } : { width: 1000, height: 900 }, deviceScaleFactor: 1 });
    pg.on('pageerror', e => errs.push(s + ': ' + e.message)); pg.on('console', m => { if (m.type() === 'error') errs.push(s + ': ' + m.text()); });
    await pg.goto('http://localhost:8791/' + (pages[s] || s) + '/'); await pg.waitForTimeout(review ? 1800 : 2600);
    const png = path.join(out, s + '.png');
    if (review) { await pg.locator('.stage').first().screenshot({ path: png }); }
    else { await pg.locator('.stage .scr').first().screenshot({ path: png }); execFileSync('python3', ['-c', `from PIL import Image;im=Image.open(r'${png}').convert('RGB');im.thumbnail((720,720));im.save(r'${png.replace('.png', '.webp')}',quality=80)`]); fs.unlinkSync(png); }
    await pg.close();
  }
  if (errs.length) console.log('ERRORS\n' + errs.join('\n')); else console.log('no page errors');
  await b.close(); srv.close();
})();
