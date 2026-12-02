# site-shell

HARD RULE (Brad, 2026-12-02): every subpage keeps its site's own header, nav, theme and footer.
Never a standalone page, never a dark page on a light site, never a page that drops the navigation.
"Don't do that style anywhere ever again."

`apply.py` enforces it on every domain site:
- Careers, Research and Privacy pages (and any page with no header) are rebuilt on the site's own home
  page: home `<head>` styles, home header + nav, home footer. Only the page's `<main>` content and its own
  stylesheets (careers.css, research.css) are kept.
- Other subpages that already have a header but an old nav get the home header (plus the home's header CSS).
- Full-window interactive pages are skipped (clearwake.ai/app, watchencyclopedia.org/x/...).

Run it LAST, after any generator (research-gen, designs-gen, sites-gen, sidestreet-gen, petgrove-gen, ...):

    python3 tools/site-shell/apply.py          # all sites
    python3 tools/site-shell/apply.py --check  # list pages that break the rule (exit 1 if any)

New generators: build subpages from the site's home page template (see designs-gen `build()`), never from a bare template.
