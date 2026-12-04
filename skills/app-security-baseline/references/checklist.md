# Security baseline checklist

Mark each item **Done / Partial / Missing** with evidence (`file:line`). Values are sensible defaults, not laws; justify deviations.

## 1. Identity

**Passwords**
- [ ] Argon2id (library defaults are fine: ~64 MiB, 3 iterations, parallelism 4)
- [ ] When the account does not exist, verify against a dummy hash so timing does not reveal accounts
- [ ] Length 8–72; new password must differ from the current one
- [ ] Rate limits: login ≈10 per email / 15 min; password change ≈5 / 15 min; admin-sent reset links ≈3 / 15 min
- [ ] Login attempts recorded (email, IP, success, reason)

**One-time links (reset, invite)**
- [ ] 32 random bytes, stored as SHA-256 (Redis or DB)
- [ ] Reset: 1 h, single use, only the latest valid. Invite: ≤7 days

**SSO (OIDC / OAuth)**
- [ ] PKCE S256
- [ ] `state` and `nonce` single use, ≈10 min TTL, stored server-side (not in process memory)
- [ ] Validate `iss`, `aud`, `nonce`, signature (cache JWKS by `max-age`)
- [ ] B2B: reject consumer tenants; account tenant/domain must match the company's configured tenant/domains
- [ ] Mobile returns: Universal Links / App Links (verified), in-app auth session (ASWebAuthenticationSession / Custom Tabs), not the system browser
- [ ] Short single-use ticket (≈60 s) to hand the session to the app

**Passkeys (WebAuthn)**
- [ ] `rpID` = app domain; explicit origin allowlist
- [ ] Challenge ≈5 min, single use
- [ ] Signature counter updated (cloned-key detection)

**TOTP**
- [ ] 6 digits, 30 s, ±1 step, constant-time compare
- [ ] Attempt limit with lockout
- [ ] Reuse protection: remember last accepted step per user
- [ ] Backup codes stored hashed, single use
- [ ] Login returns a short-lived hashed ticket (≈5 min) instead of a session when MFA is pending
- [ ] Policy per tenant (e.g. required for admins); SSO/passkeys count as their own second factor

**Phone verification (if any)**
- [ ] Codes stored as HMAC, ≈10 min; ≈3 sends and 3 attempts, lockout; resend cooldown; daily cap on phone changes

## 2. Sessions

- [ ] Access JWT 15–60 min, `iss`, `aud` per app (admin vs client), secret ≥32 chars
- [ ] Refresh: 32 random bytes, stored as hash, ≈7 days, rotated on every use, previous valid a few minutes for concurrent calls, reuse detection
- [ ] Logout deletes the presented refresh token
- [ ] Global revoke timestamp (password change, account transfer)
- [ ] Global auth guard; public routes explicitly marked
- [ ] Role/tenant/status re-read server-side each request (≈30 s cache)
- [ ] Audience rules: which roles may use which app
- [ ] Web: access token in memory only; refresh cookie `HttpOnly`, `Secure` (prod), `SameSite=Lax|Strict`, `path=/auth`
- [ ] Mobile: Keychain/Keystore `WHEN_UNLOCKED_THIS_DEVICE_ONLY`; biometrics via a separate item (`BIOMETRY_CURRENT_SET_OR_DEVICE_PASSCODE`); proactive refresh before expiry

## 3. Authorization and tenancy

- [ ] Tenant taken from the server session, never from client input
- [ ] Ownership assertion in every service (`assertCompanyAccess`-style helper), not only in controllers
- [ ] Admins cannot change their own access level
- [ ] "View as" / impersonation honored only for super-admins, server-side, and audited
- [ ] Partner/API keys: random, stored as hash + visible prefix, fixed scopes, revocable, tenant must be active
- [ ] Internal routes require a service token header

## 4. API edge

- [ ] HTTPS everywhere; HSTS
- [ ] `helmet()`
- [ ] CORS exact allowlist with credentials; never `*`
- [ ] Body limits (JSON ≈1 MB by default; raise per route with a written reason); upload type/size allowlist
- [ ] Schema validation on every input (Zod or class-validator with whitelist + forbid unknown)
- [ ] Generic error responses; internal details only in logs
- [ ] User-uploaded files served with `Content-Security-Policy: default-src 'none'; sandbox`
- [ ] Rate limits: per IP at the gateway, per account/action in the API
- [ ] `trust proxy` configured so client IP is correct behind the gateway
- [ ] Minimum mobile version enforced (HTTP 426 → force update)

## 5. Data at rest

- [ ] Disk/DB encryption from the provider
- [ ] Sensitive columns (phone, contact email, MFA secret) AES-256-GCM, key from env (32 bytes), excluded from default selects
- [ ] Third-party OAuth tokens: envelope encryption — per-token AES-256-GCM key wrapped with RSA-OAEP-256, AAD = `userId:provider`; API has public key only and refuses to start with the private key
- [ ] Own tokens stored as hashes
- [ ] Signed artifacts (passes, calendar events, meeting responses) use HMAC with dedicated secrets
- [ ] Backups: daily + PITR; restore tested monthly

## 6. Frontend servers

- [ ] CSP (self + API origin in `connect-src`), HSTS, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY` / `frame-ancestors 'none'`, `Referrer-Policy`, `Permissions-Policy`
- [ ] No secrets in the bundle (only public IDs/URLs)

## 7. Mobile

- [ ] HTTPS only in release (ATS on, `usesCleartextTraffic=false`), `allowBackup=false`
- [ ] Release accepts only an `https` base URL
- [ ] Generated env file from `.env` at bundle time, git-ignored, public values only
- [ ] Network logs only in dev builds
- [ ] Crash reporting with PII off and a scrubber for tokens/JWT/emails/cookies
- [ ] Tracking SDKs start only after consent where required (e.g. iOS ATT)
- [ ] Deep-link payloads validated strictly, then server-side
- [ ] Device integrity checks — see `react-native-security-best-practices`

## 8. Audit and retention

- [ ] Every write and every auth event recorded (who, what, when, IP)
- [ ] Batched writes (e.g. every 1 s or 500 events, bounded buffer, flush on shutdown)
- [ ] Scrub fields whose names look like password/secret/token/authorization; truncate long strings
- [ ] Configurable retention; admin read endpoint

## 9. Secrets hygiene

- [ ] `.gitignore` uses patterns (`.env*`, `!.env.example`, `*.secret`, keystores)
- [ ] No env files, keystores, `.npmrc` with tokens, or package stores tracked
- [ ] Anything that was ever committed is rotated, then history cleaned if needed
- [ ] Secrets only in a vault / CI variable groups marked secret; never in chats or tickets
