# GTA San Andreas Android projects used as references

These projects informed the runtime, CLEO and manager architecture. Only the pinned AML and CLEO sources are fetched by this branch's script. Other links are references and are not copied or silently installed.

| Project | Use here | Compatibility/licensing note |
|---|---|---|
| https://github.com/RusJJ/AndroidModLoader | Selected native runtime | MIT; AML PSDK lists GTA SA v2.00 and v2.10 64-bit |
| https://github.com/AndroidModLoader/GTA_CLEOMod | Selected CLEO module | MIT; AML plugin; source Application.mk builds armeabi-v7a |
| https://github.com/AndroidModLoader/aml-psdk | Mod SDK reference | GPL-3.0; reference only, not vendored |
| https://github.com/odeviceblack/aml-bikeflipfix | Example vehicle-handling mod | MIT; exact 2.0.0 compatibility not verified |
| https://github.com/AndroidModLoader/GTASA_OnlineRadio | Example AML audio add-on | MIT; not installed in this branch |
| https://github.com/AndroidModLoader/GTASA_PedFuncs | Example ped behaviour add-on | MIT; version-specific changes; not installed |
| https://github.com/TecoReacviteGaming/GTASA_CLEOVisualObject | CLEO/AML visual-object extension example | MIT; not installed |
| https://github.com/Geko7490/SA-Engine-Android | Mod Center/launcher UI reference | MIT; README targets classic GTA SA 2.11.311, so not copied into v2.0.0 lane |
| https://github.com/RAZORRZR0/modloader-android | Alternative folder-based Mod Loader | MIT; targets classic 2.11, not this 2.0.0 recommendation |

## Design ideas adopted
- Native plugin discovery and dependency metadata from AML.
- A separate CLEO module rather than treating desktop CLEO files as Android plugins.
- Categorized Mod Center catalogue, backup/restore concepts and explicit install-result reporting from Android launcher/mod-center projects.
- Version gates and ABI gates before installing native libraries.

No GPL-only reference code is copied into the main project. Every fetched dependency keeps its own license and notices.