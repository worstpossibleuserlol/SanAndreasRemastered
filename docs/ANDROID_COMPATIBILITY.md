# Android compatibility plan

San Andreas Remastered targets Android phones and tablets broadly. GPU-vendor-specific tuning may be used only as a measured optional path; it must not become the sole compatibility model.

No Android minimum version, target SDK, ABI list, frame-rate promise, or device certification list is finalized yet. Those values require a real application source tree and test builds.

## ABI plan

| ABI | Initial position | Acceptance condition |
|---|---|---|
| arm64-v8a | First engineering target | All native libraries built and tested on ARM64 devices |
| armeabi-v7a | Secondary investigation | Every native dependency supports it and memory limits are acceptable |
| x86_64 | Emulator/development target | All native dependencies and runtime paths support the emulator ABI |

Never declare an ABI supported because the Gradle file lists it. Inspect the generated APK and verify that every required native library exists for each ABI.

## Page size

The build must be evaluated on 4 KB and 16 KB page-size environments. For native code, update the Android Gradle Plugin, NDK, linker options, and all prebuilt dependencies in line with current Android documentation.

Record the device or emulator, OS build, output of adb shell getconf PAGE_SIZE, APK alignment result, whether every native library is 16 KB aligned, and runtime behavior after installation.

Official guide: https://developer.android.com/guide/practices/page-sizes

## Android behavior checklist

- Cold install and first launch.
- Returning from background without losing the current state.
- Incoming interruptions and audio focus changes.
- Screen cutouts, status bar, navigation bar, and immersive mode.
- Phone and tablet dimensions.
- Rotation behavior.
- Storage denied, unavailable, or low.
- Low memory and process recreation.
- Controller connection changes.
- Local saves and backup/restore.
- Correct behavior after a crash and relaunch.

Ask for permissions only when needed. Prefer scoped storage and user-selected files where the platform permits it. Do not silently scan unrelated user folders.

## Graphics and rendering

- Test at least one low-, mid-, and high-capability device.
- Include different GPU vendors when hardware is available.
- Record renderer backend and GPU driver version.
- Detect unsupported features and fall back gracefully.
- Test thermal behavior during sustained sessions.
- Keep resolution scale and quality settings bounded by device capabilities.
- Do not use unsupported private vendor APIs.

## Performance measurements

Record frame-time percentiles, sustained frame pacing, CPU/GPU utilization where available, memory pressure, loading times, thermal state, and crash logs. Capture results in a repeatable scene or route and compare the same build against the same test sequence.

Use Android GPU Inspector, Perfetto, Simpleperf, Unity Profiler (only for Unity builds), and Android Studio profilers where applicable.

## Device test record

| Field | Value |
|---|---|
| Build/commit | Not tested |
| Device/model | Not tested |
| Android version/build | Not tested |
| ABI | Not tested |
| Page size | Not tested |
| GPU/driver | Not tested |
| Test scenario | Not tested |
| Result | Not tested |
| Logs/report | Not available |

Do not write "passed" until the test has actually been run and its outcome saved.