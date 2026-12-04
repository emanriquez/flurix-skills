# Troubleshooting catalog

Format for each entry: **Symptom** (exact error) · **Cause** · **Fix** (reproducible — a patch, config or command, never a manual edit in `node_modules`) · **Prevention**.

## Build

| Symptom | Cause | Fix |
|---------|-------|-----|
| `Could not find com.facebook.react:react-native-gradle-plugin` | Gradle plugin not included | `includeBuild('../node_modules/@react-native/gradle-plugin')` in `settings.gradle`; clean; reinstall |
| Release build works locally, fails in CI | Shell-profile-dependent scripts, missing SDK/NDK/CMake | Explicit `ANDROID_HOME`/`JAVA_HOME`; install SDK components in the pipeline |
| `INSTALL_FAILED_UPDATE_INCOMPATIBLE` | Device has a build signed with another key | Uninstall (`--reinstall`), data is lost |
| Google Sign-In `DEVELOPER_ERROR` (Android) | Release key SHA-1 not registered | Add SHA-1 in Google Cloud / Firebase |
| iOS build breaks after dependency bump | Pods out of sync | `cd ios && pod install` (with `bundle exec`), clean build folder |

## Native libraries

| Symptom | Cause | Fix |
|---------|-------|-----|
| `getNativeComponent is undefined` (maps) | Library code incompatible with RN version | `patch-package` / pnpm patch on the exact version; upgrade when upstream fixes it |
| Date picker native module compile error | Missing override for newer RN | Patch on the exact version |
| Camera / vision-camera crashes after RN upgrade | Native API change | Pin compatible versions; patch; test on device |
| BLE library issues on new Android | Permission model (Android 12+ `BLUETOOTH_SCAN/CONNECT`) | Request new permissions; patch if library lags |

## Metro / JS

| Symptom | Cause | Fix |
|---------|-------|-----|
| Stale code or env values | Metro cache / generated env not refreshed | `start --reset-cache`; restart Metro after `.env` changes |
| Workspace package not found | Metro not watching the monorepo | `watchFolders` + `nodeModulesPaths` in `metro.config.js` |
| Keyboard covers inputs / jumps | `KeyboardAvoidingView` behavior per platform, nested ScrollViews | `behavior={Platform.OS === 'ios' ? 'padding' : undefined}`, one ScrollView with `keyboardShouldPersistTaps="handled"`, stable keys, avoid re-mounting inputs on each keystroke |

## Diagnostics

```bash
node -v; npx react-native info
adb logcat '*:E' | grep -i reactnative
xcrun simctl spawn booted log stream --predicate 'process == "<App>"'
```

## Bug report template

Description · Steps to reproduce · Expected · Actual · Device/OS/app version/build · Logs · Screenshots.
