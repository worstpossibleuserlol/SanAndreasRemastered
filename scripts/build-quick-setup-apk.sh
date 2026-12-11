#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
command -v gradle >/dev/null 2>&1 || {
  echo "Gradle 8.9+ is required. Install Gradle, then run this script again." >&2
  exit 1
}

gradle -p "$ROOT/android-app" --no-daemon clean assembleDebug
APK="$ROOT/android-app/app/build/outputs/apk/debug/app-debug.apk"

if [ ! -s "$APK" ]; then
  echo "Gradle finished but the expected APK is missing: $APK" >&2
  exit 1
fi

echo "Quick Setup APK built: $APK"
echo "This APK hands off to Morphe Manager; it does not patch GTA SA by itself."
