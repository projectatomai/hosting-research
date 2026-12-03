#!/usr/bin/env python3
"""No credits, no outbound links, no outside brands on our sites (Brad 2026-12-03).

python3 tools/no-brands/sweep.py [--check] [domain ...]
- unwraps every <a href> that leaves our own domains (keeps the words, drops the link)
- removes credit lines ("Source:", "Sources:", "Credit:", "Data from ...", "Photo:")
- replaces outside brand/product names with plain words (BRANDS below)
Source URLs live only in code (tools/research-gen/sources.json, Branchwell research repos).
Run after the generators and after tools/site-shell/apply.py.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', 'domain-sites')

OURS = set(d for d in os.listdir(ROOT) if '.' in d and os.path.isdir(os.path.join(ROOT, d))) | {
    'projectatom.ai', 'protomota.com', 'glimmertoday.ai', 'jotley.ai', 'inkspring.ai', 'bucksley.ai', 'graphley.ai',
    'opentalon.ai', 'textley.ai', 'jobley.ai', 'voxley.si', 'skillfarm.ai', 'lumengesso.com', 'clearwake.ai',
    'sunlaid.com', 'plainsearch.ai', 'biolock.dev', 'branchwell.ai', 'becomeapro.ai', 'carryspan.ai', 'stormwell.ai', 'glintwell.ai', 'lenswell.ai', 'reformwell.ai', 'brewwell.ai', 'vinewell.ai', 'foldwell.ai', 'teawell.ai', 'crumbwell.ai', 'sipwell.ai',
    'paywell.company', 'paywell.site', 'freeshift.ai', 'makeaclip.ai', 'moontrace.ai', 'cypressinbloom.com',
    'hellolightwell.com', 'clearmeadow.ai', 'evenharbor.ai', 'rootwardgardens.ai', 'roofwell.ai', 'faithwell.ai'}


def ours(host):
    host = host.lower().split(':')[0]
    return any(host == d or host.endswith('.' + d) for d in OURS)


A = re.compile(r'<a\b([^>]*?)\bhref="(https?:)?//([^/"?#]+)[^"]*"([^>]*)>(.*?)</a>', re.S | re.I)
CREDIT = re.compile(r'<(p|li|small|figcaption|div|span)\b[^>]*>\s*(?:<[^>]+>\s*)*(?:Sources?|Credits?|Photo|Image|Data|Citations?|References?|Further reading|Read more)\s*(?:</[^>]+>\s*)*[:：].*?</\1>', re.S | re.I)

# credit sentences and meta lines left after links are unwrapped
CREDIT_RX = [
    (re.compile(r'\s*Each (?:linked|original) (?:source|study|paper)s? belongs? to (?:its|their) authors?[^.<]*\.'), ''),
    (re.compile(r'\s*Research changes, so check the linked sources?\.'), ''),
    (re.compile(r'\s*Guidance changes, so check the linked sources?\.'), ''),
    (re.compile(r'\s*Every paper, dataset and project belongs to its authors[^<]*?terms\.'), ''),
    (re.compile(r'\s*\(each outside work keeps its own license and credit\)'), ''),
    (re.compile(r'<span class="lic">(?:License:[^<]*|(?:19|20)\d\d|Paper)</span>'), ''),
    (re.compile(r'<h3>[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+</h3>'), ''),
    (re.compile(r'<p(?: [^>]*)?>[^<>]{2,140} · (?:19|20)\d\d</p>'), ''),
    (re.compile(r'<p style="font-size:14px;margin:0 0 6px">[^<]*</p>'), ''),
    (re.compile(r'<p class="notice"><b>Whose is what\.</b>.*?</p>', re.S), '<p class="notice">Public research and open work on self-driving, in our own words. Free to copy and share.</p>'),
    (re.compile(r'<(p|li|span|small|div)\b[^>]*>\s*Wikipedia: [^<]*</\1>'), ''),
    (re.compile(r'\s*Wikipedia: [A-Z][^<]*'), ''),
]

# exact phrase fixes (applied to text first; hand-written so meaning stays right)
PHRASES = [
    ('Free and open. Written in Rust. macOS, Windows and Linux.', 'Free and open. Written in Rust. Runs on your computer.'),
    ('Available for Mac, with Windows and Linux builds.', 'Available for your computer.'),
    ('Windows and Linux installers.', 'Installers for every common computer.'),
    ('A 3D model of the iPhone Duo, opened', 'A 3D model of a folding phone, opened'),
    ('iPhone Duo teardown', 'Folding phone teardown'), ('iFixit’s Folding phone teardown', 'A published folding phone teardown'),
    ('Apple’s first folding iPhone, rebuilt', 'A folding phone, rebuilt'), ('iPhone Duo', 'Folding phone'),
    (' iPhone is a trademark of Apple Inc. iFixit is a trademark of iFixit. This is an independent project with no connection to either company.', ''),
    ('A browser written in Rust for Mac, Windows, Linux, Android and the web.', 'A browser written in Rust for your computer and the web.'),
    ('Apple Silicon and Intel, macOS 11 or later', 'Recent computers'), ('64-bit, Windows 10 or later', '64-bit computers'),
    ('Download for Windows', 'Download'), ('Download for Android', 'Download'), ('Android 8.0 or later', 'Recent devices'),
    ('Available for Mac, Windows, Linux, Android and the web.', 'Available for your computer and the web.'),
    ('No iPhone version.', ''),
    ('As Android wrote new code in memory-safe languages, memory safety bugs fell from 76% of its vulnerabilities in 2019 to 24% in 2024',
     'As one large phone system wrote new code in memory-safe languages, memory safety bugs fell from 76% of its vulnerabilities in 2019 to 24% in 2024'),
    ('Mozilla&#x27;s running record of which parts of Firefox are written in Rust and why.', 'A running record of which parts of a major browser are written in Rust and why.'),
    ('The apps for Mac, Windows, Linux and Android talk straight', 'The apps talk straight'),
    ('Mac is the first prototype. Native iPhone, iPad and Vision Pro experiences are planned. There is no public build to download.',
     'It works in your browser. There is no public build to download yet.'),
    ('Mac is the first prototype target. Native iPhone, iPad and Vision Pro experiences are planned, with no release dates announced.',
     'It works in your browser. No release dates yet.'),
    ('Matter specification (Google Home developer reference)', 'Matter specification'),
    ("It does not use Apple Home Key, Apple Wallet or HomeKit, or any other company's private system.", "It does not use any company's private system."),
    ('No Apple Home Key or HomeKit dependency', 'No private phone-company system'),
    ("Aqara U400 review: HomeKit's futuristic smart lock has arrived", 'A review of a recent smart lock'),
    ('We use no Apple Home Key, Wallet or HomeKit. Any phone that supports FIDO BioLock keys works, Android or iPhone, through the open standard alone.',
     'We use no private phone-company system. Any phone that supports the open standard works.'),
    ('No Apple Home Key, Wallet or HomeKit.', 'No private phone-company system.'),
    ('Raspberry Pi Compute Module 5', 'Small computer module'), ('(we plan to use the Small computer module) ', ''),
    ('Designed for Apple CarPlay and Android Auto', 'Works with your phone'),
    ('It won the Waymo motion prediction challenge in 2022.', 'It won a major motion prediction challenge in 2022.'),
    ('An openpilot-based assistant that runs on ordinary Linux, Windows and Android computers.', 'An open driver assistant that runs on ordinary computers.'),
    ('Code and tools for working with the Waymo Open Dataset', 'Code and tools for working with a large open driving dataset'),
    ('Waymo safety impact data hub', 'Robotaxi safety impact data'),
    ('Scalability in perception for autonomous driving: Waymo Open Dataset', 'Scalability in perception for autonomous driving: a large open dataset'),
    ('Wikipedia: Gemini 8', ''),
]

# outside brand/product -> plain words. Whole words only; order matters (longer first).
BRANDS = [
    (r'iPhones?|iPads?|iPadOS|iOS', 'phone'), (r'Apple Vision Pro|Vision Pro', 'headset'), (r'Apple Watch', 'smartwatch'),
    (r'macOS|MacBooks?(?: Pro| Air)?|Mac mini|Mac Studio', 'computer'), (r'Apple Silicon', 'our chips'),
    (r'TestFlight', 'test build'), (r'App Store|Google Play|Play Store', 'app store'), (r'HomeKit|Google Home|Alexa', 'smart home'),
    (r'Google Chrome|Chrome|Microsoft Edge|Safari|Firefox|Brave', 'your browser'),
    (r'Android', 'phone'), (r'Windows 1[01]|Microsoft Windows', 'your computer'), (r'Waymo', 'a robotaxi service'),
    (r'Raspberry Pi(?: \d| Zero| Pico)?', 'small computer module'), (r'Arduino', 'microcontroller board'),
    (r'Tesla Powerwall|Powerwall', 'home battery'), (r'Tesla', 'an electric carmaker'),
    (r'ChatGPT|OpenAI|Anthropic|Google Gemini', 'AI'), (r'Stripe', 'card processor'),
    (r'YouTube', 'video'), (r'Netflix', 'streaming'), (r'Spotify', 'music streaming'),
]
BRAND_RE = [(re.compile(r'(?<![\w/.-])(?:' + p + r')(?![\w-])'), r) for p, r in BRANDS]
TEXT = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', re.S | re.I)


def debrand(html):
    parts = TEXT.split(html)
    n = 0
    for i in range(0, len(parts), 2):  # text nodes only, never tags/scripts
        t = parts[i]
        for a, b in PHRASES:
            if a in t:
                t = t.replace(a, b); n += 1
        for rx, rep in BRAND_RE:
            t, k = rx.subn(rep, t); n += k
        parts[i] = t
    return ''.join(parts), n


def clean(html):
    n = 0
    def unwrap(m):
        nonlocal n
        if ours(m.group(3)):
            return m.group(0)
        n += 1
        return m.group(5)
    html = A.sub(unwrap, html)
    html, k = CREDIT.subn('', html); n += k
    for rx, rep in CREDIT_RX:
        html, k = rx.subn(rep, html); n += k
    html, k = debrand(html); n += k
    return html, n


def main():
    args = sys.argv[1:]
    check = '--check' in args
    only = {a for a in args if not a.startswith('--')}
    total = files = 0
    for d in sorted(os.listdir(ROOT)):
        if only and d not in only: continue
        base = os.path.join(ROOT, d)
        if not os.path.isdir(base) or d == 'functions': continue
        for dp, _, fs in os.walk(base):
            for f in fs:
                if not f.endswith('.html'): continue
                p = os.path.join(dp, f)
                s = open(p, encoding='utf-8').read()
                out, n = clean(s)
                if 'library' in p:  # link-library cards: summaries only, no work titles
                    out, k = re.subn(r'<div class="card"><h3>[^<]*</h3>', '<div class="card">', out); n += k
                if n:
                    total += n; files += 1
                    print(f'{n:4d} {os.path.relpath(p, ROOT)}')
                    if not check:
                        open(p, 'w', encoding='utf-8').write(out)
    print(f'no-brands: {total} fix(es) in {files} file(s){" (check only)" if check else ""}')
    return 1 if check and total else 0


if __name__ == '__main__':
    sys.exit(main())
