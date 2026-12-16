# DeskSaarthi branding standard

Approved project name: **DeskSaarthi**. Tagline: **Your AI. Your Desktop. Your Control.**

| Surface | Target | Current |
|---|---|---|
| Repository | DeskSaarthi | Renamed |
| Product identity | DeskSaarthi | Documentation |
| Windows executable | DeskSaarthi.exe | Inherited freefall-windows.exe |
| CLI | desksaarthi | Inherited freefall |
| MCP server | desksaarthi | Inherited freefall |
| Installer | DeskSaarthi Windows x64 MSI | Inherited Freefall packaging |
| First independent release | v0.1.0 | Not released |

## Migration rules

- Preserve upstream attribution, copyright, MIT licence and Git history. Never misrepresent upstream screenshots as our own.
- Stage code/packaging migrations in a dedicated PR with versioned configuration and backward compatibility. Do not globally replace internal module, crate, protocol, environment or config identifiers.
- Decide separate MSI upgrade identity, installation directory, data isolation and legacy uninstall behavior; never overwrite upstream installations silently.
- Migrate product-facing UI, icon assets, CLI alias, MCP docs, installer metadata, release artefacts and URLs after tests exist. Keep old interfaces where useful with documented migration.
- Audit upstream release/download/update URLs and inherited sponsor links before distributing; do not auto-download an upstream update into DeskSaarthi or imply sponsorship.
- Do not claim official association with upstream or OpenAI; confirm name/trademark/domain before commercial launch (GitHub name availability alone is insufficient).
