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

## Windows offline self-test (Phase 1 preview)

Use the test MSI from the Windows baseline workflow for this change. Earlier installers lack this command. The MSI still shares Freefall's installation identity. Use a clean Windows x64 test machine and follow the [installation precautions](WINDOWS_BASELINE.md).

Open a fresh PowerShell window as a normal user after installation and run the following command.

```powershell
desksaarthi-demo
```

The command starts a temporary loopback server on an OS-assigned port, runs the Windows client with a simulated desktop and scripted model, and exits. No model key or separate brain window is needed. It does not test real screen understanding or live control. The original Start menu launcher is unchanged.

Look for `DeskSaarthi offline demo: PASS` and exit code 0 (`$LASTEXITCODE`). Run it again to check recovery. If the command is missing, try `& "C:\Program Files\Freefall\bin\desksaarthi-demo.cmd"`. If the file is absent, check your installer version. A timeout stops the client after 45 seconds. A retry starts a fresh session.

## Development

Use feature branches and reviewable pull requests. Start by establishing reproducible Windows builds and test results, then implement features against the roadmap. No release should be described as Windows-compatible without real Windows acceptance evidence.

## License and attribution

Based on [Freefall](https://github.com/walidboulanouar/freefall), copyright (c) 2026 Freefall contributors, under the MIT licence. The original [LICENSE](LICENSE) is retained. DeskSaarthi is an independent community fork, not an official product of Freefall or OpenAI. Third-party provider/model terms also apply.
