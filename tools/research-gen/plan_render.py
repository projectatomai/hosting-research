"""Render a brand's plan (plans.py) as HTML for its research page, and as plain text for Glimmer."""
import html
from plans import PLANS, EARN, DEFAULT_EARN, copy_steps

e = lambda s: html.escape(s, quote=True)
LEVELS = 'Everyone on the team grows through the same three levels: Explorer (starting out), Builder (growing) and Guide (on the way to mastery).'


def _tree(node):
    name, kids = node
    inner = ''.join(_tree(k) for k in kids)
    return f'<li><span>{e(name)}</span>' + (f'<ul>{inner}</ul>' if kids else '') + '</li>'


def _fig(imgs, key, cls='rs-fig'):
    if not imgs or key not in imgs:
        return ''
    src, alt = imgs[key]
    return f'<figure class="{cls}"><img src="{e(src)}" alt="{e(alt)}" loading="lazy" decoding="async"></figure>'


def _split(inner, fig, flip=False):
    if not fig:
        return inner
    return f'<div class="rs-split{" rs-flip" if flip else ""}"><div>{inner}</div>{fig}</div>'


def plan_html(domain, name, imgs=None):
    """imgs: optional {'how'|'team'|'detail': (src, alt)} shown beside the sections."""
    p = PLANS.get(domain)
    if not p:
        return ''
    out = ['<section class="rs-plan" aria-labelledby="plan">',
           f'<h2 id="plan" class="rs-h2">How {e(name)} works</h2>',
           f'<p class="rs-status"><strong>Where we are:</strong> {e(p["status"])}</p>']
    out.append(_split(''.join(f'<p>{e(t)}</p>' for t in p['about']), _fig(imgs, 'detail')))
    out.append('<h3 class="rs-h3" id="how">How it works</h3><ol class="rs-flow">')
    out += [f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in p['how']]
    out.append('</ol>')
    out.append(_split(f'<h3 class="rs-h3" id="earn">How it keeps going</h3><p>{e(EARN.get(domain, DEFAULT_EARN))}</p>', _fig(imgs, 'how'), flip=True))
    if p.get('org'):
        out.append('<h3 class="rs-h3" id="team">How we\'re organized</h3>')
        out.append(f'<div class="rs-tree" role="img" aria-label="Team chart for {e(name)}"><ul>{_tree(p["org"])}</ul></div>')
        out.append(f'<p class="rs-small">{e(LEVELS)}</p>')
        out.append(_fig(imgs, 'team', 'rs-fig rs-wide-fig'))
    cols = []
    if p.get('decided'):
        cols.append('<div class="rs-card"><h3 class="rs-h3">What we\'ve decided</h3><ul class="rs-bullets rs-checks">' + ''.join(f'<li>{e(x)}</li>' for x in p['decided']) + '</ul></div>')
    if p.get('next'):
        cols.append('<div class="rs-card"><h3 class="rs-h3">What comes next</h3><ul class="rs-bullets rs-arrows">' + ''.join(f'<li>{e(x)}</li>' for x in p['next']) + '</ul></div>')
    if cols:
        out.append('<div class="rs-cols">' + ''.join(cols) + '</div>')
    out.append(f'<h3 class="rs-h3" id="copy">Start your own</h3><p>Nothing here is secret. Anyone can copy how {e(name)} works and open their own version.</p><ol class="rs-steps">')
    out += [f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in copy_steps(name, p)]
    out.append('</ol></section>')
    out.append('<h2 class="rs-h2" id="sources">The research</h2>')
    return '\n'.join(out)


def plan_text(domain, name):
    p = PLANS.get(domain)
    if not p:
        return ''
    t = [f'## How {name} works', '', f'**Where we are:** {p["status"]}', ''] + [x + '\n' for x in p['about']]
    t += ['### How it works', ''] + [f'{i}. **{a}.** {b}' for i, (a, b) in enumerate(p['how'], 1)] + ['']
    t += ['### How it keeps going', '', EARN.get(domain, DEFAULT_EARN), '']
    if p.get('org'):
        def walk(n, d=0):
            yield '  ' * d + f'- {n[0]}'
            for k in n[1]:
                yield from walk(k, d + 1)
        t += ['### How we\'re organized', ''] + list(walk(p['org'])) + ['', LEVELS, '']
    if p.get('decided'):
        t += ['### What we\'ve decided', ''] + [f'- {x}' for x in p['decided']] + ['']
    if p.get('next'):
        t += ['### What comes next', ''] + [f'- {x}' for x in p['next']] + ['']
    t += ['### Start your own', '', f'Nothing here is secret. Anyone can copy how {name} works and open their own version.', '']
    t += [f'{i}. **{a}.** {b}' for i, (a, b) in enumerate(copy_steps(name, p), 1)] + ['', '## The research', '']
    return '\n'.join(t)
