# AntiFrida — integration details

Source: [emanriquez/Android-AntiFrida](https://github.com/emanriquez/Android-AntiFrida)

## Repo layout

```text
Android-AntiFrida/
├── app/            # sample consumer
└── antifrida/      # reusable library
    ├── build.gradle
    ├── consumer-rules.pro
    └── src/main/
        ├── java/com/antifrida/
        │   ├── AntiFrida.java
        │   └── Threat.java
        └── c/      # JNI + arch/*/syscall_arch.h
```

## Option B — native sources only

Copy `antifrida/src/main/c` and wire:

```groovy
externalNativeBuild {
    cmake {
        path "src/main/c/CMakeLists.txt"
    }
}
```

You must implement the JNI bridge yourself (see `Java_com_antifrida_AntiFrida_nativeStart` in the module). Keep `c/arch/` for all ABIs you ship.

## ProGuard / R8

`consumer-rules.pro` ships with the module and applies automatically when the app enables `minifyEnabled true`. No extra keep rules required for the public API in normal use.

## O-LLVM (optional)

Off by default. In `antifrida/build.gradle`:

```groovy
externalNativeBuild {
    cmake {
        arguments "-DUSE_OLLVM=ON", "-DOLLVM_PATH=/path/to/ollvm/bin"
    }
}
```

## Troubleshooting

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| `CMake ... not found` | CMake missing | SDK Manager → SDK Tools → CMake |
| Include errors under `arch/` | Incomplete `c/` copy | Copy full `c/` including `arch/` |
| `UnsatisfiedLinkError: antifrida` | ABI not built | Add ABI to `abiFilters` in module `build.gradle` |
| Empty Logcat | Wrong filter | `adb logcat -s AntiFrida` |
| No callback | Missing Application / no `start()` | Check `android:name` and `onCreate` |

## Sample build

```bash
./gradlew :app:assembleDebug   # JDK 17 + Android SDK
```
