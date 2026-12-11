# San Andreas Remastered

**An Android-first restoration and compatibility project for Grand Theft Auto: San Andreas.**

San Andreas Remastered is a community development project focused on making a legally user-supplied copy of Grand Theft Auto: San Andreas work reliably on a broad range of modern Android phones and tablets. The project is intended to improve mobile compatibility, controls, display behavior, stability, loading, performance diagnostics, and maintainability.

> **ARM64 Quick Setup is now in source:** see the [`mod-loader` branch](mod-loader/README.md). It targets classic GTA SA 2.11.311 (arm64-v8a) and hands off to Morphe Manager for the actual local game patch. A successful launcher build is not the same as a verified patched game.

## What this project is

The goal is a mobile-focused San Andreas experience that respects the original game-data boundary while modernizing the surrounding Android technology. The work starts with understanding existing Android and reimplementation projects rather than inventing an engine without evidence.

The intended direction is:
- Use lawful, documented source code and dependencies.
- Keep the original game package and game data separate from this repository.
- Build for Android phones and tablets, not for one GPU vendor or one handset.
- Prefer robust compatibility and stability over cosmetic features that are not yet supported.
- Keep upstream projects traceable, pinned, and credited.
- Make performance claims only when supported by recorded tests.
- Preserve an understandable path for contributors to reproduce builds and report issues.

## What this project is not

San Andreas Remastered is not an official Rockstar Games product, an official mobile release, or an endorsement by Take-Two Interactive. It is not affiliated with Rockstar Games, Take-Two Interactive, or the original development teams of the projects linked below.

This repository does not provide:
- A GTA: San Andreas APK, OBB, data folder, executable, shared game library, or extracted game assets.
- A download link to an unauthorized copy of the commercial game.
- Rockstar source code, proprietary engine files, music, voice recordings, textures, models, maps, or other game content.
- A promise that every Android device or every release of the game is already supported.

Users must obtain and use their own authorized copy of the game and must comply with the terms and applicable laws that apply to that copy. A source-code license does not grant rights to Rockstar's game content, trademarks, or proprietary binaries.

## Current repository status

The original repository was created as a public project shell. The current work adds a full project guide, upstream source manifest, pinned revision information, Android compatibility planning, and a reproducible source-fetch script. The main application has not yet been selected or integrated.

| Area | Current state |
|---|---|
| Project identity and Android-first scope | Documented |
| Upstream source inventory | Added |
| Upstream revision pins | Added in UPSTREAMS.lock |
| Upstream source-fetch script | Added |
| Third-party license notes | Documented |
| Android compatibility plan | Documented |
| Mobile controls plan | Documented |
| Build and test plan | Documented |
| Android Quick Setup application source | Integrated on the mod-loader branch |
| Reproducible Quick Setup APK build | GitHub Actions build workflow passes |
| Installable Quick Setup APK | Debug-signed release artifact published |
| Patched GTA SA game APK | Created separately by Morphe Manager from the user's own compatible game APK |
| Device compatibility results | No results recorded yet |

Please do not interpret a documentation commit, a successful upstream download, a successful Gradle sync, or successful compilation of an upstream project as proof that San Andreas Remastered itself is a playable game.

## Upstream strategy

The project uses a small number of clearly separated upstream source trees. They are not automatically combined into one executable. Each repository has a different purpose, technology stack, version target, license, and maturity.

### Android 2.10 reverse-engineering reference

The source-fetch script downloads [gta-android/gta-reversed-android](https://github.com/gta-android/gta-reversed-android) into the upstream directory. It describes a rewrite and documentation effort for the Android 2.10 version of San Andreas and includes an Android project directory. Its repository declares the MIT License.

The upstream repository is archived, so it must be treated as a read-only research snapshot rather than an actively maintained dependency. Its presence does not prove that all game functions have been reimplemented, that the project is complete, or that it builds with current Android tools. Review its code, build files, documentation, and license before reusing any portion.

### Unity reimplementation reference

The source-fetch script downloads [in0finite/SanAndreasUnity](https://github.com/in0finite/SanAndreasUnity) into the references directory, pinned to its dev branch revision. It is an MIT-licensed open-source reimplementation of the San Andreas engine in Unity and documents Android as a supported build platform.

There is a critical content distinction: its README says that it expects a copy of the **PC version** of GTA: San Andreas to be supplied by the user. It is therefore not a drop-in replacement for an Android 2.10 APK/data set. It is included as a reference for cross-platform engine architecture, gameplay systems, project organization, and Unity Android deployment. Its published setup instructions identify Unity 2020.3.26 or newer; the pinned code must be checked against current tooling before attempting a build.

### Android 2.10 matching reconstruction

The source-fetch script downloads [Almamu/gtasa-android-matching](https://github.com/Almamu/gtasa-android-matching) into the research directory. This is an active C++ matching-decompilation effort for the Android 2.10 binary, with documentation for toolchains and function-matching work. The repository declares **GPL-3.0**.

This checkout is isolated as research material. Do not copy its code into another part of this project unless the project deliberately accepts and satisfies the GPL-3.0 obligations for any combined or derivative work. Keep its copyright and license notices intact. Its presence is not a claim that a complete playable Android game has already been reconstructed.

See [Upstream projects and license boundaries](docs/UPSTREAMS.md) for the full inventory and decision notes.

## Compatibility goals

The compatibility goal is broad Android coverage. It is not "Mali-only", "Snapdragon-only", or limited to a single phone.

### CPU architectures

The initial engineering investigation should prioritize ARM64 (arm64-v8a), because it is the most practical starting point for a modern Android native application. ARMv7 (armeabi-v7a) can be evaluated as a separate compatibility target if all required native code and dependencies support it. x86_64 is useful for emulator and development testing, but should not be described as a supported consumer target unless the final runtime and all native libraries are built and tested for it.

An ABI being listed in Gradle does not prove that every native library supports it. Every packaged shared library must be present for the requested ABI and must pass packaging and runtime checks.

### Android versions

The minimum Android version, target SDK, and supported API range have not been finalized. They must be chosen after auditing the selected source tree and its dependencies. Do not lower the target API simply to make an old dependency compile. Record the exact OS version, security patch, vendor build, and device model for every compatibility test.

### 4 KB and 16 KB memory pages

The project should plan for both 4 KB and 16 KB page-size environments. Android documentation explains that 16 KB page-size devices are supported beginning with Android 15 and that native applications and their prebuilt libraries must be rebuilt and checked for alignment. Use current Android Gradle Plugin and NDK guidance, inspect every native library, and verify the packaged APK or bundle.

A successful compile is not enough. The final app must be installed and exercised on a 16 KB environment. See [Android 16 KB page-size guidance](https://developer.android.com/guide/practices/page-sizes).

### GPU and rendering

Rendering must be tested across different Android GPU families and driver versions. The project should not hard-code vendor assumptions or claim universal Vulkan/OpenGL support before the renderer and all required libraries have been audited.

Graphics settings should be scalable. Potential controls include resolution scale, texture quality where supported, shadow quality, effects quality, frame-rate target, and optional advanced rendering paths. A setting should only appear when it genuinely changes a supported renderer capability.

### Memory, heat, and sustained performance

A short benchmark is not a complete mobile performance result. Testing must include sustained play sessions, loading transitions, thermal behavior, memory pressure, background/foreground transitions, and lower-memory devices. The project should measure CPU-bound and GPU-bound scenes separately and avoid fixes that simply raise power consumption or hide thermal throttling.

## Planned mobile features

The following list is a roadmap, not a statement that these features already exist.

### Touchscreen experience
- Responsive touch layout for phones and tablets.
- Adjustable control size, position, and opacity.
- Clear separation between gameplay input and Android system gestures.
- Reliable multi-touch handling.
- Optional controller support without requiring a controller.
- Sensible behavior for notches, camera cutouts, status bars, and navigation areas.

### Display and orientation
- Support for common phone aspect ratios and tablet layouts.
- Fullscreen and immersive-mode behavior that can be restored after interruptions.
- Correct handling of rotation where supported by the chosen runtime.
- No stretched HUD, clipped controls, or inaccessible menus.
- Resolution scaling that does not silently change save data or game state.

### Android lifecycle
- Safe pause/resume behavior when the user receives a call, opens a notification shade, switches apps, or locks the screen.
- Audio focus handling and correct restoration of sound.
- Save-state integrity during process recreation and low-memory events.
- Permission requests only when a real feature requires them.
- No hidden background service or unnecessary device permissions.

### Performance and stability
- Reproducible frame-time measurements, not FPS claims from a single screenshot.
- Asset and scene loading diagnostics.
- Memory-use tracking and safe resource release.
- Device-specific issue reports with logs and build identifiers.
- Thermal-aware quality options where supported.
- Crash-free launch, pause, resume, and save/load smoke tests.

### Optional quality improvements
Visual upgrades may be considered after the baseline runtime works. Any enhancement must be independently switchable, measurable, and tested against the supported device matrix. The project should preserve a reliable baseline mode for phones with limited memory or GPU throughput.

## Project architecture principles

The final architecture has not been selected. The upstream audit will decide whether the project should:
1. Continue from an Android-oriented native reimplementation.
2. Adapt a cross-platform Unity reimplementation.
3. Build a carefully separated integration of compatible components, with each component's license and source tracked.

The project must avoid combining engines merely because their repository descriptions sound similar. Unity gameplay code, native C++ reconstruction code, RenderWare references, Android launcher code, and multiplayer clients are not interchangeable components.

Regardless of the final selection, the architecture should isolate:
- Android app lifecycle and platform integration.
- Rendering and graphics configuration.
- Input mapping and controller support.
- Game data access and validation.
- Save management.
- Audio focus and audio device changes.
- Performance telemetry and diagnostics.
- Version-specific compatibility adapters.
- Build, packaging, signing, and release automation.

## Development workflow

1. **Audit before editing.** Read the upstream README, license, branch history, build files, dependencies, and current issue tracker before changing code.
2. **Pin before integrating.** Record the exact upstream commit, not only a floating branch name.
3. **Keep upstream source distinct.** Use the pinned source-fetch script or documented source references. Do not overwrite upstream history or remove attribution.
4. **Make one focused change at a time.** Keep Android lifecycle, controls, renderer, and asset-handling work reviewable.
5. **Build the exact changed target.** Do not infer that a desktop build proves an Android build.
6. **Run tests on more than one configuration.** Use emulators for repeatability and physical devices for real driver, input, thermal, and storage behavior.
7. **Record the result.** Include device, Android version, ABI, page size, build variant, test steps, actual outcome, and logs.
8. **Fix regressions before adding more features.** A feature that compiles but crashes, drops input, corrupts saves, or breaks another device is not complete.

## Branch strategy

The default branch is main. Development lanes are kept separate so platform work does not get mixed with UI, performance, or documentation changes.

| Branch | Responsibility |
|---|---|
| android-foundation | Project structure, Gradle/NDK setup, reproducible builds |
| android-2.10 | Android 2.10 compatibility investigation |
| android-2.11 | Android 2.11 compatibility investigation |
| mobile-controls | Touch layout, multi-touch, controller input |
| graphics-performance | Rendering, frame pacing, memory and thermal work |
| device-compatibility | ABI coverage, Android versions, page-size and device tests |
| upstream-integration | Audits, source updates, attribution and integration |
| docs-resources | Documentation, resource catalog and contributor guidance |

Branches are work areas, not separate products. A branch does not count as implemented functionality until it contains reviewed code and verified tests. See [Branch strategy](docs/BRANCH_STRATEGY.md).

## Build instructions

The active `mod-loader` branch contains a small Android Quick Setup launcher. Build it with `gradle -p android-app assembleDebug`; Morphe Manager remains a separate required app and performs the actual patching.

Clone the repository:

    git clone https://github.com/worstpossibleuserlol/SanAndreasRemastered.git

Fetch the pinned upstream source trees:

    bash scripts/fetch-upstreams.sh

Then inspect docs/UPSTREAMS.md and the relevant upstream README before opening its project in the appropriate toolchain. Do not assume that the research source trees form a single Android Studio project.

For a future native Android implementation, the expected toolchain may include Android Studio, Android SDK, Android NDK, CMake, Ninja, and a suitable JDK. The exact versions must be selected from the chosen upstream build files and then pinned by the project. See [Build and testing](docs/BUILDING.md).

For a Unity-based investigation, use the Unity version required by the selected SanAndreasUnity revision and follow its Android player setup instructions. Remember that this path expects PC game data and is not the same as rebuilding the Android game package.

## Testing policy

Every release candidate should be tested through a documented matrix, including:

- Clean install and first launch.
- Missing or invalid user-supplied game data.
- App background and foreground transitions.
- Screen rotation and changes in window insets.
- Touch input under simultaneous multi-touch.
- Controller connect/disconnect when controller support is enabled.
- Save and load behavior.
- Low-memory and storage-pressure conditions.
- 4 KB and 16 KB page-size environments for native builds.
- ARM64 physical device testing.
- ARMv7 only when a supported build is actually produced.
- Multiple GPU vendors and at least two Android OS versions before broad-compatibility claims.
- Long-session thermal and frame-time testing.

A test report should state what was tested and what was not. "Works on Android" is too vague to be useful.

## Useful documentation

- [Android Studio](https://developer.android.com/studio)
- [Android NDK](https://developer.android.com/ndk)
- [NDK with CMake](https://developer.android.com/ndk/guides/cmake)
- [Android game performance optimization](https://developer.android.com/games/optimize/gameperformance)
- [Android performance tools](https://developer.android.com/games/tools)
- [16 KB page-size compatibility](https://developer.android.com/guide/practices/page-sizes)
- [Android GPU Inspector](https://developer.android.com/agi)
- [Perfetto system tracing](https://perfetto.dev/docs/)
- [Vulkan on Android](https://developer.android.com/games/develop/vulkan)
- [Unity Android development](https://docs.unity3d.com/Manual/android.html)
- [Git submodules](https://git-scm.com/book/en/v2/Git-Tools-Submodules)

The expanded [Resources catalog](docs/RESOURCES.md) groups these links by use case and explains when each tool is useful.

## Repository layout

The scripts/ directory contains developer utilities such as the pinned upstream fetch script.

The upstream/ directory is the destination for the Android-oriented reference source tree downloaded by that script.

The references/ directory contains other engine implementations that are useful for architecture comparisons but are not automatically part of the Android 2.10 runtime.

The research/ directory contains isolated reverse-engineering research that may have different license obligations.

The docs/ directory contains the project roadmap, compatibility policy, build notes, resource catalog, branch strategy, and upstream license review.

The directory names do not indicate that all source projects have been merged. Each upstream remains its own project and retains its own license.

## Contribution guidelines

- Do not add proprietary game files, APKs, OBBs, extracted models, textures, maps, music, voice files, or original binaries.
- Do not add a repository as a dependency until its license and compatibility have been checked.
- Keep third-party code under its original license and preserve required notices.
- Do not copy code from projects without an explicit license.
- Keep reverse-engineering notes factual and reproducible.
- Do not claim a fix works without recording a test result.
- Prefer a small, verified compatibility improvement over a large speculative rewrite.
- Include a regression test or repeatable manual test for behavior changes.
- Keep user data and local game paths out of logs, issue reports, and commits.
- Document any new dependency, its version, license, purpose, and update policy.

## Reporting problems

A useful issue report includes:
- Device manufacturer and model.
- Android version and security patch level.
- ABI and memory page size when known.
- Exact commit or build identifier.
- Which upstream checkout was involved.
- Steps to reproduce.
- Expected behavior and actual behavior.
- Relevant logs with personal data and private file paths removed.

Do not upload proprietary game packages or game data to an issue.

## Disclaimer and trademarks

Grand Theft Auto, Grand Theft Auto: San Andreas, and related marks are trademarks and/or copyrighted works of their respective rights holders. "San Andreas Remastered" is an independent development label and is not an official product title. This project is not affiliated with, sponsored by, or endorsed by Rockstar Games or Take-Two Interactive.

All original game content remains the property of its respective rights holders. Open-source licenses apply only to the code and documentation released under those licenses. They do not grant permission to redistribute the original commercial game or its assets.

## License status

The repository does not yet assign a single root license to every project component. The Quick Setup app source, the Morphe GPL-3.0 patch source, and the other upstream references have separate license boundaries. Read [Upstream projects and license boundaries](docs/UPSTREAMS.md) and each upstream's own license before copying, modifying, or redistributing code. Read [Upstream projects and license boundaries](docs/UPSTREAMS.md) and each upstream's own license before copying, modifying, or redistributing code.

---

**The Quick Setup APK is a launcher, not a patched game. The game is only modified after Morphe completes its local patch/install flow; physical-device launch testing remains outstanding.**