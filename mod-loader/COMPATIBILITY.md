# Compatibility matrix

| Component | Intended target | Current evidence | Status |
|---|---|---|---|
| Game edition | Classic Android GTA SA | Package com.rockstargames.gtasa | Target label only |
| Recommended game version | 2.0.0 | Explicit project recommendation | Not device-tested |
| AML runtime | GTA SA Android mod loading | AML PSDK lists GTA SA v2.00 and v2.10 (64-bit) | Source pinned; build not run here |
| AML ABI | armeabi-v7a and arm64-v8a | AML Application.mk | Build not run here |
| CLEO module | CLEO Library for AML | CLEO source declares AML dependency | Build not run here |
| CLEO ABI | armeabi-v7a | CLEO Application.mk | arm64 is not declared |
| GPU families | Mali, Adreno and others | No device matrix completed | Not certified |
| Mod catalogue | 32 external sources | Archive versions and target builds vary | All unverified |

## Version warning

The separate RAZORRZR0/modloader-android project targets classic Android 2.11 and is not the runtime chosen for this 2.0.0 recommendation. AML is selected because its plugin SDK documentation lists GTA SA v2.00 support.

## Required tests
- Verify installed package and game version are the intended classic release.
- Build AML for the intended ABI and inspect produced libraries.
- Verify AML loading on a clean, user-owned copy of the exact 2.0.0 APK.
- Build CLEO and confirm the 32-bit module is loaded only into a matching ABI.
- Verify the CLEO menu, a harmless test script, disable/removal and clean relaunch.
- Test one data-only mod, one map/model mod and one texture pack separately.
- Test backup, restore, crash recovery and mod conflicts.
- Repeat on a physical Android device before publishing compatibility claims.