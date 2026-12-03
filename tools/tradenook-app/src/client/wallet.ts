// In-browser Bitcoin wallet (signet test coins while we test).
// "Create a wallet for me": a new key is made here, locked with a key only your BioLock can produce
// (WebAuthn PRF), and the locked box is stored on our server. We can never open it.
import * as btc from '@scure/btc-signer';
import { secp256k1 } from '@noble/curves/secp256k1.js';
import { api } from './api.ts';
import { b64u, unb64u, getBioLock } from './biolock.ts';

const NET = btc.TEST_NETWORK; // signet uses the same address format as testnet (tb1...)
const LOCAL_KEY = 'tn_wallet_device_key';
let unlocked: Uint8Array | null = null;

export const addressOf = (priv: Uint8Array): string => btc.p2wpkh(secp256k1.getPublicKey(priv, true), NET).address!;
export const isUnlocked = (): boolean => !!unlocked;
export const lock = (): void => { unlocked = null; };

async function aesKey(prf: Uint8Array<ArrayBuffer>, salt: Uint8Array<ArrayBuffer>): Promise<CryptoKey> {
  const base = await crypto.subtle.importKey('raw', prf, 'HKDF', false, ['deriveKey']);
  return crypto.subtle.deriveKey({ name: 'HKDF', hash: 'SHA-256', salt, info: new TextEncoder().encode('tradenook wallet v1') }, base, { name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
}

async function prfFromBioLock(salt: Uint8Array<ArrayBuffer>, cred?: string): Promise<{ prf: Uint8Array<ArrayBuffer> | null; credId: string }> {
  // A local challenge is fine here: we only need the PRF output, not a server-checked sign-in.
  const challenge = b64u(crypto.getRandomValues(new Uint8Array(32)));
  const r = await getBioLock({ challenge, rpId: location.hostname }, cred, salt);
  return { prf: r.prf ? new Uint8Array(r.prf) : null, credId: r.body.id };
}

/** Make a new wallet, lock it with the BioLock key and save the locked box. Returns the address and where the key lives. */
export async function createWallet(): Promise<{ address: string; where: 'biolock' | 'device' }> {
  const priv = secp256k1.utils.randomSecretKey();
  const salt = crypto.getRandomValues(new Uint8Array(32));
  const { prf, credId } = await prfFromBioLock(salt);
  if (prf) {
    const key = await aesKey(prf, salt);
    const iv = crypto.getRandomValues(new Uint8Array(12));
    const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, priv));
    const blob = new Uint8Array(iv.length + ct.length);
    blob.set(iv); blob.set(ct, iv.length);
    await api('/vault', { cred: credId, blob: b64u(blob), salt: b64u(salt) });
    unlocked = priv;
    return { address: addressOf(priv), where: 'biolock' };
  }
  // This browser can't lock with the BioLock key yet: keep the key on this device only.
  try { localStorage.setItem(LOCAL_KEY, b64u(priv)); } catch { /* private window */ }
  unlocked = priv;
  return { address: addressOf(priv), where: 'device' };
}

/** Unlock with the BioLock key (or the device copy). */
export async function unlock(expectAddress: string): Promise<Uint8Array> {
  if (unlocked && addressOf(unlocked) === expectAddress) return unlocked;
  let local: string | null = null;
  try { local = localStorage.getItem(LOCAL_KEY); } catch { /* ignore */ }
  if (local) {
    const priv = unb64u(local);
    if (addressOf(priv) === expectAddress) { unlocked = priv; return priv; }
  }
  const v = await api<{ cred: string; blob: string; salt: string }>('/vault');
  const salt = unb64u(v.salt);
  const { prf } = await prfFromBioLock(salt, v.cred);
  if (!prf) throw new Error('This browser couldn’t open your wallet with your BioLock. Try Chrome, Safari or Edge on the device where you made it.');
  const blob = unb64u(v.blob);
  const key = await aesKey(prf, salt);
  let priv: Uint8Array;
  try { priv = new Uint8Array(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: blob.slice(0, 12) }, key, blob.slice(12))); }
  catch { throw new Error('That BioLock key didn’t open this wallet. Use the BioLock key you made it with.'); }
  if (addressOf(priv) !== expectAddress) throw new Error('That wallet doesn’t match your account address.');
  unlocked = priv;
  return priv;
}

export async function balance(address: string): Promise<{ confirmed: number; pending: number }> {
  return api(`/chain/balance/${address}`);
}

/** Pay one or more outputs from the unlocked wallet. Returns the txid. */
export async function pay(address: string, outputs: { address: string; sats: number }[]): Promise<string> {
  const priv = await unlock(address);
  const pub = secp256k1.getPublicKey(priv, true);
  const spk = btc.p2wpkh(pub, NET).script;
  const utxos = await api<{ txid: string; vout: number; value: number }[]>(`/chain/utxo/${address}`);
  const { rate } = await api<{ rate: number }>('/chain/fees');
  const total = outputs.reduce((n, o) => n + o.sats, 0);
  utxos.sort((a, b) => b.value - a.value);
  const chosen: typeof utxos = [];
  let sum = 0, fee = 0;
  for (const u of utxos) {
    chosen.push(u); sum += u.value;
    fee = Math.ceil((11 + 68 * chosen.length + 31 * (outputs.length + 1)) * rate);
    if (sum >= total + fee) break;
  }
  if (sum < total + fee) throw new Error(`Not enough test coins. You need ${(total + fee).toLocaleString('en-US')} sats including the network fee, and have ${sum.toLocaleString('en-US')}.`);
  const tx = new btc.Transaction();
  for (const u of chosen) tx.addInput({ txid: u.txid, index: u.vout, witnessUtxo: { script: spk, amount: BigInt(u.value) } });
  for (const o of outputs) tx.addOutputAddress(o.address, BigInt(o.sats), NET);
  const change = sum - total - fee;
  if (change > 546) tx.addOutputAddress(address, BigInt(change), NET);
  tx.sign(priv);
  tx.finalize();
  const r = await api<{ txid: string }>('/chain/tx', { hex: tx.hex });
  return r.txid;
}

export function validAddress(a: string): boolean {
  try { btc.Address(NET).decode(a); return a.toLowerCase().startsWith('tb1'); } catch { return false; }
}
