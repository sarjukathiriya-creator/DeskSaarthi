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

Until packaging is migrated, the inherited runtime and build commands retain their Freefall names. Do not assume DeskSaarthi installers or branded CLI commands are available yet. Original upstream screenshots, demos and measurements in the inherited documentation describe Freefall, not a tested DeskSaarthi release.

## Development

Use feature branches and reviewable pull requests. Start by establishing reproducible Windows builds and test results, then implement features against the roadmap. No release should be described as Windows-compatible without real Windows acceptance evidence.

## License and attribution

Based on [Freefall](https://github.com/walidboulanouar/freefall), copyright (c) 2026 Freefall contributors, under the MIT licence. The original [LICENSE](LICENSE) is retained. DeskSaarthi is an independent community fork, not an official product of Freefall or OpenAI. Third-party provider/model terms also apply.
