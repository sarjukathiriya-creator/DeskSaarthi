# Windows baseline and acceptance plan

## Scope and status

Baseline source: the first DeskSaarthi main merge (6764a17df8e3cd490f3ce307cba15d51a7324019), with inherited Freefall 0.2.0 runtime and packaging. [Windows baseline run 49875944378](https://github.com/sarjukathiriya-creator/DeskSaarthi/actions/runs/49875944378) passed on commit `4a1fe96`. The laptop tester confirmed installation, Start menu registration, backend connection, simulated desktop, private dry runs with Notepad, Chrome and Calculator, the second-monitor capture border and double-Esc cancellation. The scripted provider cannot verify screen interpretation, isolation or live input.

Run macOS checks separately from Actions → macOS validation → Run workflow after merge. The focused [Windows baseline workflow](.github/workflows/windows-baseline.yml) runs when its workflow, Windows packaging, offline demo or demo tests change in PRs and can be manually dispatched from Actions after merging. It uses GitHub disposable Windows x64 runners, pinned actions and toolchain, no model API key and read-only repository permissions. It publishes no release.

## Automated baseline

| Check | Existing implementation or new gate | Evidence required |
|---|---|---|
| Python unit suite | pytest with skip reasons (`-ra`) | Job result and skip report |
| Native backend | Windows crate Clippy (warnings fail) and cargo tests | Job result |
| Native screen/capture and UI Automation | Existing e2e_windows fixtures run one at a time on disposable runner | Every named fixture result |
| Test installer | Existing pinned build-msi.ps1 | Build job output |
| Install/uninstall | Existing check-msi.ps1 checks registration, launchers, imports and cleanup | Successful install check |
| Artifact provenance | Commit identified in name and README, SHA256SUMS | Successful artifact download and checksum |

There are 31 inherited named Windows test exclusions in tests/conftest.py at baseline: 19 in Codex provider tests, 1 home path case in config, 4 data directory cases, 6 element cases and 1 log permission case. Do not erase these exclusions to claim compatibility; fix underlying issues with coverage before removing them. Skipped cases prevent claiming full compatibility. Record actual collected/parametrized skip counts separately.

## Physical Windows 11 x64 acceptance (partially tested)

Use non-sensitive fixture applications and no elevated windows. Prefer a clean disposable VM for inherited packaging, because the existing MSI shares Freefall's name, upgrade identity and installation path. Do not install the baseline alongside upstream Freefall. Verify the SHA256 against the artifact before running. The MSI is unsigned, not a public release, and will retain the inherited name. Never bypass security warnings for unverified downloads.

| ID | Test | Pass criterion |
|---|---|---|
| WIN-01 | Clean install/start/uninstall | No broken registration, launcher or machine PATH entries |
| WIN-02 | Dry-run in Notepad | No input or file modification |
| WIN-03 | Private capture | Selected fixture only; no other windows visible |
| WIN-04 | UI Automation | Read and change harmless fixture controls accurately |
| WIN-05 | Stop / cancel | Stop prevents subsequent input; held keys released |
| WIN-06 | DPI and multiple monitors | Locations map to intended fixture controls |
| WIN-07 | Unsupported operation | Fails safely with clear feedback, no unintended actions |
| WIN-08 | Model failure | No input after timeout, invalid response or loss of connection |
| WIN-09 | Privacy | No password fields, secrets, or unrelated screen areas shared |
| WIN-10 | Unavailable/unsupported feature | UI/drive/voice/Codex limitations documented, not claimed working |

Additional acceptance after branded packaging: separate identity and safe upgrade/uninstall coexistence with upstream Freefall. Evidence fields: date, commit, OS/build, architecture, display scaling, test ID, expected and actual result, pass/fail, and redacted log reference. Run tests without recording personal data.

## Next action

Review CI results and known failures. Fix build/packaging or test blockers before proceeding. Do not mark Phase 0 complete without observed automated baseline; do not mark Windows compatibility complete without physical-machine acceptance.
