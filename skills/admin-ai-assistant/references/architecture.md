# Architecture

```
Admin UI (side panel)
  → POST /ai/chat   { message, history, path, tenantId? }   (same auth/encryption as the rest of the API)
  → AI service (separate app or module)
      resolveTenant(actor, tenantId)        // 403 if a tenant admin asks for another tenant
      tier = pickModelTier(message, history)
      model(tools, systemPrompt(actor, tenant, path))
      loop ≤ N rounds: run tool calls → feed results back
  → Tools → core API with the user's access token (+ internal service token if split)
  → { reply, tier, toolsUsed[], pendingAction? }
```

Run it as a separate service when you want independent scaling/keys; it talks to the core API over HTTP, never to the DB.

## Tenant resolution

```ts
function resolveTenant(actor: Actor, requested?: string): string {
  if (actor.role === 'tenant_admin') {
    if (!actor.tenant?.id) throw new Forbidden('No active tenant');
    if (requested && requested !== actor.tenant.id) throw new Forbidden('Only your tenant');
    return actor.tenant.id;
  }
  if (requested) return requested;           // platform admin must open a tenant first
  throw new BadRequest('Open a tenant so the assistant has context');
}
```

## Tool loop (provider-agnostic sketch)

```ts
const MAX_ROUNDS = 4;
let result = await model.generate({ contents });
for (let round = 0; round < MAX_ROUNDS; round++) {
  const calls = result.functionCalls();
  if (!calls.length) break;
  const outputs = [];
  for (const call of calls) {
    toolsUsed.push(call.name);
    outputs.push({ name: call.name, response: await runTool(actor, accessToken, tenantId, call) });
  }
  contents.push(result.modelTurn(), toolResultsTurn(outputs));
  result = await model.generate({ contents });
}
const reply = result.text()?.trim();
if (!reply) throw new AppError(502, 'The assistant could not answer. Try again.');
```

## Tools

- **Read tools** (phase 1): `explain_feature(topic)`, `get_tenant`, `search_members(query, role, page)`, `get_summary`, `get_settings`, domain-specific status/board reads.
- Each tool maps args → one API call with the user's token, then **projects** the response to the few fields needed.
- Tool errors return `{ error: '<generic message>' }` to the model, details to logs.

### Writes (phase 2)

The tool does **not** call the write endpoint. It returns a `pendingAction`:

```json
{ "pendingAction": { "type": "invite_member", "summary": "Invite ana@example.com as collaborator", "payload": { "...": "..." } } }
```

The UI renders Confirm/Cancel; on Confirm the **frontend** calls the normal write endpoint (same validation, audit, permissions). The assistant is told the outcome in the next turn.

## System prompt skeleton

```
You are the assistant of <product> for administrators.
Always answer in <language>, clear and brief.
Use tools when you need real data. Do not invent numbers or people.
<Phase rule: "Do not execute changes; this version only explains and reads." | "Propose changes; the user confirms.">
The product guide below lists the features that exist. If it is there, explain it.
Never ask for or show secrets (API keys, passwords, tokens).
User role: <role>. Active tenant: <id>. Current route: <path>.
Screen context: <label>. Focus: <focus>.
- <tip 1>
- <tip 2>
Tool hints: for counts of <X> call <tool> first; for people call <tool>.
Product guide:
<curated manual>
```

## Guardrails checklist

- [ ] Tenant resolved server-side before calling the model
- [ ] Tools use the caller's token; no service account with broader scope
- [ ] Output projection per tool
- [ ] Loop cap and timeout
- [ ] Rate limit per user + tenant; usage/credits counter if billed
- [ ] Writes only via pendingAction + Confirm
- [ ] Audit: log prompt metadata (not full PII), tools used, tier, outcome
- [ ] Feature flag per phase; assistant hidden when the API key is missing (503 with a clear message)
