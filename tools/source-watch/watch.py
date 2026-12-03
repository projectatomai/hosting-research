#!/usr/bin/env python3
"""Watch every research source we use for changes (Brad 2026-12-03: source URLs live only in code and are
monitored so our research stays current; nothing is credited or linked on the sites).

python3 tools/source-watch/watch.py [--limit N] [domain ...]
Local copy of the cloud monitor (tools/source-watch/worker, Worker atom-source-watch). Reads tools/research-gen/sources.json, fetches each URL, hashes its visible text, compares with state.json
and writes changes.json: the sources whose page changed since last time. The weekly scheduled task then
re-reads those pages, updates our own-words summaries in tools/research-gen (data.py / more/*.py),
rebuilds and ships. Dead links are listed too so they can be replaced.
"""
import concurrent.futures as cf, hashlib, json, os, re, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'research-gen', 'sources.json')
STATE = os.path.join(HERE, 'state.json')
OUT = os.path.join(HERE, 'changes.json')
UA = 'Mozilla/5.0 (compatible; research-watch/1.0)'


def text_hash(body):
    t = re.sub(r'<script\b.*?</script>|<style\b.*?</style>|<[^>]+>', ' ', body, flags=re.S | re.I)
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r'\b\d{1,2}:\d{2}(:\d{2})?\b', '', t)  # ignore clocks that change every load
    return hashlib.sha256(t.encode('utf-8', 'ignore')).hexdigest()[:20]


def fetch(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': UA})
        with urllib.request.urlopen(req, timeout=25) as r:
            ctype = r.headers.get('Content-Type', '')
            body = r.read(3_000_000)
            if 'html' in ctype or 'text' in ctype:
                return r.status, text_hash(body.decode('utf-8', 'ignore'))
            return r.status, hashlib.sha256(body).hexdigest()[:20]
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:
        return 0, None


def main():
    args = sys.argv[1:]
    limit = None
    if '--limit' in args:
        i = args.index('--limit'); limit = int(args[i + 1]); del args[i:i + 2]
    only = set(args)
    src = json.load(open(SRC))
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    jobs = {}
    for d, rows in src.items():
        if only and d not in only: continue
        for r in rows:
            if r['url'].startswith('http'):
                jobs.setdefault(r['url'], []).append((d, r['title']))
    urls = list(jobs)[:limit] if limit else list(jobs)
    changed, dead, now = [], [], time.strftime('%Y-%m-%d')
    with cf.ThreadPoolExecutor(16) as ex:
        for url, (code, h) in zip(urls, ex.map(fetch, urls)):
            old = state.get(url, {})
            if h is None:
                dead.append(dict(url=url, status=code, used_on=jobs[url]))
                continue
            if old.get('hash') and old['hash'] != h:
                changed.append(dict(url=url, used_on=jobs[url], last_seen=old.get('seen')))
            state[url] = dict(hash=h, seen=now)
    json.dump(state, open(STATE, 'w'), indent=0, sort_keys=True)
    json.dump(dict(checked=len(urls), date=now, changed=changed, dead=dead), open(OUT, 'w'), indent=1, ensure_ascii=False)
    print(f'source-watch: {len(urls)} checked, {len(changed)} changed, {len(dead)} unreachable')


if __name__ == '__main__':
    main()
