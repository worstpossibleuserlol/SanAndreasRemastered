# San Andreas Remastered Quick Setup

This is a small Android companion launcher for the classic GTA SA ARM64 patch path.

## Target

- Game: Grand Theft Auto: San Andreas (classic Android)
- Package: `com.rockstargames.gtasa`
- Version: `2.11.311`
- Game ABI: `arm64-v8a`

The app checks the device ABI, the installed game version, and whether the installed game package contains an ARM64 native library before enabling the single setup button.

## User flow

1. A short splash/loading screen is shown.
2. The app checks the target device and installed game.
3. Tap **Start Setup**.
4. The app opens the official Morphe patch source deep link for the classic GTA SA package.
5. In Morphe Manager, select version 2.11.311 and enable **Add CLEO script support**. The upstream patch lists CLEO as optional/off by default.
6. Review the patch selection, provide the matching original APK if requested, then confirm patching and installation in Morphe/Android.

Morphe Manager is a separate required app and performs the actual local patching. Quick Setup never claims that the patch has installed.

## Build

Requirements: JDK 17 and Gradle 8.9+.

From the repository root:

```sh
bash scripts/build-quick-setup-apk.sh
```

Or directly:

```sh
gradle -p android-app --no-daemon assembleDebug
```

Output:

`android-app/app/build/outputs/apk/debug/app-debug.apk`

The GitHub Actions workflow builds the same debug APK and uploads it as a workflow artifact and GitHub release asset.

## Privacy and limitations

- No storage, root, Shizuku, or broad package visibility permissions are requested.
- The app only reads metadata for the specific GTA SA package and opens an HTTPS patch-source link.
- It contains no GTA SA APK/OBB/game assets, native game libraries, third-party mod archives or CLEO script packs.
- It does not silently download or install CLEO scripts.
- The game patch must be performed in Morphe Manager and confirmed by the user.
- A debug-signed Quick Setup APK is for testing; it is not a production-signed release.
