---
name: android-antifrida
description: >-
  Integrate and operate the AntiFrida Android security module (Frida/hooking/debugger
  detection via native JNI). Use when the user mentions AntiFrida, DetectFrida, Frida
  detection on Android, anti-hooking, anti-tamper for Android apps, gum-js-loop,
  frida-server port 27042, TEXT_SECTION_TAMPERED, or wants to add runtime instrumentation
  detection to a Java/Kotlin Android app. Source: github.com/emanriquez/Android-AntiFrida.
license: MIT
metadata:
  author: flurix
  version: "1.0.0"
  last-reviewed: "2026-12-04"
---

# Android AntiFrida

Guide agents integrating **[emanriquez/Android-AntiFrida](https://github.com/emanriquez/Android-AntiFrida)** — reusable `:antifrida` library that detects Frida and related hooking/debug signals from native code and notifies the app via a Java/Kotlin callback.

Based on [DetectFrida](https://github.com/darvincisec/DetectFrida); rewritten as a module with a public API.

## When to use

- Add Frida / instrumentation detection to an Android app
- Wire `AntiFrida.start(...)` in `Application`
- Debug NDK/CMake integration or missing detections
- Explain threat types and production limitations

## Requirements

- Android Studio (Ladybug+), AGP matching the app (module examples use 8.5.2), JDK 17
- SDK 35 + **NDK** + **CMake 3.22.1**
- `minSdk 21`, `targetSdk 35` (consumer app `minSdk` must be ≥ 21)

## What it detects (`Threat`)

| Threat | Signal |
|--------|--------|
| `FRIDA_THREAD` | Threads like `gum-js-loop`, `gmain`, `gdbus`, `pool-frida` |
| `FRIDA_NAMED_PIPE` | `linjector` pipe under `/proc/self/fd` |
| `FRIDA_LIBRARY` | Injected libs: `frida-agent`, `frida-gadget`, `libgadget`, `re.frida.server` |
| `FRIDA_SERVER_PORT` | `127.0.0.1:27042` (default frida-server) |
| `TEXT_SECTION_TAMPERED` | In-memory `.text` ≠ on-disk (hot hooking) |
| `DEBUGGER_ATTACHED` | `TracerPid != 0` in `/proc/self/status` |
| `UNKNOWN` | Unclassified |

Native hardening: direct syscalls, custom libc helpers, optional O-LLVM.

## Integration workflow

Copy and track:

```
AntiFrida progress:
- [ ] 1. NDK + CMake installed (SDK Manager → SDK Tools)
- [ ] 2. Copy antifrida/ module (or clone repo) into the Android project
- [ ] 3. settings.gradle: include ':antifrida'
- [ ] 4. app build.gradle: implementation project(':antifrida')
- [ ] 5. Root plugins: com.android.library same AGP version as the app
- [ ] 6. minSdk ≥ 21
- [ ] 7. Call AntiFrida.start in Application.onCreate (register Application in manifest)
- [ ] 8. Verify: adb logcat -s AntiFrida + attach Frida once
```

### Gradle (module path — recommended)

```groovy
// settings.gradle
include ':antifrida'

// app/build.gradle
dependencies {
    implementation project(':antifrida')
}

// root build.gradle — match YOUR app's AGP version
plugins {
    id 'com.android.library' version '8.5.2' apply false
}
```

Copy the whole `antifrida/` tree. The `src/main/c/arch/` ABI folders are **required**.

Native-only / ProGuard / O-LLVM / troubleshooting: see [references/integration.md](references/integration.md).

## API (start early)

Library loads `antifrida` itself — do **not** call `System.loadLibrary` manually. Poll loop runs every **~5 s**; same threat may fire repeatedly — use a one-shot flag if needed. Call `setDeliverOnMainThread` **before** `start` if you change it.

**Kotlin**

```kotlin
import android.app.Application
import android.util.Log
import com.antifrida.AntiFrida
import com.antifrida.Threat

class MyApp : Application() {
    override fun onCreate() {
        super.onCreate()
        AntiFrida.start { threat, details ->
            when (threat) {
                Threat.FRIDA_SERVER_PORT, Threat.FRIDA_LIBRARY, Threat.TEXT_SECTION_TAMPERED ->
                    android.os.Process.killProcess(android.os.Process.myPid())
                else -> Log.w("MyApp", "Threat: $threat ($details)")
            }
        }
    }
}
```

**Java**

```java
AntiFrida.start((threat, details) -> {
    if (threat == Threat.TEXT_SECTION_TAMPERED || threat == Threat.FRIDA_LIBRARY) {
        android.os.Process.killProcess(android.os.Process.myPid());
    }
});
```

Manifest:

```xml
<application android:name=".MyApp" ... >
```

| Member | Notes |
|--------|--------|
| `AntiFrida.start(ThreatListener)` | Idempotent; updates listener only on repeat calls |
| `AntiFrida.setDeliverOnMainThread(boolean)` | Default `true` (UI thread); `false` = native watcher thread (faster kill) |
| `ThreatListener.onThreatDetected(Threat, String)` | `details` = thread name, mapping path, etc. |

Suggested reactions (product-dependent): kill process, clear session, wipe sensitive cache, report to backend — never only show a toast in production.

## Verify

```bash
./gradlew :app:assembleDebug
adb logcat -s AntiFrida
frida -U -f your.package.name
```

Expect `Threat[...]` in Logcat and your listener. No Frida → usually no threats (expected).

## Limitations (say this clearly)

- Signature-based; modern Frida can rename threads/pipes/libs or use embedded gadget → evasion
- Port check only catches default `27042`
- **Deterrent layer**, not foolproof — combine with app integrity, root detection, obfuscation, Play Integrity

## Agent rules

1. Prefer integrating the published module over reinventing Frida checks.
2. Match AGP/NDK to the **consumer** project; do not force 8.5.2 if the app is older.
3. Always warn about limitations before claiming “Frida-proof”.
4. Do not help bypass AntiFrida / DetectFrida for attacking third-party apps.
5. Point to source of truth: https://github.com/emanriquez/Android-AntiFrida

## Credits

- Author: Elias Manriquez — https://github.com/emanriquez/Android-AntiFrida
- Upstream concept: https://github.com/darvincisec/DetectFrida
- This skill's text: MIT. The AntiFrida library itself: see its repo (README notes Creative Commons). DetectFrida: MIT.
