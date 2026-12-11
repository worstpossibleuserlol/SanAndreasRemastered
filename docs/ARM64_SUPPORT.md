# ARM64 setup path

## Recommended target

**Recommended for Grand Theft Auto: San Andreas Version 2.11.311 (ARM64 / arm64-v8a).**

The earlier version 2.0.0 path used a legacy ARMv7 CLEO module. Its checked-in build settings do not declare arm64-v8a, so that library must not be loaded into an ARM64 game process. The active ARM64 route uses a patch source that explicitly targets classic GTA SA 2.11.311 and stores its native game libraries under `lib/arm64-v8a/`.

## One-button launcher

The Quick Setup APK:

1. Shows a short splash/loading screen.
2. Checks that the phone supports `arm64-v8a`.
3. Checks the installed package `com.rockstargames.gtasa`, version `2.11.311`.
4. Checks that the installed game package contains an ARM64 native library.
5. Opens the official Morphe deep link for the pinned classic GTA SA patch source.

The launcher does not inject native libraries or patch the commercial game itself.

## Complete setup in Morphe

Morphe Manager is a separate required application. In Morphe:

- choose GTA SA Classic 2.11.311;
- enable **Add CLEO script support** (the upstream source marks CLEO as optional/off by default);
- review the patches selected for the game;
- provide the exact original APK if Morphe requests it;
- confirm patching and installation.

Morphe performs the patch locally. The Quick Setup app only hands off to that official process and cannot truthfully display a “patched successfully” result.

Back up saves before replacing the installed game. A patched APK is signed separately from the original and Android may require replacing/uninstalling the existing package, which can remove local game data. Keep a recoverable copy of the original game and saves.

## Included upstream classic-game patches

The pinned v1.7.0 Morphe source lists classic 2.11.311 patches for:

- Android Mod Loader;
- CLEO Android script support;
- PS2 graphics and PS2 weather colours;
- distant lights;
- extra map props;
- raised game limits;
- rendering and frame-rate improvements;
- optional performance overlay and benchmark.

Some patches have performance, battery or storage trade-offs. The overlay and benchmark are optional.

## Separate community catalogue

`mods/catalog.json` still contains 32 external mod pages across graphics, weather, maps, textures, UI/fixes and vehicles. They remain unverified candidates. The 32 community links are not all included in the Morphe patch bundle and are not automatically installed by the Quick Setup APK.

## Build

```sh
bash scripts/build-quick-setup-apk.sh
```

The APK output is `android-app/app/build/outputs/apk/debug/app-debug.apk`. GitHub Actions builds the same debug package for branch pushes.

## Scope

No GTA SA APK, OBB, save, proprietary game asset, CLEO script pack or third-party mod archive is bundled. The external Morphe patch source and Morphe Manager retain their own GPL-3.0 terms. The Quick Setup app is not affiliated with Rockstar Games or Take-Two Interactive.
