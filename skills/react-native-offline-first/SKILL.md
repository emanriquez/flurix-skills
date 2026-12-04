---
name: react-native-offline-first
description: >-
  Make critical React Native actions survive bad or no connectivity: a
  persistent queue of pending requests, connection-stability rules
  (isConnected vs isInternetReachable), separate foreground/background
  timeouts, single-flight sync, react-native-background-fetch with headless
  tasks, idempotency keys and expiry so stale actions never replay, and UI for
  pending state. Use when building offline mode, retry queues, background sync,
  NetInfo handling, actions that must not be lost (open/close a gate, check-in,
  payments confirmation), or when the user mentions modo offline, sin
  conexión, cola de reintentos, sincronización pendiente, or background fetch.
license: MIT
metadata:
  author: flurix
  version: "0.1.0"
  last-reviewed: "2026-12-04"
---

# React Native offline-first

For actions a person takes **in a place with poor signal** (garages, basements, buildings, rural areas) that must still happen. Not a full offline database: a small, safe queue for the few actions that matter.

## When to use

- An action must not be lost when the request fails for connectivity (open/close a barrier, check-in/out, confirm attendance)
- Users report "I pressed it and nothing happened" in low-signal places
- Adding background sync, NetInfo handling or `react-native-background-fetch`

## Decide first: which actions may be queued

| Queue it | Do not queue it |
|----------|-----------------|
| Idempotent or safely repeatable with a key | Anything whose meaning changes with time without an expiry (e.g. "open the gate" an hour later) |
| The server can resolve conflicts (last-write / state machine) | Payments without a server-side idempotency key |
| The user expects eventual completion | Actions that need an immediate answer to continue the flow |

Every queued item needs: `id` (idempotency key), `type`, `params`, `createdAt`, `expiresAt`, `attempts`.

## Architecture

```
Screen action
  → try online (foreground timeout)
  → on connectivity failure: enqueue { id, type, params, createdAt, expiresAt }
  → show "pending" state to the user

Triggers that run the sync (single-flight):
  - NetInfo: transition to stable connection
  - AppState → 'active'
  - App start (if stable)
  - BackgroundFetch (+ headless task on Android) when in background

Sync:
  - check connection rule for the mode (foreground/background)
  - drop expired items (log them, tell the user)
  - get session token from secure storage; if none → keep queue, stop
  - send each item with the mode's timeout and its idempotency key
  - success → remove; failure → keep, attempts++ (cap + backoff)
  - persist remaining queue atomically
```

Code sketch: [references/implementation.md](references/implementation.md).

## Rules

1. **Connection rule per mode.** Foreground: `isConnected === true` **and** `isInternetReachable !== false` (unknown counts as maybe). Background: `isConnected === true` is enough — reachability probes often do not run there.
2. **Timeouts per mode.** e.g. foreground request 15 s; background request 10 s; whole background sync 20 s (the OS gives ~30 s).
3. **Single-flight.** One module-level flag (or a promise) so NetInfo, AppState and BackgroundFetch never run two syncs at once.
4. **Native HTTP in background.** JS `fetch` can hang when the app is backgrounded; use a native-backed client with its own timeout (e.g. `react-native-blob-util`) for background sends.
5. **Idempotency key on the server.** Replays after a timeout that actually succeeded must not double-apply.
6. **Expiry.** Physical or time-sensitive actions expire (minutes, not days). Never replay an expired "open" command.
7. **Attempts cap + backoff**, then surface to the user ("We couldn't open the gate — try again").
8. **Token in secure storage readable in background** if background sync is required; document the Keychain accessibility trade-off (see `react-native-security-best-practices`).
9. **Headless task on Android** (`registerHeadlessTask` in `index.js`) so sync runs even after the app was killed; always call `finish(taskId)` and honor the timeout callback.
10. **iOS reality:** Background App Refresh can be disabled by the user (status `1`) and runs at the OS's discretion — never promise timing.

## UX

- Optimistic state with a clear **Pending** badge on the item, not a spinner that never ends
- A small banner when offline; a toast when pending actions complete or expire
- A manual "retry now" entry point (the sync is idempotent, so it is safe)
- Telemetry: `Offline_Action_Queued`, `Offline_Action_Synced`, `Offline_Action_Expired` with `type` and latency (no personal data)

## From experience

- The first version kept failed items **forever** and retried "open" commands much later — expiry and idempotency keys are not optional for physical actions.
- `fetch` hanging in background made the OS kill the task; switching background sends to a native HTTP client with its own timeout fixed it.
- Treating `isInternetReachable === null` as offline in background meant sync never ran; the rule must differ by mode.
- Without a single-flight guard, the NetInfo listener and the AppState listener fired together on resume and sent duplicates.

## Anti-patterns

- Queueing everything "just in case"
- Unbounded retries without backoff or expiry
- Silent queue: the user never learns an action is pending or was dropped
- Storing the session token in plain AsyncStorage to make background sync work
- Two different sync entry points with their own locks
