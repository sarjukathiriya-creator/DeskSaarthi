# DeskSaarthi project status

Date: 2026-12-16. Current stage: Phase 0 (in progress). First independent release: not yet published.

## Baseline

- Upstream: https://github.com/walidboulanouar/freefall
- Fork starting commit: `9f629e494186bab87a19731037c3d03981a15d91`
- Inherited project version: 0.2.0 (not DeskSaarthi release)
- Repository: https://github.com/sarjukathiriya-creator/DeskSaarthi
- Licence: MIT, original notice retained.
- Repo identity renamed; initial brand/roadmap PR prepared.

## Known gaps to verify

- Windows native client is CLI-first; full consent-driven Drive UI, graphical companion and overlay are not established.
- Background shortcuts requiring modifiers are limited; elevated windows can interfere with stop hooks.
- The inherited Codex trusted CLI ownership check is Unix-oriented; Windows needs secure native trust validation, not bypass.
- Windows real-desktop acceptance, offline speech, live mode, MCP integration and release pipeline need verification.
- Upstream package/import names and installer labels still exist; deliberate migration required.
- Inherited release/update endpoints and download links need isolation before independent packaging.

## Evidence status

This initial change is documentation-only: runtime unchanged, no Windows executable built or physical-machine test performed. Project owner will validate on Windows 11 x64; development will add reproducible automated checks and a release acceptance checklist.

Next: baseline builds/test inventory, Windows CI smoke run, secure packaging and graphical consent-flow design.
