-- Paywell D1 schema (binding PAYWELL_DB, database "paywell"). Public domain.
-- Customer ratings (one per visit). person = Paywell person id for team visits, or first name for sample links.
CREATE TABLE IF NOT EXISTS ratings (visit TEXT PRIMARY KEY, brand TEXT, person TEXT, stars INTEGER NOT NULL, note TEXT, status TEXT NOT NULL, ip_hash TEXT, created INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS ratings_person ON ratings(person, created);
CREATE INDEX IF NOT EXISTS ratings_ip ON ratings(ip_hash, created);
-- Short receipt codes that map to a signed link.
CREATE TABLE IF NOT EXISTS codes (code TEXT PRIMARY KEY, token TEXT NOT NULL, created INTEGER NOT NULL);
-- Wallet vault: BioLock-locked wallet backups we cannot open.
CREATE TABLE IF NOT EXISTS vault (cred TEXT PRIMARY KEY, auth TEXT NOT NULL, blob TEXT NOT NULL, salt TEXT NOT NULL, created INTEGER NOT NULL, updated INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS vault_hits (ip_hash TEXT NOT NULL, at INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS vault_hits_ip ON vault_hits(ip_hash, at);
-- Teams, people, BioLock keys, sessions, setup links.
CREATE TABLE IF NOT EXISTS orgs (id TEXT PRIMARY KEY, name TEXT NOT NULL, share_cents INTEGER NOT NULL, created INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS people (id TEXT PRIMARY KEY, org TEXT NOT NULL, name TEXT NOT NULL, tier INTEGER NOT NULL, admin INTEGER NOT NULL DEFAULT 0, payout_mode TEXT NOT NULL, payout_addr TEXT, created INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS people_org ON people(org, created);
CREATE TABLE IF NOT EXISTS creds (id TEXT PRIMARY KEY, person TEXT NOT NULL, jwk TEXT NOT NULL, counter INTEGER, created INTEGER NOT NULL, used INTEGER);
CREATE TABLE IF NOT EXISTS sessions (hash TEXT PRIMARY KEY, person TEXT NOT NULL, exp INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS chal (id TEXT PRIMARY KEY, exp INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS setup (token TEXT PRIMARY KEY, org TEXT NOT NULL, name TEXT NOT NULL, tier INTEGER NOT NULL, exp INTEGER NOT NULL, used INTEGER NOT NULL DEFAULT 0, created INTEGER NOT NULL);
-- Peer reviews: one per author, teammate and day.
CREATE TABLE IF NOT EXISTS peer (author TEXT NOT NULL, target TEXT NOT NULL, day TEXT NOT NULL, stars INTEGER NOT NULL, note TEXT, created INTEGER NOT NULL, PRIMARY KEY (author, target, day));
CREATE INDEX IF NOT EXISTS peer_target ON peer(target, created);
-- Team chat.
CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY AUTOINCREMENT, org TEXT NOT NULL, channel TEXT NOT NULL, person TEXT NOT NULL, body TEXT NOT NULL, created INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS messages_org ON messages(org, channel, id);
-- Strikes (Builder standard). A teammate gives one with a written reason; it counts once another teammate confirms
-- (right away on teams of two). 3 counted strikes: separated at once, final pay due now, barred for a year.
ALTER TABLE people ADD COLUMN separated INTEGER;
ALTER TABLE people ADD COLUMN rehire_after INTEGER;
ALTER TABLE people ADD COLUMN final_pay_due INTEGER;
CREATE TABLE IF NOT EXISTS strikes (id TEXT PRIMARY KEY, org TEXT NOT NULL, person TEXT NOT NULL, by_person TEXT NOT NULL, reason TEXT NOT NULL, status TEXT NOT NULL, confirmed_by TEXT, created INTEGER NOT NULL, counted_at INTEGER);
CREATE INDEX IF NOT EXISTS strikes_person ON strikes(person, status);
CREATE INDEX IF NOT EXISTS strikes_org ON strikes(org, status);
-- One-year bar across every Paywell team: each BioLock key of a person who left after 3 strikes.
CREATE TABLE IF NOT EXISTS bars (cred TEXT PRIMARY KEY, person TEXT NOT NULL, name TEXT NOT NULL, until INTEGER NOT NULL, created INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS bars_until ON bars(until);
-- Hours: each person reports their own weekly total (just the number). Paid $100 per hour, take-home.
CREATE TABLE IF NOT EXISTS hours (person TEXT NOT NULL, week TEXT NOT NULL, hours INTEGER NOT NULL, updated INTEGER NOT NULL, PRIMARY KEY (person, week));
