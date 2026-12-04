# Google Workspace setup (vendor side)

Prerequisites: Google Cloud project, verified domain (Search Console), public privacy and terms URLs, a Workspace test account.

## 1. APIs

Enable: Google Calendar API, Google Meet REST API, Google Chat API, **Google Workspace Marketplace SDK** (not the "Marketplace API").

## 2. OAuth consent screen

- Type External; app name, logo, support email, authorized domains, privacy, terms.
- Scopes: `openid`, `email`, `profile`, `https://www.googleapis.com/auth/calendar.events.owned`, `https://www.googleapis.com/auth/meetings.space.readonly`.
- Until verified: add test users (max 100).

## 3. One Web OAuth client for everything

- Redirect URIs: `{API_PUBLIC_URL}/auth/google/callback` per environment (+ localhost).
- JavaScript origins: admin and web apps per environment. Web links with Google Identity Services popup; the API exchanges the code with `redirect_uri=postmessage`.
- Mobile uses the **same client id** to request a `serverAuthCode` with the scopes the API returns. Different clients → Google rejects the exchange.
- Android Google Sign-In also needs the **SHA-1 of the release signing key** registered, or it fails with `DEVELOPER_ERROR`.

## 4. Chat bot service account

- Create a service account with **no project roles and no domain-wide delegation**.
- Create a JSON key **outside the repo**, base64 it straight to the clipboard, delete the file. Store only in the integrations worker's secret group.
- Ignore patterns as a safety net: `integrations/*.json`, `*-sa.json`.

## 5. Chat app configuration

- Name, square HTTPS avatar, description.
- **Do not** build it as a Workspace add-on (different token audience).
- Interactive features on; 1:1 messages are enough (no spaces, no App Home needed for a notifier bot).
- HTTP endpoint: `{API_PUBLIC_URL}/integrations/google-chat/events`. One project's Chat config points to **one** environment at a time.
- Authentication audience: **project number** (the long number, not the project id) → env var; the API verifies issuer `chat@system.gserviceaccount.com` and that audience.
- Visibility: test people/groups first; Marketplace controls it after publishing.
- Log errors to Cloud Logging.

## 6. Marketplace SDK

- Visibility: Private (only the owner org, for testing) → **Public** (can be unlisted) for customers.
- Installation: Individual + Admin install.
- Integrations: only "Google Chat app".
- OAuth scopes: same as the consent screen (full URLs for the sensitive ones).
- Developer info: trader status (legal name, address), site, contact email (review notices go there).
- Store listing: short (≤200 chars) and long description, category, pricing, icons 128×128 and 32×32, banner 220×140, screenshots 1280×800.
- Submit for review. After approval, confirm **App status = Live** in the Chat API config (a Disabled app shows in the listing but does not work).

## Customer admin (Google)

Done once by a Workspace admin; changes can take up to 24 h:

1. Mark the app as **trusted** in Security › API controls (avoids linking blocks).
2. Allow Chat apps at the **top-level org unit** (Chat API needs it).
3. Admin-install the app from Marketplace for everyone (or groups).
4. Keep Meet on for people who book rooms.
5. In the product: choose Google, set allowed domains, enable invites/Chat/Meet check-in — **before** people link accounts.
6. Each person links their Google account (the Marketplace install does not replace the personal link).
