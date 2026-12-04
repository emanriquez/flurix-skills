# Flurix Skills

Catálogo público de **Agent Skills** para developers — compatible con **Cursor** y **Claude Code**.

Formato: [Agent Skills](https://agentskills.io/) (`SKILL.md` + recursos opcionales).  
Inspirado en la organización por categorías de [claude-code-templates](https://github.com/davila7/claude-code-templates), sin el CLI/marketplace completo (aún).

## Install

```bash
# Todo el catálogo
npx skills add emanriquez/flurix-skills

# Un skill
npx skills add emanriquez/flurix-skills@resend
npx skills add emanriquez/flurix-skills@post-quantum-crypto
```

Copiar a mano (proyecto):

| Tool        | Destino              |
|-------------|----------------------|
| Cursor      | `.cursor/skills/`    |
| Claude Code | `.claude/skills/`    |

Guía completa: [docs/install-cursor-claude.md](docs/install-cursor-claude.md)

## Catalog

Skills live **flat** under `skills/<name>/` (required by `npx skills`). Categories below are only for browsing.

### product / ux

| Skill | Description |
|-------|-------------|
| [backoffice-best-practices](skills/backoffice-best-practices/) | Premium dense admin/CRM UX: auth shell, sidebar, DataTables, entity fichas, soft-delete, toasts. Brand-agnostic. |

### engineering

| Skill | Description |
|-------|-------------|
| [frontend-architecture-best-practices](skills/frontend-architecture-best-practices/) | React/Vite feature folders, shared API/session, route gates, contracts package, admin vs client split. |

### email

| Skill | Description |
|-------|-------------|
| [agent-email-inbox](skills/agent-email-inbox/) | Inbound email → actions with security patterns (allowlists, sandboxed processing). Upstream: Resend. |
| [email-best-practices](skills/email-best-practices/) | Deliverability, SPF/DKIM/DMARC, compliance, accessibility. Upstream: Resend. |
| [react-email](skills/react-email/) | HTML email templates with React Email. Upstream: Resend. |
| [resend](skills/resend/) | Resend API — send, receive, templates, domains, webhooks. Upstream: Resend. |
| [resend-cli](skills/resend-cli/) | Operate Resend from the terminal / CI. Upstream: Resend. |

### security

| Skill | Description |
|-------|-------------|
| [android-antifrida](skills/android-antifrida/) | Integrate AntiFrida (Frida/hooking/debugger detection) into Android apps. Source: [emanriquez/Android-AntiFrida](https://github.com/emanriquez/Android-AntiFrida). |
| [post-quantum-crypto](skills/post-quantum-crypto/) | Audit and plan PQC migration (TLS, ML-KEM, HNDL risk). |

## Layout

```text
skills/
  <skill-name>/
    SKILL.md
    references/   # optional
    scripts/      # optional
other/            # staging (not catalogued yet)
docs/
```

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/adding-a-skill.md](docs/adding-a-skill.md).

Drafts go in `other/` → promote to `skills/<skill-name>/` when ready.

## Attribution

Email skills are based on open skills from [Resend](https://resend.com/agent-skills). Check each skill’s `metadata.source` / license in `SKILL.md`. Prefer upstream when you only need the latest Resend package.

## License

MIT — see [LICENSE](LICENSE). Individual skills may declare their own license in frontmatter.
