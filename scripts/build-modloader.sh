#!/usr/bin/env bash
set -eo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
AML_DIR="$ROOT/third_party/AndroidModLoader"
CLEO_DIR="$ROOT/third_party/GTA_CLEOMod"
NDK="$ANDROID_NDK"
if [ -z "$NDK" ] || [ ! -x "$NDK/ndk-build" ]; then
  echo "Set ANDROID_NDK to an installed Android NDK directory containing ndk-build." >&2
  exit 1
fi
for source in "$AML_DIR" "$CLEO_DIR"; do
  if [ ! -d "$source/.git" ]; then
    echo "Missing source checkout: $source" >&2
    echo "Run bash scripts/fetch-modloader-sources.sh first." >&2
    exit 1
  fi
done
AML_EXPECTED="dac7077426b16f7454f6a8a5304c5ebad5a2bd0b"
CLEO_EXPECTED="1475c8e510e2c4953dfe2937fa45accc52ddfe69"
test "$(git -C "$AML_DIR" rev-parse HEAD)" = "$AML_EXPECTED" || { echo "AML source pin mismatch." >&2; exit 1; }
test "$(git -C "$CLEO_DIR" rev-parse HEAD)" = "$CLEO_EXPECTED" || { echo "CLEO source pin mismatch." >&2; exit 1; }
NDK_BUILD="$NDK/ndk-build"
echo "[1/3] Build ARM patch dependency"
"$NDK_BUILD" NDK_PROJECT_PATH="$AML_DIR" APP_BUILD_SCRIPT="$AML_DIR/ARMPatch/armpatch_src/Android.mk" NDK_APPLICATION_MK="$AML_DIR/ARMPatch/armpatch_src/Application.mk" NDK_DEBUG=0 -j2
echo "[2/3] Build Android Mod Loader"
"$NDK_BUILD" NDK_PROJECT_PATH="$AML_DIR" APP_BUILD_SCRIPT="$AML_DIR/Android.mk" NDK_APPLICATION_MK="$AML_DIR/Application.mk" NDK_DEBUG=0 -j2
echo "[3/3] Build CLEO as an AML plugin"
"$NDK_BUILD" NDK_PROJECT_PATH="$CLEO_DIR" APP_BUILD_SCRIPT="$CLEO_DIR/Android.mk" NDK_APPLICATION_MK="$CLEO_DIR/Application.mk" NDK_DEBUG=0 -j2
echo "Build commands completed. Inspect generated libs/ directories before packaging."
echo "AML and CLEO have different ABI declarations; do not copy a library across ABI folders."
