# Branchwell

Open Git hosting, running at https://branchwell.ai. This repository is Branchwell's own full source, and
Branchwell is maintained here, on Branchwell itself: https://branchwell.ai/branchwell/source

- Anyone can pull. Anyone signed in (BioLock: your device's fingerprint or face, nothing else) can push straight to a branch.
- No pull requests and no reviews. 3 votes down removes a commit or branch; 3 votes up keeps it for good.
- Public domain under the Unlicense (see LICENSE). Copy it, run your own, change anything.

## What's inside

- `src/index.ts`: routes, pages, the app API (`/api/repos`, `/api/programs`, push-key requests for desktop apps).
- `src/repo.ts`: one Durable Object (SQLite) per repository: Git objects, branches, commit records, votes, removals.
- `src/git/`: pkt-lines, pack reading and writing, deltas, SHA-1. Smart HTTP protocol v0 (clone, fetch, push).
- `src/auth.ts`: BioLock sign-in (WebAuthn, platform authenticators only, user verification required), add-a-device links, push keys.
- `src/checks.ts`: what every pushed file must pass.
- `src/features.ts`: the "New feature" badge and thumbs widget for apps (`/widget/features.v1.js`).
- `static/`: browser script and the visitor counter, bundled into `src/static.ts` by `build-static.mjs`.
- `migrations/`: the D1 database schema.

## Run your own

You need Node 20+, and a Cloudflare account with Workers, D1 and Durable Objects.

```sh
git clone https://branchwell.ai/branchwell/source.git branchwell && cd branchwell
npm install

# 1. Your own database
npx wrangler d1 create branchwell          # copy the database_id it prints
#    put that id in wrangler.jsonc (d1_databases[0].database_id)
#    and change "routes" to your own domain
for f in migrations/0*.sql; do npx wrangler d1 execute branchwell --remote --file "$f"; done

# 2. Your own address
#    set SITE in src/html.ts to your https:// address

# 3. Go
npm run deploy
```

Try it on your own computer first: run the migrations with `--local` instead of `--remote`, then `npm run dev`.
BioLock needs a real device with a fingerprint reader or face unlock, and the page's address must match the site name.

There are no secrets to set. Sign-in keys are public keys made on each person's device, and push keys
are stored only as one-way hashes.

## Working on Branchwell

1. Clone it, make your change on a branch or on `main`, and push. Sign in at /account and make a push key first.
2. Everyone can see and vote on every commit. 3 down and it is reverted, 3 up and it stays for good.
3. `npm run check` must pass.

## How branchwell.ai is deployed

branchwell.ai is deployed from this repository, never from anywhere else. `scripts/deploy.sh` clones
`main` from Branchwell, shows every change since the last deploy, and deploys only after a maintainer has
read that change and typed yes. Anyone can push here, so nothing goes live without that read.
