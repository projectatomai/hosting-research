# Live money widget (v1)

The U.S. debt ticking up every second, Bitcoin's live price with a one-year graph, and what a 1913 dollar
buys today, side by side. Used on faithwell.ai/money/ and paywell.site.

Embed on any site served by atom-domain-sites:

1. Copy `money-live.v1.js` and `money-live.v1.css` from this folder into the site's `/assets/` (do it in the
   site's generator so it stays in sync).
2. In `<head>`:
   `<link rel="stylesheet" href="/assets/money-live.v1.css"><script defer src="/assets/money-live.v1.js"></script>`
3. Where it should appear: `<div data-money-live></div>`

Data comes from `/api/money-live` (domain-sites/functions/money-live.js, routed in _middleware.js for every
host). It reads public records server side and caches them at the edge. Source URLs stay in code; the widget
shows no credits. Optional: `data-money-live-api="/api/money-live"` to point elsewhere.

Theme with CSS variables on the div or a parent: `--ml-bg` (card), `--ml-ink`, `--ml-muted`, `--ml-line`,
`--ml-up`, `--ml-down` (debt line), `--ml-accent` (Bitcoin line).
