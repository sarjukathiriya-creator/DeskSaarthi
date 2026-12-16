# DeskSaarthi changelog

All DeskSaarthi-specific changes are recorded here; upstream history remains in Git and the inherited documentation.

## Unreleased — 2026-12-16

- Renamed GitHub fork to DeskSaarthi.
- Established independent Windows-first identity and tagline.
- Added roadmap, project status and staged branding/compatibility plan.
- Preserved inherited Freefall README with attribution and the original MIT licence.
- Added focused Windows baseline workflow, acceptance checklist, and test-artifact checksum handling. PR #1 merged; runtime remains unchanged. The Windows baseline passed and produced a test MSI.
- Moved macOS Python, Rust, Swift, Swift CodeQL and installer checks to a manual workflow. Windows, Linux and non-Swift security checks remain automatic.
- Added `desksaarthi-demo` to the Windows test MSI with a temporary local backend, simulated desktop, timeout and restart checks. PR #2 completed the Phase 0 baseline.
- Keep the Windows graphics device alive through capture session teardown and verify the offline demo launcher in packaging tests.
- Added `desksaarthi` and `desksaarthi-doctor` to the Windows test MSI. Added one offline retry, opt-in event logging, and session-only Ollama and OpenRouter text planning. Recorded both PR #3 laptop runs.
- Point the Windows Start menu at the DeskSaarthi offline console. Keep the inherited installer identity and legacy launcher available by path.
