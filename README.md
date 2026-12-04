<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/readme/logo-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="docs/images/readme/logo-light.svg" />
    <img src="docs/images/readme/logo-light.svg" alt="Flurix Skills" width="88" height="88" />
  </picture>
</p>

<h1 align="center">Flurix Skills</h1>

<p align="center">
  Catálogo abierto de <a href="https://agentskills.io/">Agent Skills</a> nacidos de experiencia real.<br />
  Compatible con <b>Cursor</b> y <b>Claude Code</b>.
</p>

<p align="center">
  <a href="https://github.com/emanriquez/flurix-skills/stargazers"><img src="https://img.shields.io/github/stars/emanriquez/flurix-skills?style=flat&label=stars&color=0F766E" alt="GitHub stars" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-0F766E.svg" alt="MIT license" /></a>
  <img src="https://img.shields.io/badge/skills-10-0F766E.svg" alt="10 skills" />
  <img src="https://img.shields.io/badge/Cursor-compatible-111827.svg" alt="Cursor compatible" />
  <img src="https://img.shields.io/badge/Claude%20Code-compatible-111827.svg" alt="Claude Code compatible" />
  <a href="https://agentskills.io/"><img src="https://img.shields.io/badge/format-Agent%20Skills-134E4A.svg" alt="Agent Skills format" /></a>
</p>

<p align="center">
  <a href="#install"><b>Install</b></a>
  &nbsp;·&nbsp;
  <a href="#catalog">Catalog</a>
  &nbsp;·&nbsp;
  <a href="docs/install-cursor-claude.md">Docs</a>
  &nbsp;·&nbsp;
  <a href="CONTRIBUTING.md">Contributing</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/emanriquez/flurix-skills/issues">Issues</a>
</p>

---

## About

Este catálogo nace de **experiencia real de trabajo**, no de teoría aislada. Lo compartimos para **inspirar** a equipos y developers a construir sistemas **responsables, limpios y seguros**, con mejores prácticas que se puedan aplicar de verdad.

Solo publicamos skills que **hoy estamos usando** (o acabamos de validar en proyectos propios). Si algo deja de servirnos, lo depuramos. La idea no es acumular ruido: es transferir oficio — arquitectura, producto, seguridad, email, mobile — para que otros avancen más rápido sin reinventar los mismos errores.

Estructura inspirada en catálogos como [claude-code-templates](https://github.com/davila7/claude-code-templates), enfocada en skills reutilizables (`SKILL.md` + referencias).

| Principio | Qué significa aquí |
|-----------|-------------------|
| **Experiencia vivida** | Skills sacados de repos y productos en producción |
| **Responsable** | Seguridad, compliance y límites explícitos en las instrucciones |
| **Limpio** | Arquitectura y UX con reglas claras, sin ruido de catálogo |
| **Seguro** | Sin secretos en el repo; tokens solo por env en runtime |

## Install

Un comando con el [Skills CLI](https://skills.sh/):

```bash
# Todo el catálogo
npx skills add emanriquez/flurix-skills

# Un skill
npx skills add emanriquez/flurix-skills@repo-analyzer
npx skills add emanriquez/flurix-skills@backoffice-best-practices
npx skills add emanriquez/flurix-skills@android-antifrida
```

<details>
<summary>Instalación manual (Cursor / Claude Code)</summary>

| Tool | Destino |
|------|---------|
| Cursor (proyecto) | `.cursor/skills/<nombre>/` |
| Cursor (personal) | `~/.cursor/skills/<nombre>/` |
| Claude Code (proyecto) | `.claude/skills/<nombre>/` |
| Claude Code (personal) | `~/.claude/skills/<nombre>/` |

```bash
cp -R skills/repo-analyzer .cursor/skills/
# o
cp -R skills/repo-analyzer .claude/skills/
```

Guía completa: [docs/install-cursor-claude.md](docs/install-cursor-claude.md)

</details>

## Catalog

Skills en layout **plano** bajo `skills/<name>/` (requerido por `npx skills`). Las categorías son solo para navegar.

### Product & UX

| Skill | Descripción |
|-------|-------------|
| [backoffice-best-practices](skills/backoffice-best-practices/) | Admin/CRM denso: auth shell, sidebar, DataTables, fichas, soft-delete, toasts |

### Engineering

| Skill | Descripción |
|-------|-------------|
| [frontend-architecture-best-practices](skills/frontend-architecture-best-practices/) | Feature folders, API/session compartidos, route gates, contracts package |
| [repo-analyzer](skills/repo-analyzer/) | CLI [code-analyzer](https://github.com/emanriquez/code-analyzer): evidence pack, SCA/SAST, score VC |

### Email

| Skill | Descripción |
|-------|-------------|
| [agent-email-inbox](skills/agent-email-inbox/) | Inbound email → acciones con patrones de seguridad (upstream Resend) |
| [email-best-practices](skills/email-best-practices/) | Deliverability, SPF/DKIM/DMARC, compliance, accesibilidad |
| [react-email](skills/react-email/) | Templates HTML con React Email |
| [resend](skills/resend/) | API Resend: envío, inbound, templates, webhooks |
| [resend-cli](skills/resend-cli/) | Operar Resend desde terminal / CI |

### Security

| Skill | Descripción |
|-------|-------------|
| [android-antifrida](skills/android-antifrida/) | Integrar [AntiFrida](https://github.com/emanriquez/Android-AntiFrida) (detección Frida/hooking) |
| [post-quantum-crypto](skills/post-quantum-crypto/) | Auditoría y plan de migración PQC (TLS, ML-KEM, HNDL) |

## Layout

```text
flurix-skills/
├── skills/
│   └── <skill-name>/
│       ├── SKILL.md       # requerido
│       ├── references/    # opcional
│       └── scripts/       # opcional
├── docs/
├── other/                 # staging (aún no catalogado)
├── CONTRIBUTING.md
└── README.md
```

Cómo agregar uno nuevo: [docs/adding-a-skill.md](docs/adding-a-skill.md).

## Contributing

Las contribuciones son bienvenidas cuando aportan **oficio usable**.

1. Fork / clone  
2. Añade `skills/<nombre>/SKILL.md`  
3. Actualiza la tabla del catálogo en este README  
4. Abre un PR  

Ver [CONTRIBUTING.md](CONTRIBUTING.md). Borradores → `other/` hasta que estén listos.

## Attribution

Skills de email basados en el trabajo abierto de [Resend](https://resend.com/agent-skills). Revisa `metadata.source` / license en cada `SKILL.md`. Si solo necesitas el paquete Resend al día, preferir upstream.

## License

[MIT](LICENSE) — salvo que un skill declare otra licencia en su frontmatter.

---

<p align="center">
  <sub>Hecho para compartir oficio · sistemas responsables, limpios y seguros</sub>
</p>
