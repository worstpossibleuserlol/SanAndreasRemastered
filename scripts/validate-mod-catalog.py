#!/usr/bin/env python3
"""Validate the external mod catalogue and its ARM64 target metadata."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "mods" / "catalog.json"
CATEGORIES = {
    "graphics", "weather", "map-expansion", "map-ui", "gameplay-expansion",
    "ui", "textures", "quality-fixes", "vehicle-textures", "vehicles",
}
MODES = {
    "manual-mixed", "candidate-loose-files", "native-plugin-review",
    "manual-filesystem", "candidate-map-files", "alternate-loader-build",
    "manual-texture-import", "cleo-dependent", "manual-texture-cache",
    "manual-archive-edit", "manual-pack-review", "candidate-model-files",
}

def fail(message: str) -> None:
    raise SystemExit("catalog validation failed: " + message)

def main() -> int:
    try:
        data = json.loads(CATALOG.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(str(exc))

    items = data.get("mods")
    if not isinstance(items, list) or len(items) < 30:
        fail("expected at least 30 mod entries")
    ids: set[str] = set()
    for index, item in enumerate(items, 1):
        for key in ("id", "name", "category", "sourceUrl", "installMode", "distribution"):
            if not item.get(key):
                fail(f"entry {index} is missing {key}")
        if item["id"] in ids:
            fail("duplicate ID: " + item["id"])
        ids.add(item["id"])
        if item["category"] not in CATEGORIES:
            fail("unsupported category: " + item["id"])
        if item["installMode"] not in MODES:
            fail("unsupported install mode: " + item["id"])
        source = urlparse(item["sourceUrl"])
        if source.scheme != "https" or not source.netloc:
            fail("source URL must use HTTPS: " + item["id"])
        compatibility = item.get("compatibility", {})
        if compatibility.get("status") != "unverified" or compatibility.get("testedOnDevice") is not False:
            fail("community entries must stay unverified until physically tested: " + item["id"])
        if compatibility.get("architecture") != "arm64-v8a":
            fail("community entry must declare the ARM64 target: " + item["id"])

    target = data.get("targetGame", {})
    if target.get("version") != "2.11.311" or target.get("architecture") != "arm64-v8a":
        fail("catalogue target must be classic GTA SA 2.11.311 arm64-v8a")
    if len(ids) != len(items):
        fail("duplicate catalogue IDs found")
    if data.get("distributionPolicy", {}).get("archivesBundled") is not False:
        fail("third-party archives must remain external-only")
    print(f"OK: {len(items)} unique external-only entries; target is GTA SA 2.11.311 ARM64.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
