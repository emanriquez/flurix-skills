# Contributing to Flurix Skills

Thanks for helping grow a public catalog of Agent Skills for **Cursor** and **Claude Code**.

## What belongs here

Reusable skills for **developers in general**: workflows, APIs, security, email, testing, DevOps, etc.

Inspired by [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates), but this repo stays focused on skills (not a full CLI/marketplace yet).

## Quick path

1. Fork / clone `emanriquez/flurix-skills`
2. Add `skills/<skill-name>/SKILL.md` (flat layout — see [docs/adding-a-skill.md](docs/adding-a-skill.md))
3. Update the catalog table in [README.md](README.md) under the right topic
4. Open a PR with one skill (or one small related set)

## Quality bar

- Clear `description` (what + when)
- Concrete examples when quality depends on style
- No API keys, tokens, or private customer data
- Attribute upstream skills (`metadata.source`, license)

## Staging

Use `other/` for drafts. Promote to `skills/` when ready for the catalog.

## License

Contributions are under the MIT License unless a skill declares otherwise in its frontmatter.