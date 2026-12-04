# RN security — control catalog (generic)

Map themes to typical locations in a React Native tree. Paths are **examples**, not a required layout.

| Theme | Typical places |
|-------|----------------|
| Block policy | Root `App` entry, compliance context/provider |
| Block UI | Dedicated security-block screen (no continue) |
| JS RASP / device checks | Compliance module + third-party device integrity lib |
| Native Anti-Frida | `android/` native module + `Application` `onCreate` |
| Release-only heuristic | `android/app/...` Kotlin/Java, gated `!BuildConfig.DEBUG` |
| HTTP gateway | Single API util/service |
| Secure storage | Keychain wrapper module |
| Auth/session API | Auth service |
| Biometrics | Sign-in / unlock screens |
| Network security XML | `res/xml/` (often unused until wired in manifest) |
| Pinning (if any) | OkHttp / native pinning factory — keep **Preparado** until rotation ready |
| ATS | iOS `Info.plist` |
| Manifest / permissions | `AndroidManifest.xml`, `Info.plist` |
| ProGuard / signing | `android/app/build.gradle`, `proguard-rules.pro` |
| Crash/telemetry | Sentry (or similar) init + `beforeSend` filters |
| Push | Notification SDK + extensions as needed |

## Suggested section order for an app-owned security.md

1. Maturity legend  
2. Device compliance  
3. Native anti-tamper  
4. Network / TLS / deep links  
5. Auth & storage  
6. Release hardening  
7. Permissions  
8. Observability  
9. File map  
10. Explicit non-coverage  

Omit secrets, certificate pins, and keystore passwords from that file.
