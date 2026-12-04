# Install skills in Cursor and Claude Code

This repo follows the [Agent Skills](https://agentskills.io/) format: each skill is a folder with a `SKILL.md`.

## Option A — Skills CLI (recommended)

Works for Cursor and other agents that use the open skills ecosystem:

```bash
# Install the whole catalog
npx skills add emanriquez/flurix-skills

# Or one skill (folder name)
npx skills add emanriquez/flurix-skills@post-quantum-crypto
npx skills add emanriquez/flurix-skills@resend
```

Browse the ecosystem: [skills.sh](https://skills.sh/)

## Option B — Cursor (project skill)

Copy a skill into the project so everyone on the repo gets it:

```bash
mkdir -p .cursor/skills
cp -R path/to/flurix-skills/skills/post-quantum-crypto .cursor/skills/
```

Personal (all projects on your machine):

```bash
mkdir -p ~/.cursor/skills
cp -R path/to/flurix-skills/skills/resend ~/.cursor/skills/
```

## Option C — Claude Code

```bash
mkdir -p .claude/skills
cp -R path/to/flurix-skills/skills/react-email .claude/skills/
```

Or personal:

```bash
mkdir -p ~/.claude/skills
cp -R path/to/flurix-skills/skills/post-quantum-crypto ~/.claude/skills/
```

## Claude Code Templates catalog (optional)

If you also use [claude-code-templates](https://github.com/davila7/claude-code-templates), mirror a skill into their `cli-tool/components/skills/{category}/{name}/` layout when you want it on aitmpl.com.

## Verify

After install, ask the agent something that matches the skill `description` (for example “audita PQC” or “envía un email con Resend”). The agent should load the matching `SKILL.md`.