# Anti-patterns (quick repo scan)

Seen in real projects. Search for each; report file and line, never the secret value.

| Anti-pattern | How to find | Fix |
|--------------|-------------|-----|
| Env files tracked | `git ls-files \| grep -E '(^\|/)\.env'` | Untrack, pattern in `.gitignore`, **rotate** every value |
| Per-person secret files ignored by name | `.gitignore` lists `.x-alice.secret` but not the others | Pattern `*.secret`; rotate the leaked one |
| `.npmrc` with registry tokens tracked | `git ls-files \| grep npmrc` | Token via env (`${NPM_TOKEN}`), rotate |
| Package store / build output tracked | `git ls-files \| cut -d/ -f1 \| sort \| uniq -c` | Ignore `.pnpm-store`, `node_modules`, `dist` |
| Fallback password in bootstrap code | grep `PASSWORD \|\|` / `?? '` near admin seeding | Fail closed |
| Login skips hashing for unknown users | `user ? verify(...) : false` | Dummy hash compare |
| MFA/OAuth state in a process `Map` | grep `new Map(` in auth code | Redis/DB with TTL |
| TOTP code accepted twice | no `lastUsedStep` | Store and reject reuse |
| Tokens in `localStorage`/`sessionStorage` without CSP | grep storage + check nginx/CDN headers | Memory + HttpOnly cookie; CSP |
| Frontend server without security headers | nginx/CDN config | CSP, HSTS, nosniff, frame-ancestors, referrer, permissions |
| CORS `*` with credentials | grep `origin: '*'` / `origin: true` | Exact allowlist |
| Generic error leaks stack/schema | inspect exception filter | Generic body, details in logs |
| Outdated crypto/parsing libs | `crypto-js`; `xlsx` from npm (no longer maintained there, known CVEs) | `@noble/*` / WebCrypto; maintained parser |
| Mobile Keychain `AFTER_FIRST_UNLOCK` for session | grep `ACCESSIBLE.` | `WHEN_UNLOCKED_THIS_DEVICE_ONLY` |
| Public server IPs / internal hosts in README | grep IPs in docs | Move to private ops docs |
| Unofficial client libraries for messaging platforms | e.g. reverse-engineered WhatsApp clients | Official API/provider; account-ban and ToS risk |
