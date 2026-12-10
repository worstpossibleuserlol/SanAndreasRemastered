# Build and testing guide

## Current status

There is currently no San Andreas Remastered Android application source, Gradle project, or installable APK in this repository. The downloaded upstream source trees are separate projects for research. Their build instructions do not automatically apply to the parent repository.

This document will be updated when a runtime foundation is selected and the first buildable application project is committed.

## Clone the repository

    git clone https://github.com/worstpossibleuserlol/SanAndreasRemastered.git

## Fetch pinned upstream code

    bash scripts/fetch-upstreams.sh

The script clones three independent projects and checks out exact recorded commits. It does not merge their code or build an application. Read each upstream README and license before building or reusing code.

## Upstream build notes

### gta-reversed-android

Open the checkout under upstream/gta-reversed-android and follow that repository's own coding guidelines and Android Studio setup instructions. The upstream is archived. Its build needs to be audited against current Android Studio, Android Gradle Plugin, SDK, NDK, and device behavior before being used as a foundation.

### SanAndreasUnity

Open the Unity project under references/SanAndreasUnity with the Unity version specified by its pinned README. Its setup requires cloning its own nested submodules recursively. The README describes Android builds, but also states that the user must provide the PC version of GTA: San Andreas game data. This path does not consume the Android 2.10 APK as its game-data source.

### gtasa-android-matching

This is a C++ matching-decompilation research project under research/gtasa-android-matching. Read its getting-started, toolchain, workflow and license documentation. It is GPL-3.0. Do not merge code from it into another distributable component without a deliberate license decision and compliance plan.

## Future Android application toolchain

The selected source tree will determine exact versions. The anticipated tools are Android Studio and Android SDK, Android NDK for native source, CMake and Ninja where required by the native build, a JDK version compatible with the selected Gradle/Android Gradle Plugin, Unity Editor only if the Unity route is selected, and Git.

Pin versions in the build configuration or a toolchain document once verified. Do not invent or copy version numbers from an unrelated project.

## Build verification checklist

- Clean checkout from a recorded commit.
- Download the exact pinned upstream revisions.
- Install only documented SDK/NDK packages.
- Run the exact Gradle/Unity/CMake build command from a clean state.
- Save complete build logs and tool versions.
- Inspect APK contents and ABI libraries.
- Check APK/AAB alignment for 16 KB page-size support when native libraries are packaged.
- Install on an emulator and a physical Android device.
- Launch, pause, resume, save/load, and uninstall.
- Record failures and reproduce them before fixing.

## Reporting

A build report must state the exact command, tool versions, commit SHA, target ABI, result, and any warnings. "Build successful" must not be used if only Gradle sync or editor import succeeded.