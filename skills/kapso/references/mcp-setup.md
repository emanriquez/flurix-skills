# Kapso MCP setup reference

Upstream: [Project MCP](https://docs.kapso.ai/docs/whatsapp/mcp) · [Build with AI](https://docs.kapso.ai/docs/build-with-ai)

## Two servers

| Server | URL | Purpose |
|--------|-----|---------|
| Docs MCP | `https://docs.kapso.ai/mcp` | Search/read Kapso documentation |
| Project MCP | `https://api.kapso.ai/mcp` | Operate a live Kapso project |

Docs MCP never replaces Project MCP for send/list/configure.

## Auth (Project MCP)

- **Browser**: URL only → sign in → pick project → grant scopes  
- **API key**: `Authorization: Bearer …` or `X-API-Key: …`  
- Env: `KAPSO_API_KEY` (project key from app.kapso.ai)

Start with **Read only**. Enable `mcp:messages:send` only when the user wants outbound.

## Common Project MCP tools

Grouped tools with `action` + `params` (names evolve — call `help` / `status` first):

- `status` — auth, project, counts, next steps  
- `whatsapp_numbers` — list / get / health / setup  
- `whatsapp_conversations` / `whatsapp_messages` — read & send  
- `setup_links` — customer WhatsApp onboarding URLs  
- `whatsapp_webhooks` — inbound event config  
- `search_docs` — docs from inside Project MCP  

On `insufficient_scope`, reconnect with the missing permission — do not invent a workaround.

## Cursor

Copy from repo root `.mcp.json.example` into Cursor MCP config, or merge servers into your user `mcp.json`.

## Claude Code / Codex

See snippets in the skill `SKILL.md` and Kapso docs CodeGroups.
