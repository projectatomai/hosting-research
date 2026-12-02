-- Tradenook market D1 schema (binding TRADENOOK_DB, database "tradenook").
CREATE TABLE IF NOT EXISTS users (id TEXT PRIMARY KEY, name TEXT NOT NULL, city TEXT NOT NULL DEFAULT '', wallet_kind TEXT NOT NULL DEFAULT 'none', wallet_address TEXT NOT NULL DEFAULT '', created INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS creds (id TEXT PRIMARY KEY, user_id TEXT NOT NULL, jwk TEXT NOT NULL, alg INTEGER NOT NULL, counter INTEGER NOT NULL DEFAULT 0, created INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS creds_user ON creds(user_id);
CREATE TABLE IF NOT EXISTS challenges (id TEXT PRIMARY KEY, challenge TEXT NOT NULL, user_id TEXT, created INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS sessions (token_hash TEXT PRIMARY KEY, user_id TEXT NOT NULL, expires INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS vault (user_id TEXT PRIMARY KEY, cred TEXT NOT NULL, blob TEXT NOT NULL, salt TEXT NOT NULL, updated INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS listings (id TEXT PRIMARY KEY, seller_id TEXT NOT NULL, title TEXT NOT NULL, description TEXT NOT NULL, category TEXT NOT NULL, item_condition TEXT NOT NULL, city TEXT NOT NULL, mode TEXT NOT NULL, box TEXT NOT NULL DEFAULT '', floor_sats INTEGER NOT NULL DEFAULT 0, photos INTEGER NOT NULL DEFAULT 0, status TEXT NOT NULL DEFAULT 'open', created INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS listings_status ON listings(status, created);
CREATE INDEX IF NOT EXISTS listings_seller ON listings(seller_id, created);
CREATE TABLE IF NOT EXISTS photos (listing_id TEXT NOT NULL, idx INTEGER NOT NULL, mime TEXT NOT NULL, data BLOB NOT NULL, PRIMARY KEY (listing_id, idx));
CREATE TABLE IF NOT EXISTS offers (id TEXT PRIMARY KEY, listing_id TEXT NOT NULL, buyer_id TEXT NOT NULL, sats INTEGER NOT NULL, status TEXT NOT NULL, created INTEGER NOT NULL, UNIQUE(listing_id, buyer_id));
CREATE TABLE IF NOT EXISTS trades (id TEXT PRIMARY KEY, listing_id TEXT NOT NULL UNIQUE, seller_id TEXT NOT NULL, buyer_id TEXT NOT NULL, sats INTEGER NOT NULL, mode TEXT NOT NULL, seller_pct INTEGER NOT NULL, seller_sats INTEGER NOT NULL, nook_sats INTEGER NOT NULL, seller_address TEXT NOT NULL, nook_address TEXT NOT NULL DEFAULT '', status TEXT NOT NULL, txid TEXT NOT NULL DEFAULT '', ship_to TEXT NOT NULL DEFAULT '', tracking TEXT NOT NULL DEFAULT '', thanks_sats INTEGER NOT NULL DEFAULT 0, thanks_txid TEXT NOT NULL DEFAULT '', created INTEGER NOT NULL, updated INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS trades_seller ON trades(seller_id, updated);
CREATE INDEX IF NOT EXISTS trades_buyer ON trades(buyer_id, updated);
CREATE TABLE IF NOT EXISTS ratings (trade_id TEXT NOT NULL, from_id TEXT NOT NULL, to_id TEXT NOT NULL, role TEXT NOT NULL, honest INTEGER NOT NULL, described INTEGER NOT NULL, note TEXT NOT NULL DEFAULT '', created INTEGER NOT NULL, PRIMARY KEY (trade_id, from_id));
CREATE INDEX IF NOT EXISTS ratings_to ON ratings(to_id, created);
CREATE TABLE IF NOT EXISTS hits (key TEXT NOT NULL, at INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS hits_key ON hits(key, at);
