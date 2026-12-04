---
name: backoffice-best-practices
description: >-
  Build and review admin dashboards, CRM backoffices, auth shells, dense data
  tables, entity detail pages, and control panels with a premium data-dense UX.
  Use when creating or redesigning backoffice UI, admin panels, sidebars,
  DataTables, record fichas, soft-delete/trash tabs, global toasts, KPI cards,
  or shadcn/Tailwind admin layouts. Distilled from real product practice
  (stack-agnostic branding; React + Tailwind patterns as the default).
license: MIT
metadata:
  author: flurix
  version: "1.1.0"
  last-reviewed: "2026-12-04"
---

# Backoffice best practices

Product-agnostic rules for **dense admin / CRM / ops dashboards**. Prefer clarity and operator speed over marketing flair.

Default implementation stack (swap only if the project already has an equivalent):

| Concern | Default |
|---------|---------|
| UI primitives | shadcn/ui patterns (Radix + Tailwind) |
| Icons | One SVG set — prefer `lucide-react` (never emoji-as-icon) |
| Utils | `cn()` = `clsx` + `tailwind-merge`; variants via `class-variance-authority` |
| Charts | `recharts` (Area / Bar / Pie + custom tooltips) |
| Motion | Short transitions; respect `prefers-reduced-motion` |
| Toasts | One global toast system for the whole app |

Do **not** bake a specific product brand into new UIs. Use the **consumer project’s** CSS tokens / primary color. If none exist, define neutral slate/zinc surfaces + one accent token.

## When to use

- New admin, CRM, analytics, or ops UI
- Login / 2FA / org-picker auth shell
- App shell with collapsible sidebar
- Dense tables, filters, empty states
- Entity record detail page (“ficha”) with KPIs + tabs
- Soft-delete / trash / restore flows
- UI review: “does this feel like a serious backoffice?”

## Aesthetic (pro, dense)

- **Surfaces:** page `bg-slate-50/60` (dark: `bg-zinc-950`); cards white / `zinc-900` with light borders
- **Geometry:** cards `rounded-xl`–`rounded-2xl`; inputs/badges `rounded-lg`
- **Shadows:** soft (`shadow-sm` or equivalent) — avoid heavy multi-layer glow
- **Type:** titles tight tracking; secondary muted (`slate-500`)
- **Density:** maximize scannable data; minimal padding waste; grid + tables over hero marketing blocks

Micro-interactions:

- Buttons: `transition` ~200ms, `active:scale-[0.98]`
- Rows: soft hover background, no layout-shifting scale
- Overlays: short fade/zoom-in (~200ms)
- Sidebar: width transition ~300ms

## Core UX patterns

### 1. Auth shell

- Split or focused form; keep white-label hooks (logo URL, primary) if multi-tenant
- Cover: credentials, 2FA, org/company picker, passkey when in scope
- Errors/success via global toasts — never silent failures
- Details: [references/patterns.md](references/patterns.md#auth-shell)

### 2. App shell / sidebar

- Collapsible sidebar; clear active item; soft hover
- Mobile drawer without breaking navigation
- Footer: user identity + logout
- Dark mode parity with the rest of the shell

### 3. Data table

Toolbar **above**: search + filters + primary CTA. Pagination **below**.

- Semantic status badges (success / warning / danger)
- Empty state: muted Lucide icon + short label + CTA
- Row hover; keep actions discoverable (row menu or trailing icons)
- Prefer progressive enhancement: redesign chrome even if grid lib stays underneath

### 4. Entity record detail (ficha)

At-a-glance identity header → KPI strip → tabbed body in section cards.

1. Contact / identity  
2. Tags + internal notes  
3. Domain-specific blocks  
4. Billing / meta  

Shared building blocks: section card + KPI chip. Loading and empty states match table density.

### 5. Destructive data (soft-delete)

Default for operator-owned records (tasks, drafts, CRM rows):

- Soft-delete with `deletedAt` (+ actor id when useful)
- List tabs: **Active** / **Trash**
- API: exclude deleted by default; `restore`; permanent delete; optional bulk
- Trash: no edit; calendar/insights ignore deleted
- Confirm permanent delete

### 6. Feedback

- One toast pipeline app-wide (migrate legacy notification stacks gradually)
- Never leave UI frozen after mutations — optimistic UI or immediate toast + refresh

### 7. Audit timeline ("everything leaves a trace")

- Every write records who, what and when; record details, work orders and orders show it as a **timeline tab** (newest first, actor avatar, short verb phrase, relative + absolute time).
- AI-accepted changes appear as made by the person who accepted them, with an "AI suggestion" marker.
- The timeline reads from the same audit store the API writes to; no separate "activity" feature to keep in sync.

### 8. "View as" (impersonation)

- Only super-admins see the control; the **server** decides visibility with the impersonated user's scope (an `as=<userId>` parameter is ignored for any other role).
- Persistent banner while active ("Viewing as Ana · Exit"), different accent color, and exit in one click.
- Writes while impersonating are either blocked or audited with both identities — decide explicitly.

### 9. AI inside the backoffice

- Assistant entry in the topbar (side sheet) or a bottom-right bubble with a floating panel; never a full-height takeover.
- Any AI output that fills data is labeled **Suggestion** with **Accept / Edit / Discard**.
- Architecture, guardrails and copilot ideas: `admin-ai-assistant`.

### 10. Locale and formats

Agents default to US formats; set them explicitly in one formatter module and in the project docs:

| Concern | Decide |
|---------|--------|
| Currency | Symbol, thousands/decimal separators, decimals (e.g. `$1.112.698` with no decimals) |
| Tax | Rate and whether prices show gross or net |
| Dates | `dd-mm-aaaa` vs ISO; relative times in timelines |
| Measures | Units and decimal comma (`3,20 × 1,60 m`) |
| National IDs | Validation + formatting in the domain package, search ignoring dots/dashes |

UI copy: short, concrete, buttons start with a verb ("Generate quote", "Approve cut", "Mark ready").

## Anti-patterns

- Emoji as icons  
- Missing `cursor:pointer` on clickables  
- Hover that shifts layout (scale on cards in dense grids)  
- Low-contrast text (&lt; 4.5:1)  
- Instant state changes with no transition  
- Invisible focus rings  
- Ornament / marketing hero patterns inside ops screens  
- Tables with no search/filter when the dataset is non-trivial  
- Hard-deleting user work without a trash path  
- Impersonation decided only in the frontend  
- AI output written into records without a visible suggestion step  

## Pre-delivery checklist

```
Backoffice UI check:
- [ ] No emoji icons; one SVG icon set
- [ ] cursor-pointer on interactive controls
- [ ] Hover/focus transitions 150–300ms; reduced-motion respected
- [ ] Contrast ≥ 4.5:1; visible focus
- [ ] Responsive sanity: 375 / 768 / 1024 / 1440
- [ ] Table: search + filter + CTA + empty state
- [ ] Mutations: toast or inline feedback
- [ ] Brand tokens from the product — not a hardcoded third-party palette
- [ ] Soft-delete considered for destructive actions
- [ ] Writes visible in an audit timeline on the record
- [ ] Locale formats (currency, dates, measures) from one formatter
```

## Agent rules

1. Optimize for **operators** (speed, density, recoverability), not landing-page drama.  
2. Reuse primitives; don’t invent a second button/input language mid-app.  
3. If the repo already uses MUI/Ant/etc., wrap or migrate **screen by screen** — don’t big-bang replace.  
4. Keep domain copy and routes; only lift UX structure from this skill.  
5. For deeper screen recipes, open [references/patterns.md](references/patterns.md).

## From experience

- Showing the **audit timeline on every record** reduced "who changed this?" questions more than any permission tweak, and made the pilot easier to supervise.
- Restricting "View as" on the **server** was necessary: a front-only impersonation still downloaded the full dataset.
- Starting AI as visible suggestions built trust; operators accepted most of them once they could edit before saving.
- Writing the locale table into project docs up front avoided a whole round of format fixes in tables, PDFs and exports.

## Origin

Patterns distilled from production desk/CRM and B2B backoffice design systems and iteration notes (auth → shell → tables → record details → soft-delete → audit → AI). Branding and product names intentionally omitted so the skill stays reusable.
