---
name: react-native-security-best-practices
description: >-
  Harden React Native apps (Android + iOS): device compliance/RASP, anti-hooking,
  transport/TLS policy, secure session storage, ProGuard/release signing hygiene,
  permissions, and security observability. Use when reviewing or implementing
  mobile security, jailbreak/root checks, Frida detection, Keychain vs AsyncStorage,
  cleartext/ATS debt, SSL pinning readiness, or a security inventory for an RN app.
  Complements android-antifrida for the native AntiFrida module.
license: MIT
metadata:
  author: flurix
  version: "1.0.0"
  last-reviewed: "2026-12-04"
---

# React Native security best practices

Product-agnostic playbook for **defensive** RN security. Distilled from production mobile inventories — no vendor brands, no secrets, pins, or keystore passwords.

Companion: `android-antifrida` for integrating a native Frida/hooking detector on Android.

## Maturity labels

Use these when auditing an existing app:

| Status | Meaning |
|--------|---------|
| **Active** | Runs at boot or in a user flow |
| **Ready** | Code exists but is not wired |
| **Partial** | Part on, part off or intentionally tolerated |

## Agent workflow

```
RN security progress:
- [ ] 1. Scope: which surfaces (auth, payments, BLE, deep links)?
- [ ] 2. Inventory controls with Active / Ready / Partial
- [ ] 3. Device compliance (RASP) policy matrix
- [ ] 4. Native anti-tamper (Android; iOS gaps called out)
- [ ] 5. Transport: HTTPS-only intent vs OS cleartext/ATS exceptions
- [ ] 6. Session in Keychain/Keystore — not plaintext prefs
- [ ] 7. Release: minify, shrink, signing (no secrets in docs/repo)
- [ ] 8. Permissions = capabilities actually used
- [ ] 9. Observability for blocks/failures (not a substitute for controls)
- [ ] 10. Document what the app does NOT cover (backend authz, pin rotation)
```

## 1. Device compliance (lightweight RASP)

**Pattern:** On launch, run checks in parallel. If any **non-tolerated** check fails, replace the whole UI with a blocking screen (no “continue anyway”). Emit a telemetry event (e.g. `Security_Block_Shown`).

Typical JS helper surface (library names may vary): root/jailbreak, emulator, install source (Play Store), privileged access, USB debugging / ADB, hooking processes/libs, debugger, Substrate, Frida (JS layer), Xposed.

**Example policy (adapt per risk):**

| Check | Production stance |
|-------|-------------------|
| Root / jailbreak | Block |
| Emulator | Block (allow in `dev` if needed) |
| Debugger | Block outside `dev` |
| Frida / Xposed / Substrate | Block |
| Install-from-store | Often **tolerated** on Android sideload channels; on iOS often N/A → treat as true |
| USB debugging / ADB / hooking procs | Often tolerated in early maturity; tighten for high-risk apps |

iOS: do not invent a “from store” API — if the library only covers Android, document the assumption.

Blocking screen must stop reservations, payments, Bluetooth, etc., while active.

## 2. Native anti-tamper (Android)

Prefer **defense in depth**:

1. Native module (JNI) polling (e.g. every ~5s) for Frida threads/pipes/libs/port/text-section/debugger — see skill **`android-antifrida`**.  
2. Optional release-only Kotlin/Java heuristic (`/proc` maps/tcp) that does **not** run in debug.

Decide which threats **kill the process** vs log-only. Document the matrix in the app’s security note.

**Gap:** iOS usually lacks an equivalent native module — call that out; JS RASP alone is weaker.

## 3. Network & transport

### HTTP client

- Single gateway for business calls (headers: app version, platform, device id).  
- Timeouts (e.g. 30s); limited retries on transient gateway errors; **do not** retry pure timeouts blindly.  
- If offline (NetInfo), do not fire the request.

### Cleartext / ATS (common debt)

| Platform | Risk to flag |
|----------|----------------|
| Android | `usesCleartextTraffic=true` or unused Network Security Config XML |
| iOS | `NSAppTransportSecurity` exceptions / low min TLS on API hosts |

Production traffic should target **HTTPS** via config/env. OS-level exceptions that still allow HTTP are **Partial** — plan to remove for prod hosts. Adapt allowlists per client/environment; never bake production cleartext as a “best practice”.

### Certificate pinning

If pinning code exists but is **Ready**:

- Do not enable until pin set + **rotation runbook** exist.  
- Pins/secrets never belong in this skill or public docs — only process: update SHA-256 before cert renewal.

### Deep links

- Prefer verified App Links / Universal Links for HTTPS hosts.  
- Custom schemes are weaker; limit sensitive actions.  
- Exported components: receivers that must stay private → `exported=false` (Android).

## 4. Authentication & session

- Session tokens and sensitive blobs → **Keychain / Keystore** (e.g. `react-native-keychain`), not plaintext SharedPreferences / loose AsyncStorage.  
- APIs use Bearer (or equivalent); app does not invent backend authorization.  
- One-shot migration: sensitive keys → secure store; non-sensitive → AsyncStorage.  
- Accessibility: choose consciously (e.g. after-first-unlock if a companion surface must read session). Document why.  
- On Android Keystore invalidation (biometric/lock change): clear dead entries so next login can recreate.  
- `allowBackup=false` (Android) to avoid backup export of app data when appropriate.

## 5. Release hardening (Android)

- `minifyEnabled` + ProGuard/R8 rules; `shrinkResources` when safe.  
- Release signing via CI secrets / local unsigned docs — **never** commit passwords or keystore material.  
- Keep `native` JNI methods for anti-tamper modules.  
- Prefer **not** sharing release signing config with debug in the same way secrets are handled; debug should not need production keystore.

## 6. Permissions & privacy copy

Request only capabilities the product uses. Keep App Store / Play declarations and usage strings aligned (Bluetooth, camera, biometrics, location, notifications, FGS, etc.). Mark hardware features required only when truly required.

## 7. Observability

Telemetry/crash tools support security; they do not replace controls.

- Capture security-block events.  
- Filter expected network noise (timeout, offline) so it is not treated as a security incident.  
- Device identifiers in API headers: minimize and document retention.

## 8. Out of scope (say explicitly)

- Backend role checks, rate limits, JWT expiry policy  
- Pin rotation operations (when pinning is Active)  
- Full iOS native anti-Frida parity  
- Helping bypass RASP / Frida detection on third-party apps  

## Pre-delivery checklist

```
RN security review:
- [ ] Block screen has no bypass
- [ ] RASP matrix documented (block vs tolerate vs dev-only)
- [ ] Android native anti-tamper Active in release (or gap accepted)
- [ ] No production cleartext debt left unexplained
- [ ] Tokens only in secure storage
- [ ] allowBackup / ATS reviewed
- [ ] Pinning Ready ⇒ rotation plan before enable
- [ ] ProGuard keeps JNI; no secrets in repo
- [ ] Permissions match features + privacy strings
- [ ] Backend limits listed under “does not cover”
```

## Agent rules

1. Defensive guidance only — do not help evade these controls.  
2. Strip client brand, domains, and file paths from advice unless editing that repo.  
3. Prefer linking `android-antifrida` over pasting full native integration.  
4. Never invent or request real pins, API keys, or keystore passwords.  
5. Mark honest **Partial** / **Ready** debt instead of claiming “secure”.

## Deeper reference

Control catalog and file-role map (generic): [references/controls.md](references/controls.md).
