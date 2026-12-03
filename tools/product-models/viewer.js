// Tiny 3D viewer for our own .glb product models. Public domain (Unlicense).
// Usage: <button data-view-3d="lowline-chair.glb" data-target="id-of-box">, then this script. Drag to turn, scroll or pinch to zoom.
// Only one 3D view runs at a time; opening another puts the last one back to its drawing.
(() => {
  const VS = `attribute vec3 p;attribute vec3 n;uniform mat4 m;uniform mat4 v;varying vec3 vn;varying float vh;
void main(){vn=(m*vec4(n,0.)).xyz;vh=p.y;gl_Position=v*m*vec4(p,1.);}`;
  const FS = `precision mediump float;varying vec3 vn;varying float vh;uniform vec4 c;uniform float met;
void main(){vec3 N=normalize(vn);vec3 L=normalize(vec3(.45,.85,.6));float d=max(dot(N,L),0.);float f=.42+.58*d;
float s=pow(max(dot(reflect(-L,N),vec3(0.,0.,1.)),0.),24.)*met;gl_FragColor=vec4(c.rgb*f+s*.6,1.);}`;
  function mul(a, b) { const o = new Float32Array(16); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { let s = 0; for (let k = 0; k < 4; k++) s += a[k * 4 + j] * b[i * 4 + k]; o[i * 4 + j] = s; } return o; }
  function persp(f, a, n, fa) { const t = 1 / Math.tan(f / 2); return new Float32Array([t / a, 0, 0, 0, 0, t, 0, 0, 0, 0, (fa + n) / (n - fa), -1, 0, 0, 2 * fa * n / (n - fa), 0]); }
  function rotY(r) { const c = Math.cos(r), s = Math.sin(r); return new Float32Array([c, 0, -s, 0, 0, 1, 0, 0, s, 0, c, 0, 0, 0, 0, 1]); }
  function rotX(r) { const c = Math.cos(r), s = Math.sin(r); return new Float32Array([1, 0, 0, 0, 0, c, s, 0, 0, -s, c, 0, 0, 0, 0, 1]); }
  function trans(x, y, z) { return new Float32Array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, x, y, z, 1]); }

  async function load(url) {
    const buf = await (await fetch(url)).arrayBuffer(); const dv = new DataView(buf);
    const jl = dv.getUint32(12, true); const js = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 20, jl)));
    const bin = 20 + jl + 8; const out = [];
    let lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
    for (const pr of js.meshes[0].primitives) {
      const get = (i) => { const a = js.accessors[i], bv = js.bufferViews[a.bufferView]; return new Float32Array(buf, bin + bv.byteOffset, a.count * 3); };
      const pa = js.accessors[pr.attributes.POSITION]; lo = lo.map((v, k) => Math.min(v, pa.min[k])); hi = hi.map((v, k) => Math.max(v, pa.max[k]));
      const mat = js.materials[pr.material].pbrMetallicRoughness;
      out.push({ p: get(pr.attributes.POSITION), n: get(pr.attributes.NORMAL), c: mat.baseColorFactor, met: mat.metallicFactor || 0 });
    }
    return { prims: out, lo, hi };
  }

  async function view(cv) {
    const gl = cv.getContext('webgl', { antialias: true }); if (!gl) { cv.replaceWith(Object.assign(document.createElement('p'), { textContent: '3D needs a browser with WebGL turned on.' })); return; }
    cv._gl = gl;
    const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); return o; };
    const pg = gl.createProgram(); gl.attachShader(pg, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pg, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pg); gl.useProgram(pg);
    const M = await load(cv.dataset.glb);
    const bufs = M.prims.map(pr => { const b1 = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b1); gl.bufferData(gl.ARRAY_BUFFER, pr.p, gl.STATIC_DRAW); const b2 = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b2); gl.bufferData(gl.ARRAY_BUFFER, pr.n, gl.STATIC_DRAW); return { b1, b2, count: pr.p.length / 3, c: pr.c, met: pr.met }; });
    const ctr = M.lo.map((v, k) => (v + M.hi[k]) / 2); const size = Math.max(...M.hi.map((v, k) => v - M.lo[k]));
    let yaw = -0.6, pitch = 0.42, dist = size * 2.1, raf = 0;
    const L = { p: gl.getAttribLocation(pg, 'p'), n: gl.getAttribLocation(pg, 'n'), m: gl.getUniformLocation(pg, 'm'), v: gl.getUniformLocation(pg, 'v'), c: gl.getUniformLocation(pg, 'c'), met: gl.getUniformLocation(pg, 'met') };
    function draw() {
      raf = 0; const dpr = Math.min(devicePixelRatio || 1, 2); const w = cv.clientWidth * dpr, h = cv.clientHeight * dpr;
      if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
      gl.viewport(0, 0, w, h); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.enable(gl.DEPTH_TEST);
      const model = mul(rotX(pitch), mul(rotY(yaw), trans(-ctr[0], -ctr[1], -ctr[2])));
      const vp = mul(persp(0.7, w / h, size * 0.05, size * 20), trans(0, 0, -dist));
      gl.uniformMatrix4fv(L.m, false, model); gl.uniformMatrix4fv(L.v, false, vp);
      for (const b of bufs) {
        gl.bindBuffer(gl.ARRAY_BUFFER, b.b1); gl.enableVertexAttribArray(L.p); gl.vertexAttribPointer(L.p, 3, gl.FLOAT, false, 0, 0);
        gl.bindBuffer(gl.ARRAY_BUFFER, b.b2); gl.enableVertexAttribArray(L.n); gl.vertexAttribPointer(L.n, 3, gl.FLOAT, false, 0, 0);
        gl.uniform4fv(L.c, b.c); gl.uniform1f(L.met, b.met); gl.drawArrays(gl.TRIANGLES, 0, b.count);
      }
    }
    const req = () => { if (!raf) raf = requestAnimationFrame(draw); };
    const pts = new Map(); let pinch = 0;
    cv.style.touchAction = 'none';
    cv.addEventListener('pointerdown', e => { cv.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); });
    cv.addEventListener('pointermove', e => {
      if (!pts.has(e.pointerId)) return; const [px, py] = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
      if (pts.size === 2) { const [a, b] = [...pts.values()]; const d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pinch) dist = Math.max(size * 0.6, Math.min(size * 8, dist * pinch / d)); pinch = d; }
      else { yaw += (e.clientX - px) * 0.01; pitch = Math.max(-0.2, Math.min(1.45, pitch + (e.clientY - py) * 0.01)); }
      req();
    });
    const up = e => { pts.delete(e.pointerId); pinch = 0; };
    cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
    cv.addEventListener('wheel', e => { e.preventDefault(); dist = Math.max(size * 0.6, Math.min(size * 8, dist * Math.exp(e.deltaY * 0.001))); req(); }, { passive: false });
    new ResizeObserver(req).observe(cv); req();
  }
  let live = null;
  function close() {
    if (!live) return; const { cv, box, keep, btn } = live; live = null;
    const ext = cv._gl && cv._gl.getExtension('WEBGL_lose_context'); if (ext) ext.loseContext();
    box.replaceChildren(...keep); btn.textContent = 'Turn it in 3D'; btn.setAttribute('aria-pressed', 'false');
  }
  document.querySelectorAll('[data-view-3d]').forEach(btn => btn.addEventListener('click', () => {
    const box = document.getElementById(btn.dataset.target);
    if (live && live.btn === btn) { close(); return; }
    close();
    const cv = document.createElement('canvas'); cv.className = 'v3d'; cv.dataset.glb = btn.dataset.view3d;
    cv.setAttribute('aria-label', 'Turnable 3D model. Drag to turn, scroll to zoom.');
    live = { cv, box, btn, keep: [...box.childNodes] };
    box.replaceChildren(cv); btn.textContent = 'Show the drawing'; btn.setAttribute('aria-pressed', 'true');
    view(cv);
  }));
  document.querySelectorAll('canvas[data-glb]').forEach(view);
})();
