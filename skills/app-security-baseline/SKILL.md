---
name: app-security-baseline
description: >-
  Baseline security for a SaaS web app, mobile app and Node/NestJS API, as a
  replicable checklist with concrete values: Argon2id passwords, SSO with PKCE
  and one-time state/nonce, passkeys, TOTP with replay protection, short JWT +
  rotating hashed refresh tokens, multi-tenant isolation, helmet/CORS/Zod,
  envelope encryption for third-party tokens, field encryption, CSP/HSTS,
  mobile Keychain, and audit logs that scrub secrets. Use when designing auth,
  auditing an app before production, reviewing a multi-tenant API, or when the
  user asks "qué me falta de seguridad", MFA, sesiones, aislamiento entre
  empresas, payload encryption, or a security checklist.
license: MIT
metadata:
  author: flurix
  version: "0.1.0"
  last-reviewed: "2026-12-04"
---

# App security baseline

A **minimum** that every web + mobile + API product should meet before real users. It is distilled from production SaaS backoffices and mobile apps, including the mistakes. Defensive only.

Companions: `react-native-security-best-practices` (device/RASP, mobile transport), `post-quantum-crypto` (TLS/PQC readiness).

## Workflow

```
Security baseline progress:
- [ ] 1. Scope: surfaces (web admin, web client, mobile, partner API, workers), tenants, data classes
- [ ] 2. Walk references/checklist.md section by section; mark Done / Partial / Missing
- [ ] 3. Check references/anti-patterns.md against the repo (secrets in git first)
- [ ] 4. Stack specifics: references/nestjs.md
- [ ] 5. If a payload-encryption layer exists or is requested: references/payload-encryption.md
- [ ] 6. Output: findings table (control, status, evidence file:line, fix, priority)
```

Report **Partial** honestly instead of claiming "secure". Never print secret values found during the audit; name the file and say "rotate".

## The baseline in one screen

| Area | Must have |
|------|-----------|
| Passwords | Argon2id; **dummy hash compare when the user does not exist**; 8–72 chars; per-account rate limit |
| SSO | PKCE S256, single-use `state` and `nonce` (≈10 min), validate tenant/domain of the company, reject consumer tenants when B2B |
| Passkeys | Single-use challenge (≈5 min), origin allowlist, signature counter update |
| TOTP | 30 s, ±1 step, constant-time compare, attempt limit, **reject reuse of the same step** |
| One-time links | 32 random bytes, stored as SHA-256, single use, short TTL, only the latest is valid |
| Access token | Short JWT (15–60 min) with `iss`/`aud` per app |
| Refresh token | Opaque, random, stored hashed, rotated on each use, reuse detection (short grace for concurrent requests) |
| Per request | Role, tenant and status **re-read from the server** (short cache), not trusted from the JWT |
| Global revoke | Password change / account transfer invalidates everything issued before |
| Tenancy | Tenant always from the session; every service asserts ownership before read/write |
| API edge | helmet, exact CORS allowlist, body size limits, schema validation on every input, generic errors, `trust proxy` behind gateway, rate limits per IP (gateway) and per account (API) |
| Third-party tokens | Envelope encryption; the API holds only the **public** key; only the worker that uses them can decrypt |
| Own tokens | Store hashes only (refresh, reset, invite, partner keys) |
| Sensitive columns | AES-256-GCM with a key from env; excluded from default queries |
| Web | Access token in memory; refresh in `HttpOnly; Secure; SameSite` cookie scoped to the auth path; CSP + HSTS + `nosniff` + frame denial on the frontend server |
| Mobile | Keychain/Keystore `WHEN_UNLOCKED_THIS_DEVICE_ONLY`; HTTPS only; no backups; minimum app version enforced by the API (HTTP 426) |
| Audit | Every write and every auth event logged; secrets scrubbed by field name; configurable retention |
| Internal routes | Workers call `/internal/*` with a service token; never exposed publicly |

Detail and exact values: [references/checklist.md](references/checklist.md).

## From experience

- **Fail closed on bootstrap.** An "ensure admin" routine with a fallback password in code means any environment missing one env var ships an admin with a known password. If the variable is missing, do not create the admin.
- **In-memory auth state breaks on the second replica.** MFA challenges, OAuth `state` and passkey challenges belong in Redis/DB with TTL, not in a process `Map`.
- **Ignore files drift per person.** Rules like `.mfa-alice.secret`, `.mfa-bob.secret` miss the third person; use patterns (`*.secret`, `.env*` with `!.env.example`).
- **Re-reading role/tenant per request** made suspensions effective in seconds instead of at token expiry.
- **Envelope encryption with public-key-only API**: compromising the API does not leak customers' Google/Microsoft tokens. Make the API refuse to start if it finds the private key.
- **Payload encryption is not a substitute** for HTTPS, sessions and authorization. Document what it does *not* protect (see reference) or it creates false confidence.

## References

| File | Open when |
|------|-----------|
| [references/checklist.md](references/checklist.md) | Running the audit or designing auth from scratch |
| [references/nestjs.md](references/nestjs.md) | The API is NestJS / Express |
| [references/payload-encryption.md](references/payload-encryption.md) | An app-level encryption layer exists or is proposed |
| [references/anti-patterns.md](references/anti-patterns.md) | Quick scan of a repo for common mistakes |
