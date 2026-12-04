# Backoffice patterns (recipes)

Generic recipes. Replace accent/brand with the consumer product tokens.

## Auth shell

**Goal:** First premium surface users see; must not break existing auth flows.

Typical pieces:

- Foundation: Tailwind (or project CSS), `cn()`, Button / Input / Label / Card / Badge
- `AuthLayout` (brand panel | form) with optional white-label logo/primary
- `LoginForm` / views: password, 2FA, org picker, passkey
- Global `<Toaster />` mounted once at app root

Out of scope for the first pass: full registration/recovery (own iteration), main shell, data tables.

Checklist:

- [ ] Micro-interactions + `prefers-reduced-motion`
- [ ] Auth paths verified (password / 2FA / multi-org / passkey as applicable)
- [ ] Coexistence: if legacy UI kit remains global, keep login free of mixed icon sets

## App shell / sidebar

- Same navigation API/categories as before — restyle, don’t renumber routes blindly
- Active item: accent indicator (bar or pill) + soft hover
- Collapsible desktop; drawer on mobile
- Header strip can carry brand accent; footer shows avatar + logout

## Data table

```
[ Title                         ] [ Primary CTA ]
[ Search........ ] [ Filters... ]
┌──────────────────────────────────────────────┐
│ rows…                                         │
└──────────────────────────────────────────────┘
[ Pagination ]
```

- Semantic badges (e.g. emerald success, amber warning, rose danger)
- Empty: Lucide + label + CTA that starts the happy path
- Hover rows with color only (no translate that jumps the grid)

## Entity record detail (ficha)

```
[ Avatar ] Name · contacts · tags · primary CTA
[ KPI ] [ KPI ] [ KPI ] [ KPI ]
[ Tabs ─────────────────────────────────────── ]
[ Section card: Contact ]
[ Section card: Notes / tags ]
[ Section card: Domain ]
[ Section card: Billing ]
```

Reuse `SectionCard` + `Kpi` components across entities (clients, companies, tickets).

## Soft-delete

Suggested API shape:

| Method | Behavior |
|--------|----------|
| `GET /resource?deleted=exclude\|only\|include` | Default `exclude` |
| `DELETE /resource/:id` | Soft-delete |
| `POST /resource/:id/restore` | Restore |
| `DELETE /resource/:id/permanent` | Hard delete |
| `POST /resource/bulk-delete` | Soft bulk |

UI: tabs **Active** / **Deleted**; bulk actions on Active; restore + permanent on Deleted. Downstream lists (calendars, insights) exclude deleted by default.

## Toasts

- Single system; adapter from legacy `addNotification` if needed
- Keep in-app notification bell/history separate if product needs it
- Theme toaster for light/dark with the shell

## Iterative delivery

Ship backoffice polish in thin vertical slices:

1. Login  
2. Auth rest (recovery)  
3. Shell  
4. One pilot DataTable  
5. Global toasts  
6. One record detail page  
7. Soft-delete on one resource  

Update a libraries/registry note in the project when stack choices change.
