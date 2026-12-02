// Site shell (header, nav, theme, footer) shared by every page, plus Markdown and diff rendering.
import { NO_ORPHANS } from './static';

export const esc = (s: unknown) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
export const SITE = 'https://branchwell.ai';

export const LOGO = `<svg aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#1f6b43"/><path d="M17 39V9" fill="none" stroke="#f3f8f1" stroke-width="3.6" stroke-linecap="round"/><path d="M17 30c0-7 5-9 12-10" fill="none" stroke="#f3f8f1" stroke-width="3.6" stroke-linecap="round"/><circle cx="17" cy="11" r="4" fill="#f3f8f1"/><circle cx="31" cy="20" r="4.6" fill="#f2b84b"/></svg>`;
const FAVICON = 'data:image/svg+xml,' + encodeURIComponent(LOGO.replace(' aria-hidden="true"', ''));

const CSS = `*{box-sizing:border-box}:root{--bg:#f7f8f3;--fg:#17221b;--mut:#536258;--card:#ffffff;--line:#dfe5dc;--a:#1f6b43;--aT:#ffffff;--soft:#e8f0e6;--warn:#9a3b1c;--ok:#1f6b43;--amber:#a86a0c;--code:#f0f3ee}
@media (prefers-color-scheme:dark){:root{--bg:#0e1511;--fg:#e7efe8;--mut:#a3b4a8;--card:#152019;--line:#26352c;--a:#71d39b;--aT:#0e1511;--soft:#1b2a21;--warn:#ff9d7a;--ok:#71d39b;--amber:#f2b84b;--code:#111a14}}
html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
img{max-width:100%;height:auto}.wrap{max-width:1160px;margin:0 auto;padding:0 20px}a{color:inherit}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:var(--a);color:var(--aT);padding:10px 16px;border-radius:999px;z-index:9}
a:focus-visible,button:focus-visible,summary:focus-visible,input:focus-visible,textarea:focus-visible,select:focus-visible{outline:3px solid var(--a);outline-offset:3px;border-radius:6px}
header{display:flex;align-items:center;justify-content:space-between;padding:18px 0;gap:16px;flex-wrap:wrap}
.brand{font-weight:800;font-size:22px;letter-spacing:-.02em;color:var(--fg);text-decoration:none;display:flex;align-items:center;gap:10px;min-height:48px}.brand svg{width:38px;height:38px}
nav{display:flex;gap:4px;flex-wrap:wrap;align-items:center}nav a{color:var(--mut);text-decoration:none;font-size:15px;font-weight:600;padding:12px 14px;border-radius:999px;min-height:48px;display:inline-flex;align-items:center}nav a:hover,nav a[aria-current]{color:var(--fg);background:var(--soft)}
nav a.me{border:1.5px solid var(--line);color:var(--fg)}
.hero{display:grid;grid-template-columns:1.1fr 1fr;gap:40px;align-items:center;padding:28px 0 56px}
.eyebrow{display:inline-block;font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.12em;color:var(--a);margin:0 0 14px}
h1{font-size:clamp(40px,6.2vw,70px);line-height:1.02;margin:0 0 20px;letter-spacing:-.04em}h1.sm{font-size:clamp(32px,4.6vw,52px)}h1.xs{font-size:clamp(26px,3.4vw,38px);margin:0 0 8px}
.lede{font-size:20px;color:var(--mut);max-width:620px;margin:0 0 28px}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:12px 24px;border-radius:999px;background:var(--a);color:var(--aT);text-decoration:none;font-weight:700;border:0;cursor:pointer;font:inherit;font-weight:700}
.btn.ghost{background:transparent;color:var(--fg);border:1.5px solid var(--line)}.btn.sm{min-height:40px;padding:8px 16px;font-size:15px}.btn[disabled]{opacity:.5;cursor:default}
h2{font-size:clamp(28px,4vw,42px);letter-spacing:-.03em;line-height:1.1;margin:0 0 12px}h3{line-height:1.25}
.sec{padding:56px 0;border-top:1px solid var(--line)}p.sub{color:var(--mut);max-width:700px;margin:0 0 28px;font-size:18px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px}.card h3{font-size:19px;margin:0 0 6px}.card p{margin:0;color:var(--mut)}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;padding:0;margin:0;list-style:none}
.steps li{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px}.steps li:before{counter-increment:s;content:counter(s);display:inline-grid;place-items:center;width:36px;height:36px;border-radius:50%;background:var(--a);color:var(--aT);font-weight:700;margin-bottom:10px}
.steps b{display:block;font-size:19px;margin:0 0 6px}.steps span{color:var(--mut)}
.band{background:var(--a);color:var(--aT);border-radius:28px;padding:40px;display:grid;grid-template-columns:1.2fr 1fr;gap:28px;align-items:center}
.band h2{color:var(--aT)}.band p{opacity:.92;margin:0 0 14px;font-size:18px}.band .btn{background:var(--aT);color:var(--a)}
.prose{max-width:780px}.prose p,.prose li{color:var(--mut);font-size:18px}.prose h2{margin-top:44px}.prose h3{font-size:22px;margin:28px 0 6px;color:var(--fg)}.prose strong,.prose b{color:var(--fg)}
pre,code{font:14px/1.55 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}code{background:var(--code);border:1px solid var(--line);border-radius:6px;padding:1px 6px}
pre{background:var(--code);border:1px solid var(--line);border-radius:14px;padding:14px 16px;overflow:auto;color:var(--fg)}pre code{background:none;border:0;padding:0}
.copy{display:flex;gap:8px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:6px 6px 6px 16px;max-width:560px}.copy code{border:0;background:none;padding:0;flex:1;min-width:0;overflow:auto;white-space:nowrap}
.notice{background:var(--soft);border-radius:18px;padding:16px 20px;font-size:16px;margin:0 0 24px;max-width:780px}.notice b{color:var(--a)}
.err{color:var(--warn);font-weight:600}
table.list{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;font-size:15px}
table.list td,table.list th{padding:11px 14px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}table.list tr:last-child td{border-bottom:0}table.list th{font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:var(--mut)}
table.list a{text-decoration:none;font-weight:600}table.list a:hover{text-decoration:underline}table.list .m{color:var(--mut)}table.list .r{text-align:right;white-space:nowrap}
.crumbs{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:16px;margin:0 0 14px;color:var(--mut)}.crumbs a{font-weight:700;color:var(--fg)}
.bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin:0 0 16px}
.tabs{display:flex;gap:6px;flex-wrap:wrap}.tabs a{padding:8px 16px;border-radius:999px;text-decoration:none;font-weight:600;font-size:15px;color:var(--mut);border:1.5px solid var(--line)}.tabs a[aria-current]{background:var(--soft);color:var(--fg);border-color:transparent}
.tag{display:inline-block;padding:2px 10px;border-radius:999px;font-size:12px;font-weight:700;letter-spacing:.02em;background:var(--soft);color:var(--fg);white-space:nowrap}
.tag.new{background:#fff1d6;color:#7a4a00}.tag.kept{background:#dff3e6;color:#145232}.tag.removed{background:#fbe1d8;color:#8a2a0c}.tag.system{background:var(--soft);color:var(--mut)}
@media (prefers-color-scheme:dark){.tag.new{background:#3a2a0a;color:#f6cf86}.tag.kept{background:#163a26;color:#9fe3bb}.tag.removed{background:#3d1a10;color:#ffb39a}}
.votes{display:inline-flex;gap:6px;align-items:center}.votes form{display:inline}.votes button{min-height:36px;min-width:52px;padding:4px 12px;border-radius:999px;border:1.5px solid var(--line);background:var(--card);color:var(--fg);font:inherit;font-size:14px;font-weight:700;cursor:pointer}
.votes button[aria-pressed=true]{background:var(--a);color:var(--aT);border-color:var(--a)}.votes button:disabled{opacity:.55;cursor:default}
.md{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:8px 28px 20px;overflow-wrap:anywhere}.md img{max-width:100%;border-radius:12px}.md h1{font-size:34px;margin:18px 0 10px}.md h2{font-size:26px;margin:28px 0 8px}.md h3{font-size:20px;margin:22px 0 6px}
.md p,.md li{color:var(--fg);font-size:16px}.md table{border-collapse:collapse}.md td,.md th{border:1px solid var(--line);padding:6px 10px}.md blockquote{margin:0;padding:4px 16px;border-left:4px solid var(--line);color:var(--mut)}
.src{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:auto}.src table{border-collapse:collapse;width:100%}.src td{padding:0 12px;font:13px/1.55 ui-monospace,SFMono-Regular,Menlo,monospace;white-space:pre;vertical-align:top}.src td.n{color:var(--mut);text-align:right;user-select:none;width:1%;border-right:1px solid var(--line)}
.diff .add{background:rgba(46,160,67,.14)}.diff .del{background:rgba(220,70,40,.14)}.diff .hunk td{color:var(--mut);background:var(--soft)}
.file{margin:0 0 18px}.file h3{font-size:15px;margin:0 0 8px;font-family:ui-monospace,Menlo,monospace;font-weight:600}
form.stack{display:grid;gap:12px;max-width:520px}form.stack label{font-weight:700}form.stack input,form.stack textarea{width:100%;font:inherit;padding:12px 14px;border-radius:14px;border:1.5px solid var(--line);background:var(--card);color:var(--fg)}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:28px}.muted{color:var(--mut)}.small{font-size:14px}
.diagram{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:20px}.diagram svg{width:100%;height:auto;display:block}
main,.hero>*,.grid2>*,.band>*,.prose{min-width:0}pre{max-width:100%}
footer{border-top:1px solid var(--line);padding:24px 0 40px;color:var(--mut);font-size:14px;display:flex;gap:10px 18px;flex-wrap:wrap;align-items:center;margin-top:56px}footer a{padding:10px 0}
@media (max-width:860px){.hero,.band,.grid2{grid-template-columns:1fr}.hero{padding-top:8px}table.list .hide{display:none}.md{padding:4px 16px 16px}}`;

export interface PageOpts { title: string; description?: string; path: string; body: string; me?: { handle: string } | null; head?: string; noindex?: boolean; current?: string; scripts?: string[] }

const NAV: [string, string][] = [['/companies', 'Companies'], ['/repos', 'Projects'], ['/how-to-pull', 'How to pull'], ['/how-to-contribute', 'How to contribute'], ['/rules', 'How votes work'], ['/features', 'For apps'], ['/careers', 'Careers']];

export function page(o: PageOpts): Response {
  const title = o.path === '/' ? o.title : `${o.title} | Branchwell`;
  const desc = o.description || 'Branchwell hosts open Git repositories. Anyone can pull. Anyone signed in can push. People vote on each commit.';
  const url = SITE + o.path;
  const nav = NAV.map(([h, t]) => `<a href="${h}"${o.current === h ? ' aria-current="page"' : ''}>${t}</a>`).join('') +
    (o.me ? `<a class="me" href="/account">${esc(o.me.handle)}</a>` : `<a class="me" href="/signin">Sign in</a>`);
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(title)}</title><meta name="description" content="${esc(desc)}"><link rel="canonical" href="${esc(url)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Branchwell"><meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(desc)}"><meta property="og:url" content="${esc(url)}">
<meta name="twitter:card" content="summary"><meta name="twitter:title" content="${esc(title)}"><meta name="twitter:description" content="${esc(desc)}">
${o.noindex ? '<meta name="robots" content="noindex">' : ''}<meta name="theme-color" content="#f7f8f3" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#0e1511" media="(prefers-color-scheme: dark)">
<link rel="icon" href="${FAVICON}"><style>${CSS}</style>${o.head || ''}${NO_ORPHANS}</head>
<body><a class="skip" href="#main">Skip to content</a><div class="wrap">
<header><a class="brand" href="/" aria-label="Branchwell home">${LOGO}Branchwell</a><nav aria-label="Main">${nav}</nav></header>
<main id="main">${o.body}</main>
<footer><span>Branchwell</span><a href="/companies">Companies</a><a href="/branchwell/source">Source</a><a href="/research">Research</a><a href="/careers">Careers</a><a href="/privacy">Privacy</a></footer>
</div>${(o.scripts || []).map((s) => `<script src="${s}" defer></script>`).join('')}</body></html>`;
  return new Response(html, { headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': o.me ? 'private, no-store' : 'no-cache', ...SECURITY } });
}

export const SECURITY = {
  'x-content-type-options': 'nosniff', 'referrer-policy': 'strict-origin-when-cross-origin', 'x-frame-options': 'DENY',
  'content-security-policy': "default-src 'self'; img-src 'self' data: https:; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; connect-src 'self' https://projectatom.ai; frame-ancestors 'none'; base-uri 'self'; form-action 'self'",
};

export function ago(ms: number): string {
  const s = Math.max(1, Math.round((Date.now() - ms) / 1000));
  if (s < 60) return 'just now';
  const m = Math.round(s / 60); if (m < 60) return `${m} min ago`;
  const h = Math.round(m / 60); if (h < 48) return `${h} hour${h === 1 ? '' : 's'} ago`;
  const d = Math.round(h / 24); if (d < 60) return `${d} days ago`;
  return new Date(ms).toISOString().slice(0, 10);
}
export const sizeText = (n: number) => n < 1024 ? `${n} B` : n < 1048576 ? `${(n / 1024).toFixed(1)} KB` : `${(n / 1048576).toFixed(1)} MB`;

// ---------- Markdown (safe: everything is escaped first) ----------
export function markdown(src: string, linkBase = '', rawBase = ''): string {
  const fix = (u: string, raw: boolean) => {
    if (/^(https?:|mailto:|#)/i.test(u)) return u;
    if (/^javascript:/i.test(u)) return '#';
    if (u.startsWith('/')) return u;
    return (raw ? rawBase : linkBase) + u.replace(/^\.\//, '');
  };
  const inline = (t: string) => {
    const codes: string[] = [];
    t = t.replace(/`([^`]+)`/g, (_, c) => { codes.push(`<code>${esc(c)}</code>`); return `\u0000${codes.length - 1}\u0000`; });
    t = esc(t);
    t = t.replace(/!\[([^\]]*)\]\(([^)\s]+)\)/g, (_, alt, u) => `<img src="${esc(fix(u.replace(/&amp;/g, '&'), true))}" alt="${alt}" loading="lazy">`);
    t = t.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, txt, u) => { const h = fix(u.replace(/&amp;/g, '&'), false); return `<a href="${esc(h)}"${/^https?:/.test(h) ? ' rel="noopener nofollow ugc"' : ''}>${txt}</a>`; });
    t = t.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>').replace(/(^|[^*])\*([^*\s][^*]*)\*/g, '$1<em>$2</em>');
    t = t.replace(/(^|[\s(])(https?:\/\/[^\s<)]+)/g, (_, p, u) => `${p}<a href="${u}" rel="noopener nofollow ugc">${u}</a>`);
    return t.replace(/\u0000(\d+)\u0000/g, (_, i) => codes[+i]);
  };
  const lines = src.replace(/\r\n?/g, '\n').split('\n');
  const out: string[] = [];
  let i = 0;
  while (i < lines.length) {
    const l = lines[i];
    if (/^```/.test(l)) { const buf: string[] = []; i++; while (i < lines.length && !/^```/.test(lines[i])) buf.push(lines[i++]); i++; out.push(`<pre><code>${esc(buf.join('\n'))}</code></pre>`); continue; }
    const h = l.match(/^(#{1,6})\s+(.*)$/); if (h) { const n = h[1].length; const id = h[2].toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); out.push(`<h${n} id="${id}">${inline(h[2])}</h${n}>`); i++; continue; }
    if (/^\s*(---|\*\*\*)\s*$/.test(l)) { out.push('<hr>'); i++; continue; }
    if (/^\s*$/.test(l)) { i++; continue; }
    if (/^>/.test(l)) { const buf: string[] = []; while (i < lines.length && /^>/.test(lines[i])) buf.push(lines[i++].replace(/^>\s?/, '')); out.push(`<blockquote>${markdown(buf.join('\n'), linkBase, rawBase)}</blockquote>`); continue; }
    if (/^\|/.test(l) && i + 1 < lines.length && /^\|?\s*:?-+/.test(lines[i + 1])) {
      const row = (s: string) => s.replace(/^\||\|$/g, '').split('|').map((c) => c.trim());
      const head = row(l); i += 2; const rows: string[][] = [];
      while (i < lines.length && /^\|/.test(lines[i])) rows.push(row(lines[i++]));
      out.push(`<table><thead><tr>${head.map((c) => `<th>${inline(c)}</th>`).join('')}</tr></thead><tbody>${rows.map((r) => `<tr>${r.map((c) => `<td>${inline(c)}</td>`).join('')}</tr>`).join('')}</tbody></table>`);
      continue;
    }
    if (/^\s*([-*+]|\d+\.)\s+/.test(l)) {
      const ordered = /^\s*\d+\./.test(l);
      const items: string[] = []; let cur: string[] | null = null;
      const base = l.match(/^\s*/)![0].length;
      while (i < lines.length) {
        const x = lines[i];
        const m = x.match(/^(\s*)([-*+]|\d+\.)\s+(.*)$/);
        if (m && m[1].length <= base) { if (cur) items.push(cur.join('\n')); cur = [m[3]]; i++; continue; }
        if (/^\s*$/.test(x)) {
          const nx = lines[i + 1];
          if (nx !== undefined && (/^\s+\S/.test(nx) || (/^\s*([-*+]|\d+\.)\s+/.test(nx) && ordered === /^\s*\d+\./.test(nx)))) { i++; continue; }
          break;
        }
        if (cur && /^\s+\S/.test(x)) { cur.push(x.replace(/^\s{1,4}/, '')); i++; continue; }
        break;
      }
      cur = cur || [];
      if (cur.length) items.push(cur.join('\n'));
      const tag = ordered ? 'ol' : 'ul';
      out.push(`<${tag}>${items.map((it) => { const [first, ...rest] = it.split('\n'); const sub = rest.join('\n').trim(); return `<li>${inline(first.replace(/ {2}$/, ''))}${sub ? (/^\s*([-*+]|\d+\.)\s/.test(sub) ? markdown(sub, linkBase, rawBase) : '<br>' + sub.split('\n').map((s) => inline(s.trim())).join('<br>')) : ''}</li>`; }).join('')}</${tag}>`);
      continue;
    }
    const buf: string[] = [];
    while (i < lines.length && !/^\s*$/.test(lines[i]) && !/^(#{1,6}\s|```|>|\|)/.test(lines[i]) && !/^\s*([-*+]|\d+\.)\s+/.test(lines[i])) buf.push(lines[i++]);
    out.push(`<p>${buf.map((s, k) => inline(s.trimEnd()) + (k < buf.length - 1 ? (/ {2}$/.test(s) ? '<br>' : ' ') : '')).join('')}</p>`);
  }
  return out.join('\n');
}

// ---------- line diff ----------
export function diffLines(a: string, b: string): { t: ' ' | '+' | '-'; s: string; na?: number; nb?: number }[] {
  const A = a ? a.replace(/\n$/, '').split('\n') : [], B = b ? b.replace(/\n$/, '').split('\n') : [];
  let p = 0; while (p < A.length && p < B.length && A[p] === B[p]) p++;
  let sa = A.length, sb = B.length; while (sa > p && sb > p && A[sa - 1] === B[sb - 1]) { sa--; sb--; }
  const a2 = A.slice(p, sa), b2 = B.slice(p, sb);
  const mid: { t: ' ' | '+' | '-'; s: string }[] = [];
  if (a2.length * b2.length > 4_000_000) { a2.forEach((s) => mid.push({ t: '-', s })); b2.forEach((s) => mid.push({ t: '+', s })); }
  else {
    const n = a2.length, m = b2.length; const L = Array.from({ length: n + 1 }, () => new Uint32Array(m + 1));
    for (let x = n - 1; x >= 0; x--) for (let y = m - 1; y >= 0; y--) L[x][y] = a2[x] === b2[y] ? L[x + 1][y + 1] + 1 : Math.max(L[x + 1][y], L[x][y + 1]);
    let x = 0, y = 0;
    while (x < n || y < m) {
      if (x < n && y < m && a2[x] === b2[y]) { mid.push({ t: ' ', s: a2[x] }); x++; y++; }
      else if (x < n && (y >= m || L[x + 1][y] >= L[x][y + 1])) mid.push({ t: '-', s: a2[x++] });
      else mid.push({ t: '+', s: b2[y++] });
    }
  }
  const all = [...A.slice(0, p).map((s) => ({ t: ' ' as const, s })), ...mid, ...A.slice(sa).map((s) => ({ t: ' ' as const, s }))];
  let na = 1, nb = 1;
  return all.map((r) => { const o = { ...r, na: r.t !== '+' ? na : undefined, nb: r.t !== '-' ? nb : undefined }; if (r.t !== '+') na++; if (r.t !== '-') nb++; return o; });
}

export function diffHtml(a: string, b: string): string {
  const rows = diffLines(a, b);
  const keep = new Array(rows.length).fill(false);
  rows.forEach((r, i) => { if (r.t !== ' ') for (let k = Math.max(0, i - 3); k <= Math.min(rows.length - 1, i + 3); k++) keep[k] = true; });
  let out = ''; let gap = false; let shown = 0;
  rows.forEach((r, i) => {
    if (!keep[i]) { gap = true; return; }
    if (gap && out) out += `<tr class="hunk"><td class="n"></td><td class="n"></td><td>&#8943;</td></tr>`;
    gap = false;
    if (shown++ > 1500) return;
    out += `<tr class="${r.t === '+' ? 'add' : r.t === '-' ? 'del' : ''}"><td class="n">${r.na ?? ''}</td><td class="n">${r.nb ?? ''}</td><td>${r.t === ' ' ? ' ' : r.t} ${esc(r.s)}</td></tr>`;
  });
  return out ? `<div class="src diff"><table>${out}</table></div>` : '<p class="muted">No text changes.</p>';
}
