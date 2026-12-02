# No orphans

Brad's rule: no single word alone on the last line of any paragraph, card or heading, on any site.

- `assets/no-orphans/no-orphans.css` – `text-wrap: balance` on headings, `text-wrap: pretty` on body text.
- `assets/no-orphans/no-orphans.js` – joins the last two words of every text block with a non-breaking space
  (on load and for text added later; long pairs that would overflow a narrow screen are left alone).
- `python3 tools/no-orphans/build_snippet.py` – rebuilds `assets/no-orphans/snippet.html` (inline CSS + JS)
  and `domain-sites/functions/_no-orphans.js`. Run after editing either file.
- Domain sites (Pages atom-domain-sites): `functions/_middleware.js` adds the snippet to every HTML page,
  so every generator's output is covered automatically.
- Other static sites: `python3 tools/no-orphans/inject.py <folder>` adds or refreshes the snippet in every .html file.
- `node tools/no-orphans/check.js [--inject] <file-or-url> ...` counts orphans at 390px and 1280px.
