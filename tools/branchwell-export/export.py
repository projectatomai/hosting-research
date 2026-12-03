#!/usr/bin/env python3
"""Export all our public research into a plain Git repo for Branchwell (branchwell.ai/research).

  python3 tools/branchwell-export/export.py OUT_DIR [path/to/protomota-com]

Writes, for every site that has a Research page:
  sites/<domain>/README.md   plan + every source, summarized in our own words (Markdown)
  sites/<domain>/sources.json the same sources as data: title, source, year, url, summary, group
  sites/<domain>/img/*.webp   the research photos, when the site has them
plus tools/research-gen (the generator and its data files) and README / CONTRIBUTING / LICENSE.
Re-run any time; it overwrites OUT_DIR's sites/ and tools/ folders.
"""
import json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
RG = os.path.normpath(os.path.join(HERE, '..', 'research-gen'))
sys.path.insert(0, RG)
from glimmer import collect, CC0, ROOT  # noqa: E402
from plan_render import plan_text  # noqa: E402
from build import more_groups  # noqa: E402


# Never on Branchwell: Project ATOM itself, personal sites, and brands Brad asked to keep off (2026-12-02).
# Never exported to public Branchwell research. Project ATOM's own site (projectatom.ai, from protomota-com)
# is allowed on Branchwell only as a PRIVATE repo: atom/projectatom-site (Brad, 2026-12-03). Deploys stay on GitHub.
KEEP_OFF = {'projectatom.ai', 'braddunlap.info', 'brightpatchstories.com', 'neverwastv.com', 'trendii.ai', 'quillflow.ai', 'otherworldvision.com', 'noctvrne.ai', 'jotkey.ai', 'champagnedamage.com', 'doctors.projectatom.ai'}


def main(out, protomota):
    sites = {d: v for d, v in collect(protomota).items() if d not in KEEP_OFF}
    for sub in ('sites', 'tools'):
        shutil.rmtree(os.path.join(out, sub), ignore_errors=True)
    rows = []
    for d in sorted(sites):
        name, intro, items = sites[d]
        dest = os.path.join(out, 'sites', d)
        os.makedirs(dest, exist_ok=True)
        groups = [('Key sources', items)] + more_groups(d, [it[3] for it in items])
        md = [f'# {name}: research', '', intro, '']
        pt = plan_text(d, name)
        if pt:
            md += [pt.replace('## The research', '').rstrip(), '']
        md += ['## The research', '']
        data = []
        for head, group in groups:
            md += [f'### {head}', '']
            for title, source, year, url, summary in group:
                meta = source + (f', {year}' if year else '')
                md += [f'- **[{title}]({url})**  ', f'  *{meta}*  ', f'  {summary}', '']
                data.append(dict(title=title, source=source, year=year, url=url, summary=summary, group=head))
        img = os.path.join(ROOT, d, 'research', 'img')
        if os.path.isdir(img):
            os.makedirs(os.path.join(dest, 'img'), exist_ok=True)
            for f in sorted(os.listdir(img)):
                if f.endswith('.webp'):
                    shutil.copy(os.path.join(img, f), os.path.join(dest, 'img', f))
            pics = [f for f in ('hero', 'how', 'team', 'detail') if os.path.exists(os.path.join(dest, 'img', f + '.webp'))]
            if pics:
                md[2:2] = [' '.join(f'![{name} {p}](img/{p}.webp)' for p in pics[:1]), '']
        md += ['---', '', f'Live page: https://{d}/research', '', CC0, '']
        open(os.path.join(dest, 'README.md'), 'w').write('\n'.join(md))
        json.dump(data, open(os.path.join(dest, 'sources.json'), 'w'), indent=1, ensure_ascii=False)
        rows.append((d, name, len(data)))
    # The generator and its data, so anyone can rebuild the pages.
    t = os.path.join(out, 'tools', 'research-gen')
    shutil.copytree(RG, t, ignore=shutil.ignore_patterns('out', '__pycache__', '*.pyc'))
    total = sum(r[2] for r in rows)
    readme = ['# Research', '',
              f'{total:,} public sources from {len(rows)} sites, each summarized in plain words with a link to the original. '
              'Every site also has its full plan: how it works, how it keeps going, how the team is organized and how to start your own.', '',
              '## Get it', '', '```sh', 'git clone https://branchwell.ai/research.git', 'cd research', 'git pull   # any time, to get the newest', '```', '',
              '## Add to it', '',
              'Edit any `sites/<site>/README.md` or `sources.json`, commit, and push straight to `main` (or a new branch). '
              'There is no pull request and no review. People vote on each commit: 3 votes down removes it, 3 votes up keeps it for good. '
              'Full steps: https://branchwell.ai/how-to-contribute', '',
              '## What a good source looks like', '',
              '- A real, public link anyone can open (a study, an official page, a dataset).',
              '- A short summary in your own words. No copied paragraphs.',
              '- No prices, no ads, no private personal details.', '',
              '## Sites', '', '| Site | Sources |', '|---|---|']
    readme += [f'| [{n}](sites/{d}/README.md) | {c} |' for d, n, c in rows]
    readme += ['', '## License', '', CC0, '']
    open(os.path.join(out, 'README.md'), 'w').write('\n'.join(readme))
    open(os.path.join(out, 'CONTRIBUTING.md'), 'w').write('\n'.join([
        '# Contributing', '',
        '1. Sign in at https://branchwell.ai/signin with BioLock (face, fingerprint or device PIN).',
        '2. Make a push key at https://branchwell.ai/account. Git asks for it the first time you push.',
        '3. Edit, commit, push:', '', '```sh', 'git add -A', 'git commit -m "Add a source on ..."', 'git push', '```', '',
        'Your commit lands right away if it passes the checks (no secrets, no file over 10 MB, valid JSON). '
        'It shows as new until 3 people vote it up. If 3 people vote it down first, it is removed from the branch.', '',
        'Want to try something bigger? Push a new branch: `git push origin HEAD:my-idea`. Branches follow the same 3-vote rule.', '']))
    open(os.path.join(out, 'LICENSE'), 'w').write(
        'CC0 1.0 Universal (public domain dedication)\n\nTo the extent possible under law, the contributors have waived all copyright '
        'and related rights to the summaries, plans and code in this repository. See https://creativecommons.org/publicdomain/zero/1.0/\n\n'
        'Each linked original source belongs to its own authors and keeps its own license.\n')
    print(f'{total} sources, {len(rows)} sites -> {out}', file=sys.stderr)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
