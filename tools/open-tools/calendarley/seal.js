// Calendarley sealed requests: a booking request is sealed with the calendar owner's public key,
// so only the owner's browser can open it. Uses the browser's built-in crypto. Public domain.
(function () {
  const enc = new TextEncoder(), dec = new TextDecoder();
  const b64u = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  const unb64u = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((s.length + 3) % 4)), (c) => c.charCodeAt(0));
  const RSA = { name: 'RSA-OAEP', modulusLength: 2048, publicExponent: new Uint8Array([1, 0, 1]), hash: 'SHA-256' };
  const Seal = {
    b64u, unb64u,
    randomId(n = 16) { return b64u(crypto.getRandomValues(new Uint8Array(n))); },
    async newKeys() {
      const kp = await crypto.subtle.generateKey(RSA, true, ['encrypt', 'decrypt']);
      return { pub: b64u(await crypto.subtle.exportKey('spki', kp.publicKey)), priv: await crypto.subtle.exportKey('jwk', kp.privateKey) };
    },
    async seal(obj, pub) {
      const pk = await crypto.subtle.importKey('spki', unb64u(pub), { name: 'RSA-OAEP', hash: 'SHA-256' }, false, ['encrypt']);
      const aes = await crypto.subtle.generateKey({ name: 'AES-GCM', length: 256 }, true, ['encrypt']);
      const iv = crypto.getRandomValues(new Uint8Array(12));
      const ct = await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, aes, enc.encode(JSON.stringify(obj)));
      const wrapped = await crypto.subtle.encrypt({ name: 'RSA-OAEP' }, pk, await crypto.subtle.exportKey('raw', aes));
      return [b64u(wrapped), b64u(iv), b64u(ct)].join('.');
    },
    async open(blob, privJwk) {
      const [w, iv, ct] = blob.split('.');
      const sk = await crypto.subtle.importKey('jwk', privJwk, { name: 'RSA-OAEP', hash: 'SHA-256' }, false, ['decrypt']);
      const raw = await crypto.subtle.decrypt({ name: 'RSA-OAEP' }, sk, unb64u(w));
      const aes = await crypto.subtle.importKey('raw', raw, 'AES-GCM', false, ['decrypt']);
      return JSON.parse(dec.decode(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: unb64u(iv) }, aes, unb64u(ct))));
    },
  };
  window.Seal = Seal;
})();
