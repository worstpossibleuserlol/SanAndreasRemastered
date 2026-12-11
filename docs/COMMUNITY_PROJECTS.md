# GTA San Andreas Android projects used as references

The ARM64 branch uses the Morphe patch source as its patch catalogue and relies on Morphe Manager to do the actual on-device APK patching. Other projects are UI or architecture references only.

| Project | Use here | Compatibility/licensing note |
|---|---|---|
| https://github.com/RAZORRZR0/gtasa-de-morphe-patches | Active patch source | GPL-3.0; classic GTA SA 2.11.311, arm64-v8a; pins AML, CLEO and game patches |
| https://github.com/MorpheApp/morphe-manager | External patching application | GPL-3.0 with separate branding restrictions; not vendored, not rebranded |
| https://github.com/Geko7490/SA-Engine-Android | UI reference | MIT; launcher and Mod Center layout patterns; no source copied |
| https://github.com/RusJJ/AndroidModLoader | Legacy AML reference | MIT; general Android plugin loader, but not the selected exact 2.11.311 patch package |
| https://github.com/AndroidModLoader/GTA_CLEOMod | Legacy CLEO reference | MIT; old source build declares armeabi-v7a only; disabled for ARM64 |
| https://github.com/LuJimMods/LuJimCLEO64 | ARM64 CLEO experiment | GPL-3.0; alpha README states script execution is not implemented, so not selected |

## UI decisions

Quick Setup uses an original compact single-action screen inspired by the clarity of Android launcher/Mod Center projects: target game, version and ABI status, one primary setup button, progress feedback and a save-backup warning. It does not copy another project's source or assets.

The Quick Setup APK does not reproduce Morphe's patching UI or bypass its install confirmations. The actual patching UI and APK processing stay inside Morphe Manager.
