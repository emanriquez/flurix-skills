# Frontend structure reference

## Import matrix

| From ↓ / To → | `app/` | `features/X` | `shared/` | `components/ui` | `lib/` | `contracts` |
|---------------|--------|--------------|-----------|-----------------|--------|-------------|
| `app/` | — | public barrel | yes | rare | yes | types only |
| `features/X` | no | only via **other** feature barrels (sparingly) | yes | yes | yes | yes |
| `shared/` | no | **no** (avoid cycles) | internal ok | yes | yes | yes |
| `components/ui` | no | no | no | internal | yes | no |

`shared` must not import from `features/*`. If it needs a type, move the type to `shared` or `contracts`.

## Gate + shell sequence

```text
main.tsx
  └─ App routes
       ├─ public pages (login, invite, …)
       └─ PrivateSession (gate)
            ├─ BootScreen
            ├─ Navigate → login
            ├─ Profile / 2FA completion
            ├─ Audience block
            └─ ShellLayout + Outlet (session context)
                 └─ feature pages
```

## What belongs in `shared/api`

- Auth: login, refresh, logout, invite, totp, passkey  
- Session profile type + role helpers (`isFullPlatformAdmin`, …)  
- Resource CRUD used by ≥2 features  
- Upload helpers that need the same auth headers  

Feature-only endpoints can live in `features/x/api.ts` that calls the low-level `request()` if you export it, or thin wrappers in `shared/api` grouped by comment sections.

## Contracts package

Typical exports:

- Zod schemas for create/update payloads  
- Shared enums (`roles`, `statuses`, space kinds)  
- Pure helpers (phone normalize, plan math, seal/open payload)  
- Partner/OpenAPI fragments  

API validates with the same schemas the admin form assumes. Front may import **types** and small pure helpers; keep heavy Node-only code out of the contracts entry used by Vite.

## Growth stages

| Stage | Do this |
|-------|---------|
| Greenfield SPA | Single app + `features` + `shared/api` |
| Second audience | Second app; extract `packages/contracts` |
| Shared chrome | Optional `packages/ui` for atoms/composites used twice |
| Many domains | Keep features shallow; split huge `api.ts` by domain files under `shared/api/` |

## Review prompts

- Can I delete a feature folder without editing unrelated features (only `app/` routes + nav)?  
- Is there a type defined in three repos? → contracts.  
- Does a new screen call `fetch` directly? → reject.  
- Does `shared/` import a page component? → reject.  
