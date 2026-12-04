# App-level payload encryption

An extra layer **on top of HTTPS** that encrypts request/response bodies. Two variants seen in production; pick deliberately and document the limits.

## Variant A — shared symmetric key (simple)

- Wire format: `{ "e": "<iv>:<ciphertext>:<mac>" }` (hex), errors encrypted too.
- AES-256-CBC + PKCS#7, **encrypt-then-MAC** with HMAC-SHA256 over `iv + ciphertext`.
- On open: verify the MAC in constant time **before** decrypting (prevents padding-oracle attacks).
- Keys derived from one 32-char secret: AES = the secret's bytes; HMAC = `sha256(secret + ":mac")`.
- Libraries: `@noble/ciphers` + `@noble/hashes` — pure, audited JS that runs the same in Node, browsers and React Native (Hermes), no native modules.

## Variant B — per-session key (stronger)

- Pre-auth (login, MFA setup/verify): ECDH P-256 handshake → envelope with AES-256-GCM.
- After MFA: client and server share a session key derived with HKDF (server secret + session id + user id).
- Body: `{ v: 1, iv, ct, tag }` (base64url), header flags the encrypted response so the client knows to open it (expose the header in CORS).
- Optional: bind requests with GCM AAD (method + path + session id) to prevent cut-and-paste between endpoints.

## What it protects / what it does not

| Protects | Does not protect |
|----------|------------------|
| Bodies are unreadable in DevTools, inspection proxies, gateway/LB logs | Anyone who extracts the client key (Variant A: it ships in the JS/app binary) can read and forge |
| Tampering without the key is rejected | Replay of a captured body (add nonce/timestamp if needed) |
| Personal data does not land in plaintext infra logs | Forward secrecy (Variant A: one leaked key opens all stored traffic) |
| | XSS: script running in the page has the session key too (Variant B in `sessionStorage`) |

The real security is still **HTTPS + session + server-side authorization**. Write this table into the project docs.

## Costs

- Base64/hex grows bodies ~37–100 %: raise body limits for bulk imports and explain why in code.
- Debugging is harder: provide a dev-only toggle and never enable it in production builds.

## Avoid

- `crypto-js` (unmaintained) — prefer `@noble/*` or WebCrypto.
- Decrypting before verifying integrity.
- Reusing IVs; always random 12 bytes (GCM) / 16 bytes (CBC).
