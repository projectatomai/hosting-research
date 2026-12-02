-- BioLock: one-time, 10-minute links to add another device to an account (never a QR code).
CREATE TABLE IF NOT EXISTS device_links (id TEXT PRIMARY KEY, account_id TEXT NOT NULL, created_at INTEGER NOT NULL, expires_at INTEGER NOT NULL, used_at INTEGER);
