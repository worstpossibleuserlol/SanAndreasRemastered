#!/usr/bin/env python3
"""Validate external mod catalogue shape, IDs, HTTPS links and compatibility flags."""
from __future__ import annotations
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT=Path(__file__).resolve().parents[1]
CATALOG=ROOT/"mods"/"catalog.json"
CATEGORIES={"graphics","weather","map-expansion","map-ui","gameplay-expansion","ui","textures","quality-fixes","vehicle-textures","vehicles"}
MODES={"manual-mixed","candidate-loose-files","native-plugin-review","manual-filesystem","candidate-map-files","alternate-loader-build","manual-texture-import","cleo-dependent","manual-texture-cache","manual-archive-edit","manual-pack-review","candidate-model-files"}

def fail(message: str) -> None:
    raise SystemExit("catalog validation failed: "+message)

def main() -> int:
    try:
        data=json.loads(CATALOG.read_text(encoding="utf-8"))
    except (OSError,json.JSONDecodeError) as exc:
        fail(str(exc))
    items=data.get("mods")
    if not isinstance(items,list) or len(items)<30:
        fail("expected at least 30 mod entries")
    ids=set()
    for index,item in enumerate(items,1):
        for key in ("id","name","category","sourceUrl","installMode","distribution"):
            if not item.get(key): fail(f"entry {index} missing {key}")
        if item["id"] in ids: fail("duplicate ID: "+item["id"])
        ids.add(item["id"])
        if item["category"] not in CATEGORIES: fail("unsupported category: "+item["id"])
        if item["installMode"] not in MODES: fail("unsupported install mode: "+item["id"])
        url=urlparse(item["sourceUrl"])
        if url.scheme!="https" or not url.netloc: fail("source URL must use HTTPS: "+item["id"])
        compat=item.get("compatibility",{})
        if compat.get("status")!="unverified" or compat.get("testedOnDevice") is not False:
            fail("entries must remain unverified until device-tested: "+item["id"])
    if data.get("targetGame",{}).get("version")!="2.0.0": fail("target version must remain 2.0.0")
    if data.get("distributionPolicy",{}).get("archivesBundled") is not False:
        fail("third-party archives must remain external-only")
    print(f"OK: {len(items)} unique external-only mod entries validated.")
    return 0

if __name__=="__main__":
    sys.exit(main())
