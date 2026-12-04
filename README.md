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
  <img src="https://img.shields.io/badge/skills-15-0F766E.svg" alt="15 skills" />
  <img src="https://img.shields.io/badge/Cursor-compatible-111827.svg" alt="Cursor compatible" />
  <img src="https://img.shields.io/badge/Claude%20Code-compatible-111827.svg" alt="Claude Code compatible" />
  <a href="https://agentskills.io/"><img src="https://img.shields.io/badge/format-Agent%20Skills-134E4A.svg" alt="Agent Skills format" /></a>
</p>

<p align="center">
  <a href="#install"><b>Install</b></a>
  &nbsp;·&nbsp;
  <a href="#catalog">Catalog</a>
  &nbsp;·&nbsp;
  <a href="#recommended">Recommended</a>
  &nbsp;·&nbsp;
  <a href="#mcp-kapso">MCP</a>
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
npx skills add emanriquez/flurix-skills@ui-ux-pro-max
npx skills add emanriquez/flurix-skills@kapso
npx skills add emanriquez/flurix-skills@backoffice-best-practices
```

<details>
<summary>Skills oficiales de Kapso (complemento)</summary>

Para workflows profundos de integración WhatsApp, Kapso publica su propio catálogo:

```bash
npx skills add gokapso/agent-skills
```

El skill [`kapso`](skills/kapso/) de este repo es el **hub** (MCP + CLI + cuándo usar qué). Los de `gokapso` cubren integrate / automate / observe / calling.

</details>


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

## MCP (Kapso)

Usamos [Kapso](https://kapso.ai) para WhatsApp. En el repo hay un ejemplo listo para Cursor/Claude:

- [`.mcp.json.example`](.mcp.json.example) — Docs MCP + Project MCP  
- [`.env.example`](.env.example) — `KAPSO_API_KEY` (nunca commitear la real)

| Server | URL | Para qué |
|--------|-----|----------|
| **kapso-docs** | `https://docs.kapso.ai/mcp` | Documentación (sin secretos) |
| **kapso** | `https://api.kapso.ai/mcp` | Operar el proyecto (mensajes, números, webhooks…) |

Copia el ejemplo a tu config MCP de Cursor y exporta `KAPSO_API_KEY` solo si necesitas Project MCP. Empieza en **read-only**. Guía: [skills/kapso](skills/kapso/) · [docs Kapso MCP](https://docs.kapso.ai/docs/whatsapp/mcp).

## Catalog

Skills en layout **plano** bajo `skills/<name>/` (requerido por `npx skills`). Las categorías son solo para navegar.

### WhatsApp / Kapso

| Skill | Descripción |
|-------|-------------|
| [kapso](skills/kapso/) | Hub Kapso: Project MCP, Docs MCP, CLI, seguridad; apunta a [gokapso/agent-skills](https://github.com/gokapso/agent-skills) |

### Product & UX

| Skill | Descripción |
|-------|-------------|
| [ui-ux-pro-max](skills/ui-ux-pro-max/) | Design intelligence (estilos, paletas, tipografía, UX). Upstream: [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [diagram-design](skills/diagram-design/) | Hub → [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design): diagramas HTML+SVG editoriales |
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
| [react-native-security-best-practices](skills/react-native-security-best-practices/) | RASP, anti-tamper, TLS/cleartext, Keychain, ProGuard, permisos (sin marca ni secretos) |
| [app-store-compliance](skills/app-store-compliance/) | Hub → [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance): Store/Play pre-submit |
| [android-antifrida](skills/android-antifrida/) | Integrar [AntiFrida](https://github.com/emanriquez/Android-AntiFrida) (detección Frida/hooking) |
| [post-quantum-crypto](skills/post-quantum-crypto/) | Auditoría y plan de migración PQC (TLS, ML-KEM, HNDL) |

## Recommended

Skills/herramientas de [trending](https://github.com/trending) (diario + [mensual](https://github.com/trending?since=monthly)) que encajan con el criterio Flurix. Detalle: [docs/recommended-skills.md](docs/recommended-skills.md).

```bash
npx skills add mjmirza/app-store-compliance@app-store-compliance
npx skills add cathrynlavery/diagram-design
npx skills add mattpocock/skills          # ingeniería composable
npx skills add gokapso/agent-skills       # WhatsApp (junto a nuestro hub kapso)
```

También útiles: [obra/superpowers](https://github.com/obra/superpowers), [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills), [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser), [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill), MCP [Chrome DevTools](https://github.com/ChromeDevTools/chrome-devtools-mcp) / [Infisical](https://github.com/Infisical/infisical).

No catalogamos bundles ofensivos de red-team ni hunters OSINT: chocan con el posicionamiento de sistemas responsables.

## Layout

```text
flurix-skills/
├── skills/
│   └── <skill-name>/
│       ├── SKILL.md       # requerido
│       ├── references/    # opcional
│       └── scripts/       # opcional
├── docs/
├── .mcp.json.example      # Kapso Docs + Project MCP
├── .env.example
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

- Skills de email: [Resend](https://resend.com/agent-skills).
- [ui-ux-pro-max](skills/ui-ux-pro-max/): [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (MIT).
- Hubs [app-store-compliance](skills/app-store-compliance/), [diagram-design](skills/diagram-design/): apuntan a upstream (no vendor del playbook completo).

Revisa `metadata.source` / license en cada `SKILL.md`. Si solo necesitas el paquete al día, preferir upstream.

## License

[MIT](LICENSE) — salvo que un skill declare otra licencia en su frontmatter.

---

<p align="center">
  <sub>Hecho para compartir oficio · sistemas responsables, limpios y seguros</sub>
</p>
