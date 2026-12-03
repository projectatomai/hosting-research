"""Apply the Commonwake-specific no-pay/no-funding rule after site generation."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2] / 'domain-sites/commonwakemarine.org'

def sub(s, pattern, replacement=''):
    return re.sub(pattern, lambda _: replacement, s, count=1, flags=re.S)

p = ROOT / 'research/index.html'
s = p.read_text()
s = sub(s, r'<a href="#costs">.*?</a>')
s = sub(s, r'<div class="rs-split rs-flip"><div><h3 class="rs-h3" id="earn">.*?</figure></div>')
s = sub(s, r'<h3 class="rs-h3" id="pay">.*?</p>')
s = sub(s, r'<div class="rs-card"><h3 class="rs-h3" id="costs">.*?</ul></div>')
s = sub(s, r'<li><a href="https://paywell\.site/"[^>]*>Paywell</a>.*?</li>')
s = sub(s, r'src="/research/img/hero\.webp(?:\?v=deck)?" alt="[^"]*"', 'src="/research/img/hero.webp?v=deck" alt="Passengers looking out over an open ocean at sunset from a ship’s deck"')
p.write_text(s)

p = ROOT / 'careers/index.html'
s = p.read_text()
s = sub(s, r'<div><b>Paid hourly, in cash</b>.*?</div>')
s = sub(s, r'<div><b>Daily Bitcoin bonus</b>.*?</div>')
s = sub(s, r'<section><h2>Our pay promise</h2>.*?</section>')
s = sub(s, r'<section><h2>How bonuses are worked out</h2>.*?</section>')
s = sub(s, r'<div><h3>Pay and ratings</h3>.*?</div>')
if '<h3>Planned employee benefits</h3>' not in s:
    s = s.replace('<p>Everyone on our team gets these, free.</p>', '<p>Our team benefits include free food for as long as you work here.</p>')
    s = s.replace('<div><h3>Work anywhere we work</h3>', '<div><h3>Planned employee benefits</h3><p>Free lodging, a car and electronics are planned for later, for the duration of employment.</p></div><div><h3>Work anywhere we work</h3>',1)
p.write_text(s)

p = ROOT / 'start/index.html'
s = p.read_text()
s = sub(s, r'(<h2>Build your team</h2>)<p>.*?</p>', '<h2>Build your team</h2><p>Bring together people with marine design, fabrication, electrical and testing experience. Agree on roles and availability as a team.</p>')
s = sub(s, r'<a href="https://paywell\.site/?"[^>]*>Paywell</a> for [^<.]+?(?:, and |, |; )(?=<a)', '')
p.write_text(s)
