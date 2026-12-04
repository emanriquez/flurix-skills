# Android release script (outline)

```bash
#!/usr/bin/env bash
# Build a release-signed Android app and install it on a connected phone.
#   ./scripts/android-release.sh                 APK for the phone's ABI + install + open
#   ./scripts/android-release.sh --device <id>   choose a device
#   ./scripts/android-release.sh --reinstall     uninstall first (debug build installed)
#   ./scripts/android-release.sh --all-abis      universal APK to share
#   ./scripts/android-release.sh --no-install    build only
#   ./scripts/android-release.sh --aab           Play Store bundle, build only
set -euo pipefail

ADB="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-$HOME/Library/Android/sdk}}/platform-tools/adb"
fail() { echo "✗ $*" >&2; exit 1; }
step() { echo "→ $*"; }

DEVICE="" REINSTALL=0 ALL_ABIS=0 INSTALL=1 AAB=0
while [ $# -gt 0 ]; do
  case "$1" in
    --device) DEVICE="${2:?--device needs an id}"; shift ;;
    --reinstall) REINSTALL=1 ;;
    --all-abis) ALL_ABIS=1 ;;
    --no-install) INSTALL=0 ;;
    --aab) AAB=1; INSTALL=0; ALL_ABIS=1 ;;
    -h|--help) sed -n '2,8p' "$0"; exit 0 ;;
    --) ;;
    *) fail "Unknown option $1" ;;
  esac; shift
done

# signing (outside git)
[ -f android/keystore.properties ] || fail "Missing android/keystore.properties (copy the .example)."

# device
if [ "$INSTALL" = 1 ] || [ "$ALL_ABIS" = 0 ]; then
  [ -x "$ADB" ] || fail "adb not found at $ADB (set ANDROID_HOME)."
  # pick the only device, or require --device when several
fi

ABI=""
[ "$ALL_ABIS" = 0 ] && [ -n "$DEVICE" ] && ABI="$("$ADB" -s "$DEVICE" shell getprop ro.product.cpu.abi | tr -d '\r')"
ARCH_ARG="-PreactNativeArchitectures=${ABI:-armeabi-v7a,arm64-v8a,x86,x86_64}"

cd android
if [ "$AAB" = 1 ]; then step "Building .aab"; ./gradlew bundleRelease "$ARCH_ARG"
else step "Building APK (${ABI:-all ABIs})"; ./gradlew assembleRelease "$ARCH_ARG"; fi

VERSION="$(sed -n 's/^ *versionName "\(.*\)"/\1/p' app/build.gradle | head -1)"
CODE="$(sed -n 's/^ *versionCode \([0-9]*\)/\1/p' app/build.gradle | head -1)"
# copy artifact to release/<app>-$VERSION-$CODE.(apk|aab)

# install: if adb reports INSTALL_FAILED_UPDATE_INCOMPATIBLE → tell the user to use --reinstall
```

## Checklist before a store upload

- [ ] `versionCode` bumped, `versionName` set
- [ ] Release API URL correct for the variant
- [ ] Signed with the release key (not debug)
- [ ] ProGuard/R8 on; mapping file kept for crash deobfuscation (upload to the crash tool)
- [ ] Source maps uploaded for JS crashes
- [ ] Permissions and privacy declarations match features
- [ ] Smoke test on a real device from the exact artifact
