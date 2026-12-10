#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CLEO_DIR="$ROOT/third_party/GTA_CLEOMod"
SOURCE="$CLEO_DIR/libs/armeabi-v7a/libCLEOMod.so"

if [ "$#" -ne 1 ]; then
  echo "Usage: bash scripts/stage-cleo-module.sh /path/to/Android/data/com.rockstargames.gtasa/mods" >&2
  exit 2
fi

TARGET_INPUT="$1"
if [ ! -d "$TARGET_INPUT" ]; then
  echo "Target must be an existing directory selected by the user." >&2
  exit 1
fi
TARGET="$(cd "$TARGET_INPUT" && pwd -P)"
case "/$TARGET/" in
  */Android/data/com.rockstargames.gtasa/mods/) ;;
  *)
    echo "Refusing unexpected target. Expected the classic GTA SA 2.0.0 AML mods directory." >&2
    exit 1
    ;;
esac

if [ ! -f "$SOURCE" ]; then
  echo "CLEO module build output not found: $SOURCE" >&2
  echo "Fetch sources and run scripts/build-modloader.sh first." >&2
  exit 1
fi

BACKUP_DIR="$(cd "$TARGET/.." && pwd -P)/.modloader-backups"
mkdir -p "$BACKUP_DIR"
if [ -f "$TARGET/libCLEOMod.so" ]; then
  STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
  cp -p "$TARGET/libCLEOMod.so" "$BACKUP_DIR/libCLEOMod.so.$STAMP.bak"
fi

TMP="$TARGET/.libCLEOMod.so.tmp"
cp "$SOURCE" "$TMP"
mv -f "$TMP" "$TARGET/libCLEOMod.so"
cmp -s "$SOURCE" "$TARGET/libCLEOMod.so"

echo "CLEO module staged successfully."
echo "This only copies the AML plugin. AML itself must already be loaded by the game."
