# Device test matrix

This is a blank test record. It intentionally contains no claimed compatibility results.

## Coverage targets

| Category | Planned coverage | Status |
|---|---|---|
| Android OS | At least two supported API levels after minimum version is chosen | Not tested |
| CPU ABI | ARM64 first; ARMv7 evaluated separately | Not tested |
| Page size | 4 KB and 16 KB for native builds | Not tested |
| GPU vendors | Multiple available vendor families | Not tested |
| Screen sizes | Compact phone, large phone, tablet | Not tested |
| Input | Touch, multi-touch, controller where supported | Not tested |
| Lifecycle | Launch, pause, resume, process recreation | Not tested |
| Long session | Sustained frame pacing, memory and thermal state | Not tested |

## Results template

Copy the following block for each physical device or emulator:

- Date:
- Commit SHA:
- Build variant:
- Device model:
- Android version/build:
- ABI:
- Page size:
- GPU and driver:
- Display resolution/refresh rate:
- Test scenario:
- Duration:
- Launch result:
- Touch/input result:
- Save/load result:
- Memory observations:
- Frame-time/FPS observations:
- Thermal observations:
- Crash or warning details:
- Evidence/log location:
- Tested by:

## Result vocabulary

- **Not tested** — no test has been run.
- **Blocked** — an explicit blocker prevented testing.
- **Pass** — all stated checks passed on this exact configuration.
- **Fail** — at least one stated check failed.
- **Partial** — some checks passed and others did not.

Never generalize a result from one phone to all Android phones.