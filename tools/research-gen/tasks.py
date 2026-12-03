"""Turn each company's research plan into tasks.json for OpenTalon.

Reads the `next` items in plans.py, matches each domain to its Branchwell company and writes
out/tasks/<company>/tasks.json. Publish each file at the root of <company>/research on Branchwell,
where OpenTalon's Branchwell projects view imports it.

Each task: id, title, description, company, repo (the project to work in), source (the research page), status.
Domains that are not Branchwell companies are skipped.

    python3 tools/research-gen/tasks.py            # write out/tasks/
    python3 tools/research-gen/tasks.py --check    # list the mapping only
"""
import json
import pathlib
import re
import sys
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from plans import PLANS  # noqa: E402

BRANCHWELL = 'https://branchwell.ai'
OUT = pathlib.Path(__file__).parent / 'out' / 'tasks'
# Protomota brands stay on GitHub and never get Branchwell tasks.
SKIP = {'protomota'}
HEADERS = {'User-Agent': 'research-gen/1.0', 'Accept': 'application/json'}


def get(path):
    request = urllib.request.Request(f'{BRANCHWELL}{path}', headers=HEADERS)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def stem(domain):
    return re.sub(r'^(www\.|hello)', '', domain.split('.')[0].lower())


def match_companies(programs):
    by_domain = {p['domain'].lower(): p for p in programs if p.get('domain')}
    by_handle = {p['handle'].lower(): p for p in programs}
    matched = {}
    for domain in PLANS:
        company = by_domain.get(domain.lower()) or by_handle.get(stem(domain))
        if company and company['handle'] not in SKIP:
            matched[domain] = company
    return matched


def project_repo(handle):
    names = {r['name'].split('/', 1)[-1] for r in get(f'/api/repos?owner={handle}').get('repos', [])}
    for name in ('app', 'website', 'source', 'research'):
        if name in names:
            return f'{BRANCHWELL}/{handle}/{name}'
    return None


def tasks_for(domain, company, repo):
    plan = PLANS[domain]
    source = f'https://{domain}/research/'
    context = plan.get('status', '').strip()
    tasks = []
    for number, item in enumerate(plan.get('next', []), start=1):
        title = item.strip().rstrip('.')
        description = f'{item.strip()}\n\nWhere things stand: {context}' if context else item.strip()
        tasks.append(dict(id=f"{company['handle']}-{number}", title=title, description=description,
                          company=company['handle'], repo=repo, source=source, status='open'))
    return tasks


def main():
    matched = match_companies(get('/api/companies')['programs'])
    skipped = sorted(set(PLANS) - set(matched))
    if '--check' in sys.argv:
        for domain, company in sorted(matched.items()):
            print(f"{domain:32} {company['handle']}")
        print('skipped:', ', '.join(skipped) or 'none')
        return
    written = 0
    for domain, company in sorted(matched.items()):
        repo = project_repo(company['handle'])
        tasks = tasks_for(domain, company, repo) if repo else []
        if not tasks:
            continue
        folder = OUT / company['handle']
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'tasks.json').write_text(json.dumps({'company': company['handle'], 'tasks': tasks}, indent=2) + '\n')
        written += 1
    print(f'wrote {written} tasks.json files to {OUT}; skipped {len(skipped)}: {", ".join(skipped)}')


if __name__ == '__main__':
    main()
