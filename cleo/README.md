# CLEO integration

CLEO is included as the AML-based CLEO Library module, not the old standalone CLEO installer.

Upstream: https://github.com/AndroidModLoader/GTA_CLEOMod
Pin: 1475c8e510e2c4953dfe2937fa45accc52ddfe69
License: MIT

## Why this implementation

The standalone CLEO-ANDROID 2.0.1 README lists Android 4.1–11 and root access. This branch instead uses the CLEO module designed to load inside AML. The AML plugin SDK lists GTA SA v2.00 as a supported development target.

## Build target

The CLEO source's Application.mk currently declares armeabi-v7a only. Do not place that library in an arm64-v8a folder or claim 64-bit support. Confirm the installed game ABI before installing it.

## Install model

1. Install and verify AML in the user's own classic GTA SA installation.
2. Build the CLEO module from the pinned source.
3. Place the matching libCLEOMod.so in the game's AML mods folder.

For a shell-accessible target, scripts/stage-cleo-module.sh can perform this copy with a backup and post-copy comparison. It refuses target paths that do not end in the classic package's AML mods directory.
4. Launch and check the AML log for the CLEO module.
5. Configure the CLEO script location using the CLEO module's settings.

No CLEO scripts are bundled. The upstream CLEO README warns that random scripts may damage or delete game data. This project does not auto-download, enable or run unknown script packs.