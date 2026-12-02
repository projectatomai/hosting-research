// Tiny JSON client for tradenook.ai/api.
export class ApiError extends Error {
  constructor(public status: number, message: string) { super(message); }
}

export async function api<T = any>(path: string, body?: unknown): Promise<T> {
  const init: RequestInit = { credentials: 'same-origin' };
  if (body !== undefined) {
    init.method = 'POST';
    init.headers = { 'content-type': 'application/json' };
    init.body = JSON.stringify(body);
  }
  let r: Response;
  try { r = await fetch('/api' + path, init); } catch { throw new ApiError(0, 'You seem to be offline. Check your connection and try again.'); }
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new ApiError(r.status, j.error || 'Something went wrong. Please try again.');
  return j as T;
}

export interface Trust { count: number; score: number; tier: 'Explorer' | 'Builder' | 'Guide'; sellerPct: number; }
export interface PublicUser { id: string; name: string; city: string; created: number; trust: Trust; }
export interface Listing {
  id: string; sellerId: string; title: string; description: string; category: string; condition: string; city: string;
  mode: 'local' | 'ship' | 'consign'; box: string; boxLabel: string; photos: number; status: string; created: number; hasMinimum: boolean;
  seller?: PublicUser;
}
export interface Me {
  user: { id: string; name: string; city: string; walletKind: 'none' | 'mine' | 'own'; walletAddress: string; created: number };
  trust: Trust; owedRatings: string[]; vault: { cred: string; updated: number } | null;
}
export interface Config { network: string; test: boolean; boxes: Record<string, string>; categories: string[]; conditions: string[]; nookAddress: string; splits: Record<string, number>; }
export interface Trade {
  id: string; status: string; mode: string; sats: number; sellerPct: number; sellerSats: number; nookSats: number;
  sellerAddress: string; nookAddress: string; txid: string; shipTo: string; tracking: string; thanksSats: number; thanksTxid: string;
  created: number; updated: number; role: 'buyer' | 'seller';
}
