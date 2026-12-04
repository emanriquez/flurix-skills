---
name: kapso
description: >-
  Build and operate WhatsApp products with Kapso: Project MCP, Docs MCP, CLI,
  webhooks, templates, conversations, and agent workflows. Use when the user
  mentions Kapso, WhatsApp Cloud API via Kapso, kapso MCP, setup links,
  broadcasts, WhatsApp flows, or integrating messaging into an app. Prefer live
  MCP/CLI over inventing API calls; install official gokapso/agent-skills for
  deep integrate/automate/observe workflows.
license: MIT
metadata:
  author: flurix
  version: "1.0.0"
  last-reviewed: "2026-12-04"
---

# Kapso

Hub skill for **[Kapso](https://kapso.ai)** — WhatsApp infrastructure for products and agents.

Docs: [docs.kapso.ai](https://docs.kapso.ai) · Build with AI: [docs.kapso.ai/docs/build-with-ai](https://docs.kapso.ai/docs/build-with-ai)

## Choose the right surface

| Need | Use |
|------|-----|
| Live project ops (send, inbox, numbers, webhooks) | **Project MCP** `https://api.kapso.ai/mcp` or **Kapso CLI** |
| Product/API questions while coding | **Docs MCP** `https://docs.kapso.ai/mcp` or `https://docs.kapso.ai/llms.txt` |
| Deep code workflows (integrate / automate / observe) | Official skills: `npx skills add gokapso/agent-skills` |

A human must create a Kapso project first. Agents operate after that.

## Official Kapso agent skills

```bash
npx skills add gokapso/agent-skills
```

| Skill | When |
|-------|------|
| `integrate-whatsapp` | Connect numbers, webhooks, send messages/templates, flows |
| `integrate-whatsapp-calling` | Voice agents, answer/outbound WhatsApp calls |
| `automate-whatsapp` | Workflows, agents, functions, databases |
| `observe-whatsapp` | Logs, delivery debug, webhook triage, health |

Env for those skills / CLI:

```bash
export KAPSO_API_BASE_URL="https://api.kapso.ai"
export KAPSO_API_KEY="your-project-api-key"   # from app.kapso.ai — never commit
```

## MCP setup (Cursor)

Example committed in this repo: [`.mcp.json.example`](../../.mcp.json.example). Copy to Cursor MCP settings or project config.

**Docs only (safe, no secrets):**

```json
{
  "mcpServers": {
    "kapso-docs": {
      "url": "https://docs.kapso.ai/mcp"
    }
  }
}
```

**Project MCP (live WhatsApp ops)** — browser login or API key:

```json
{
  "mcpServers": {
    "kapso": {
      "url": "https://api.kapso.ai/mcp",
      "headers": {
        "Authorization": "Bearer ${env:KAPSO_API_KEY}"
      }
    }
  }
}
```

Browser sign-in: configure only the URL, then approve scopes (prefer **Read only** until send/write is needed).

Claude Code:

```bash
claude mcp add --transport http kapso-docs https://docs.kapso.ai/mcp
claude mcp add --transport http kapso https://api.kapso.ai/mcp \
  --header "Authorization: Bearer $KAPSO_API_KEY"
```

Full MCP guide: [docs.kapso.ai/docs/whatsapp/mcp](https://docs.kapso.ai/docs/whatsapp/mcp) · Details: [references/mcp-setup.md](references/mcp-setup.md)

## CLI quick path

```bash
curl -fsSL https://kapso.ai/install.sh | bash
kapso setup
kapso whatsapp numbers list
kapso whatsapp messages send --phone-number "<id-or-e164>" --to 15551234567 --text "Hello"
```

Prefer CLI when it is installed and authenticated; fall back to Project MCP or SDK.

## Agent workflow

```
Kapso task progress:
- [ ] 1. Clarify: docs question vs live project action vs code integration
- [ ] 2. Ensure MCP/CLI/skills available (no invented endpoints)
- [ ] 3. status / numbers list before send
- [ ] 4. Confirm recipient + template rules (24h session vs template)
- [ ] 5. Prefer read-only scopes until write/send approved
- [ ] 6. Never commit KAPSO_API_KEY or webhook secrets
- [ ] 7. For deep integrate/automate/observe → load gokapso skill
```

## Safety rules

1. Do not send WhatsApp messages without explicit user intent and a confirmed number.  
2. Do not log or commit API keys, webhook secrets, or setup tokens.  
3. Broadcasts need dedicated scopes (`mcp:broadcasts:*`) — inbox send ≠ broadcast.  
4. Prefer Docs MCP answers over memory for API shapes.  
5. Contact erasure / deletes require elevated scopes — confirm first.

## SDK pointers

- TypeScript: `@kapso/whatsapp-cloud-api`  
- Webhooks: verify signatures; see platform webhook docs  
- Customer onboarding: setup links (Project MCP `setup_links`)
