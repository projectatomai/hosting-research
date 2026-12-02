-- Paygrove live-mode D1 schema (binding PAYGROVE_DB). Test mode needs none of this.
CREATE TABLE IF NOT EXISTS ratings (visit TEXT PRIMARY KEY, brand TEXT, person TEXT, stars INTEGER NOT NULL, note TEXT, status TEXT NOT NULL, ip_hash TEXT, created INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS ratings_person ON ratings(person, created);
CREATE INDEX IF NOT EXISTS ratings_ip ON ratings(ip_hash, created);
-- Short receipt codes that map to a signed link.
CREATE TABLE IF NOT EXISTS codes (code TEXT PRIMARY KEY, token TEXT NOT NULL, created INTEGER NOT NULL);
