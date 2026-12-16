# DeskSaarthi project status

Date: 2026-12-16. Current stage: Phase 0 (in progress). First independent release: not yet published.

## Baseline

- Upstream: https://github.com/walidboulanouar/freefall
- Fork starting commit: `9f629e494186bab87a19731037c3d03981a15d91`
- Inherited project version: 0.2.0 (not DeskSaarthi release)
- Repository: https://github.com/sarjukathiriya-creator/DeskSaarthi
- Licence: MIT, original notice retained.
- Repo identity renamed; identity/roadmap PR #1 merged (6764a17df8e3cd490f3ce307cba15d51a7324019). Focused Windows baseline workflow prepared for review.

## Known gaps to verify

- Windows native client is CLI-first; full consent-driven Drive UI, graphical companion and overlay are not established.
- Background shortcuts requiring modifiers are limited; elevated windows can interfere with stop hooks.
- The inherited Codex trusted CLI ownership check is Unix-oriented; Windows needs secure native trust validation, not bypass.
- Windows real-desktop acceptance, offline speech, live mode, MCP integration and release pipeline need verification.
- Upstream package/import names and installer labels still exist; deliberate migration required.
- Inherited release/update endpoints and download links need isolation before independent packaging.

## Evidence status

The inherited CI workflow reports active, but no run results were present when checked. A new focused Windows workflow runs Python, Clippy/native/desktop fixtures, and then builds, installs, checks and uninstalls the inherited MSI, retaining a checksum-protected test artifact only after success. No workflow result, Windows build, or physical-machine test has been observed yet. See [WINDOWS_BASELINE.md](WINDOWS_BASELINE.md). Runtime remains unchanged.

Next: merge the baseline workflow, run it from Actions, examine results and record evidence; then fix blockers before rebranding the installer or adding the graphical consent flow.
