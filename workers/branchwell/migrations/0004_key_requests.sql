-- Desktop apps ask for a push key; the person approves it on a signed-in device.
CREATE TABLE IF NOT EXISTS key_requests (id TEXT PRIMARY KEY, code TEXT NOT NULL UNIQUE, name TEXT NOT NULL, status TEXT NOT NULL,
  account_id TEXT, ip_hash TEXT, created_at INTEGER NOT NULL, expires_at INTEGER NOT NULL);
