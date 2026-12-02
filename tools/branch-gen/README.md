# branch-gen

Adds a prominent "We're open source / Open your own branch" band above the "Join our team" band (or the footer) of every domain site's home page, in each brand's voice:
anyone can open their own branch without asking us, and can give it a different name; our designs, research and open specs are public domain.
Regulated brands also get "Every branch still needs its own local licenses."

- Edit `data.py`, then run `python3 tools/branch-gen/build.py` (or pass domains).
- research-gen/build.py runs this at the end, so re-running research-gen after a site generator keeps the note.
- Mac-hosted sites (moontrace, sunlaid, lightwell, cypress mirror, skillfarm) and Glimmer use `inject()` from build.py with their own copy.
