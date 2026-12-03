// BioLock keys (WebAuthn) for sign-in, plus the PRF extension to lock the wallet backup.
const b64u = (buf: ArrayBuffer | Uint8Array): string => {
  const bytes = buf instanceof Uint8Array ? buf : new Uint8Array(buf);
  let s = '';
  for (const b of bytes) s += String.fromCharCode(b);
  return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
};
export const unb64u = (s: string): Uint8Array<ArrayBuffer> => {
  const b = atob(s.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((s.length + 3) % 4));
  const out = new Uint8Array(b.length);
  for (let i = 0; i < b.length; i++) out[i] = b.charCodeAt(i);
  return out;
};
export { b64u };

export const bioLockSupported = (): boolean => typeof window.PublicKeyCredential === 'function' && !!navigator.credentials;

export async function createBioLock(o: { challenge: string; rp: { id: string; name: string }; user: { id: string; name: string; displayName: string } }) {
  const cred = (await navigator.credentials.create({
    publicKey: {
      challenge: unb64u(o.challenge),
      rp: o.rp,
      user: { id: unb64u(o.user.id), name: o.user.name, displayName: o.user.displayName },
      pubKeyCredParams: [{ type: 'public-key', alg: -7 }, { type: 'public-key', alg: -8 }, { type: 'public-key', alg: -257 }],
      authenticatorSelection: { residentKey: 'required', requireResidentKey: true, userVerification: 'required' },
      attestation: 'none',
      timeout: 120000,
      extensions: { prf: {} } as AuthenticationExtensionsClientInputs,
    },
  })) as PublicKeyCredential | null;
  if (!cred) throw new Error('BioLock key creation was cancelled.');
  const r = cred.response as AuthenticatorAttestationResponse;
  return { id: cred.id, clientDataJSON: b64u(r.clientDataJSON), attestationObject: b64u(r.attestationObject) };
}

export async function getBioLock(o: { challenge: string; rpId: string }, allow?: string, prfSalt?: Uint8Array<ArrayBuffer>) {
  const extensions: Record<string, unknown> = {};
  if (prfSalt) extensions.prf = { eval: { first: prfSalt } };
  const cred = (await navigator.credentials.get({
    publicKey: {
      challenge: unb64u(o.challenge),
      rpId: o.rpId,
      userVerification: 'required',
      timeout: 120000,
      allowCredentials: allow ? [{ type: 'public-key', id: unb64u(allow) }] : [],
      extensions: extensions as AuthenticationExtensionsClientInputs,
    },
  })) as PublicKeyCredential | null;
  if (!cred) throw new Error('Sign-in was cancelled.');
  const r = cred.response as AuthenticatorAssertionResponse;
  const ext = cred.getClientExtensionResults() as { prf?: { results?: { first?: ArrayBuffer } } };
  return {
    body: { id: cred.id, clientDataJSON: b64u(r.clientDataJSON), authenticatorData: b64u(r.authenticatorData), signature: b64u(r.signature), userHandle: r.userHandle ? b64u(r.userHandle) : '' },
    prf: ext.prf?.results?.first ? new Uint8Array(ext.prf.results.first) : null,
  };
}
