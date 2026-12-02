# Paygrove plan

Status 2026-12-02: website, team app preview (web, installable) and customer rating pages are built in
**test mode**. No real money moves. paygrove.ai is not registered yet.

Where things live
- Site: `domain-sites/paygrove.ai/` (static pages built by `tools/paygrove-gen/build.py`; `rate/`, `app/` hand-written JS).
- Rating API: `domain-sites/functions/paygrove-api.js`, called from `_middleware.js` for host paygrove.ai
  (`/api/rate/sample|check|code|submit`, `/r/<token>` serves the rating page).
- Preview before the domain exists: branch `paygrove` of this repo → https://paygrove.atom-domain-sites.pages.dev
- Live mode switch: Pages env `PAYGROVE_LIVE=1`, secret `PAYGROVE_LINK_KEY`, D1 binding `PAYGROVE_DB` (schema.sql).
  Until all three exist the API stays in test mode (public test key, sample links only, records nothing).

## Pay model (Brad 2026-12-02)
- Base pay: the legal minimum wage where the person works (the higher of federal, state and local),
  in USD, through a normal payroll provider, with normal payroll tax withholding and overtime.
- Weekly Bitcoin bonus (Brad 2026-12-02) = score × tier shares × company's value of one share. Company-funded.
  - Score 0-100 over a rolling 4 weeks: customer reviews 60% + peer reviews 40% (5★ = 100, 1★ = 0). Customer 1-2★ count only
    after verification. No reviews in a week: score holds.
  - Peer reviews: teammates who worked with you, 1-5★ on teamwork/care/reliability + optional note, weekly, private (reviewee and
    managers don't see who wrote it), one per teammate per week, no self-review, collusion/brigading flagged and removed.
  - Three tiers (Brad's names): Explorer (start, 1 share), Builder (growing, 1.5 shares), Guide (on the way to mastery, 2 shares).
    Moving up reviewed quarterly (score + teammates). Moving down only after a full quarter of low scores, written notice, disputable.
- Bonuses are wages: valued in USD on payday, on the pay stub and W-2, with federal/state withholding and
  FICA. Nothing is hidden from payroll.
- Bonus never below 0; only the current unpaid week can change. Never touches wages, earned pay, wallet balances or paid bonuses.
  Disputes within 14 days, paused while reviewed, decision in 5 business days by someone outside the team; ties go to the team member.
- Diagram: paygrove.ai home + /how-it-works; shared snippet tools/paygrove-gen/bonus_diagram.html on every brand fair-pay page
  (Petgrove, Homegrove, Pureloo, Clothworks).

## Signup: where the Bitcoin goes (Brad 2026-12-02)
- After the passkey is made, step 2 asks: "Create a wallet for me" (default; non-custodial wallet made with the account, backup locked by the passkey via /api/vault) or "Use my own wallet" (paste an address; checked for bech32/bech32m checksum or base58 format; bonuses sent there each payday).
- Changeable any time in Wallet > Where your bonus goes. Live: changing the payout address needs passkey re-confirm + 24-hour hold + notice (anti-hijack).

## Team chat (Brad 2026-12-02)
- Part of the team app (web first): channels per company, messages, emoji reactions, GIFs, shout-outs. Warm and fun, not corporate.
- Preview: sample channels; posts stay in the viewer's browser only. Live: Durable Object per company channel (WebSocket) + D1 history, R2 for images.
- GIFs in the preview are our own animated stickers (no third-party GIF service, which would track people). A GIF search can come later through our own proxy.
- Chat never affects pay; shout-outs are just kind words.

## Sign-in (Brad 2026-12-02, final): passkeys only, on all our sites and apps
- WebAuthn passkeys (face or fingerprint). No usernames, no passwords, no Apple or Google sign-in.
- Accounts are issued by the company: a one-time setup link (short expiry, single use) registers the first passkey; adding a device needs a new link.
- Server: verify WebAuthn assertions (challenge in KV, 5-minute expiry), store only public keys, rate-limit attempts.
- Money moves (send, convert) always show a review screen and ask for the passkey again (user verification required).
- Risk: whoever gets a setup link can enroll a passkey. Links go only to the person's own phone/email, expire in 24 hours, and every new device shows in Security with a notice.

## Tap to pay (Brad 2026-12-02)
- No kiosks. Team members' phones running the Paygrove app take payment: the customer taps their phone (with the Paygrove app) to the team member's phone and approves in their own app, priced in USD, paid in Bitcoin.
- Right after paying, the customer's app asks them to rate the visit. A great rating raises the team member's rating bonus, paid by the company (not a tip; no tip screens).
- Android: phone-to-phone NFC works (Host Card Emulation on the payer, reader mode on the team phone). Web NFC works only in Chrome on Android.
- iPhone: apps can't freely do phone-to-phone NFC. Card emulation needs Apple's NFC & SE entitlement and agreement (offered in some countries incl. the US since iOS 18.1); reading NDEF tags is allowed. Until that's approved: fallback is a one-time QR payment request (Bitcoin/Lightning invoice) on the team phone that the customer scans; Bluetooth/ultrasonic proximity is a later option.
- Compliance: taking customer payments in Bitcoin = merchant payment processing. Use a licensed processor/custodian to receive and settle (and to convert to USD if the company wants), with sales tax and receipts as usual. Paygrove itself must not hold customer funds.
- Preview: "Take payment" tab simulates the tap, shows the QR fallback and the customer's rating prompt. Nothing moves.

## Paygrove Android app: person-to-person Bitcoin by tapping phones (built 2026-12-02)
- Code: apps/paygrove-android (Kotlin, Compose, BDK 3.2.0). CI: .github/workflows/paygrove-android.yml builds the APK and an emulator smoke test; APK + screenshots on release `paygrove-android-test`. Move to its own repo (projectatomai/paygrove) when one can be created.
- Wallet backup locked by the passkey (Brad 2026-12-02): nobody writes down recovery words. On create, the app makes a passkey
  (Credential Manager, RP ID paygrove.atom-domain-sites.pages.dev until paygrove.ai is ours) with the WebAuthn PRF extension.
  HKDF(PRF) gives an AES-256-GCM key that encrypts the wallet words on the phone, plus an access value whose SHA-256 the server keeps.
  The locked box goes to D1 `vault` via POST /api/vault/save|get|delete (30 calls / 10 min per IP). We can't open it: non-custodial.
  New phone: sign in with the synced passkey, fetch, decrypt. No passkey/PRF available: wallet still works, Home shows "Backup is off".
  assetlinks.json (served by paygrove-api.js) pins the committed TEST signing key app/paygrove-test.keystore; swap for a private release key at launch.
  Daily use: words also kept on the phone under an Android Keystore key. Face/fingerprint to open and to confirm every payment.
- Signet only (test coins, no value) while TEST_MODE = true. Mainnet needs the checks below.
- Tap to pay: the payee's phone emulates an NFC Forum Type 4 tag (HostApduService) holding https://paygrove.ai/pay?u=<BIP21>&r=<rating link>. The payer's app reads it in reader mode, shows dollars first, confirms with face/fingerprint, sends. A phone without the app (including iPhone, which reads NFC URL tags natively) opens paygrove.ai/pay and pays from any wallet. QR shows the same link.
- After paying, if the request carries a rating link, the payer is asked to rate (company-funded bonus, never a tip).
- Next: Lightning for instant small payments (e.g. LDK Node) so the payee sees "paid" in seconds; iPhone app with Apple's NFC entitlement; mainnet switch.

## Customer rating links
- Token = base64url(JSON {v visit id, b brand, s service, p first name, d date, x expiry}) + "." + HMAC-SHA256 (12 bytes).
- One rating per visit (D1 primary key), 14-day expiry, honeypot, IP hashed with the secret for fraud review.
- Delivery: QR on receipts, SMS, email. Short receipt codes map to tokens in the `codes` table.
- Brand sites (Petgrove, Homegrove, Pureloo, MyFabrics) link `https://paygrove.ai/rate`, `/fair-pay`, `/learn`.

## Mobile apps (next, via app-factory once money flows are approved)
- The web app at /app/ is the single source of the UI and works now on any phone (add to home screen).
- iPhone: SwiftUI app, XcodeGen, Paygrove's own bundle id and Apple team, TestFlight only (never submit for
  review; Brad submits). Passkeys + Face ID, push for "bonus paid" and "new rating".
- Android: Kotlin + Compose, same API, internal testing track.
- Both are thin clients over a Paygrove API (Workers + D1 for ratings; payroll and wallet data come from the
  licensed providers below). Wallet keys never stored by Paygrove servers.
- Not built yet on purpose: shipping a wallet app before custody and licensing are settled would mislead people.

## Checks needed before any real money moves
Payroll and wage law
1. Pick a payroll provider that can pay part of wages in Bitcoin, or pay the bonus in USD on the stub and
   have a licensed provider buy and deliver the BTC (common route). Base wage always USD.
2. Minimum wage, overtime and pay-frequency rules per state/city (FL, WA, Seattle rates differ; Seattle's
   local minimum is above the state's). Bonus can't be used to meet minimum wage.
3. Wage-deduction rules: negative ratings only reduce an unearned, unpaid, discretionary performance bonus.
   Have employment counsel confirm the bonus plan wording in FL and WA (WA is strict about deductions and
   "earned" bonuses). Written bonus policy signed at hire.
4. Washington: paid sick leave, final-pay timing, and whether a Bitcoin-paid bonus satisfies "paid in
   lawful money" rules (it does not for base wages; keep the bonus clearly separate and optional to convert).
5. No-tipping: fine legally; make sure no tip credit is taken anywhere and no tip lines appear in POS.

Tax
6. IRS: virtual currency paid to employees is wages at fair market value when paid (IRS Notice 2014-21, Q&A 11);
   subject to federal income tax withholding (supplemental rate allowed),
   FICA and FUTA; reported on W-2. State withholding where applicable (FL and WA have no state income tax).
7. Employees' later sales/spends are their capital gains/losses; give them cost basis records (the app keeps
   date + USD value of each bonus). Brokers' 1099-DA reporting applies to the conversion provider.

Money transmission and custody
8. Paygrove must not hold or transmit customer or employee funds itself unless licensed. Use a licensed
   custodian/exchange (state money-transmitter licenses or a NY trust charter partner; FinCEN MSB).
   Prefer self-custody wallets for employees with a guided backup, plus an optional custodial partner account.
9. The wallet lives in the same app as pay and team chat (Brad 2026-12-02): receive, send, trade. Trading (BTC↔USD) only through a licensed exchange partner embedded in the app (state money-transmitter licenses / FinCEN MSB, e.g. a crypto-as-a-service provider); they do KYC. Show rate and fee in USD before confirm.
10. Washington DFI money transmitter rules for crypto (WA covers virtual currency); Florida OFR (FL treats
    virtual currency under money services businesses law).

Consumer, privacy, ratings
11. FTC rules on reviews/ratings: never gate or incentivize customers, never suppress honest negatives
    (they're kept and reviewed, just not counted against pay unless verified).
12. SMS: TCPA consent and 10DLC registration for rating texts; CAN-SPAM for emails.
13. Privacy policy and data retention for pay records (FLSA: 3 years payroll, 2 years supporting records).
14. Security review of the API and the wallet flows before launch; no seed phrases ever sent to servers.

Related threads: WA cannabis Bitcoin legality research is a separate thread.
