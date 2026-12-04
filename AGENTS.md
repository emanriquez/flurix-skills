# Agent notes

This repository is a catalog of [Agent Skills](https://agentskills.io/).

- Discoverable skills live in `skills/<name>/SKILL.md` (flat).
- Drafts stay in `other/` until promoted.
- When helping maintain this repo: update README catalog tables, keep descriptions trigger-rich, never commit secrets.
- Run `python3 scripts/validate_skills.py` before committing (also runs in CI).
- Own skills: `license: MIT` + `metadata.author: flurix`, `version`, `last-reviewed`. Vendored: `## Attribution`, `metadata.source`, upstream `LICENSE` file.
- Language: README/CONTRIBUTING/docs in Spanish; SKILL.md and references in English.
- Dual target: Cursor (`.cursor/skills`) and Claude Code (`.claude/skills`) via `npx skills add` or copy — see `docs/install-cursor-claude.md`.