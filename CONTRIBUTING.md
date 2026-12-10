# Contributing to San Andreas Remastered

Thanks for helping improve the Android compatibility foundation.

## Before starting

1. Read the root README.
2. Read the upstream and license boundaries in docs/UPSTREAMS.md.
3. Read the asset and copyright policy in docs/ASSET_AND_LICENSE_POLICY.md.
4. Check the branch responsibility in docs/BRANCH_STRATEGY.md.
5. Inspect the exact upstream and its current issue list before changing code.

## Change expectations

- Keep changes small, focused, and reviewable.
- Prefer tested fixes over speculative rewrites.
- Preserve third-party license and copyright notices.
- Document new dependencies and their licenses.
- Do not commit commercial game files or original game assets.
- Do not claim broad Android compatibility from a single device.
- Include reproduction steps and logs with sensitive paths removed.
- Mention tests that were not run.

## Useful pull request details

A pull request should include the problem being addressed, why the selected layer is the correct place to fix it, files and components changed, upstream changes or dependencies introduced, license impact, build command and tool versions, device/OS/ABI/page-size test results, known limitations, and a rollback plan.

## Code quality

Keep Android lifecycle code defensive. Avoid unbounded allocations, blocking the UI thread, unnecessary permissions, hidden background work, fragile hard-coded storage paths, and vendor-only assumptions. Treat loading, interruption, low-memory recovery, and user data as first-class mobile concerns.