---
name: agent-ready-docs
description: >-
  Set up project documentation so coding agents (Claude Code, Cursor) work
  correctly from the first session: a root CLAUDE.md / AGENTS.md with a
  numbered reading order, a docs/ spec set (business context, data model,
  screens and flows, visual guide, open decisions, calculations, API and
  security, deployment), a domain glossary, and the "do not invent business
  rules" contract with visible TODO(decisión) markers. Use when starting or
  onboarding a repo for AI-assisted development, when an agent keeps inventing
  rules or styles, when writing CLAUDE.md or AGENTS.md, or when the user asks to
  "documentar el proyecto para agentes", especificación, glosario, or
  "decisiones abiertas".
license: MIT
metadata:
  author: flurix
  version: "0.1.0"
  last-reviewed: "2026-12-04"
---

# Agent-ready docs

Documentation whose main reader is a coding agent, and whose second reader is a new teammate. The goal is not completeness; it is that the agent **reads the right thing first** and **stops instead of guessing** when the docs are silent.

## When to use

- New repo, or first time an agent works on an existing one
- The agent invents business rules, colors, copy, or flows
- Writing or reviewing `CLAUDE.md` / `AGENTS.md`
- A prototype needs a spec that both people and agents can follow

## Workflow

```
Agent-ready docs progress:
- [ ] 1. Interview the owner: business, users/roles, phases, what is NOT decided
- [ ] 2. Write CLAUDE.md (root) with the numbered reading order
- [ ] 3. Create docs/00–08 from references/templates.md (skip what does not apply)
- [ ] 4. Fill docs/05 open decisions BEFORE screens and code
- [ ] 5. Add the glossary to CLAUDE.md (terms the agent will meet in code and UI)
- [ ] 6. Add working rules (no invented rules, TODO(decisión), mock data, formats)
- [ ] 7. Mirror pointers for other agents (AGENTS.md, .cursor rules) — one source of truth
- [ ] 8. Ask the agent to summarize the project; fix whatever it got wrong in the docs
```

## The root file (`CLAUDE.md` / `AGENTS.md`)

Keep it short; it is loaded every session. It must contain:

| Section | Content |
|---------|---------|
| What this repo is | One paragraph: product, stage (prototype / v1 / prod), who it is for |
| Reading order | Numbered list of `docs/` files with one line each on *why* to read it |
| Stack and layout | Monorepo map, where business rules live, where UI tokens live |
| Commands | dev, typecheck, test, build — exact commands |
| Working rules | See below |
| Phases | Build order, so the agent prioritizes correctly |
| Glossary | Domain terms → meaning (table) |

Put detail in `docs/`, not here. If the root file grows past ~150 lines, move sections out.

## The `docs/` set

| File | Answers | Notes |
|------|---------|-------|
| `00-plan` | Why the project exists, architecture, phases, risks | Source document; others refine it |
| `01-business-context` | What the business does, who uses the system, what hurts today | Written in the users' words |
| `02-data-model` | Entities, rules, example data | Rules here are binding |
| `03-screens-and-flows` | Screen inventory by role, main flows | **The spec of the UI** |
| `04-visual-guide` | Tokens, tone, components, density | Wins over any design skill's defaults |
| `05-open-decisions` | What is NOT decided yet, with the example value to use meanwhile | The most important file for agents |
| `06-calculations` | How KPIs, prices, capacities are computed today (often from spreadsheets) | Formulas + a worked example |
| `07-api-and-security` | Contract, auth, roles, env vars | Link, don't duplicate, from the root file |
| `08-deployment` | Environments, CI/CD, backups, pilot plan, pre-prod checklist | |

Templates: [references/templates.md](references/templates.md).

## Working rules to copy into the root file

1. **Do not invent business rules.** If it is not in `docs/`, check `05-open-decisions`. If it is not there either, ask, or leave `TODO(decisión): <question>` visible in the code and UI.
2. **Open decisions use a configurable example value**, never a silent guess.
3. **Mock data is believable but clearly fictitious** — invented names and IDs, never real customer data.
4. **Business rules live in one place** (e.g. a pure `domain` package with tests) and both front and API import them.
5. **Formats are explicit**: currency, tax, date, decimal separator, units. Agents default to US formats otherwise.
6. **UI copy rules**: short, concrete, buttons start with a verb.
7. **The visual guide wins** over any installed design/UX skill: the skill is a reference for accessibility and patterns, not for palette or fonts.

## Docs that pay off twice

- **Product docs as assistant help.** A structured product manual (`what it is`, `roles`, `flows`, `policies`, `pricing`) is also the knowledge source for an in-app AI assistant's "explain feature" tool. See `admin-ai-assistant`.
- **Docs generated in CI.** A check pipeline that regenerates technical docs and a dependency/SAST report (e.g. Snyk → Markdown) and pushes them to a wiki keeps "current state" docs honest. Hand-written docs keep the *why*; generated docs keep the *what*.

## From experience

- The **open-decisions file changed the agent's behavior more than any prompt**: once there was a place to look and an approved fallback (`TODO(decisión)`), invented rules mostly stopped.
- A **numbered reading order** matters: agents that read the data model and the screen spec before touching code produce first drafts that need far fewer corrections.
- Writing **how numbers are calculated today** (often in spreadsheets) before building dashboards avoided KPIs that looked right but disagreed with what the business reports.
- Fix the **docs**, not the chat, when the agent gets something wrong; the next session starts from the docs.
- One source of truth: when `CLAUDE.md`, Cursor rules and a README each described the stack, they drifted. Keep one and point to it.

## Anti-patterns

- A root file that is a full spec (loaded every session, mostly irrelevant to the task)
- Docs that state decisions nobody made — worse than no docs
- Real customer data in mocks or examples
- Duplicated env-var tables in several files
