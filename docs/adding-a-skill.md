# Adding a skill

## Layout

Keep skills **flat** under `skills/` so `npx skills` can discover them (same as [resend-skills](https://github.com/resend/resend-skills) and [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)). Use the root README to group by topic.

```text
skills/<skill-name>/
├── SKILL.md          # required
├── references/       # optional deep docs
├── scripts/          # optional helpers
└── examples.md       # optional
```

- `skill-name` = kebab-case, max 64 chars, must match frontmatter `name`
- Prefer one job per skill; split large topics with progressive disclosure (`references/`)

## SKILL.md template

```markdown
---
name: my-skill-name
description: >-
  What the skill does and when to use it. Include trigger terms the agent
  should match. Write in third person.
---

# My skill name

## Instructions
Step-by-step guidance.

## Examples
Concrete inputs and expected outcomes.
```

## Description rules

- Third person (“Audits TLS…” not “I audit…”)
- Include **what** and **when**
- Keep `SKILL.md` under ~500 lines; put detail in `references/`

## Catalog tags (README only)

Group new skills in the root README under a section such as **email**, **security**, **devops**, **frontend**. Do **not** nest folders by category.

Staging unfinished work in `other/` first is fine — see [other/README.md](../other/README.md).

## Checklist

- [ ] Frontmatter `name` matches folder name
- [ ] Description has trigger terms
- [ ] No secrets or private URLs
- [ ] Third-party content attributed (`metadata.source` or README note)
- [ ] Root `README.md` catalog updated (under the right topic section)
- [ ] Tested once in Cursor and/or Claude Code