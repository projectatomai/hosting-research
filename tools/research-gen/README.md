# research-gen

Builds a `/research/` page on every domain site from `data.py` (public sources, summarized in our own words, every source linked).

- Edit `data.py`, then run `python3 tools/research-gen/build.py` (or pass domains to build only some).
- Re-run it after any site generator (petgrove-gen, clothworks-gen, sidestreet-gen, ...) so the Research page and footer links come back.
- Each page reuses the site's own careers page (or privacy page) as its template, so it keeps the site's look, footer and visitor-counter rules.
- moontrace.ai is skipped here: it is a separate Pages project on the Mac (/Volumes/Expand/Projects/Atom/site-mirrors/moontrace).
- Rules: no prices or money, no advice, no links or mentions of our other brands, accurate titles and sources only.
