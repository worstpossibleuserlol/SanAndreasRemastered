# CLEO — ARM64 integration

The active ARM64 path does **not** use the older standalone `GTA_CLEOMod` build from the previous 2.0.0 work. That source's checked-in `Application.mk` only declares `armeabi-v7a`.

Use the CLEO port included in the pinned Morphe patch source:

- Source: https://github.com/RAZORRZR0/gtasa-de-morphe-patches
- Commit: `daaf81031bf56528ffdf2f128776efbb6ef6c8ce`
- Patch: **Add CLEO script support**
- Target: classic GTA SA `2.11.311`, `arm64-v8a`
- Integration: installed by Morphe as part of the user's patched game APK and its Mod Loader files.

## Setup

1. Install Morphe Manager from its official source: https://morphe.software
2. Open the San Andreas Remastered Quick Setup APK and tap its setup button.
3. Morphe opens the pinned patch source filtered to `com.rockstargames.gtasa`.
4. Select classic GTA SA 2.11.311 and enable **Add CLEO script support**. The upstream patch lists CLEO as optional and disabled by default.
5. Patch the exact original game APK, then install the patched output.

The CLEO patch supports the source's classic 2.11 ARM64 target. Do not manually copy the legacy ARMv7 `libCLEOMod.so` into this game.

No additional CLEO script packs are bundled by San Andreas Remastered. Only use scripts from sources you trust; the upstream CLEO project warns that untrusted scripts can damage game data. Back up saves before patching.
