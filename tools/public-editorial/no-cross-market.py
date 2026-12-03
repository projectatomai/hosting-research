#!/usr/bin/env python3
"""Keep each site's public editorial focused on its own product."""
import re
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2] / 'domain-sites'
EXCLUDE = {'clearmeadow.ai','cypressinbloom.com','paywell.site'}
PRIVATE = {'app','api','x','checkout','market','open'}
LEGAL = {'privacy','legal','terms','disclosures','licenses','accessibility'}
R = re.S | re.I
BRAND_LINK = r'<a\b[^>]*href=["\'](?:https?://(?:www\.)?paywell\.(?:site|company)(?:[/#?][^"\']*)?|/?#paywell)["\'][^>]*>[^<]*</a>'
def editorial(s, legal=False):
    if legal:
        return re.sub(r'<a href=["\']/?#paywell["\']>Paywell</a>', '',s,flags=R)
    s = re.sub(r'<h3\b[^>]*\bid="services"[^>]*>Shared services we use</h3>\s*<ul class="rs-services">.*?</ul>\s*<p class="rs-small">.*?</p>', '',s,flags=R)
    s = re.sub(r'<p\b[^>]*>Shared services you can use, or replace with your own:.*?</p>', '',s,flags=R)
    s = re.sub(r'<section\b[^>]*\bid="services"[^>]*>\s*(?:<div class="prose">)?\s*<(?:p|span)\b[^>]*>Shared services</(?:p|span)>\s*<h2\b[^>]*>The services we use</h2>.*?</section>', '',s,flags=R)
    s = re.sub(r'<section\b[^>]*\bid="paywell"[^>]*>.*?</section>', '',s,flags=R)
    s = re.sub(r'<section\b[^>]*>\s*<h2\b[^>]*>(?:Feedback|Fair ratings|Fair to our team|More from [^<]+|More of our (?:projects|products))</h2>.*?</section>', '',s,flags=R)
    s = re.sub(r'<div class="(?:card|tile)">\s*<h3\b[^>]*>(?:Fair ratings|Fair to our team|Disputes and mistakes|Ratings)</h3>(?=[\s\S]{0,350}?(?:team member|teammate|rating that affects|customer.{0,20}rate|dispute)).*?</div>', '',s,flags=R)
    s = re.sub(r'<div class="card">\s*<h3(?:\s[^>]*)?>'+BRAND_LINK+r'</h3>\s*<p[^>]*>[^<]*</p>\s*</div>', '',s,flags=R)
    s = re.sub(r'<li>\s*'+BRAND_LINK+r'\s*(?:<span>[^<]*</span>)?\s*</li>', '',s,flags=R)
    s = re.sub(r'<p[^>]*>Shifts, pay, bonuses and ratings all live in one place:.*?</p>', '',s,flags=R)
    s = re.sub(r'<li><b>Get paid\.?\s*</b>\s*<span>[^<]*Paywell[^<]*</span>\s*</li>', '',s,flags=R)
    s = re.sub(r'<h2\b[^>]*id="feedback"[^>]*>Feedback</h2>\s*<div class="ct-cards">\s*<div>.*?</div>\s*</div>', '',s,flags=R)
    s = re.sub(r'<div class="pgflow"[^>]*aria-label="How daily Bitcoin bonuses are worked out"[^>]*>.*?<div class="pw">[^<]*(?:<b>[^<]*</b>[^<]*)?</div>\s*</div>', '',s,flags=R)
    s = re.sub(r'<a\b[^>]*href=["\']/?#(?:services|paywell)["\'][^>]*>\s*(?:Paywell|Shared services|The services we use)\s*</a>', '',s,flags=R)
    s = re.sub(r'<a\b[^>]*href=["\']https?://(?:www\.)?paywell\.(?:site|company)(?:[/#?][^"\']*)?["\'][^>]*>[^<]*</a>', '',s,flags=R)
    for a,b in (
        ('Teammates and customers give feedback on the work.', ''),
        ('rate each other openly, and ', ''),
        ('rate one another openly, and ', ''),
        ('A shift board (Freeshift uses Paywell)', 'A shift board'),
        ('Pay at the kiosk. Payments run on Paywell. No paper receipt.', 'Use the counter kiosk. There are no paper receipts.'),
        (' Paying runs on Paywell, the pay platform our organizations share.', ''),
        (' Pay, shifts and ratings run on Paywell.', ''),
        ('Open the shift board on Paywell.', 'Open the shift board.'),
        ('; your ratings and tier come with you.', '.'),
        (' Tiers show experience, not rank.', ''),
        (' Hourly wage every week, Bitcoin bonus every day, all through Paywell.', ''),
        ('Create your Paywell account with BioLock.', 'Set up your sign-in.'),
        (' Card readers and Bitcoin payments connect through Paywell next.', ''),
        (' Paying online through Paywell comes next.', ''),
        (', and payments through Paywell', ''),
        (' and payments through Paywell', ''),
        (', shared team data, and payments through Paywell', ', and shared team data'),
        (' through </a>', '</a>'),
        (' through .', '.'),
        (' Read the Paywell product plan.', ''),
    ):
        s=s.replace(a,b)
    s = re.sub(r'<p>(?:With a BioLock key on your phone or computer|On your phone or computer)\. There are no passwords\.</p>', '<p>Use the sign-in option shown on your phone or computer.</p>', s)
    return s

def run(args):
    check='--check' in args
    changes=[]
    for p in sorted(ROOT.glob('*')):
        if not p.is_dir() or '.' not in p.name or p.name in EXCLUDE:continue
        for f in sorted(p.rglob('*.html')):
            route=set(f.relative_to(p).parts[:-1])
            if route & PRIVATE:continue
            old=f.read_text()
            new=editorial(old, bool(route & LEGAL))
            if old!=new:
                changes.append(f)
                if not check:f.write_text(new)
    print(len(changes),'HTML updates across',len({p.relative_to(ROOT).parts[0] for p in changes}),'domains')
    return int(check and bool(changes))
if __name__=='__main__':
    sys.exit(run(sys.argv[1:]))
