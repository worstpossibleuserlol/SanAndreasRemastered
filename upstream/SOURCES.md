# Pinned upstream source map

This repository deliberately keeps upstream projects separate. The fetch script checks out exact commit hashes for reproducibility.

| Directory | Repository | Commit | License | Role |
|---|---|---|---|---|
| upstream/gta-reversed-android | https://github.com/gta-android/gta-reversed-android | 9a118fa1b4f58e345622b52a150eccf911c744e1 | MIT | Android 2.10 code reference; upstream is archived |
| references/SanAndreasUnity | https://github.com/in0finite/SanAndreasUnity | f685c437f48721afc0787f27d22c85d96e8684c7 | MIT | Unity reimplementation; dev branch; uses PC game data |
| research/gtasa-android-matching | https://github.com/Almamu/gtasa-android-matching | 3522df1564fa94741cebb7b71bcb704e87d20e52 | GPL-3.0 | Android v2.10 matching decompilation research |

Reference-only projects are listed in docs/UPSTREAMS.md. They are not copied because their license or technical role does not justify importing them into the source tree yet.