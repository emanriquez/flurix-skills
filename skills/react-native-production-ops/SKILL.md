---
name: react-native-production-ops
description: >-
  Operate a React Native app in production: per-country / per-environment
  builds (bundle id, API, env), Android release signing kept out of git,
  versionCode discipline, release scripts that build for the connected
  device's ABI and install over USB or wireless adb, APK vs AAB, patching
  dependencies reproducibly (patch-package / pnpm patchedDependencies) instead
  of editing node_modules or forking whole libraries, monorepo Metro setup, CI
  for AAB, and a troubleshooting catalog. Use when preparing a release,
  setting up flavors or white-label builds, fixing Gradle/Metro/native build
  errors, signing issues, or when the user mentions release Android, firmar
  APK, AAB Play Store, versionCode, adb inalámbrico, patch-package, or builds
  por país.
license: MIT
metadata:
  author: flurix
  version: "0.1.0"
  last-reviewed: "2026-12-04"
---

# React Native production ops

The unglamorous part of shipping RN apps: builds that are reproducible on any machine and in CI, releases you can repeat, and known errors with known fixes. Security of the binary itself lives in `react-native-security-best-practices`.

## Build variants (environments, countries, white label)

| Concern | Rule |
|---------|------|
| Config per variant | One `config.<variant>.ts` with non-secret values (API URL, bundle id, feature flags, locale); select at build time |
| Secrets | Never in `.env.<variant>` tracked in git; keep `.env.example`, inject in CI, generate a git-ignored typed file at bundle time |
| Identity | Distinct `applicationId` / bundle id per country or brand; Android `productFlavors`, iOS schemes/targets |
| API target | Release builds point to an **explicit** production URL per variant and accept only `https`; a release silently pointing to dev is a bug |
| Local override | A git-ignored `apps/mobile/.env` may override the API for debug; restart Metro to regenerate |

## Android release

- Release keystore and `keystore.properties` **outside git** (template `keystore.properties.example`); **back both up** — without them you cannot update the app on Play.
- Register the release key **SHA-1** wherever Google Sign-In / Firebase needs it.
- Bump `versionCode` before every store upload; name artifacts `<app>-<versionName>-<versionCode>.apk|aab`.
- A release script beats a README of commands. Useful flags: `--device <id>`, `--reinstall` (signature mismatch with a debug build), `--all-abis` (universal APK to share), `--aab` (store bundle), `--no-install`.
- Build only the connected device's ABI for speed (`adb shell getprop ro.product.cpu.abi` → `-PreactNativeArchitectures=<abi>`).
- Detect "installed app signed with another key" and tell the user to `--reinstall` (it wipes app data).
- Wireless adb: `adb pair <ip>:<pair-port> <code>` once, then `adb connect <ip>:<port>`.

Script outline: [references/release-script.md](references/release-script.md).

## Dependencies and native patches

1. **Never edit `node_modules` by hand** as a documented fix — it is lost on the next install and differs per machine.
2. Use `patch-package` (`postinstall`) or **pnpm `patchedDependencies`** with exact versions; commit the patch, explain it in one line at the top.
3. Copy a whole library into the repo only when it is abandoned **and** you will own it; strip its example apps (and their keystores), record upstream + commit, and plan removal.
4. Pin versions of native-heavy deps (maps, camera, BLE, date pickers) and upgrade them one at a time with a device test.
5. pnpm 11: `allowBuilds` to approve/deny install scripts explicitly (deny funding banners, allow native builders); `allowUnusedPatches` when backend deploys skip mobile deps.

## Monorepo

- Metro must resolve workspace packages (e.g. a shared `contracts` package): configure `watchFolders` and `resolver.nodeModulesPaths` in `metro.config.js`.
- Mobile-only patches do not apply to backend deploy installs; that is expected.

## CI

- Pipeline installs JDK + Android SDK, restores caches, runs `./gradlew bundleRelease` with signing from secure files/variables, publishes the AAB as an artifact.
- A separate "check" pipeline can regenerate docs and a dependency/SAST report and push them to a wiki (see `agent-ready-docs`).
- Scripts must not depend on a developer's shell profile (`source ~/.zprofile`); set `ANDROID_HOME`/`JAVA_HOME` explicitly or fail with a clear message.

## Troubleshooting

Catalog with symptom → cause → fix: [references/troubleshooting.md](references/troubleshooting.md). Keep one in each app repo and update it whenever a fix takes more than an hour.

## From experience

- The same team ran two apps: one with a release script (device ABI, signature check, artifact naming) and one with ad-hoc `package.json` one-liners tied to a shell profile. The script version was the one people could actually release from.
- Troubleshooting docs that said "open `node_modules/...` and delete this line" kept coming back after every install; the fix was already in `patches/` but the docs were never updated.
- Per-country `.env` files ended up tracked; a typed config per variant plus CI-injected secrets avoids it.
- A release build temporarily pointing to the dev API made it to testers; make the release URL explicit and visible in an "About" screen.
- Disabling font scaling globally (`allowFontScaling = false`) hid layout bugs but broke accessibility; fix layouts instead.
