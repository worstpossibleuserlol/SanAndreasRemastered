# Compatibility matrix

| Component | ARM64 target | Evidence | Status |
|---|---|---|---|
| GTA edition | Classic Android GTA SA | `com.rockstargames.gtasa` | Exact package gate |
| Game version | `2.11.311` | Morphe patch source v1.7.0 target | Source-declared |
| ABI | `arm64-v8a` | Morphe patch source stores classic native libraries under `lib/arm64-v8a/` | Source-declared |
| AML / Mod Loader | ARM64 | Included by Morphe patch source's “Add mod loader” patch | Source-declared |
| CLEO | ARM64 port for classic 2.11 | Included by “Add CLEO script support” patch | Optional patch; must be selected |
| PS2 graphics | ARM64 plugin | “Add PS2 graphics” patch | Source-declared |
| PS2 weather colours | ARM64 data patch | “Use PS2 weather colours” patch | Source-declared |
| Distant lights | ARM64 plugin | “Add distant lights” patch | Source-declared |
| Map props | ARM64 plugin/data | “Add extra map props” patch | Source-declared |
| 32 community catalogue links | Mixed/unspecified versions | Individual pages and archives vary | Unverified |

## Version split

- **Active ARM64 path:** classic GTA SA 2.11.311, `arm64-v8a`.
- **Legacy path:** classic GTA SA 2.0.0 with the older 32-bit CLEO module. This is not an ARM64 native-plugin target.
- Do not mix ARMv7 `.so` files with an ARM64 game process.

## Morphe patches available for classic 2.11.311

The pinned v1.7.0 source lists 12 classic-game patches, including:

- Add mod loader
- Add CLEO script support (optional; off by default)
- Add PS2 graphics
- Use PS2 weather colours
- Add distant lights
- Add extra map props
- Raise game limits
- Speed up rendering
- Unlock 60 FPS
- Raise CPU clocks for late frames
- Show performance overlay (optional)
- Add benchmark mode (optional)

Some patches have performance or storage trade-offs. Keep the optional benchmark and overlay disabled unless needed.

## Required validation before a compatibility claim

- Verify the installed app is package `com.rockstargames.gtasa`, version `2.11.311`.
- Confirm the device supports `arm64-v8a`.
- Use a complete original APK matching the patch source's exact version; avoid an incompatible split bundle.
- Back up save data before replacing the original signed application.
- Patch with Morphe, select CLEO explicitly, install the patched output, and verify a clean game launch.
- Test the Mod Loader menu, one compatible test mod, CLEO menu, disable/removal and save restoration on a physical ARM64 device.

The repository itself has not yet completed those physical-device acceptance tests.
