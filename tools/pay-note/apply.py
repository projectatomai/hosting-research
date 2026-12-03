#!/usr/bin/env python3
"""Cash pay note (Brad 2026-12-03): all pay is mailed in cash ($100 bills), rounded UP to the next $100 (cash or
Bitcoin), and resent automatically if lost, no questions asked. Adds one block to every fair-pay page, the
Paywell and Freeshift pay pages, and any start/ or research/ page whose generator does not already say it. Idempotent (data-pay-cash). Run after the generators and site-shell.
    python3 tools/pay-note/apply.py [domain ...]
"""
import os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'domain-sites')
TEXT = ('Your pay is mailed to you in cash, in $100 bills, with a pay record showing your hours and the taxes withheld. '
        'Every payment is rounded up to the next $100, whether it comes in cash or in Bitcoin. If it gets lost in the mail, '
        'doesn’t arrive, or goes missing for any other reason, we automatically send another. No questions asked.')
BLOCK = ('<section data-pay-cash="1" style="max-width:860px;margin:32px auto;padding:24px 22px;border:1px solid currentColor;'
         'border-radius:18px;box-sizing:border-box"><h2 style="margin:0 0 8px">Pay mailed in cash</h2>'
         f'<p style="margin:0;line-height:1.6">{TEXT}</p></section>')
EXTRA = ['paywell.site/index.html', 'paywell.site/how-it-works/index.html', 'freeshift.ai/index.html']
# phrase fixes where pages describe how wages are delivered
PHRASES = [('Hourly, in U.S. dollars, through regular payroll with normal tax withholding.',
            'Hourly, in U.S. dollars, mailed in cash in $100 bills and rounded up to the next $100, with normal tax withholding and a pay record.'),
           (', at least the minimum wage where they work, through normal payroll.',
            ', at least the minimum wage where they work, mailed in cash and rounded up to the next $100.')]
# Sites with nobody on staff (no team, no pay): never add the pay note; strip it if present.
NO_STAFF = {'faithwell.ai'}
RX = re.compile(r'<section data-pay-cash="1".*?</section>', re.S)


def main():
    only = set(sys.argv[1:])
    targets = []
    for d in sorted(os.listdir(ROOT)):
        if only and d not in only: continue
        if d in NO_STAFF:
            for sub in ('start', 'research'):
                f = os.path.join(ROOT, d, sub, 'index.html')
                if os.path.exists(f):
                    t = open(f, encoding='utf-8').read(); u = RX.sub('', t)
                    if u != t: open(f, 'w', encoding='utf-8').write(u)
            continue
        f = os.path.join(ROOT, d, 'fair-pay', 'index.html')
        if os.path.exists(f): targets.append(f)
        # every site's guide and how-we-work page must say it too: add the block where a generator didn't
        for sub in ('start', 'research'):
            f = os.path.join(ROOT, d, sub, 'index.html')
            if os.path.exists(f):
                t = open(f, encoding='utf-8').read()
                if 'data-pay-cash' in t or 'next $100' not in t:
                    targets.append(f)
    targets += [os.path.join(ROOT, x) for x in EXTRA if (not only or x.split('/')[0] in only) and os.path.exists(os.path.join(ROOT, x))]
    n = 0
    for f in targets:
        s = open(f, encoding='utf-8').read(); o = s
        for a, b in PHRASES: s = s.replace(a, b)
        s = RX.sub('', s)
        i = s.rfind('</main>')
        if i < 0: i = s.rfind('<footer')
        if i < 0: continue
        s = s[:i] + BLOCK + s[i:]
        if s != o:
            open(f, 'w', encoding='utf-8').write(s); n += 1
    print(f'pay-note: {n} of {len(targets)} pages updated')


if __name__ == '__main__':
    main()
