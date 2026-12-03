#!/usr/bin/env python3
"""Remove cash and compensation copy from public editorial HTML after generation."""
import os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / 'domain-sites'
EXCLUDE = {'clearmeadow.ai', 'cypressinbloom.com', 'paywell.site'}
PROTECTED = {'privacy', 'terms', 'legal', 'disclosures', 'app', 'api', 'market', 'checkout', 'x'}
R = re.S | re.I
FAIR_HREF = r'(?:https?://[^/"\']+)?(?:\.{1,2}/|/)?fair-pay/?'
PAY_HEAD = r'(?:Our pay promise|How bonuses are worked out|Fair pay\. No tipping\.|How our pay works|How we pay(?: our team)?|Pay mailed in cash|How we share what we earn|How we reward good work)'
COMP = r'(?:Payroll set up for daily bonuses|Part-time, hourly, daily (?:Bitcoin )?bonuses(?:, no tipping)?\.?|Part-time, hourly, (?:a )?bonus every day(?:, no tipping)?\.?|Paid in cash, by mail|Recognized every day)'
TEAM_HOURS = 'Roles are part-time, with flexible hours and days off.'
PAIRS = [
    ("Part-time roles paid by the hour, work as much or as little as you want, take days off whenever you want, a bonus paid out automatically every day, holistic health care, and free groceries and meal delivery.", "Part-time roles with flexible hours and days off, holistic health care, and free groceries and meal delivery."),
    ("All our roles are part-time and paid by the hour.", "All our roles are part-time."),
    ("Teammates and customers rate the work, and nobody's pay depends on one person's opinion.", "Teammates and customers give feedback on the work."),
    (" Nobody&#x27;s pay depends on one person&#x27;s opinion.", ""),
    (" Nobody's pay depends on one person's opinion.", ""),
    ("for hourly pay, daily bonuses and ratings", "for team feedback"),
    ("raises their bonus", "shares your feedback"),
    ("another paid role", "another role"),
]
EDITORIAL = [
    (r',?\s+(?:and |with |plus )?(?:paid by the hour|a daily Bitcoin bonus|daily Bitcoin bonuses)(?:\s*,\s*with (?:a )?daily (?:Bitcoin )?bonus)?(?=\.|,|</)', ''),
    (r'\bPart-time, paid by the hour, with a daily Bitcoin bonus\.', 'Part-time roles.'),
    (r',?\s+(?:with |for |earns? |is paid )?\$100 (?:an|per|each) hour(?: with taxes included|, taxes included)?(?:\s*(?:plus|and|,)\s*(?:a )?daily (?:Bitcoin )?bonus(?:es)?)?', ''),
    (r'\s+(?:and )?(?:get paid by the hour plus a daily Bitcoin bonus|a Bitcoin bonus every day)', ''),
    (r'\s+Our daily Bitcoin bonuses are treated as pay for exactly this reason\.', ''),
    (r'\s+Our team earns \$100 an hour with taxes included and a daily bonus\.', ''),
    (r'\s*No cash or cards at the door\.', ''),
    (r'\s*We take no cash and no cards at the restaurant[.:]', ''),
    (r'\bNo cash, no card readers, no tip screens\.', 'No card readers or tip screens.'),
    (r'\bno cash is handled at the restaurant\b', 'all orders are handled online'),
    (r'\bno cash or cards\b', 'no on-site payments'),
    (r'\bnever takes cash or cards and never stores card numbers\b', 'never collects or stores card numbers'),
    (r'\bwith no cash, no cards', 'with checkout online'),
]

BENEFIT_COPY = [
    (r'<div class="ct-facts">(?:<div>.*?</div>)+\s*</div>', ''),
    (r'<section\b[^>]*>\s*<h2\b[^>]*>(?:Taken care of|Team benefits|Employee benefits|Our benefits)</h2>.*?</section>', ''),
    (r'<p>Our benefits plan includes free food while you work here\. Free lodging, a car and electronics are planned for later, for the duration of employment\.</p>', ''),
    (r'<p>Everyone on our team gets these, free\.</p>', ''),
    (r'<p>Roles are part-time, with flexible hours and days off\.</p>', ''),
    (r'\s*Part-time roles with flexible hours and days off, holistic health care, and free groceries and meal delivery\.', ''),
    (r'\s*Part-time roles with flexible hours\.', ''),
    (r'<li><b>(?:Flexible hours|Health care and food|Employer-provided health care|Days off whenever you want)\.?\s*</b>.*?</li>', ''),
    (r'<div><h3>(?:Holistic health care|Health and time off|Flexible hours, days off anytime|Free food|Free lodging|Free electronics|Free car)</h3>.*?</div>', ''),
]
def suppress_benefits(s):
    for patt, repl in BENEFIT_COPY:
        s = re.sub(patt, repl, s, flags=R)
    return s

def public_copy(s):
    s = re.sub(r'<section\b[^>]*\bdata-pay-cash="[^"]*"[^>]*>.*?</section>', '',s,flags=R)
    s = re.sub(r'<section\b[^>]*>\s*(?:<div class="band">\s*<div>)?\s*<h2\b[^>]*>'+PAY_HEAD+r'</h2>.*?</section>', '',s,flags=R)
    s = re.sub(r'<h[23]\b[^>]*\bid="pay"[^>]*>.*?</h[23]>\s*<p>.*?</p>', '', s,flags=R)
    s = re.sub(r'<div><b>(?:Paid hourly, in cash|Daily Bitcoin bonus)</b>[^<]*</div>', '', s,flags=R)
    s = re.sub(r'<p>\s*<a\b[^>]*href=["\']'+FAIR_HREF+r'["\'][^>]*>.*?</a>\s*</p>', '', s, flags=R)
    s = re.sub(r'<li>\s*<a\b[^>]*href=["\']'+FAIR_HREF+r'["\'][^>]*>.*?</a>\s*</li>', '', s,flags=R)
    s = re.sub(r'<a\b[^>]*href=["\'](?:'+FAIR_HREF+r'|#pay)["\'][^>]*>.*?</a>', '',s,flags=R)
    s = re.sub(r'<p>Then read these pages on this site:</p>\s*<ul>\s*</ul>', '',s,flags=R)
    s = re.sub(r'<li>\s*'+COMP+r'\s*</li>', '',s,flags=R)
    s = re.sub(r'<(?:li|div)>\s*<b>('+COMP+r')\.?\s*</b>\s*<span>[^<]*</span>\s*</(?:li|div)>', '',s,flags=R)
    s = re.sub(r'<li><h2>Pay your team well</h2>.*?</li>', '',s,flags=R)
    s = re.sub(r'<p[^>]*>Hire people part-time and pay \$100.*?</p>', '<p>'+TEAM_HOURS+'</p>',s,flags=R)
    s = re.sub(r'(<a\b[^>]*>Paywell</a>\s*<span>)(?:pays|handles|runs)[^<]*(</span>)', r'\1lets customers share feedback.\2',s,flags=R)
    s = re.sub(r'(<li>)Paywell\s*<span>(?:pays|handles|runs)[^<]*(</span></li>)',r'\1Paywell <span>lets customers share feedback.\2',s,flags=R)
    s = re.sub(r'The team uses <a\b[^>]*>Paywell</a> to (?:track|manage)[^<]*\.', '',s,flags=R)
    for a,b in PAIRS: s=s.replace(a,b)
    s = re.sub(r'(Join our team at [^".]+\. )Part-time roles paid by the hour[^"]*',r'\1Part-time roles with flexible hours.',s,flags=R)
    # Remove remaining named organization-design entries, not unrelated sentence
    # fragments, numbers or product payment controls.
    s = re.sub(r'<div class="card"><h3>Pay and bonuses</h3>.*?</div>', '', s, flags=R)
    s = re.sub(r'<p>\s*<a\b[^>]*>(?:Read our full fair pay policy|Read the fair pay policy)</a>\s*</p>', '', s, flags=R)
    for patt, repl in EDITORIAL:
        s = re.sub(patt, repl, s, flags=re.I)

    return suppress_benefits(s)

def run(args):
    check = '--check' in args
    domains = {a for a in args if not a.startswith('--')}
    changed = retired = 0
    for base in sorted(ROOT.iterdir()):
        if not base.is_dir() or '.' not in base.name or base.name in EXCLUDE or domains and base.name not in domains: continue
        for page in base.rglob('*.html'):
            rel = page.relative_to(base)
            if PROTECTED.intersection(rel.parts[:-1]): continue
            if rel.parts[0] == 'fair-pay':
                if not check: page.unlink()
                retired += 1
                continue
            original = page.read_text()
            clean = public_copy(original)
            if clean != original:
                changed += 1
                if not check: page.write_text(clean)
    print(f'public pay/cash cleanup: {changed} page updates and {retired} fair-pay retirements')
    return bool(check and (changed or retired))

if __name__ == '__main__':
    sys.exit(run(sys.argv[1:]))
