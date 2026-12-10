#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
AML_DIR="$ROOT/third_party/AndroidModLoader"
CLEO_DIR="$ROOT/third_party/GTA_CLEOMod"
AML_URL="https://github.com/RusJJ/AndroidModLoader.git"
CLEO_URL="https://github.com/AndroidModLoader/GTA_CLEOMod.git"
AML_COMMIT="dac7077426b16f7454f6a8a5304c5ebad5a2bd0b"
CLEO_COMMIT="1475c8e510e2c4953dfe2937fa45accc52ddfe69"
command -v git >/dev/null 2>&1 || { echo "Git is required." >&2; exit 1; }
for path in "$AML_DIR" "$CLEO_DIR"; do
  if [ -e "$path" ]; then echo "Refusing to overwrite source checkout: $path" >&2; exit 1; fi
done
mkdir -p "$ROOT/third_party"
git clone --no-checkout "$AML_URL" "$AML_DIR"
git -C "$AML_DIR" checkout --detach "$AML_COMMIT"
git -C "$AML_DIR" submodule update --init --recursive
test "$(git -C "$AML_DIR" rev-parse HEAD)" = "$AML_COMMIT"
git clone --no-checkout "$CLEO_URL" "$CLEO_DIR"
git -C "$CLEO_DIR" checkout --detach "$CLEO_COMMIT"
git -C "$CLEO_DIR" submodule update --init --recursive
test "$(git -C "$CLEO_DIR" rev-parse HEAD)" = "$CLEO_COMMIT"
echo "Fetched pinned AML and CLEO sources."
