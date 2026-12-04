---
name: app-store-compliance
description: >-
  Prepare iOS App Store and Google Play submissions: rejection patterns, privacy
  manifests, Data safety, demo accounts, and pre-submit guards. Use when the user
  mentions App Store review, Play Console rejection, privacy nutrition labels,
  pre-submission checklist, or shipping a React Native / native mobile app.
  Prefer the upstream mjmirza/app-store-compliance skill + guard scripts; this
  hub wires when to use them alongside react-native-security-best-practices.
license: NOASSERTION
metadata:
  upstream: https://github.com/mjmirza/app-store-compliance
---

# App Store / Play compliance (hub)

Hub for **[mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance)** — playbook + pre-submission guard that catches common Apple/Google rejection causes before review.

Does **not** guarantee approval. Complements Flurix `react-native-security-best-practices` (runtime hardening ≠ store policy).

## Install upstream (required for the real skill + guard)

```bash
npx skills add mjmirza/app-store-compliance@app-store-compliance

# Guard / playbook clone (scan your app tree)
git clone https://github.com/mjmirza/app-store-compliance ~/repositories/app-store-compliance
bash ~/repositories/app-store-compliance/agent-os/hooks/app-store-compliance-guard.sh "/path/to/your/app"
```

Website: [mjmirza.github.io/app-store-compliance](https://mjmirza.github.io/app-store-compliance/)

## When to use

- About to submit to App Store Connect or Play Console  
- Already rejected — map the email to a known pattern + fix  
- Privacy manifest / Data safety vs actual SDKs  
- Demo account + live backend readiness  

## Agent workflow

```
Store compliance progress:
- [ ] 1. Install/update upstream skill + playbook (git pull if STALE)
- [ ] 2. Run guard against the app root (Xcode / Android / Expo)
- [ ] 3. Fix CRITICAL findings first
- [ ] 4. Walk PRE-SUBMISSION-CHECKLIST (account + listing + privacy)
- [ ] 5. Cross-check runtime security (Flurix react-native-security-best-practices)
- [ ] 6. Record readiness notes; do not claim “will be approved”
```

## Verdict meanings (guard)

| Output | Meaning |
|--------|---------|
| `BLOCKED.` | Critical rejection risk — fix then re-scan |
| `CLEAR.` | No critical code risk; human checks still required |
| `Rule pack STALE.` | Pull playbook; rules > ~60 days old |
| `NOT CHECKED.` | Wrong folder / no iOS-Android project found |

## Agent rules

1. Prefer upstream docs and guard over inventing guideline numbers.  
2. Never invent Apple/Google policy cites.  
3. Expo without native folders: still check config; suggest `prebuild` for native coverage.  
4. Pair with `android-antifrida` / RN security for runtime — store review is separate.  
5. Do not help evade review with deceptive listings or hidden behavior.
