# Operations

## Secrets layout

| Group | Holds |
|-------|-------|
| API | Provider client ids/secrets, sealing **public** key + `kid`, link HMAC secret, Chat project number |
| Integrations worker | Provider client ids/secrets, sealing **private** key + `kid` (+ previous during rotation), Chat service-account key, bot credentials |

Generate keys locally (never on a shared server), one set per environment, copy each value straight to the secret store, delete the files:

```bash
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -out seal-k1.pem
openssl pkey -in seal-k1.pem -pubout -out seal-k1.pub.pem
base64 -i seal-k1.pem | tr -d '\n' | pbcopy        # → private key (worker group only)
base64 -i seal-k1.pub.pem | tr -d '\n' | pbcopy    # → public key (both groups)
openssl rand -base64 48 | pbcopy                   # → link HMAC secret (API group)
rm seal-k1.pem seal-k1.pub.pem
```

A helper script that copies each value to the clipboard one by one, prints nothing and leaves no files is worth writing.

## Rotation

| Credential | Regenerate | After |
|------------|-----------|-------|
| Google client secret | Add new secret, deploy, then delete old | Stored tokens keep working |
| Chat service-account key | New JSON key → base64, delete old in console | Deploy |
| Microsoft client secret | New secret + new expiry date, deploy before the old expires | — |
| Bot password | New secret | Deploy |
| Link HMAC secret | `openssl rand -base64 48` | Links in already-sent emails stop working |
| Sealing key pair | See below | Re-seal |

**Sealing key rotation (k1 → k2):**

1. Worker group: new private key as current with `kid=k2`; old as `PREVIOUS_PRIVATE_KEY` with `PREVIOUS_KID=k1`.
2. API group: new public key, `kid=k2`. Deploy.
3. In the worker: run the re-seal job in count-only mode, then `--apply`.
4. When pending = 0, remove the `PREVIOUS_*` variables and deploy.

Losing the private key without rotating means every person must link again.

## Disconnect a tenant

- Stop the tenant's jobs, delete all people's tokens (revoke at Google), delete stored Chat spaces / Teams conversations / message references.
- Microsoft has no API to revoke one delegated refresh token without signing the person out everywhere: delete it; the customer admin removes the enterprise app to cut access fully.

## Local development

- Same variable names as the secret store in a git-ignored `.env`; **restart the API** after changes (env read at startup).
- Mobile: regenerate the build-time env file (restart Metro) after changing the client id.
- Works locally: linking, creating events with Meet/Teams, email RSVP. **Does not:** Chat and Teams bots (need public HTTPS) — test in dev.

## Test checklist

1. Choose provider and allowed domain for a test tenant; save.
2. Link a person on web and mobile.
3. Book a room with guests and video: event in organizer calendar, guests invited.
4. RSVP from email, web and chat: booking status updates.
5. Join the meeting as organizer inside the check-in window: auto check-in recorded.
6. Repeat with Microsoft: tenant consent, Teams package, link, book, reply from Teams, ask the bot in natural language.
7. Disconnect the tenant: tokens gone, integration log shows it.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| Panel shows provider "not configured" | API does not see client id/secret | Restart locally; check secret group in envs |
| Linking fails: "missing public key" | Public sealing key absent in API (prod) | Add and deploy |
| Linked, but no events/messages | Worker not consuming | Worker logs; worker secret group; keys |
| Mobile cannot link Google | App and API use different OAuth clients | One client id; rebuild |
| Android `DEVELOPER_ERROR` | Release key SHA-1 not registered | Add SHA-1 in Google Cloud/Firebase |
| "Use your work account" | Personal Microsoft account | Use a Microsoft 365 work account |
| "Not in the connected organization" | Account from another tenant | Connect the right tenant / use matching account |
| Consent blocked at customer | Unverified publisher or tenant policy | Publisher Verification; admin approval |
| Bot silent | Wrong endpoint URL, wrong project number, or testing locally | Check URLs and audience; test in dev |
