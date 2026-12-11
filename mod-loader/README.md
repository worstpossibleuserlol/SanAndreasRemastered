# San Andreas Remastered — ARM64 Mod Loader

**Recommended for Grand Theft Auto: San Andreas Version 2.11.311 (ARM64 / arm64-v8a).**

This is the active 64-bit lane. The earlier GTA SA 2.0.0 / standalone CLEO route is legacy 32-bit guidance and is not compatible with 64-bit native game plugins.

## Selected runtime

This branch uses the maintained Morphe patch source:

- Source: https://github.com/RAZORRZR0/gtasa-de-morphe-patches
- Pinned source commit: `daaf81031bf56528ffdf2f128776efbb6ef6c8ce`
- Source release: `v1.7.0`
- Target package: `com.rockstargames.gtasa`
- Target version: `2.11.311`
- Target ABI: `arm64-v8a`

For classic GTA SA, the patch source provides an ARM64 AML/Mod Loader, a Mod Loader menu, and a CLEO Android port for this exact target. It also provides PS2 graphics, PS2 weather colours, distant lights, map props, a game-limit adjuster, performance improvements, a frame-rate patch and an optional performance overlay.

The old standalone `AndroidModLoader/GTA_CLEOMod` source in the legacy notes has an `Application.mk` that only declares `armeabi-v7a`. Do not stage that `libCLEOMod.so` into the ARM64 game. The old source is not used by the active ARM64 installer path.

## One-button setup APK

The Android project in `android-app/` builds **San Andreas Remastered Quick Setup**. It has a startup loading screen and one main button. It checks for:

- an ARM64-capable Android device;
- the classic GTA SA package `com.rockstargames.gtasa`;
- exact game version `2.11.311`.

When those checks pass, the button opens the official Morphe add-source link for the pinned patch source, filtered to the GTA SA classic package:

`https://morphe.software/add-source?github=RAZORRZR0/gtasa-de-morphe-patches&app=com.rockstargames.gtasa`

**Important:** Quick Setup is a launcher/handoff APK, not the patching engine. Morphe Manager must be installed. Morphe performs the bytecode patching and Android installation locally on the device. In Morphe, choose classic GTA SA 2.11.311, enable **Add CLEO script support**, review the selected patches, then patch and install. The Morphe patch source marks CLEO optional by default, so the user must explicitly enable it.

Morphe's simple patching mode is designed to reduce setup steps, but it still requires the exact original APK and a final install confirmation. Back up GTA SA saves before patching: replacing a game build signed by Rockstar with a separately signed patched build can require uninstalling the original and may remove local app data.

## Build the APK

From the repository root:

```sh
gradle -p android-app assembleDebug
```

The APK is created at:

`android-app/app/build/outputs/apk/debug/app-debug.apk`

GitHub Actions also builds and publishes a downloadable debug APK for pushes to this branch. The APK contains no Rockstar files, no third-party mod archives, and no native game libraries; the ARM64 game patches are supplied by the external Morphe patch source.

## The 32-mod catalogue

Open `mods/catalog.json`. It contains 32 external community mod pages across graphics, weather, maps, textures, UI/fixes and vehicles. They are source links only. They are not all included in the Morphe patch bundle and have not been verified against 2.11.311. Do not treat catalogue entries as one-tap compatible until each archive is checked and tested.

## Android storage and distribution

Morphe patches a user-provided game APK locally. This repository does not download, bundle or redistribute GTA SA APKs, OBBs, saves or proprietary game assets. It also does not rehost the third-party community mod archives.

The Quick Setup APK itself requests no broad storage permission. It only checks the installed package/version and opens the Morphe app link. The actual patch and install flow is performed by Morphe and Android.

## Current limits

- No physical-device install test has been completed by this repository.
- The 32 extra catalogue entries are unverified; the Morphe source's included patch set is the verified-by-source ARM64 target list.
- The quick setup app cannot report “installed” because Morphe owns the patch/install process. It only hands off to Morphe.
- The previous 2.0.0 / ARMv7 documentation is retained as legacy reference, not the recommended ARM64 path.

See [ARM64 support](../docs/ARM64_SUPPORT.md), [CLEO notes](../cleo/README.md), [compatibility matrix](COMPATIBILITY.md), and [community projects](../docs/COMMUNITY_PROJECTS.md).
