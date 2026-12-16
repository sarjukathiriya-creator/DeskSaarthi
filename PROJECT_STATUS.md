# DeskSaarthi project status

Date: 2026-12-16. Current stage: Phase 1 (in progress). First independent release: not yet published.

## Baseline

- Upstream: https://github.com/walidboulanouar/freefall
- Fork starting commit: `9f629e494186bab87a19731037c3d03981a15d91`
- Inherited project version: 0.2.0 (not DeskSaarthi release)
- Repository: https://github.com/sarjukathiriya-creator/DeskSaarthi
- Licence: MIT, original notice retained.
- Repo identity renamed; identity/roadmap PR #1 merged (6764a17df8e3cd490f3ce307cba15d51a7324019). [Phase 0 PR #2](https://github.com/sarjukathiriya-creator/DeskSaarthi/pull/2) merged at `7b00330` after Windows baseline, CI and CodeQL passed.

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

[PR #3](https://github.com/sarjukathiriya-creator/DeskSaarthi/pull/3) merged at `6b00330`. The offline demo passed twice on the tester's laptop. See [Windows evidence](WINDOWS_BASELINE.md).

Phase 1B adds an interactive console, offline diagnostics, one retry for failed demo backends, optional event logging and session-only text planning through Ollama or OpenRouter. The launcher starts offline. The MSI retains its Freefall identity. PR #4 merged. The laptop tester confirmed offline diagnostics, multiple demo sessions, logging and exit code 0. Real model responses remain unverified. The old Freefall Start menu entry hit an occupied port 8765. The replacement DeskSaarthi shortcut needs laptop verification. Live desktop automation and graphical controls remain separate roadmap work.
