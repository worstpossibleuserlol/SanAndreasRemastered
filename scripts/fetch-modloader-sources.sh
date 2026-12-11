#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$ROOT/third_party/gtasa-de-morphe-patches"
URL="https://github.com/RAZORRZR0/gtasa-de-morphe-patches.git"
COMMIT="daaf81031bf56528ffdf2f128776efbb6ef6c8ce"

command -v git >/dev/null 2>&1 || { echo "Git is required." >&2; exit 1; }
if [ -e "$DEST" ]; then
  echo "Refusing to overwrite existing checkout: $DEST" >&2
  exit 1
fi
mkdir -p "$ROOT/third_party"
git clone --no-checkout "$URL" "$DEST"
git -C "$DEST" checkout --detach "$COMMIT"
test "$(git -C "$DEST" rev-parse HEAD)" = "$COMMIT"

README="$DEST/README.md"
test -f "$README"
grep -q '2.11.311' "$README"
grep -q 'GTA: SA (classic)' "$README"
grep -q 'Add CLEO script support' "$README"
echo "Verified pinned Morphe patch source for classic GTA SA 2.11.311 ARM64."
