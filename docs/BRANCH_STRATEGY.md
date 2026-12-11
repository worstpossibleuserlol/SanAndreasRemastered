# Branch strategy

The default branch is main. Feature branches should be short-lived, focused, and merged only after review and verification.

| Branch | Responsibility | Merge criteria |
|---|---|---|
| android-foundation | Gradle/NDK project skeleton, app lifecycle, reproducible builds | Clean Android build and launch smoke test |
| android-2.10 | Android 2.10 compatibility investigation | Documented input version, lawful test data, repeatable tests |
| android-2.11 | Android 2.11 compatibility investigation | Version-specific behavior verified; no assumptions from 2.10 |
| mobile-controls | Touch UI, scaling, multi-touch and controller handling | Input tests on different display sizes |
| graphics-performance | Renderer, memory, frame pacing, load and thermal work | Before/after measurements and no known regressions |
| device-compatibility | ABI, OS version, page size and GPU/device matrix | Reproducible test records |
| upstream-integration | Update and adapt upstream source dependencies | License review, commit pin, build/test evidence |
| docs-resources | Guides, resource list, issue templates, contributor docs | Links checked and instructions match repository state |
| mod-loader | ARM64 Morphe patch source integration and one-button Android Quick Setup for classic GTA SA 2.11.311 | Reproducible launcher APK build; catalogue checks; Morphe patch and physical-device tests separately verified |

## Rules

- Start new work from the latest main.
- Keep commits limited to one logical change.
- Do not develop unrelated features on the same branch.
- Update pinned upstream revisions only on upstream-integration.
- Keep version-specific game data adapters separate until their differences are known.
- Never merge a branch solely because it has commits; require review and test evidence.
- Delete merged branches only after confirming the merged commit is in main.

The names correspond to development responsibilities. Creating a branch does not mean the feature is implemented.