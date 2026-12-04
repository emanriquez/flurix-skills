# Templates

Skeletons only. Replace `<…>` and delete sections that do not apply. Write in the product's language; keep code identifiers in English.

## Root `CLAUDE.md`

```markdown
# <Product> · <stage: prototype | v1 | production>

<One paragraph: what it is, who uses it, what problem it solves.>

- Product language: <es-CL | en-US | …>. Code identifiers: English.

Before working, read `docs/` in this order:
1. `docs/01-business-context.md`: what the business does and who uses the system.
2. `docs/02-data-model.md`: entities, rules and example data.
3. `docs/03-screens-and-flows.md`: screens by role and main flows. **This is the UI spec.**
4. `docs/04-visual-guide.md`: tokens, tone and components.
5. `docs/05-open-decisions.md`: what is not decided. Do not invent; use the example value marked as configurable.
6. `docs/06-calculations.md`: how numbers are computed today.
7. `docs/00-plan.md`: source plan (architecture, phases, risks).
8. `docs/07-api-and-security.md` and `docs/08-deployment.md` when touching API or infra.

## Layout

<tree of apps/ and packages/ with one line each>

- Business rules only in `<packages/domain>` (front and API reuse them).
- Visual tokens in `<path>`.

## Commands

<dev / typecheck / test / build>

## Working rules

- Do not invent business rules. Not in docs/ → check 05-open-decisions → else ask or leave `TODO(decisión): …` visible.
- Mock data: believable but clearly fictitious. Never real customer data.
- Formats: <currency format>, <tax %>, <date format>, <decimal separator>, <units>.
- UI copy: short and concrete; buttons start with a verb.
- <Product principles, e.g. "AI is a suggestion the user confirms", "every write leaves an audit trail">

## Phases (build order)

1. <phase>
2. <phase>

## Glossary

| Term | Meaning |
| --- | --- |
| <term> | <meaning> |
```

## `docs/05-open-decisions.md`

```markdown
# Open decisions

Rule for agents: if something here is undecided, use the example value, make it configurable, and mark it in UI/code with `TODO(decisión): #<n>`.

| # | Question | Example value to use meanwhile | Owner | Status |
|---|----------|--------------------------------|-------|--------|
| 1 | <e.g. days without activity before a client returns to the shared pool> | <30, configurable> | <role> | Open |
```

## `docs/03-screens-and-flows.md`

```markdown
# Screens and flows

## Roles
| Role | Sees | Can do |
|------|------|--------|

## Screen inventory
| Screen | Route | Roles | Purpose | Main actions |
|--------|-------|-------|---------|--------------|

## Flows
### <Flow name>
1. <actor> does <action> on <screen>
2. System <response> (state change, audit entry)
Edge cases: <…>
```

## `docs/06-calculations.md`

```markdown
# Calculations

## <KPI or rule>
- Today computed in: <spreadsheet / system>
- Formula: <…>
- Worked example: <inputs → output>
- Edge cases: <rounding, tax, currency, empty periods>
```

## `docs/08-deployment.md` (minimum)

```markdown
# Deployment

| Env | Purpose | URLs |
|-----|---------|------|

## Local start
<commands>

## Critical env vars (names only, never values)

## Backups
- Daily + point-in-time recovery. **Test a restore every month.**

## Pre-production checklist
- [ ] TLS + HSTS
- [ ] CORS allowlist, no `*`
- [ ] MFA enforced, no bypass
- [ ] Rate limits on login/MFA
- [ ] Secrets only in vault/env
- [ ] Out-of-scope features hidden by config

## Pilot
- Who, how long, and a **measurable exit criterion** (e.g. "retire the spreadsheet if nobody goes back to it in 10 business days").
```
