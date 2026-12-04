---
name: workspace-calendar-integrations
description: >-
  Integrate a multi-tenant SaaS with Google Workspace and Microsoft 365:
  Google Calendar + Meet, Google Chat bot, Microsoft Graph calendar + Teams
  meetings, Teams bot, account linking, per-tenant admin setup, .ics fallback,
  busy/free events, minimal OAuth scopes, envelope-encrypted refresh tokens,
  a single integrations worker, key rotation, verification/marketplace steps
  and troubleshooting. Use when the user mentions Google Calendar API, Meet,
  Google Chat app, Workspace Marketplace, Microsoft Graph, Entra app
  registration, Azure Bot, Teams app package, OAuth consent, calendar sync, or
  integraciones con Google/Microsoft.
license: MIT
metadata:
  author: flurix
  version: "0.1.0"
  last-reviewed: "2026-12-04"
---

# Workspace calendar integrations (Google + Microsoft)

How to connect a B2B product to its customers' Google Workspace or Microsoft 365 so meetings land in their calendars, chat bots notify people, and nothing breaks when keys rotate. Provider consoles change often: **re-check names and limits against current docs**.

Companion: `app-security-baseline` (envelope encryption, SSO validation).

## Model

- Each **tenant (customer company) chooses one provider**: Google, Microsoft or none.
- Each **person links their own account** once; the same step gives identity and calendar access.
- Meetings are created in the **organizer's** calendar with guests and optional Meet/Teams link. Without a linked account, the invitation goes by email with an `.ics`.
- Chat (Google Chat / Teams) only for notifications and quick actions (confirm attendance, cancel). Keep it narrow.
- Personal reservations can be **free** reminders (do not block the agenda); rooms stay **busy**.

## Architecture

```
API ──enqueue──▶ queue "integrations" ──▶ worker-integrations (1 replica, Recreate)
 │                                           │ holds PRIVATE key, talks to Google/Microsoft
 └ holds PUBLIC key only (can seal tokens, cannot read them)
```

- One worker owns all provider calls: simpler rate limiting, no duplicate events, one place for retries.
- Refresh tokens: **envelope encryption** (AES-256-GCM per token, data key wrapped with RSA-OAEP-256, AAD `userId:provider`, key id `kid`).
- In production the API **refuses to start** if it sees the private key; linking fails clearly if the public key is missing.
- Outside production, a generated dev key pair keeps local setup simple.
- Signed links (RSVP from email) use a dedicated HMAC secret, different from JWT secrets (enforced at startup).
- Kill switches: `INTEGRATIONS_PAUSED=true` (worker stops consuming, jobs wait) and `INTEGRATIONS_PROVIDERS=google|microsoft`.

## Minimal scopes

| Provider | Scopes | Why |
|----------|--------|-----|
| Google | `openid email profile`, `calendar.events.owned`, `meetings.space.readonly` | Events the app owns; read Meet participants for auto check-in |
| Microsoft (delegated only) | `openid profile email offline_access User.Read Calendars.ReadWrite` | Identity + organizer calendar; **no application permissions** |

Sensitive Google scopes require OAuth verification (days to weeks, with a demo video). Plan it before the first customer.

## Setup order (from zero or full regeneration)

1. Own keys: RSA pair for sealing, link HMAC secret — generated locally, pasted straight into the secret store, files deleted
2. Google Cloud: APIs, consent screen, **one Web OAuth client for API, web and mobile**, Chat service account (no domain-wide delegation), Chat app config, Marketplace SDK
3. Microsoft: multi-tenant app registration (sign-in + calendar), single-tenant bot registration, Azure Bot resource with Teams channel, Teams app package
4. CI/secret store: variables split between the API group and the integrations-worker group
5. Deploy, check worker logs, run the test checklist

Step-by-step: [references/google.md](references/google.md) · [references/microsoft.md](references/microsoft.md) · [references/operations.md](references/operations.md) (tenant admin steps, rotation, disconnect, troubleshooting).

## Decisions to validate live

Write down decisions taken from documentation that have **not** been proven against real tenants, with what to test:

| Topic | Decision | Validate |
|-------|----------|----------|
| Calendar | `calendar.events.owned` | Create/move/delete with guests and Meet |
| Meet check-in | `meetings.space.readonly` | Participant list includes the organizer's Google `sub` |
| Chat DMs | `spaces:findDirectMessage` with the bot | Bot can write 1:1 after admin or user install |
| Teams proactive | `conversationUpdate` on install; fallback create conversation | Admin policy install delivers the event per person |
| Teams bot auth | Bot Connector REST + manual Bot Framework JWT verification | Issuer, audience = bot app id, allowed `serviceUrl` |

## From experience

- **One Google OAuth client** for API, web and mobile avoided "code exchange rejected" errors; mobile requests a `serverAuthCode` and the API exchanges it.
- Saving the Chat app **as a Workspace add-on** changes the token audience and breaks verification; keep it a plain Chat app.
- Microsoft stopped creating multi-tenant bots (mid-2025): the bot is single-tenant, yet it can message other tenants once each customer installs the Teams app.
- Track the **client secret expiry date** as a variable and warn 30 days before; Entra secrets max out at 24 months.
- Bots (Chat/Teams) **cannot be tested on localhost**: providers need a public HTTPS endpoint. Plan a dev environment for them.
- External trust is not code: Publisher Verification (Microsoft), OAuth verification and Marketplace listing (Google), a security review and a pentest of public callbacks — schedule them before the first real customer.
