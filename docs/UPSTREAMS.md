# Upstream projects and license boundaries

This file records the upstream projects reviewed for San Andreas Remastered. Their source repositories are downloaded into separate folders by scripts/fetch-upstreams.sh at exact commit revisions. They are not automatically combined into one executable.

## Pinned source checkouts

| Local path | Upstream | Revision | License declared upstream | Purpose |
|---|---|---|---|---|
| upstream/gta-reversed-android | [gta-android/gta-reversed-android](https://github.com/gta-android/gta-reversed-android) | 9a118fa1b4f58e345622b52a150eccf911c744e1 | MIT | Android 2.10 reverse-engineering/reimplementation reference |
| references/SanAndreasUnity | [in0finite/SanAndreasUnity](https://github.com/in0finite/SanAndreasUnity) | f685c437f48721afc0787f27d22c85d96e8684c7 (dev) | MIT | Unity engine reimplementation with documented Android builds |
| research/gtasa-android-matching | [Almamu/gtasa-android-matching](https://github.com/Almamu/gtasa-android-matching) | 3522df1564fa94741cebb7b71bcb704e87d20e52 (main) | GPL-3.0 | Android 2.10 C++ matching-decompilation research |

The revisions are pinned in UPSTREAMS.lock so the exact source snapshot is reproducible. Update them deliberately after reviewing upstream changes and recording the new commit ID.

## Included upstream details

### gta-reversed-android

- Project description: reimplementation/rewrite of GTA: San Andreas Android 2.10.
- Repository: https://github.com/gta-android/gta-reversed-android
- Local checkout: upstream/gta-reversed-android
- Declared license: MIT; preserve the upstream copyright and license text when reusing code.
- Status: archived/read-only upstream. Do not treat it as an actively maintained dependency.
- Relevance: Android-specific project layout and a direct reference for the 2.10 mobile version.
- Caution: repository existence and an Android folder are not proof of a complete playable implementation or current SDK compatibility. Audit the source and build files before selecting it as the runtime foundation.

### SanAndreasUnity

- Project description: open-source reimplementation of the San Andreas engine in Unity.
- Repository: https://github.com/in0finite/SanAndreasUnity
- Tracked upstream branch: dev
- Local checkout: references/SanAndreasUnity
- Pinned commit: f685c437f48721afc0787f27d22c85d96e8684c7
- Declared license: MIT.
- Relevance: multi-platform architecture and documented Android support; useful comparison for touch, gameplay, scene and Unity build structure.
- Critical requirement: upstream documentation says it needs the PC version of GTA San Andreas game data supplied by the user. It is not a direct reader for the Android APK's asset layout.
- Tooling note: the pinned README lists Unity 2020.3.26 or newer. Verify project settings and packages before upgrading Unity.

### gtasa-android-matching

- Project description: matching decompilation attempt for GTA: San Andreas Android v2.10.
- Repository: https://github.com/Almamu/gtasa-android-matching
- Local checkout: research/gtasa-android-matching
- Declared license: GPL-3.0.
- Relevance: C++ source reconstruction, build-toolchain investigation, symbol/debug information research, and Android-versus-PC differences.
- License boundary: keep it isolated. If code from this repository is combined with the main app or a distributed derivative, obtain a proper GPL-3.0 compliance review and provide the required corresponding source, notices, and license. Do not relicense it as MIT or proprietary.
- Maturity note: the project describes itself as a matching-decompilation effort. Do not label its output a finished game port unless its maintainers and our own tests support that claim.

## Reference-only repositories

These projects are documented but are not downloaded automatically.

### SAMP-Mobile

Repository: https://github.com/kuzia15/SAMP-Mobile

Its README describes two version-specific branches:
- GTA-2.10: ARM32 and ARM64 support, ShadowHook integration.
- GTA-2.11: ARM64 only, Gloss integration and 16 KB page-size support.

This is an SA:MP mobile client, not a standalone single-player GTA:SA engine. The repository metadata did not identify an explicit license and the root file listing did not show a license file during this review. Therefore, treat it as **reference-only**: do not copy, vendor, or redistribute its source until the upstream owner provides clear permission. Its branch and compatibility notes may guide questions for our own platform audit.

### openSA

Repository: https://github.com/LakoMoor/openSA

- Declared license: MIT.
- Language/runtime: C++ on top of librw.
- Status described by its README: early-stage data/streaming layer and viewers, not a complete playable game.
- Data target: a user-owned GTA:SA 1.0 US PC installation.
- Useful research: archive and game-data parsing, streaming slots, model/texture loading and LOD concepts.
- Limitation: its documented viewer build is desktop-oriented. No Android port is claimed here.

### librw

Repository: https://github.com/aap/librw

- Declared license: MIT.
- Purpose: reimplementation of RenderWare Graphics.
- Relationship: used by openSA as its rendering library.
- Decision: reference-only until the final runtime architecture is selected. Do not add it to the Android application just because another research project uses it; check API fit, renderer backend, build requirements, and mobile support first.

### SA-Engine-Android

Repository: https://github.com/Geko7490/SA-Engine-Android

- Declared license: MIT, according to the repository's license file.
- Purpose: an Android launcher/mod-center for a user-installed GTA:SA Android app, plus experimental native and Unity-related work.
- Useful research: Android launcher structure, build/CI setup, user-selected game install handling, diagnostics and safe backup/restore design.
- Critical limitation: its README explicitly says it is not a full replacement game or a guaranteed playable engine APK. It must not be described as the San Andreas Remastered game engine.

## Selection rules

A project may become a production dependency only after all of the following have been checked:
1. The license is explicit, compatible with the intended distribution, and retained in the repository.
2. The code actually solves a required part of the Android runtime.
3. Its Android API, NDK, ABI, graphics, and memory-page requirements are known.
4. The project is active enough for our needs or a documented maintenance plan exists.
5. Dependencies and transitive licenses have been reviewed.
6. A build or a small integration test passes.
7. The decision and exact upstream commit are recorded here.

Do not infer permission to reuse source from a public GitHub repository alone. A missing license means no permission to copy should be assumed. Game assets, music, models, maps, original application packages, executables and shared libraries have separate rights from an open-source code license.

## How to update an upstream checkout

- Fetch the upstream repository.
- Review commits and changes since the currently pinned revision.
- Check the upstream license and third-party notices.
- Test the new revision in isolation.
- Update UPSTREAMS.lock and scripts/fetch-upstreams.sh together.
- Record the new hash and rationale in this document.

Do not update a pinned source just to make it appear current. Reproducibility is more important than always tracking the newest upstream commit.

## ARM64 Mod Loader branch — active external runtime

The `mod-loader` branch uses [RAZORRZR0/gtasa-de-morphe-patches](https://github.com/RAZORRZR0/gtasa-de-morphe-patches), pinned at `daaf81031bf56528ffdf2f128776efbb6ef6c8ce` (release v1.7.0, GPL-3.0). Its classic Android target is the package `com.rockstargames.gtasa`, version `2.11.311`, ABI `arm64-v8a`. It provides patches for the Mod Loader, CLEO, PS2 graphics/weather, distant lights, map props, game limits and performance.

The separate [Morphe Manager](https://github.com/MorpheApp/morphe-manager) application is GPL-3.0 and remains an external dependency. San Andreas Remastered Quick Setup only opens the source deep link; it does not copy Morphe code or patch the commercial game itself.

The older [AndroidModLoader/GTA_CLEOMod](https://github.com/AndroidModLoader/GTA_CLEOMod) branch is not the ARM64 path: its checked-in `Application.mk` declares `armeabi-v7a` only. Its old staging script has been disabled to prevent accidentally using that 32-bit library.

No third-party patch binary is rehosted in this repository. The source is linked and pinned for provenance; users patch their own original game locally through Morphe.
