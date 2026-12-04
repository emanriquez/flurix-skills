---
name: post-quantum-crypto
description: >-
  Audit and plan post-quantum cryptography (PQC) migration: RSA/ECC inventory,
  TLS edge (Cloudflare/CDN), harvest-now-decrypt-later risk, maturity levels,
  hybrid ML-KEM, trust proxy / real client IP, and what not to rewrite (AES/HMAC).
  Use when the user mentions PQC, post-quantum, quantum cryptography, RSA migration,
  ML-KEM, X25519MLKEM768, NIST FIPS 203/204/205, Cloudflare quantum, or asks to
  review crypto readiness / migración post-cuántica across any project.
license: MIT
metadata:
  author: flurix
  version: "1.0.0"
  last-reviewed: "2026-12-04"
---

# Post-quantum cryptography (PQC) readiness

Skill for agents auditing **any** app or infra: inventory classical crypto, score maturity, and produce a prioritized migration plan. Do **not** treat recent quantum-computing headlines as “RSA is broken today”; treat them as **accelerate migration**. Facts below were last checked on the `metadata.last-reviewed` date — re-verify NIST and CDN timelines before advising.

## When to run

- User asks about PQC, post-quantum, RSA→PQC, Cloudflare quantum, ML-KEM/Kyber
- Security review of TLS, envelope encryption, JWTs, SSH, VPN, certificates
- “What do we still need for quantum readiness?”

## Core facts (keep current)

| Topic | Guidance |
| --- | --- |
| Threat | **Harvest now, decrypt later** on classical key exchange (RSA/ECDH). Auth/signatures less urgent than encryption of long-lived secrets. |
| Already OK | AES-256, ChaCha20, HMAC-SHA-2/3, Argon2/bcrypt/scrypt (symmetric / password hashing). |
| Migrate | TLS key agreement → hybrid **X25519MLKEM768** (ML-KEM / FIPS 203). Later: signatures **ML-DSA** (FIPS 204), **SLH-DSA** (FIPS 205). |
| Edge shortcut | CDN/proxy (e.g. Cloudflare orange cloud) gives visitor→edge PQC without app rewrites. |
| Do not | Force “PQ hybrid only” to origins that lack ML-KEM (525/handshake failures). Prefer **hybrid** + classical fallback. |
| Official signals | NIST PQC standards; accelerated industry timelines (e.g. large CDNs targeting full PQC mid/late decade). Re-check dates when advising. |

## Agent workflow

Copy and fill:

```
PQC audit progress:
- [ ] 1. Scope (what to protect)
- [ ] 2. Crypto inventory
- [ ] 3. Maturity score
- [ ] 4. Edge / TLS check
- [ ] 5. App crypto check
- [ ] 6. Internal systems check
- [ ] 7. Client IP / proxy honesty (if behind CDN)
- [ ] 8. Report + prioritized backlog
```

### 1. Scope

Ask (or infer) what must stay confidential for **years**:

| Scope | Typical focus |
| --- | --- |
| Public web / API only | Edge TLS + CDN PQC |
| App + internal | Edge TLS, service mesh/SSH, secrets at rest |
| Includes OAuth/provider tokens | Envelope wrap of refresh tokens (RSA-OAEP → hybrid KEM) |
| Regulated / long retention | Prioritize transit + at-rest wraps first |

If the user excludes third-party integrations, **skip** provider-token envelope work; still cover edge + internal.

### 2. Crypto inventory

Search the repo and infra for:

```text
RSA, RSA-OAEP, ECDSA, ECDH, X25519, P-256, P-384
openssl genpkey, createPrivateKey, publicEncrypt, privateDecrypt
jwt RS256/ES256, seal, envelope, wrap key
TLS, cert-manager, Let's Encrypt, Cloudflare, APIM, ingress
SSH host keys, WireGuard/IPsec, mTLS
```

Classify each hit:

| Class | Examples | PQC urgency |
| --- | --- | --- |
| A. Transit key agreement | TLS 1.2/1.3 RSA/ECDHE | **High** if data is sensitive long-term |
| B. At-rest asymmetric wrap | RSA-OAEP wrapping AES data keys | **High** if blobs live years |
| C. Signatures / identity | Certs, JWT RS/ES, code signing | **Medium** (plan; less “harvest now”) |
| D. Symmetric | AES-GCM, HMAC, Argon2 | **Low** — leave alone |

### 3. Maturity score

Assign one level; cite evidence.

| Level | Meaning |
| --- | --- |
| **0** | No inventory; classical TLS only; origin IP public |
| **1** | Inventory done; TLS 1.3; secrets hygiene OK |
| **2** | Edge PQC (CDN hybrid KEM) on public hostnames |
| **3** | Origin/CDN path planned; real client IP; cert renewal under proxy |
| **4** | App at-rest wraps hybrid or PQ; key rotation/`kid` proven |
| **5** | PQ auth (certs/signatures) where ecosystem allows; vendors tracked |

### 4. Edge / TLS checklist

For each public hostname (`app`, `admin`, `api`, …):

- [ ] DNS proxied through CDN that offers hybrid KEM (e.g. Cloudflare **Proxied**)
- [ ] SSL mode **Full (strict)** (valid origin cert)
- [ ] TLS 1.3 on at edge
- [ ] Automatic PQ key exchange **on**; compliance “PQ hybrid only” **off** until origins support ML-KEM
- [ ] API/dynamic routes: **cache bypass**
- [ ] Analytics shows **`X25519MLKEM768`** (or current hybrid name) for modern browsers
- [ ] Smoke: `HTTP 200`, `server: cloudflare` (or CDN), no 520/525/526

Verify without relying on stale local DNS:

```bash
CF_IP=$(dig @1.1.1.1 +short A example.com | head -1)
curl -sI --resolve example.com:443:$CF_IP https://example.com/ | grep -iE 'HTTP/|server:|cf-'
```

**Origin cert renewal:** with orange-cloud, HTTP-01 to origin IP often breaks. Plan DNS-01 or CDN Origin CA.

### 5. App crypto checklist

- [ ] List every RSA/ECC use in application code
- [ ] Symmetric seals (AES+HMAC) → document as PQ-tolerant
- [ ] RSA/ECC envelope → roadmap `vN` hybrid (classical + ML-KEM) with `kid` + reseal job
- [ ] Prefer library support that exists on the runtime (OpenSSL 3.5+, BoringSSL, language bindings) — do not invent custom PQC
- [ ] JWT: HS* stays; RS/ES → plan migration when stack supports ML-DSA / PQ JWT

Minimal Nest/Express pattern for IP honesty behind Cloudflare (activity logs / future IP limits):

```ts
// main: app.set('trust proxy', true);
// helper: prefer CF-Connecting-IP, then req.ip
export function getClientIp(req: { headers: Record<string, unknown>; ip?: string; socket?: { remoteAddress?: string } }) {
  const cf = req.headers['cf-connecting-ip'];
  const v = Array.isArray(cf) ? cf[0] : cf;
  if (typeof v === 'string' && v.trim()) return v.trim();
  return req.ip || req.socket?.remoteAddress || '';
}
```

Replace `req.ip` in audit logs and IP-based rate limits. If using `@nestjs/throttler`, tracker must use the same helper.

### 6. Internal systems

- [ ] Redis/Mongo/Postgres: TLS in transit where exposed beyond localhost/VPC
- [ ] SSH: modern algorithms; track PQ-SSH when available
- [ ] mTLS / service mesh: inventory classical certs; schedule PQ when CA supports
- [ ] CI secrets / KMS: prefer AES/KMS; flag RSA wrap CMKs for vendor PQ roadmap

### 7. Client IP / proxy honesty

Symptoms of missing config: activity logs show CDN anycast (`104.16–104.31`, `172.64–172.71`, etc.).

- [ ] `trust proxy` (or framework equivalent) enabled
- [ ] Prefer `CF-Connecting-IP` (or CDN equivalent)
- [ ] Optional: nginx `real_ip` from CDN IP ranges
- [ ] Test: login → logged IP equals public IP (`ifconfig.me`), not CDN

### 8. Report template

Return this structure to the user:

```markdown
# PQC readiness — [project]

## Verdict
Level **N/5** — [one sentence]

## Scope
[what was included / excluded]

## Inventory
| Asset | Algorithm | Class A–D | Urgency | Action |
| --- | --- | --- | --- | --- |

## Edge
| Host | Proxied | PQ hybrid seen | Notes |
| --- | --- | --- | --- |

## Backlog
### Necessary (now)
1. …
### Recommended (next)
1. …
### Later / ecosystem
1. …
### Explicitly out of scope
1. …
```

## Priority order (default)

1. **Necessary:** public TLS via PQ-capable edge; Full (strict); no cache on APIs; origin cert renewal plan  
2. **Recommended:** real client IP; inventory + maturity doc; disable broken classical-only pins  
3. **When libraries ready:** hybrid KEM for at-rest key wrap; reseal existing blobs  
4. **Later:** PQ certificates / signatures / SSH  
5. **Never as first move:** rewrite AES/HMAC/Argon2; force PQ-only to unready origins

## Anti-patterns

- Claiming “RSA is broken today” without nuance  
- Shipping custom PQC primitives  
- Orange-cloud without Full (strict) / renewal plan  
- `trust proxy: true` on a publicly reachable origin **without** CDN IP allowlist or authenticated origin pull (spoofed `X-Forwarded-For`) — prefer `CF-Connecting-IP` and lock origin to CDN  
- Mixing “fix crypto” with “product crypto” in one panic rewrite  

## Extra detail

- Full checklists and commands: [checklist.md](checklist.md)
