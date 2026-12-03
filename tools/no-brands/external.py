#!/usr/bin/env python3
"""No credits, no outbound links, no outside brands for a site that lives in its own repo (Brad 2026-12-03).

python3 tools/no-brands/external.py SITE_DIR [--check]
Runs sweep.clean() on every served .html file under SITE_DIR (skips node_modules, dist, tools, tests),
plus the app-site wording below (our apps run on computers, phones and tablets; no outside brand names).
JS/TS sources are not touched: grep them and fix by hand.
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sweep as S  # noqa: E402

SKIP = {'node_modules', '.git', 'dist', 'tools', 'test', 'tests', 'e2e', '.wrangler', 'native', 'supabase', 'docs',
        'scripts', 'playwright-report', 'test-results', 'video-production', 'output', 'temp', '.next', 'out'}

# hand-written wording for app sites, applied to text before the generic brand swaps
APP_PHRASES = [
    ('macOS, Windows and Linux', 'any computer'), ('Mac, Windows and Linux', 'any computer'), ('Mac, Windows, and Linux', 'any computer'),
    ('Windows and Linux', 'other computers'), ('Windows or Linux', 'other computers'),
    ('for Mac, iPhone and iPad', 'for your computer'), ('for Mac, iPad and iPhone', 'for your computer'),
    ('on Mac, iPhone and iPad', 'on your computer'), ('Mac, iPhone and iPad', 'your computer'),
    ('iPhone and iPad', 'phone and tablet'), ('iPad and iPhone', 'phone and tablet'),
    ('Download for Mac', 'Download'), ('Download for macOS', 'Download'), ('Get it for Mac', 'Download'),
    ('for Mac', 'for your computer'), ('on your Mac', 'on your computer'), ('on the Mac', 'on your computer'),
    ('your Mac', 'your computer'), ('a Mac', 'a computer'), ('Mac app', 'desktop app'), ('Mac apps', 'desktop apps'),
    ('Mac App Store', 'app store'),
]
APP_BRANDS = [(re.compile(r'(?<![\w/.-])(?:Macs?|Linux|Windows)(?![\w-])'), 'computer')]


def debrand_app(html):
    parts = S.TEXT.split(html)
    n = 0
    for i in range(0, len(parts), 2):
        t = parts[i]
        for a, b in APP_PHRASES:
            t, k = re.subn(r'(?<![\w-])' + re.escape(a) + r'(?![\w-])', b, t); n += k
        for rx, rep in APP_BRANDS:
            t, k = rx.subn(rep, t); n += k
        parts[i] = t
    return ''.join(parts), n


def clean(html):
    html, n = S.clean(html)
    html, k = debrand_app(html)
    # attributes people read: alt, title, aria-label, meta descriptions
    def attr(m):
        nonlocal k
        v, j = debrand_app(m.group(2))
        v, j2 = S.debrand(v); k += j + j2
        return m.group(1) + v + '"'
    html = re.sub(r'((?:alt|title|aria-label|content)=")([^"<>]*)"', attr, html)
    return html, n + k


def main():
    args = sys.argv[1:]
    check = '--check' in args
    root = next(a for a in args if not a.startswith('--'))
    total = files = 0
    for dp, dns, fs in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP and not d.startswith('.')]
        for f in fs:
            if not f.endswith('.html'): continue
            p = os.path.join(dp, f)
            s = open(p, encoding='utf-8').read()
            out, n = clean(s)
            if out != s:
                total += n; files += 1
                print(f'{n:4d} {os.path.relpath(p, root)}')
                if not check: open(p, 'w', encoding='utf-8').write(out)
    print(f'no-brands external: {total} fix(es) in {files} file(s){" (check only)" if check else ""}')
    return 1 if check and total else 0


if __name__ == '__main__':
    sys.exit(main())
