---
name: admin-ai-assistant
description: >-
  Add an LLM assistant to a multi-tenant admin / backoffice / CRM safely: three
  layers (product help, chat with tools, per-screen copilots), tenant fixed by
  the session not the model, tools that call the API with the user's own token,
  writes proposed by the model and executed only after the user confirms,
  phased rollout (read-only → confirmed writes → copilots), fast/smart model
  routing, tool-loop caps, rate limits and "AI is a suggestion" UI. Use when
  building an AI assistant, copilot, agent widget, function calling or tool use
  inside an admin panel, or when the user mentions asistente IA, copiloto,
  chatbot interno, "la IA sugiere", or LLM tools over business data.
license: MIT
metadata:
  author: flurix
  version: "0.1.0"
  last-reviewed: "2026-12-04"
---

# Admin AI assistant

How to put an LLM inside a backoffice **without giving it more power than the person using it**. Provider-agnostic (Gemini, Claude, OpenAI…); examples use function calling.

Companions: `backoffice-best-practices` (UI density, panels), `app-security-baseline` (tenancy, rate limits), `agent-ready-docs` (product docs reused as help).

## Three layers

| Layer | Does | Example |
|-------|------|---------|
| **Help** | Explains the product from a curated manual | "What does the VIP level do?" |
| **Chat + tools** | Reads (and later acts) on the tenant's data | "How many guests are pending?" / "Invite ana@…" |
| **Screen copilot** | Contextual suggestion on the current view | On Members: "3 accepted invites have no password yet — send access?" |

Start with **Help + read-only tools**. Add writes only with a Confirm step.

## Hard rules

1. **The tenant comes from the session.** The model never chooses or switches tenant; a tenant admin asking about another tenant gets 403 before the model runs.
2. **Tools call your API with the user's own access token**, never the database directly. Authorization, tenancy and audit apply exactly as if the person clicked.
3. **Writes: the model proposes → the UI shows a Confirm/Cancel card → the API executes.** The model never executes a write by itself.
4. **Rate limit per user + tenant** (Redis), plus a credits/usage counter if it is billed.
5. **Tool outputs are projected to the minimum fields** the answer needs (no full records, no secrets, no other tenants' personal data).
6. **Cap the tool loop** (e.g. 4 rounds) and fail with a friendly message.
7. **System prompt states the limits**: language, "use tools for real data, do not invent numbers or people", "this version only explains and reads", "never ask for or show secrets".
8. **Audience**: decide which roles see the assistant (often admins only in v1).

Architecture and code sketch: [references/architecture.md](references/architecture.md).

## Phased rollout

| Phase | Scope | Risk |
|-------|-------|------|
| 0 Spike | Endpoint + model router + side panel + 2–3 read tools | Low |
| 1 Help + data Q&A | `explain_feature` from the product manual; counts, lists, status | Low |
| 2 Confirmed writes | Invite, accept, update status, patch settings — each behind Confirm | Medium |
| 3 Copilots | Per-screen suggestions, triage/prioritization, drafts (quote from brief, follow-up message) | Medium |
| Out of scope | Bulk syncs without confirmation, credentials/MFA flows, cross-tenant personal data | — |

Ship each phase behind a flag; keep a "Decisions" table (provider, models, scope, audience) closed before coding.

## UI patterns

- Entry: topbar button or bottom-right bubble → side sheet or floating panel (not a full-height takeover).
- Context chip: active tenant + current screen (the route is sent with each message).
- Messages show **tool chips** ("searched members", "read settings") so users see where facts came from.
- Writes render as a card: summary of the change + **Confirm** / **Cancel**; result as a toast.
- Every AI output is labeled **Suggestion** with **Accept / Edit / Discard** when it fills a form or proposes data.
- Starter hints, typing indicator, and a usage/credits chip if billed.

Details: [references/ui.md](references/ui.md).

## Model routing

A cheap **fast** model by default and a **smart** model when the request needs it: long history (≥6 turns), long message (>~280 chars), analysis verbs ("analyze", "compare", "why", "recommend", "how do I configure"), counting across many entities, or multiple questions. Keep the heuristic in one function and log which tier answered.

## From experience

- Passing the **user's token to the tools** was the decision that made the rest safe: no separate permission model for the AI to get wrong.
- A **curated product manual** (what exists, by screen) stopped the model from answering "the platform doesn't support that" for features that do exist. Tell it in the system prompt that the guide is authoritative.
- **Per-screen guidance** (label, focus, tips) in the system prompt improved answers more than a bigger model.
- Explicit tool hints ("for counts of spaces call X first; for people call Y") cut hallucinated numbers.
- Starting **read-only** let the business trust the assistant before it could change anything.

## Anti-patterns

- Giving the model a service account or DB access
- Letting the model pick the tenant from the conversation
- Auto-executing writes "because the model was confident"
- Returning full entities to the model (PII leakage, token cost)
- Unbounded tool loops
- Shipping AI suggestions without a visible label and an undo/discard path
