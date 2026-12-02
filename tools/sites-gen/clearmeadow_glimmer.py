#!/usr/bin/env python3
"""Mirror Clearmeadow's /prevention/ guides into Glimmer (D1 glimmer-social), category 'preventive-care'.
Run: python3 tools/sites-gen/clearmeadow_glimmer.py > out.json  (list of [sql, params]); upserts with stable ids."""
import json, os, re, sys, uuid, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clearmeadow_prevention as P

NS = uuid.UUID('6f1d3c2a-5b7e-4c1d-9a2f-3e4d5c6b7a81')
CC0 = 'Public domain (CC0): copy and share freely. Each linked source belongs to its authors. General health information, not medical advice. In an emergency, call 911.'

def md(body):
    t = body
    t = re.sub(r'<table>.*?<tbody>', '', t, flags=re.S)
    t = re.sub(r'</tbody></table>', '\n', t)
    t = re.sub(r'<tr><td>(.*?)</td><td>(.*?)</td></tr>', lambda m: f'\n- **{m.group(1)}**: {m.group(2)}', t, flags=re.S)
    t = re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>', r'[\2](\1)', t)
    t = re.sub(r'<h2>(.*?)</h2>', r'\n\n### \1\n', t)
    t = re.sub(r'<li>', '\n- ', t)
    t = re.sub(r'<(p|div)[^>]*>', '\n\n', t)
    t = re.sub(r'<b>|</b>', '**', t)
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    return re.sub(r'\n{3,}', '\n\n', t).strip()

UP = " ON CONFLICT(id) DO UPDATE SET title=excluded.title, body=excluded.body, source_title=excluded.source_title, source_url=excluded.source_url, source_publisher=excluded.source_publisher;"
INS = "INSERT INTO gl_posts(id,kind,author_id,category,title,body,source_title,source_url,source_publisher,stance,ai_made,created_at) VALUES (?,'library','glimmer','preventive-care',?,?,?,?,'Clearmeadow','neutral',1,strftime('%Y-%m-%dT%H:%M:%fZ','now'))" + UP

out = [["INSERT INTO gl_categories(slug,name,description,status,sort,created_at) VALUES ('preventive-care','Preventive care','Plain-language guides to staying well: screenings, heart numbers, movement, food, sleep, mental health, vaccines and everyday protection, from public health guidance. Public domain (CC0).','open',190,strftime('%Y-%m-%dT%H:%M:%fZ','now')) ON CONFLICT(slug) DO UPDATE SET name=excluded.name, description=excluded.description;", []]]
top = '\n'.join(f'{i}. **{a}** {b}' for i, (a, b) in enumerate(P.TOP_TEN, 1))
guides = '\n'.join(f'- [{t}](https://clearmeadow.ai/prevention/{s}/): {c}' for s, t, c, _, _ in P.TOPICS)
hub = f"The best public guidance on staying well, in plain words.\n\n### Ten things that matter most\n\n{top}\n\n### Guides\n\n{guides}\n\nFrom https://clearmeadow.ai/prevention/\n\n{CC0}"
out.append([INS, [str(uuid.uuid5(NS, 'clearmeadow-prevention')), 'Preventive care: ten things that matter most', hub, 'Preventive care · Clearmeadow', 'https://clearmeadow.ai/prevention/']])
for s, t, c, d, b in P.TOPICS:
    url = f'https://clearmeadow.ai/prevention/{s}/'
    out.append([INS, [str(uuid.uuid5(NS, 'clearmeadow-prevention-' + s)), f'Preventive care: {t}', md(b) + f'\n\nFrom {url}\n\n{CC0}', f'{t} · Clearmeadow', url]])
json.dump(out, sys.stdout)
