"""Render a brand's plan (plans.py) as HTML for its research page, and as plain text for Glimmer."""
import html
from openmodel import M as OPEN, SERVICES
from plans import PLANS, EARN, DEFAULT_EARN, copy_steps

e = lambda s: html.escape(s, quote=True)
LEVELS = 'Everyone grows through the same three levels: Explorer (starting out), Builder (growing) and Guide (on the way to mastery). Levels show experience, not rank. Guides teach and help; nobody gives orders.'
SELF_ORG = ('{name} is self-organized. There are no managers and no bosses. The people doing the work decide how it gets done, together. '
            'Work is grouped into circles, not departments, and every circle is equal: anyone can join one, pick up an open role, or start a new circle when something needs doing.')
PRINCIPLES = [
    ('The people doing the work decide', 'Decisions are made by the people closest to the work. Anyone affected is asked first, and if nobody has a serious objection, it goes ahead.'),
    ('Open roles', 'Every role is posted where the whole team can see it. Anyone ready for it can pick it up, and people move between circles whenever they want.'),
    ('Everything in the open', 'Plans, decisions, numbers and every circle\'s work are written down where everyone can read them.'),
    ('Peer review, not performance reviews', 'After each shift, teammates rate each other and customers rate the work. Nobody\'s pay depends on one person\'s opinion.'),
    ('Recognized every day', 'A bonus is paid out automatically every day, based on those customer and teammate ratings.'),
    ('Paid in cash, by mail', 'Pay is mailed to each person in cash, in $100 bills, with a pay record showing hours and taxes withheld. Every payment, cash or Bitcoin, is rounded up to the next $100. If it is lost or never arrives, we send another automatically. No questions asked.'),
    ('Fair when people disagree', 'The people involved talk it through first. If they cannot settle it, a trained reviewer from outside the team helps.'),
]
VOLUNTEER_PRINCIPLE = ('Recognized openly', 'Good work is thanked in the open by the people it helped, and anyone can see who built what.')
CASH_PAY = ('Everyone is paid by the hour, part-time, with a bonus every day. Pay is mailed to each person in cash, in $100 bills, '
            'with a pay record showing their hours and the taxes withheld. Every payment is rounded up to the next $100, whether it comes '
            'in cash or in Bitcoin. If pay gets lost in the mail or does not arrive for any reason, we automatically send another. No questions asked.')
REQUIRED_NOTE = 'Some roles exist only because the law requires them. People in those roles carry the legal duties the law gives them, but they do not manage the team.'


def _wrap(t, w=15, maxl=4):
    words, lines, cur = t.split(), [], ''
    for wd in words:
        if cur and len(cur) + 1 + len(wd) > w:
            lines.append(cur); cur = wd
        else:
            cur = (cur + ' ' + wd).strip()
    lines.append(cur)
    if len(lines) > maxl:
        lines = lines[:maxl]; lines[-1] = lines[-1].rstrip('.,') + '…'
    return lines


def _svg_text(lines, x, y, size, weight=600):
    lh = size * 1.2
    y0 = y - (len(lines) - 1) * lh / 2
    tsp = ''.join(f'<tspan x="{x:.1f}" y="{y0 + i * lh:.1f}">{e(l)}</tspan>' for i, l in enumerate(lines))
    return f'<text text-anchor="middle" dominant-baseline="middle" font-size="{size}" font-weight="{weight}" fill="currentColor">{tsp}</text>'


def network_svg(name, circles):
    """A flat network: equal circles of work on a ring, every circle linked to every other and to the shared plan in the middle."""
    import math
    W = 660; cx = cy = W / 2; k = len(circles)
    R = 224 if k > 1 else 0
    r = 78 if k <= 6 else 68
    pts = [(cx + R * math.cos(-math.pi / 2 + 2 * math.pi * i / k), cy + R * math.sin(-math.pi / 2 + 2 * math.pi * i / k)) for i in range(k)]
    g = [f'<svg class="rs-net-svg" viewBox="0 0 {W} {W}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{e(name)} as a network of equal, self-organized circles with no managers: {e(", ".join(circles))}">',
         '<g stroke="currentColor" stroke-opacity=".22" stroke-width="1.5" fill="none">']
    def seg(a, b, ra, rb, extra=''):
        dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1
        ux, uy = dx / d, dy / d
        return f'<line x1="{a[0] + ux * ra:.1f}" y1="{a[1] + uy * ra:.1f}" x2="{b[0] - ux * rb:.1f}" y2="{b[1] - uy * rb:.1f}"{extra}/>'
    for i in range(k):
        for j in range(i + 1, k):
            if k > 3 or True:
                # skip peer links that would cross the shared-plan hub
                ax, ay = pts[i]; bx, by = pts[j]
                t = max(0, min(1, ((cx - ax) * (bx - ax) + (cy - ay) * (by - ay)) / (((bx - ax) ** 2 + (by - ay) ** 2) or 1)))
                if math.hypot(ax + t * (bx - ax) - cx, ay + t * (by - ay) - cy) < 92:
                    continue
            g.append(seg(pts[i], pts[j], r + 4, r + 4, ' stroke-dasharray="4 6"'))
    g.append('</g><g stroke="currentColor" stroke-opacity=".45" stroke-width="2">')
    for x, y in pts:
        g.append(seg((cx, cy), (x, y), 82, r + 4))
    g.append('</g>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="78" fill="currentColor" fill-opacity=".1" stroke="currentColor" stroke-opacity=".6" stroke-width="2"/>')
    g.append(_svg_text(['Shared plan,', 'open to', 'everyone'], cx, cy, 17, 700))
    for (x, y), c in zip(pts, circles):
        g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="currentColor" fill-opacity=".06" stroke="currentColor" stroke-opacity=".55" stroke-width="2"/>')
        g.append(_svg_text(_wrap(c, 13 if k <= 6 else 12), x, y, 16 if k <= 6 else 15))
    g.append('</svg>')
    return ''.join(g)


def _principles(p):
    return [VOLUNTEER_PRINCIPLE if (p.get('volunteers') and a == 'Recognized every day') else (a, b) for a, b in PRINCIPLES
            if not (p.get('volunteers') and a == 'Paid in cash, by mail')]


def org_html(name, p):
    """'How we organize ourselves': self-organized, no managers. Flat network diagram + equal circles + how it works."""
    org = p['org']
    circles = [c for c in org[1] if not c[0].startswith('Roles ')]
    req = [c for c in org[1] if c[0].startswith('Roles ')]
    out = ['<h3 class="rs-h3" id="team">How we organize ourselves</h3>',
           f'<p class="rs-selforg">{e(SELF_ORG.format(name=name))}</p>',
           f'<div class="rs-net">{network_svg(name, [c[0] for c in circles])}</div>',
           '<ul class="rs-circles" aria-label="Circles of work">']
    for c, kids in circles:
        chips = ''.join(f'<li>{e(k[0])}</li>' for k in kids)
        out.append(f'<li><b>{e(c)}</b>' + (f'<ul>{chips}</ul>' if chips else '') + '</li>')
    out.append('</ul>')
    out.append('<h3 class="rs-h3" id="no-managers">How it works without managers</h3><ol class="rs-flow rs-flow-3">')
    out += [f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in _principles(p)]
    out.append('</ol>')
    out.append(f'<p class="rs-small">{e(LEVELS)}</p>')
    if req or p.get('required'):
        roles = ', '.join(k[0] for c in req for k in c[1])
        txt = p.get('required') or REQUIRED_NOTE
        out.append(f'<p class="rs-small"><strong>Roles the law requires{": " + e(roles) if roles else ""}.</strong> {e(txt)}</p>')
    return '\n'.join(out)


def org_text(name, p):
    org = p['org']
    t = ['### How we organize ourselves', '', SELF_ORG.format(name=name), '', 'Circles of work (all equal, no managers):', '']
    for c, kids in org[1]:
        t.append(f'- {c}' + (': ' + ', '.join(k[0] for k in kids) if kids else ''))
    t += ['', '#### How it works without managers', ''] + [f'{i}. **{a}.** {b}' for i, (a, b) in enumerate(_principles(p), 1)]
    t += ['', LEVELS, '']
    if p.get('required'):
        t += [p['required'], '']
    return t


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
           f'<h2 id="plan" class="rs-h2">Our organization model: how {e(name)} works</h2>',
           f'<p class="rs-status"><strong>Where we are:</strong> {e(p["status"])}</p>']
    out.append(_split(''.join(f'<p>{e(t)}</p>' for t in p['about']), _fig(imgs, 'detail')))
    out.append('<h3 class="rs-h3" id="how">How it works</h3><ol class="rs-flow">')
    out += [f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in p['how']]
    out.append('</ol>')
    out.append(_split(f'<h3 class="rs-h3" id="earn">How it pays for itself</h3><p>{e(EARN.get(domain, DEFAULT_EARN))}</p>', _fig(imgs, 'how'), flip=True))
    if not p.get('volunteers'):
        out.append(f'<h3 class="rs-h3" id="pay">How we pay our team</h3><p>{e(CASH_PAY)}</p>')
    om = OPEN.get(domain)
    if om:
        out.append('<div class="rs-cols">'
                   '<div class="rs-card"><h3 class="rs-h3" id="costs">What it costs to run</h3><ul class="rs-bullets rs-arrows">'
                   + ''.join(f'<li>{e(x)}</li>' for x in om['costs']) + '</ul></div>'
                   '<div class="rs-card"><h3 class="rs-h3" id="setup">How to set one up</h3><ol class="rs-bullets rs-num">'
                   + ''.join(f'<li><b>{e(a)}.</b> {e(b)}</li>' for a, b in om['setup']) + '</ol></div></div>')
        if om['services']:
            out.append('<h3 class="rs-h3" id="services">Shared services we use</h3><ul class="rs-services">'
                       + ''.join(f'<li><a href="{SERVICES[k][1]}" rel="noopener">{e(SERVICES[k][0])}</a> <span>{e(SERVICES[k][2])}.</span></li>' for k in om['services'])
                       + '</ul><p class="rs-small">Anyone starting their own can use these services too, or set up their own.</p>')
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
    t = [f'## Our organization model: how {name} works', '', f'**Where we are:** {p["status"]}', ''] + [x + '\n' for x in p['about']]
    t += ['### How it works', ''] + [f'{i}. **{a}.** {b}' for i, (a, b) in enumerate(p['how'], 1)] + ['']
    t += ['### How it pays for itself', '', EARN.get(domain, DEFAULT_EARN), '']
    if not p.get('volunteers'):
        t += ['### How we pay our team', '', CASH_PAY, '']
    if p.get('org'):
        t += org_text(name, p)
    om = OPEN.get(domain)
    if om:
        t += ['### What it costs to run', ''] + [f'- {x}' for x in om['costs']] + ['']
        t += ['### How to set one up', ''] + [f'{k}. **{a}.** {b}' for k, (a, b) in enumerate(om['setup'], 1)] + ['']
        if om['services']:
            t += ['### Shared services we use', ''] + [f'- [{SERVICES[k][0]}]({SERVICES[k][1]}): {SERVICES[k][2]}.' for k in om['services']] + ['']
    if p.get('decided'):
        t += ['### What we\'ve decided', ''] + [f'- {x}' for x in p['decided']] + ['']
    if p.get('next'):
        t += ['### What comes next', ''] + [f'- {x}' for x in p['next']] + ['']
    t += ['### Start your own', '', f'Nothing here is secret. Anyone can copy how {name} works and open their own version.', '']
    t += [f'{i}. **{a}.** {b}' for i, (a, b) in enumerate(copy_steps(name, p), 1)] + ['', '## The research', '']
    return '\n'.join(t)
