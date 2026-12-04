---
name: frontend-architecture-best-practices
description: >-
  Structure React (Vite) frontends with feature folders, shared API/session
  layers, route gates, and shared contracts packages. Use when scaffolding a
  new SPA, splitting admin vs client apps, organizing features/, shared/,
  components/ui, routing, auth sessions, HTTP clients, monorepo packages, or
  reviewing frontend architecture / folder structure. Complements
  backoffice-best-practices (UX); this skill is about code architecture.
license: MIT
metadata:
  author: flurix
  version: "1.1.0"
  last-reviewed: "2026-12-04"
---

# Frontend architecture best practices

Product-agnostic rules for **maintainable React SPAs** (Vite + TypeScript by default). Distilled from production multi-app desk/CRM frontends.

Companion skill for visuals/UX density: `backoffice-best-practices`.

## Default target shape

```text
apps/
  admin/src/          # operator backoffice
  client/src/         # end-user surface (if separate audience)
packages/
  contracts/          # shared Zod schemas + DTO types (FE + API)
```

Inside each app:

```text
src/
  main.tsx
  app/                # route tree composition ONLY
    App.tsx
  features/           # one folder per product capability
    auth/
      pages/
      components/
      PrivateSession.tsx
      index.ts        # public barrel
    shell/
    <domain>/
  shared/             # cross-feature infrastructure
    api.ts            # HTTP + DTO helpers used by many features
    session.ts        # session context types
    notify.ts         # toasts / notifications adapter
    ui/               # reusable composites (tabs, avatars) — not domain pages
  components/ui/      # design-system primitives (Button, Input, …)
  lib/                # tiny pure utils (cn, formatters)
```

## Hard rules

1. **Features own screens.** Pages and domain dialogs live under `features/<name>/`, not a flat `pages/` dump.
2. **Public API via `index.ts`.** Other features import from `@/features/auth`, never deep paths into another feature’s internals.
3. **`app/` only wires routes.** No business fetch logic in the router file beyond thin guards/redirects.
4. **`shared/` is infrastructure**, not “misc”. Allowed: API client, session types, notify, google/oauth helpers, cross-app UI kits. If only one feature uses it → move into that feature.
5. **Primitives ≠ product UI.** `components/ui` = shadcn-style atoms. Domain widgets stay in the feature or `shared/ui`.
6. **One HTTP gateway.** All authenticated calls go through a single module (`shared/api` or `shared/http`) with token attach, refresh-on-401, and typed returns.
7. **Contracts package for shared truth.** Enums, Zod schemas, payload seal/open, partner DTOs live in `packages/contracts` (or equivalent) imported by API + fronts — do not duplicate type unions in three places.
8. **Audience split.** Admin and end-user apps are separate entrypoints when roles/UX diverge; share contracts + small UI kits, not one mega-bundle with `if (role)` everywhere.

## Auth & session architecture

Use a **layout route gate** (e.g. `PrivateSession`) that:

1. Boots with a loading screen  
2. `refreshSession()` / cookie+bearer restore  
3. Redirects to login if anonymous  
4. Blocks on incomplete profile / required 2FA  
5. Enforces audience (collaborator must not enter admin app)  
6. Renders `ShellLayout` + `<Outlet />` with session context  

Route table patterns:

- Public: `/login`, recover, invite, reset  
- Private tree under the gate  
- Role home via small redirect components (`RoleHome`)  
- Legacy path redirects keep bookmarks alive  

Keep profile in gate state (or a thin session store). Prefer **outlet context** or explicit props into the shell over a giant global Redux for auth alone.

Session staleness: emit a small window event (e.g. `session-stale`) from the API layer when refresh fails mid-flight; the gate re-hydrates once (guard against concurrent refresh storms).

## HTTP client checklist

```
API layer:
- [ ] Base URL from env
- [ ] Authorization header when access token present
- [ ] credentials: 'include' if refresh cookie
- [ ] Single-flight refresh on 401, then retry once
- [ ] Typed request helpers per resource (not raw fetch in components)
- [ ] Error shape normalized for toasts
- [ ] Optional payload sealing shared via contracts
```

Components call `loadX` / `saveX` functions — they do not assemble `fetch` URLs.

## Feature folder recipe

```text
features/people/
  People.tsx              # route screen or section
  PeopleTabs.tsx
  SuspendDialog.tsx
  index.ts                # export what app/ or shell may import
```

Grow when needed: `hooks/`, `api.ts` (feature-local wrappers), `types.ts`. Prefer feature-local API wrappers that call `shared/api` over importing 50 named exports into a page.

## Domain package and repositories (mock | API)

Lets a clickable prototype become the real product without rewriting screens.

```text
packages/
  domain/             # pure TS: types + business rules (price, tax, IDs, capacity…) + tests
apps/web/src/
  features/<name>/repo.ts      # the only place that knows where data comes from
  features/mappers/apiToDomain.ts
  mocks/                        # believable, clearly fictitious data
```

1. **Business rules live only in `domain`**, as pure functions with unit tests. Front and API both import them; no rule is re-implemented in a component or a controller.
2. **Repositories return domain types.** Each feature exposes `listX`, `getX`, `saveX` that read mocks when no API base URL is configured and call `shared/api` otherwise. Screens never know which.
3. **Mappers at the edge.** API DTO → domain type in one file per resource; the UI never consumes raw DTOs.
4. **Same types in both modes**, so switching from mocks to API is a config change, not a refactor.
5. **Scope freeze in config.** A `productionV1Scope`-style flag hides menu entries and routes that are not part of the release; navigation reads it from one place.

```ts
export async function listClients(q?: string): Promise<Client[]> {
  if (!hasApi()) return filterMocks(mockClients, q);
  const rows = await apiRequest<ApiClient[]>(`/clients${toQuery({ q })}`);
  return rows.map(mapClient);
}
```

## Large lists

- Prefer a **paged endpoint** returning `{ items, total, counts }` (counts for filter chips over the visible universe) over downloading everything and filtering in memory.
- The server runs items, total and counts **in parallel**; on a remote DB that was ~0.7 s and ~11 KB vs ~3 s and ~2.7 MB for the full download.
- Bulk imports: send in batches (e.g. 250 rows) from a background task with global progress; let the server group identical updates.
- Keep filter/page state in URL search params so views are shareable.

## Cross-feature communication

Order of preference:

1. Lift state to shell / parent route  
2. URL search params for shareable UI state (tabs, filters)  
3. Rare `CustomEvent` for shell refresh after a deep save (document the event name next to the API helper)  
4. Avoid feature↔feature imports of internals  

## Monorepo tips

- `pnpm` workspaces + `turbo` for `dev`/`build`/`typecheck`  
- App package names scoped (`@org/admin`, `@org/client`)  
- Path alias `@/` → `src/` in each app  
- Shared UI package only when **two apps** need the same composite; until then duplicate small atoms or share via contracts only  

## Anti-patterns

- God `api.ts` that also renders UI  
- Feature importing another feature’s private component file  
- Business rules copied in admin + client + API without contracts  
- “utils/” folder that accumulates domain modules  
- Auth checks copy-pasted into every page instead of a gate + role redirects  
- Mixing MUI/Ant/shadcn primitives randomly across new screens (migrate by surface)  
- Putting all routes and data fetching inside `App.tsx`  
- Components that branch on `if (mock)` instead of going through a repository  
- Raw API DTOs rendered directly in screens  

## From experience

- Starting with **repositories over mocks** let users validate flows weeks before the API existed; the later API switch touched repos and mappers only.
- A **pure `domain` package with tests** caught rule drift between the quote screen and the API (tax, rounding, IDs) that manual testing missed.
- Loading the full dataset "for the dashboard" was fine at hundreds of rows and painful at thousands; design the paged endpoint early for any list that grows with the business.
- Session tokens: keep the access token in memory and the refresh in an HttpOnly cookie; see `app-security-baseline`.

## Agent workflow

When asked to add a screen or refactor front structure:

```
Front architecture progress:
- [ ] 1. Pick app (admin vs client vs new)
- [ ] 2. Create or extend features/<name>/ (+ barrel)
- [ ] 3. Register route in app/App.tsx (gate if private)
- [ ] 4. Add/extend shared/api (or feature api wrapper)
- [ ] 5. Reuse contracts types/schemas — no duplicate enums
- [ ] 6. Shell/nav entry if discoverable
- [ ] 7. Toasts via shared notify — no ad-hoc alerts
```

For visual density and table and record-detail UX, also load `backoffice-best-practices`.

## Deeper reference

Folder responsibilities, import matrix, and growth stages: [references/structure.md](references/structure.md).
