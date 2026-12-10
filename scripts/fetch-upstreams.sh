#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if ! command -v git >/dev/null 2>&1; then
  echo "Git is required. Install Git and run this script again." >&2
  exit 1
fi

clone_at_commit() {
  local name="$1"
  local url="$2"
  local commit="$3"
  local destination="$4"

  if [[ -e "$destination" ]]; then
    echo "Refusing to overwrite existing path: $destination" >&2
    echo "Move that directory out of the way, then run the script again." >&2
    exit 1
  fi

  mkdir -p "$(dirname "$destination")"
  echo "Cloning $name..."
  git clone --no-checkout "$url" "$destination"
  git -C "$destination" checkout --detach "$commit"
}

clone_at_commit \
  "gta-reversed-android (MIT, archived research)" \
  "https://github.com/gta-android/gta-reversed-android.git" \
  "9a118fa1b4f58e345622b52a150eccf911c744e1" \
  "upstream/gta-reversed-android"

clone_at_commit \
  "SanAndreasUnity (MIT, Unity reference)" \
  "https://github.com/in0finite/SanAndreasUnity.git" \
  "f685c437f48721afc0787f27d22c85d96e8684c7" \
  "references/SanAndreasUnity"
git -C references/SanAndreasUnity submodule update --init --recursive

clone_at_commit \
  "gtasa-android-matching (GPL-3.0 isolated research)" \
  "https://github.com/Almamu/gtasa-android-matching.git" \
  "3522df1564fa94741cebb7b71bcb704e87d20e52" \
  "research/gtasa-android-matching"

echo
echo "Pinned upstream checkouts downloaded."
echo "Read docs/UPSTREAMS.md before reusing or modifying any source."
echo "The GPL-3.0 research checkout must remain license-compliant."
echo "No GTA game APK, OBB, or proprietary game assets were downloaded."