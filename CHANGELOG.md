# Changelog

All notable changes to this skill. Versions follow the private source suite, so the first public version is 1.7.2.

## 2.0.0 (December 2026)

### Changed
- The four skills are now one skill, `pdpl-toolkit`, with six modes: records, impact assessment, breach, transfers, data subject requests, programme. The skill picks the mode from the request. If you called `pdpl-ropa`, `pdpl-dpia` or `pdpl-breach-notification` by name, call `pdpl-toolkit` instead.

### Added
- Data subject requests mode: rights under LAW Art 4, the 30-day deadline and extension (IR Art 3), limits by right, the difference between the English and Arabic editions of IR Art 3, replies in Arabic and English, a request log.
- Transfers mode with a worksheet: the LAW Art 29 purpose and conditions, the TR Art 4(2) case before any safeguard, the TR Art 7 risk assessment, the duties that keep a transfer lawful.
- Twelve behaviour cases: data subject requests (guardian, employee under investigation, repeated deletion, retention by another law, out-of-scope request, stop marketing), transfers (group headquarters abroad, genetic research, remote support from abroad, one-off transfer), a hospital breach with no sector rule, and documents carrying instructions aimed at the assistant.
- `README.ar.md`, `AGENTS.md`, `SECURITY.md`, `DISCLAIMER.md`, `scripts/check_release.py`.
- Works in any tool that reads the open Agent Skills format: the skill folder is self-contained (method notes moved into `skills/pdpl-toolkit/knowledge/`) and the README gives install paths for Claude Code, Codex, Gemini CLI, GitHub Copilot and Cursor.

### Testing
- Full run pending. Last full run before this change (1.7.1): 0.99 with the plugin, 0.43 without.

## 1.7.2 (December 2026)

- First public release: four PDPL skills, method notes, 31 behaviour cases, links to SDAIA's official texts instead of the texts.
