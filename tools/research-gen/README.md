# research-gen

Builds a `/research/` page on every domain site from `data.py` (public sources, summarized in our own words, every source linked).

- Edit `data.py`, then run `python3 tools/research-gen/build.py` (or pass domains to build only some).
- Re-run it after any site generator (petgrove-gen, clothworks-gen, sidestreet-gen, ...) so the Research page and footer links come back.
- Then run `python3 tools/site-shell/apply.py` (hard rule: every subpage keeps the site's header, nav, theme and footer).
- Each page reuses the site's own careers page (or privacy page) as its template, so it keeps the site's look, footer and visitor-counter rules.
- moontrace.ai is skipped here: it is a separate Pages project on the Mac (/Volumes/Expand/Projects/Atom/site-mirrors/moontrace).
- Rules: no prices or money, no advice, no links or mentions of our other brands, accurate titles and sources only.

## Glimmer mirror (keep in sync)
Every site's research is also in Glimmer (projectatom.ai/glimmer, library category `site-research`, one post per site plus an index).
After changing any research (data.py, apps.py, extra.py, or protomota-com lib/research-sources.js), run
`python3 tools/research-gen/glimmer.py ../protomota-com > ../protomota-com/d1/glimmer/0092_site_research.sql`
and apply that file to D1 `glimmer-social` (wrangler d1 execute glimmer-social --remote --file …, or the D1 query API).
Statements are upserts with stable ids, so re-running updates in place. Bright Iris research lives in data.py like the rest.
- Each item gets an anchor id `s1`, `s2`, ... in list order. chewandrinse.com's home page links to these numbers (tools/chewandrinse-gen/build.py), so append new chewandrinse items at the end.
