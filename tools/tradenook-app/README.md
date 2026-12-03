# Tradenook market (tradenook.ai/market)

The working Tradenook trading website. TypeScript end to end, open source (Unlicense), free to copy.

- `../../domain-sites/functions/tradenook-api.ts`: the API (Cloudflare Pages Functions, compiled by Pages). Routed from `_middleware.js` for `tradenook.ai/api/*`.
- `src/client/*.ts`: the browser app, bundled to `../../domain-sites/tradenook.ai/market/app.js` with `npm run build` (commit the built file; Pages has no build step).
- `schema.sql`: D1 database `tradenook`, bound to Pages project `atom-domain-sites` as `TRADENOOK_DB`.

Rules it enforces: BioLock-only sign-in; no listed prices; one offer per buyer per item, and the first offer that meets the seller's private minimum (optional) takes it; all payments in Bitcoin, checked on chain; consignment splits paid in one transaction (seller 50% Explorer, 55% Builder, 60% Guide; the rest to the nook); small items ship in box S, M or L with a printable 4 × 6 label; both sides must rate every trade before the next offer, and every rating is public (`/api/ratings.json`); after rating, the buyer can send extra with a slider.

Test mode: Bitcoin signet only (via mempool.space/signet). Real funds need a code change plus a typed go-ahead.

Local test: `npx wrangler pages dev ../../domain-sites --d1 TRADENOOK_DB=tnlocal --binding DEV_HOST=tradenook.ai`, then open http://localhost:8788/market/.
