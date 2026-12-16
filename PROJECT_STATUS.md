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

[Windows baseline run 49875944378](https://github.com/sarjukathiriya-creator/DeskSaarthi/actions/runs/49875944378) passed on commit `4a1fe96`. The laptop tester confirmed installation, Start menu registration, backend connection, simulated desktop, private dry runs with Notepad, Chrome and Calculator, the second-monitor capture border and double-Esc cancellation. The scripted provider cannot verify screen interpretation, isolation or live input.

See [Windows acceptance plan](WINDOWS_BASELINE.md) for remaining tests. Windows, Linux and CodeQL for Python, Rust and GitHub Actions run automatically. The manual macOS workflow includes Swift CodeQL. macOS validation runs on demand after GitHub could not allocate hosted Mac runners in PR #2.

Next, review the updated CI results before merging PR #2. The installer still uses the inherited Freefall name.
