# San Andreas Remastered — Mod Loader

**Recommended for Grand Theft Auto: San Andreas Version 2.0.0**

This branch uses Android Mod Loader (AML) as its native mod runtime and adds an AML-based CLEO module. It targets the classic Android game, not the Definitive Edition.

## Included
- AML source pinned to an upstream commit.
- CLEO-for-AML source pinned to an upstream commit.
- Fetch and native build scripts for AML and CLEO.
- A 32-entry catalogue covering graphics, weather, map expansions, UI, textures, fixes and vehicles.
- A safe local ZIP/folder staging helper for non-executable game assets.
- Compatibility notes and references to other GTA Android mod projects.

## How the loader works

AML loads native Android .so mods into the game. AML documents the game-side mod directory as Android/data/com.rockstargames.gtasa/mods/. AML also documents an internal fallback directory. CLEO is supplied as an AML mod named CLEO Library; it adds CLEO script support to the AML runtime.

The runtime itself must be loaded by the game. AML upstream documentation describes an APK/Dex loading integration. This branch fetches and builds source, but does not patch an arbitrary game APK: the exact v2.0.0 Java entrypoint, APK layout, signing and split-package state must be validated against the user's own installation first.

## Fetch sources
Run from repository root:

~~~sh
bash scripts/fetch-modloader-sources.sh
~~~

The script checks out exact commits from upstream/MOD_LOADER.lock and initializes nested submodules.

## Build
Install Android NDK, set ANDROID_NDK to its directory, then run:

~~~sh
ANDROID_NDK=/path/to/ndk bash scripts/build-modloader.sh
~~~

AML's Application.mk lists armeabi-v7a and arm64-v8a. CLEO's Application.mk lists armeabi-v7a only. The build script respects those upstream ABI definitions; it does not relabel a 32-bit CLEO binary as arm64.

Build outputs stay in ignored third_party source trees until packaging is implemented and tested. This is source/build integration, not a released APK.

## CLEO installation model

CLEO is built as an AML mod. After AML is installed and working in the exact target game, the matching libCLEOMod.so is placed in the game's AML mods directory. For a shell-accessible target, run:

~~~sh
bash scripts/stage-cleo-module.sh /path/to/Android/data/com.rockstargames.gtasa/mods
~~~

The helper backs up a previous copy and verifies the new file. It only copies the CLEO plugin; it does not load AML into the game or bypass Android storage restrictions. CLEO scripts are separate user-selected content; no third-party script packs are bundled here.

Do not install random CLEO scripts. The CLEO project's own README warns that untrusted scripts may damage or delete game data. Use only scripts from sources you trust, inspect their behaviour, and keep a separate save backup. The loader does not silently fetch or run scripts.

## Mod catalogue
Open mods/catalog.json. It has 32 external entries. Each includes source page, category, suggested install mode, conflict group and an explicit unverified compatibility state.

Not every item is a folder-ready AML plugin. Some require manual texture-cache work, another loader or CLEO support. The catalogue does not call them one-click installs.

## Android storage
On Android 11+, ordinary apps cannot write another app's Android/data folder through the normal document picker. A companion app must use a separately supported, user-authorized mechanism or stop with an error. This branch's staging helper is a desktop/local tool; it does not bypass Android scoped storage.

Never show installed/success unless files were actually written and verified. Back up game data and saves first. Add one mod at a time and read AML/CLEO logs after launch.

## Current limitations
- No installable companion APK or polished Mod Center UI is built in this branch.
- No game APK, OBB, save data, community mod archives or CLEO script packs are included.
- AML and CLEO sources have not been compiled in this environment.
- No 2.0.0 physical-device compatibility test has been completed.
- No universal injection method is claimed for all GTA SA APKs.

See mod-loader/COMPATIBILITY.md, cleo/README.md and docs/COMMUNITY_PROJECTS.md.