# Useful resources

A curated catalog for Android game engineering and San Andreas research. These links are references, not a promise that every tool is required or already integrated.

## Project-specific source repositories

| Resource | What it is useful for | Boundary |
|---|---|---|
| [gta-reversed-android](https://github.com/gta-android/gta-reversed-android) | Android 2.10 reverse-engineering/reimplementation reference | MIT; archived |
| [SanAndreasUnity](https://github.com/in0finite/SanAndreasUnity) | Unity reimplementation and Android build architecture | MIT; uses PC GTA:SA data |
| [gtasa-android-matching](https://github.com/Almamu/gtasa-android-matching) | Android v2.10 C++ matching-decompilation research | GPL-3.0; isolated research |
| [SAMP-Mobile](https://github.com/kuzia15/SAMP-Mobile) | Version-specific Android client branches and ABI/page-size research | No explicit license found in reviewed root |
| [openSA](https://github.com/LakoMoor/openSA) | Game data parsing, streaming, model/texture and LOD research | MIT; early-stage desktop viewers |
| [librw](https://github.com/aap/librw) | RenderWare Graphics reimplementation reference | MIT; not yet selected as a dependency |
| [SA-Engine-Android](https://github.com/Geko7490/SA-Engine-Android) | Launcher, mod-center, Android CI and local-file handling examples | MIT; not a full game engine |

## Android platform development

- [Android Studio](https://developer.android.com/studio) — IDE, SDK Manager, emulator tools, APK Analyzer, profiler, build diagnostics and signing tools.
- [Android developer documentation](https://developer.android.com/) — platform lifecycle, app permissions, storage, input, graphics, compatibility and testing guidance.
- [Android NDK](https://developer.android.com/ndk) — native C and C++ development for Android.
- [NDK with CMake](https://developer.android.com/ndk/guides/cmake) — supported way to build native code with the Android Gradle Plugin or from CMake.
- [Android NDK samples](https://github.com/android/ndk-samples) — official example projects for native Android APIs.
- [Android Gradle Plugin](https://developer.android.com/build) — Android application packaging and build system.
- [Android ABI guide](https://developer.android.com/ndk/guides/abis) — supported native ABIs and ABI-specific build outputs.
- [Android app compatibility](https://developer.android.com/guide/practices/compatibility) — compatibility considerations across devices.
- [Android app quality](https://developer.android.com/docs/quality-guidelines/core-app-quality) — baseline app-quality expectations.

## Native libraries and memory-page compatibility

- [16 KB page-size support](https://developer.android.com/guide/practices/page-sizes) — required reading for apps with native libraries or SDKs containing native code.
- [NDK release notes](https://developer.android.com/ndk/downloads/revision_history) — check changes in compiler, linker and platform toolchains before pinning an NDK.
- [Android CMake guide](https://developer.android.com/ndk/guides/cmake) — configure CMake for the Android toolchain.
- [APK Analyzer](https://developer.android.com/studio/debug/apk-analyzer) — inspect APK contents, ABIs, native libraries and packaging.
- [bundletool](https://developer.android.com/tools/bundletool) — inspect and test Android App Bundles and APK sets.

16 KB support must be verified on the final packaged native libraries, not assumed from a setting in Gradle. Test both 4 KB and 16 KB environments where possible. Every third-party native dependency must satisfy the same requirement.

## Performance profiling

- [Android game performance optimization](https://developer.android.com/games/optimize/gameperformance) — diagnose CPU/GPU bottlenecks, frame pacing, load time and sustained performance.
- [Android game optimization overview](https://developer.android.com/games/optimize/overview) — tools and APIs for device-aware performance management.
- [Android game profiling tools](https://developer.android.com/games/tools) — CPU, memory and graphics analysis tools.
- [Android GPU Inspector](https://developer.android.com/agi) — GPU workload analysis and frame profiling on supported devices.
- [Perfetto](https://perfetto.dev/docs/) — system tracing for CPU scheduling, frame timing, memory and other system activity.
- [Simpleperf](https://developer.android.com/ndk/guides/simpleperf) — native CPU profiling.
- [Android Performance Tuner](https://developer.android.com/games/sdk/performance-tuner) — quality and performance telemetry for supported games.
- [Android Dynamic Performance Framework](https://developer.android.com/games/optimize/adpf) — adapt workload to device thermal and performance conditions where supported.

## Graphics

- [Vulkan on Android](https://developer.android.com/games/develop/vulkan) — Android Vulkan development guidance.
- [OpenGL ES on Android](https://developer.android.com/develop/ui/views/graphics/opengl) — OpenGL ES platform information.
- [RenderDoc](https://renderdoc.org/) — graphics frame capture and inspection, where supported by the target runtime and device.
- [Arm Mobile Studio](https://developer.arm.com/Tools%20and%20Software/Arm%20Mobile%20Studio) — CPU/GPU profiling tools for supported Arm devices.
- [Khronos Vulkan Registry](https://registry.khronos.org/vulkan/) — Vulkan API specifications and reference material.

The project should choose a graphics API based on the actual upstream renderer. Adding Vulkan to the README does not mean the engine already uses Vulkan.

## Unity-specific references

These links apply only if the project selects or continues with the SanAndreasUnity route:
- [Unity Android manual](https://docs.unity3d.com/Manual/android.html)
- [Unity Android build settings](https://docs.unity3d.com/Manual/android-BuildProcess.html)
- [Unity profiler](https://docs.unity3d.com/Manual/Profiler.html)
- [Unity mobile optimization](https://docs.unity3d.com/Manual/MobileOptimization.html)

The pinned SanAndreasUnity repository includes its own submodules. Clone it recursively and follow its own Unity version requirements. Its game-data requirement is the PC release, not an Android package.

## Development and collaboration

- [Git documentation](https://git-scm.com/doc)
- [Git submodules](https://git-scm.com/book/en/v2/Git-Tools-Submodules)
- [GitHub Actions documentation](https://docs.github.com/actions)
- [GitHub issue templates](https://docs.github.com/issues/tracking-your-work-with-issues/configuring-issues-for-your-repository/creating-issue-templates-for-your-repository)
- [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
- [Semantic Versioning](https://semver.org/spec/v2.0.0.html)

## Research and source control habits

- Always read the repository's actual license file; a README badge alone is not enough.
- Pin an upstream revision and record the hash.
- Separate code license from game asset ownership.
- Do not mirror unlicensed repositories into this project.
- Do not use random APK mirrors, extracted binary packs, or redistributed game-data folders as build dependencies.
- Store only reproducible source, configuration, tests, original documentation, and properly licensed third-party components.
- Treat old Android builds as compatibility evidence only after reproducing their exact build environment.
- Keep a dated note whenever an upstream dependency is replaced, removed, or promoted from research to production.

Last reviewed: 2026-12-10.