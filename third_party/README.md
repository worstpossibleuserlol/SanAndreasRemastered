# Third-party runtime sources

The Mod Loader branch fetches pinned upstream sources into locally ignored folders. Their exact commits are in upstream/MOD_LOADER.lock.

## Android Mod Loader (AML)
- Repository: https://github.com/RusJJ/AndroidModLoader
- Pinned commit: dac7077426b16f7454f6a8a5304c5ebad5a2bd0b
- Declared license: MIT
- AML plugin SDK documentation lists GTA San Andreas v2.00 and v2.10 (64-bit) as supported game targets.

## CLEO for AML
- Repository: https://github.com/AndroidModLoader/GTA_CLEOMod
- Branch: RUSJJ_CLEO_MOD
- Pinned commit: 1475c8e510e2c4953dfe2937fa45accc52ddfe69
- Declared license: MIT
- CLEO is built as an AML mod, not a separate standalone installer.
- Its checked-in Application.mk targets armeabi-v7a only; do not package it as an arm64 plugin.

Both checkouts have nested submodules. Fetch them with scripts/fetch-modloader-sources.sh. Their notices and licenses remain authoritative.

No Rockstar game APK, OBB, save file or proprietary game asset is included.