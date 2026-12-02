-- Paygrove live-mode D1 schema (binding PAYGROVE_DB). Test mode needs none of this.
CREATE TABLE IF NOT EXISTS ratings (visit TEXT PRIMARY KEY, brand TEXT, person TEXT, stars INTEGER NOT NULL, note TEXT, status TEXT NOT NULL, ip_hash TEXT, created INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS ratings_person ON ratings(person, created);
CREATE INDEX IF NOT EXISTS ratings_ip ON ratings(ip_hash, created);
-- Short receipt codes that map to a signed link.
CREATE TABLE IF NOT EXISTS codes (code TEXT PRIMARY KEY, token TEXT NOT NULL, created INTEGER NOT NULL);
-- Wallet vault: passkey-locked wallet backups (works without live mode; only needs PAYGROVE_DB).
CREATE TABLE IF NOT EXISTS vault (cred TEXT PRIMARY KEY, auth TEXT NOT NULL, blob TEXT NOT NULL, salt TEXT NOT NULL, created INTEGER NOT NULL, updated INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS vault_hits (ip_hash TEXT NOT NULL, at INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS vault_hits_ip ON vault_hits(ip_hash, at);
