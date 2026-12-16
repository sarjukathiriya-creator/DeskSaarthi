# DeskSaarthi Windows roadmap

Target: safe, reliable Windows desktop assistant. Each phase requires a PR, automated checks where applicable, updated status/changelog, and acceptance evidence. v0.1.0 is a target, not a release promise.

| Phase | Scope | Acceptance gate |
|---|---|---|
| 0 | Project foundation and baseline | Pin upstream commit; inventory Windows capabilities and risks; verify CI and baseline installer |
| 1 | Windows build/runtime reliability (offline demo verified, Phase 1B console and doctor in testing) | Clean Windows x64 install, startup, doctor, uninstall; no admin execution required to operate ordinary apps |
| 2 | Branding and graphical companion | Original UI, branded packaging, correct local config/update isolation, consent UI |
| 3 | Input and accessibility | Reversible Notepad/Calculator fixtures, input pacing, cancellation, keyboard release, privilege limits |
| 4 | Capture and display geometry | Multiple monitors, scaling, window isolation, redaction, capture failure handling |
| 5 | Speech and interaction | Push-to-talk and offline STT path; permission and data-flow disclosures; latency measurement |
| 6 | Guide/overlay | Accurate annotations with no unsolicited input; accessibility and multi-monitor tests |
| 7 | Codex provider | Native Windows executable trust validation; safe subprocess isolation; authenticated test without exposing credentials |
| 8 | Local models | Ollama / compatible endpoints, local vision and secure LAN/tunnel setup, error and timeout handling |
| 9 | Background and Drive modes | Explicit consent and safe unsupported-operation handling; stop and takeover tested |
| 10 | History and workflows | Opt-in storage, redaction/retention, editable reusable tasks, no automatic consequential actions |
| 11 | Privacy and security | Threat model, permission boundaries, safe defaults, prompt-injection tests, confirmation and stop tests |
| 12 | MCP/Jarvis integration | Least-privilege local interface, protocol tests, authenticated access and command validation |
| 13 | Release engineering | Repeatable Windows CI, installer integrity, dependency/SBOM checks, physical Windows acceptance matrix, release notes |

## Release gates

Mandatory: no unintended input on dry run; no bypass of risky-action confirmations; safe stop and release of held inputs; no screen/credential leak outside configured providers; reliable installation/upgrade/uninstall; verified source/build correspondence. Windows 10/11, scaling, displays and real desktop behavior must be tested before making compatibility claims. Retain upstream macOS/Linux functionality where practical.
