# DeskSaarthi

**Your AI. Your Desktop. Your Control.**

DeskSaarthi is a Windows-first, open-source desktop AI assistant in development, forked from [Freefall](https://github.com/walidboulanouar/freefall). Our goal is reliable, user-supervised computer use with voice, text, screen understanding, local or hosted models, and native Windows application control.

> Development preview: DeskSaarthi has not published its own binary yet. The inherited Windows implementation has a CLI and native backends but is not a validated full Windows desktop assistant.

## Project status

- [Roadmap and acceptance criteria](DEVELOPMENT_ROADMAP.md)
- [Current status and baseline](PROJECT_STATUS.md)
- [Windows validation plan](WINDOWS_BASELINE.md)
- [Brand and compatibility plan](BRANDING.md)
- [DeskSaarthi changelog](CHANGELOG.md)
- [Inherited Freefall documentation](UPSTREAM_README.md)
- [Windows implementation](clients/windows/README.md)
- [Security](SECURITY.md) and [contributing](CONTRIBUTING.md)

## Initial targets

Windows 11 x64 first; Windows 10 support requires separate verification. Planned features include a native graphical companion, screen capture, UI Automation, safe mouse and keyboard control, local vision models, offline speech, Codex integration and MCP. Support for existing macOS and Linux backends should not regress.

Until packaging is migrated, the inherited runtime and build commands retain their Freefall names. Original upstream screenshots, demos and measurements in the inherited documentation describe Freefall, not a tested DeskSaarthi release.

## Windows console (Phase 1B test MSI)

Open **DeskSaarthi** from the Start menu after installing this test build. The console starts at `[demo] >` without connecting to port 8765 or requesting a model key. Apps and features still lists Freefall. Older builds can open the same console from `C:\Program Files\Freefall\bin\desksaarthi.cmd` if Phase 1B is installed. The separate legacy `freefall.cmd` still uses the original backend.

For command-line checks, open a fresh non-administrator PowerShell window.

```powershell
desksaarthi-doctor
desksaarthi
```

The doctor checks the installed client and launchers on disk, reports whether the optional OpenRouter key is present and runs a local demo. A passing check exits with code 0. It does not test provider credentials or network access.

The console starts in scripted demo mode every time. Type `/demo` twice to test restart and cleanup. Each run uses a fresh loopback backend and simulated desktop. It retries one failed demo once. Plain text in demo mode plays the same fixed script regardless of your input. Use `/doctor` to troubleshoot, `/help` to list commands and `/quit` to exit.

### Choose a model for text planning

- Use `/model ollama:NAME`, replacing NAME with a model from `ollama list` on this laptop. Ollama must already be running at 127.0.0.1 port 11434. Choose an installed local model for offline use. Ollama itself can route cloud models externally.
- Use `/model openrouter:ID` with the exact hosted model ID if you have set `OPENROUTER_API_KEY` before launch. Confirm with `YES` to send subsequent tasks to OpenRouter and its provider. Usage may incur charges. Keep keys and sensitive data out of the prompt.
- Type a task and press Enter. Each model request contains only a planning instruction and the current task. No screenshots, prior messages or control tools are supplied. The console prints suggested steps and takes no actions. Failed model requests are never automatically resent.
- Use `/model demo` to return to the offline script. Model selection is session-only. Invalid selections and declined confirmations reset to demo.

Optional `/log on` appends UTC timestamps, operation names and outcomes to `%LOCALAPPDATA%\DeskSaarthi\events.log`. It omits task text, replies, keys and model IDs. Use `/log off` to stop. Delete the file manually to clear history.

## Windows offline self-test (Phase 1 preview)

Use the test MSI from the Windows baseline workflow for this change. Earlier installers lack this command. The MSI still shares Freefall's installation identity. Use a clean Windows x64 test machine and follow the [installation precautions](WINDOWS_BASELINE.md).

Open a fresh PowerShell window as a normal user after installation and run the following command.

```powershell
desksaarthi-demo
```

The command starts a temporary loopback server on an OS-assigned port, runs the Windows client with a simulated desktop and scripted model, and exits. No model key or separate brain window is needed. It does not test real screen understanding or live control.

Look for `DeskSaarthi offline demo: PASS` and exit code 0 (`$LASTEXITCODE`). Run it again to check recovery. If the command is missing, try `& "C:\Program Files\Freefall\bin\desksaarthi-demo.cmd"`. If the file is absent, check your installer version. A timeout stops the client after 45 seconds. A retry starts a fresh session.

## Development

Use feature branches and reviewable pull requests. Start by establishing reproducible Windows builds and test results, then implement features against the roadmap. No release should be described as Windows-compatible without real Windows acceptance evidence.

## License and attribution

Based on [Freefall](https://github.com/walidboulanouar/freefall), copyright (c) 2026 Freefall contributors, under the MIT licence. The original [LICENSE](LICENSE) is retained. DeskSaarthi is an independent community fork, not an official product of Freefall or OpenAI. Third-party provider/model terms also apply.
