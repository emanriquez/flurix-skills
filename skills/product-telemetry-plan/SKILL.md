---
name: product-telemetry-plan
description: >-
  Design what a web or mobile app should measure before instrumenting it: an
  event catalog by category (auth, navigation, core transaction, payments,
  devices, connectivity, errors, security), naming convention, required and
  forbidden properties (no PII), critical events with alerts, a single typed
  tracking hook, API call logging, and a plan-vs-code coverage check. Works
  with Application Insights, Sentry, PostHog, Amplitude, Firebase, etc. Use
  when the user mentions telemetry, analytics, tracking plan, eventos de
  telemetría, App Insights, instrumentación, KPIs from events, or wants to know
  what to track in an app.
license: MIT
metadata:
  author: flurix
  version: "0.1.0"
  last-reviewed: "2026-12-04"
---

# Product telemetry plan

A tracking plan is a **contract**: which events exist, what they mean, which properties they carry, and which ones wake someone up. Write it before scattering `trackEvent(...)` across screens.

## Workflow

```
Telemetry plan progress:
- [ ] 1. List the product's core loop (e.g. find → book → pay → use → rate)
- [ ] 2. Draft the catalog by category (template: references/catalog-template.md)
- [ ] 3. Mark critical events and define their alert/dashboard
- [ ] 4. Define common properties and the PII deny-list
- [ ] 5. Generate typed event constants + one tracking hook
- [ ] 6. Instrument the critical events first, then the rest
- [ ] 7. Coverage check: catalog vs code (script or grep), fix gaps
- [ ] 8. Dashboards + alerts live before calling it done
```

## Categories

| Category | Typical events |
|----------|----------------|
| Auth & user | `User_Login_Success`, `User_Login_Failed`, `User_Logout`, `User_Registered`, `User_Account_Deleted` |
| Navigation | `Screen_Viewed` (one event with `screenName`, not one event per screen) |
| Core transaction | `<Entity>_Created`, `_Created_Failed`, `_Edited`, `_Cancelled`, `_Completed`, `_Rated` |
| Discovery | `<Item>_Searched`, `_Selected`, `_Filtered`, `_Favorited` |
| Payments | `Payment_Method_Added`, `Payment_Started`, `Payment_Completed`, `Payment_Failed` |
| Devices / hardware | `QR_Scanned`, `BLE_Connected`, `BLE_Failed`, `Location_Permission_Granted/Denied` |
| Connectivity | `Offline_Entered`, `Offline_Action_Queued/Synced/Expired` |
| Errors | `Error_API` (endpoint group, status, code), exceptions via the crash tool |
| Security | `Security_Block_Shown` (which check), `Session_Revoked`, `App_Update_Forced` |
| App lifecycle | `App_Launched`, `App_Foreground`, `Push_Received`, `Push_Opened` |

## Naming and properties

- `Object_Action` in PascalCase with underscore, past tense (`Booking_Created`). One verb list for the whole app.
- **Common properties** added by the hook, not by each call: `platform`, `appVersion`, `build`, `env`, `country`/`tenant` (ids), `sessionId`, anonymous `userId`.
- **Event properties**: ids, enums, counts, durations, amounts as numbers with currency code.
- **Deny-list** (never send): names, emails, phones, national IDs, license plates, full card data (not even last 4 unless the vendor is PCI-scoped), exact coordinates (round or bucket), free text typed by users, tokens. Enforce in the hook with a scrubber.

## Implementation rules

1. **Typed constants**: `Events.BookingCreated` from one file generated from the catalog — no string literals in screens.
2. **One hook/service** (`useTelemetry`) wraps the vendor SDK: `track`, `screen`, `exception`; adds common properties; scrubs; no-ops when consent is missing.
3. **Consent first** where required (e.g. iOS ATT, GDPR): the SDK starts only after consent.
4. **API call logger** in the HTTP gateway: endpoint group, status, latency, retries — not bodies.
5. **Critical events have owners**, an alert threshold and a dashboard tile.
6. **Do not log expected noise** (timeouts while offline) as errors; tag it.

## Critical events (typical)

| Event | Why | Alert |
|-------|-----|-------|
| `Security_Block_Shown` | Possible tampering or false positives | Spike vs baseline |
| `User_Login_Success` / `_Failed` | Conversion and lockouts | Failure ratio |
| Core `<Entity>_Created` | Business health | Drop vs same hour last week |
| `Payment_Completed` / `_Failed` | Revenue | Failure ratio, provider error codes |
| `Error_API` | UX breakage | Rate per endpoint group |
| Crash-free sessions | Stability | Below target |

## From experience

- A good catalog document existed, but code covered only a fraction of it and the events used string literals in each screen. Generate constants from the catalog and **check coverage in CI**.
- The first catalog listed properties like names, plates, balances and exact map coordinates. Those are personal or sensitive; replace with ids, buckets and enums.
- "Next steps: alerts and dashboards" stayed pending for months — define them in the plan so instrumentation is not done until they exist.
- One `Screen_Viewed` event with a `screenName` property beat dozens of `Screen_X` events for funnels and maintenance.

Template: [references/catalog-template.md](references/catalog-template.md).
