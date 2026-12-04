# PQC checklists (any project)

Companion to [SKILL.md](SKILL.md). Use these lists during audits; copy into tickets as needed.

## A. Edge / CDN (Cloudflare-oriented; adapt names for other CDNs)

### DNS / proxy
- [ ] Public A/AAAA/CNAME for web and API are **Proxied** (orange), not DNS-only
- [ ] Do not invent hostnames; use the project’s real hosts (`app`, `api`, …)
- [ ] After flip: dig `@1.1.1.1` returns CDN anycast, not origin

### SSL / TLS
- [ ] Encryption mode: **Full (strict)**
- [ ] Edge TLS 1.3: On
- [ ] Automatic key exchange / PQ to origin preference: On
- [ ] Compliance “post-quantum hybrid only”: **Off** until every origin/outbound supports ML-KEM
- [ ] Client sees CDN Universal SSL (or equivalent), not only the bare origin LE cert when testing via CDN IP

### Cache / WAF
- [ ] Rule: bypass cache for API and authenticated HTML if needed
- [ ] Confirm API responses are `DYNAMIC` / `BYPASS`, never accidental `HIT` of JSON auth bodies

### Verify PQC negotiation
- [ ] Dashboard analytics: TLS key exchange includes **`X25519MLKEM768`** (name may evolve)
- [ ] Test with a current Chrome/Firefox desktop session (not only curl—many CLIs stay classical)

### Commands
```bash
# Public DNS
dig @1.1.1.1 +short A api.example.com

# Force CDN path (avoids stale local resolver)
IP=$(dig @1.1.1.1 +short A api.example.com | head -1)
curl -sI --resolve api.example.com:443:$IP https://api.example.com/health

# Expect CDN headers (Cloudflare example)
# server: cloudflare
# cf-ray: …

# Origin cert dates (connect to origin IP with SNI) — ops host only
echo | openssl s_client -connect ORIGIN_IP:443 -servername api.example.com 2>/dev/null \
  | openssl x509 -noout -dates -subject -issuer
```

### Origin certificate renewal under proxy
Pick one and document it:
- [ ] **DNS-01** ACME (API token to DNS provider), or
- [ ] **CDN Origin CA** installed on nginx/ingress, or
- [ ] Platform-managed certs (AKS/ingress/cert-manager with DNS challenge)

HTTP-01 to the origin often fails once DNS answers CDN IPs.

---

## B. Application code

### Search patterns
```text
RSA|RSA-OAEP|rsa_keygen|generateKeyPairSync\('rsa'
ECDSA|ECDH|X25519|P-256|secp256
publicEncrypt|privateDecrypt|createSign|createVerify
RS256|ES256|PS256|algorithm.*RS
seal|envelope|wrapKey|kek|DEK
openssl genpkey|certbot|tls\.|https\.createServer
```

### Classification table (fill per repo)
| File / system | Algorithm | Role | Class (A–D) | Keep / migrate | Owner |
| --- | --- | --- | --- | --- | --- |

### Necessary code/config (typical)
- [ ] Framework **trust proxy** (or hop count) behind CDN/load balancer
- [ ] Central **getClientIp()** preferring CDN header (`CF-Connecting-IP`, `True-Client-IP`, etc.)
- [ ] Activity / audit / fraud logs use getClientIp
- [ ] IP rate limits / throttlers use getClientIp (not shared CDN IP)

### Recommended when at-rest RSA wrap exists
- [ ] Versioned blob format (`v2`, `v3`, …) + `kid`
- [ ] Dual-read old/new during migration
- [ ] Offline/online **reseal** job
- [ ] Hybrid wrap (RSA-OAEP + ML-KEM or ML-KEM-only) only with supported libs
- [ ] Private key only on the service that must decrypt (split public seal / private open)

### Do not rewrite first
- [ ] AES-256-GCM / CBC+HMAC application payloads
- [ ] HMAC session / RSVP / CSRF tokens
- [ ] Argon2 / bcrypt password hashes
- [ ] Random IDs / UUIDs

### NestJS sketch
```ts
// main.ts
app.set('trust proxy', true); // or hop count if origin is exposed

// common/client-ip.ts
import type { Request } from 'express';
export function getClientIp(request: Request): string {
  const cf = request.headers['cf-connecting-ip'];
  const fromCf = Array.isArray(cf) ? cf[0] : cf;
  if (fromCf?.trim()) return fromCf.trim();
  return request.ip || request.socket.remoteAddress || '';
}
```

### Fastify
```ts
new FastifyAdapter({ trustProxy: true })
// same header preference for CF-Connecting-IP
```

### Optional whoami (delete after test)
```http
GET /whoami → { ip: getClientIp(req) }
```
Compare to `https://ifconfig.me`. Remove before long-lived production if it leaks network info broadly—or protect it.

---

## C. Internal / ops

- [ ] Inventory SSH host key types; avoid ancient RSA-only policies where possible
- [ ] DB/cache TLS for non-local links
- [ ] VPN / IPsec: ask vendor PQ roadmap (many CDNs/SASE already ship hybrid KE)
- [ ] Backup encryption: AES/KMS OK; flag RSA-wrapped DEKs
- [ ] Third-party APIs called from workers: PQ is their edge problem; still use TLS 1.3

---

## D. Maturity rubric (quick)

| Level | Evidence |
| --- | --- |
| 0 | No inventory |
| 1 | Inventory + TLS 1.3 |
| 2 | Public hosts on PQ edge |
| 3 | Origin SSL/IP honesty/renewal OK |
| 4 | At-rest asymmetric migrated or scheduled with reseal |
| 5 | PQ signatures/certs in use where available |

---

## E. Backlog labels

Use consistent labels in issues:

- `pqc-necessary` — edge TLS / breakage risk  
- `pqc-recommended` — IP honesty, inventory docs  
- `pqc-app-crypto` — envelope / JWT asym migration  
- `pqc-later` — signatures, SSH, vendors  
- `pqc-wont` — explicit non-goals (e.g. skip OAuth provider wraps)

---

## F. Smoke test script (adapt hosts)

```bash
#!/usr/bin/env bash
set -euo pipefail
CF=104.21.8.35   # or: dig @1.1.1.1 +short A app.example.com | head -1
hosts=(app.example.com admin.example.com api.example.com)
for h in "${hosts[@]}"; do
  echo "=== $h ==="
  path=/; [[ $h == api.* ]] && path=/health
  curl -sI --max-time 20 --resolve "$h:443:$CF" "https://$h$path" \
    | tr -d '\r' | grep -iE '^(HTTP/|server:|cf-|content-type:)' || true
done
```

---

## G. References to re-check (living)

- NIST PQC project / FIPS 203 (ML-KEM), 204 (ML-DSA), 205 (SLH-DSA)
- CDN docs: “post-quantum cryptography”, `X25519MLKEM768`
- OpenSSL 3.5+ / BoringSSL ML-KEM support notes for **origin** PQ

Do not hardcode year deadlines in tickets without re-reading current NIST/vendor guidance.
