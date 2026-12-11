# Third-party sources used by the ARM64 branch

## Morphe GTA SA classic patch source

- Repository: https://github.com/RAZORRZR0/gtasa-de-morphe-patches
- Pinned commit: `daaf81031bf56528ffdf2f128776efbb6ef6c8ce`
- Release: `v1.7.0`
- License: GPL-3.0
- Classic target: `com.rockstargames.gtasa` version `2.11.311`, `arm64-v8a`
- Contains ARM64 AML/Mod Loader, CLEO port, PS2 graphics/weather, distant lights, extra map props, game-limit and performance patches.

The source is consumed by Morphe Manager as a remote patch source. This repository does not rehost its prebuilt game libraries or copy its patch binaries.

## Morphe Manager

- Repository: https://github.com/MorpheApp/morphe-manager
- Website: https://morphe.software
- License: GPL-3.0 with additional branding restrictions.
- Used as an external patching application; not bundled or rebranded by this project.

## UI reference

- https://github.com/Geko7490/SA-Engine-Android
- License: MIT.
- Its Android launcher/Mod Center demonstrates a clean card-and-status layout and clear install/backup feedback. San Andreas Remastered's Quick Setup uses an original, smaller one-action UI rather than copying its source files.

## Legacy references

- https://github.com/RusJJ/AndroidModLoader — MIT. Its general AML source informed the older integration work.
- https://github.com/AndroidModLoader/GTA_CLEOMod — MIT. Legacy CLEO module build file only declares `armeabi-v7a`; **not used on the active ARM64 path**.
- https://github.com/LuJimMods/LuJimCLEO64 — GPL-3.0, v0.2.0-alpha. Its own README states it does not execute CLEO scripts yet; it is not selected as the functional CLEO runtime.

No Rockstar APK, OBB, save data or proprietary asset is included. The external Morphe patch source and all mod archives retain their own licences and terms.
