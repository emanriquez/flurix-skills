# Microsoft 365 setup (vendor side)

Prerequisites: Entra tenant and Azure subscription, verified domain in Entra, Microsoft Partner ID (for Publisher Verification), privacy and terms URLs, a test tenant with Teams (Microsoft 365 developer program).

## 1. App registration — sign-in + calendar

- Account types: **multiple Entra ID tenants** (not personal accounts — reject consumer tenants in the API).
- Web redirect: `{API_PUBLIC_URL}/auth/microsoft/callback`; add `{API_PUBLIC_URL}/integrations/microsoft/consent/callback`. No implicit tokens. One registration with both environments' URIs, or one per environment.
- API permissions → Microsoft Graph → **Delegated**: `openid`, `profile`, `email`, `offline_access`, `User.Read`, `Calendars.ReadWrite`. **No application permissions.** Each customer consents for their tenant.
- Token configuration: optional claim `email` on the ID token.
- Client secret (≤24 months). Store `CLIENT_ID`, `CLIENT_SECRET` and **`CLIENT_SECRET_EXPIRES_AT`** (ISO date); warn 30 days before in the admin panel and worker logs.
- Branding: logo, home page, terms, privacy; publisher domain + Publisher Verification.
- Mobile: no own redirect; the API handles the callback and returns to the app scheme with a **one-minute, single-use ticket** — never tokens in the URL.

## 2. App registration — bot

- Single tenant (vendor tenant), no redirect URI, client secret.
- Store bot app id, password and tenant id.
- Single-tenant bots can still message users in other tenants once each customer installs the Teams app.

## 3. Azure Bot resource

- Standard plan (Teams channel is free), type Single Tenant, use the existing bot registration.
- Messaging endpoint: `{API_PUBLIC_URL}/integrations/teams/messages`.
- Add the **Microsoft Teams** channel.
- API accepts only activities with a valid Bot Framework JWT, a Microsoft `serviceUrl`, and a tenant connected in the product.

## 4. Teams app package

- Personal-scope bot, a few commands (e.g. "my bookings", "today", "help"), color 192×192 and outline 32×32 icons.
- Generate the `.zip` from the admin panel (injecting bot id and API host) or with a build script.
- Later: publish to the Teams Store through Partner Center (recommended path for single-tenant bots used by other tenants).

## Customer admin (Microsoft)

1. A Global / Cloud Application / Privileged Role admin clicks "Connect Microsoft 365" in the product and grants delegated consent; the product stores the customer `tenantId`.
2. Optional: Entra › Enterprise applications › "Assignment required" to limit to a group; Conditional Access applies normally.
3. Teams admin center: upload the custom app package (permission policies must allow custom apps) and add it via setup policy as installed for everyone/groups so the bot can write first (can take hours).
4. Enable invites/notifications in the product.
5. Each person links their Microsoft account or uses "Sign in with Microsoft".
