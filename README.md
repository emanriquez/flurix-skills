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
  <img src="https://img.shields.io/badge/skills-49-0F766E.svg" alt="49 skills" />
  <img src="https://img.shields.io/badge/Cursor-compatible-111827.svg" alt="Cursor compatible" />
  <img src="https://img.shields.io/badge/Claude%20Code-compatible-111827.svg" alt="Claude Code compatible" />
  <a href="https://agentskills.io/"><img src="https://img.shields.io/badge/format-Agent%20Skills-134E4A.svg" alt="Agent Skills format" /></a>
</p>

<p align="center">
  <a href="#install"><b>Install</b></a>
  &nbsp;·&nbsp;
  <a href="#catalog">Catalog</a>
  &nbsp;·&nbsp;
  <a href="#also-recommended">Also recommended</a>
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

Solo publicamos skills que **hoy estamos usando** (o acabamos de validar). Incluye oficio propio Flurix y skills open-source que usamos a diario (con atribución). Si algo deja de servir, lo depuramos.

| Principio | Qué significa aquí |
|-----------|-------------------|
| **Experiencia vivida** | Skills de producción + vendored de tools que corremos |
| **Responsable** | Seguridad, compliance y límites explícitos |
| **Limpio** | Layout plano `skills/<name>/` para `npx skills` |
| **Seguro** | Sin secretos en el repo; tokens solo por env |

## Install

```bash
# Todo el catálogo
npx skills add emanriquez/flurix-skills

# Ejemplos
npx skills add emanriquez/flurix-skills@diagram-design
npx skills add emanriquez/flurix-skills@app-store-compliance
npx skills add emanriquez/flurix-skills@code-review
npx skills add emanriquez/flurix-skills@ffmpeg-skill
npx skills add emanriquez/flurix-skills@kapso
```

<details>
<summary>Instalación manual (Cursor / Claude Code)</summary>

| Tool | Destino |
|------|---------|
| Cursor (proyecto) | `.cursor/skills/<nombre>/` |
| Cursor (personal) | `~/.cursor/skills/<nombre>/` |
| Claude Code (proyecto) | `.claude/skills/<nombre>/` |
| Claude Code (personal) | `~/.claude/skills/<nombre>/` |

Guía: [docs/install-cursor-claude.md](docs/install-cursor-claude.md)

</details>

<details>
<summary>Complementos oficiales (no duplicados aquí)</summary>

```bash
npx skills add gokapso/agent-skills          # WhatsApp deep workflows
npx skills add mattpocock/skills             # updates del set engineering
npx skills add cathrynlavery/diagram-design  # updates diagramas
npx skills add mjmirza/app-store-compliance@app-store-compliance
npx skills add kajisho5/ffmpeg-skill
```

</details>

## MCP (Kapso)

- [`.mcp.json.example`](.mcp.json.example) — Docs MCP + Project MCP  
- [`.env.example`](.env.example) — `KAPSO_API_KEY` (nunca commitear la real)

| Server | URL |
|--------|-----|
| **kapso-docs** | `https://docs.kapso.ai/mcp` |
| **kapso** | `https://api.kapso.ai/mcp` |

Guía: [skills/kapso](skills/kapso/) · [docs Kapso MCP](https://docs.kapso.ai/docs/whatsapp/mcp)

## Catalog

Layout plano: `skills/<name>/SKILL.md`.

### Flurix (propios)

| Skill | Descripción |
|-------|-------------|
| [kapso](skills/kapso/) | Hub WhatsApp/Kapso (MCP + CLI); deep skills vía gokapso |
| [backoffice-best-practices](skills/backoffice-best-practices/) | Admin/CRM denso |
| [frontend-architecture-best-practices](skills/frontend-architecture-best-practices/) | Feature folders, API/session, contracts |
| [repo-analyzer](skills/repo-analyzer/) | Evidence packs / score ([code-analyzer](https://github.com/emanriquez/code-analyzer)) |
| [react-native-security-best-practices](skills/react-native-security-best-practices/) | RASP, TLS, Keychain, ProGuard |
| [android-antifrida](skills/android-antifrida/) | AntiFrida Android |
| [post-quantum-crypto](skills/post-quantum-crypto/) | Migración PQC |
| [agent-ready-docs](skills/agent-ready-docs/) | CLAUDE.md/AGENTS.md, docs/ numerados, decisiones abiertas |
| [app-security-baseline](skills/app-security-baseline/) | Checklist de seguridad web, móvil y API (auth, sesiones, multiempresa) |
| [admin-ai-assistant](skills/admin-ai-assistant/) | Asistente IA en un admin: tools con el token del usuario, escrituras con confirmación |
| [react-native-offline-first](skills/react-native-offline-first/) | Cola offline con idempotencia y vencimiento, background fetch |
| [react-native-production-ops](skills/react-native-production-ops/) | Builds por país, firma y release Android, parches, troubleshooting |
| [workspace-calendar-integrations](skills/workspace-calendar-integrations/) | Google Workspace y Microsoft 365: calendario, Meet/Teams, bots, rotación |
| [product-telemetry-plan](skills/product-telemetry-plan/) | Catálogo de eventos, sin PII, eventos críticos y cobertura en CI |

### Design & media (vendored)

| Skill | Upstream |
|-------|----------|
| [ui-ux-pro-max](skills/ui-ux-pro-max/) | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [diagram-design](skills/diagram-design/) | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) |
| [ffmpeg-skill](skills/ffmpeg-skill/) | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) |

### Mobile store (vendored)

| Skill | Upstream |
|-------|----------|
| [app-store-compliance](skills/app-store-compliance/) | [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) |
| [app-store-audit](skills/app-store-audit/) | same |

> **Licencia distinta:** estas dos usan [OpenRoots Agent License 2.3](https://openroots.org/licenses/ora/2.3) (no MIT): gratis bajo USD 20M de ingresos anuales, royalty por encima y sin permiso para entrenar modelos de IA. Además necesitan el clon del upstream para correr sus scripts.

### Compliance — seguridad, privacidad e IA (vendored)

| Skill | Descripción | Upstream |
|-------|-------------|----------|
| [iso27001](skills/iso27001/) | Gap analysis, SoA, registro de riesgos, Anexo A 2013/2022, políticas, preparación para certificación | [Sushegaad/Claude-Skills-Governance-Risk-and-Compliance](https://github.com/Sushegaad/Claude-Skills-Governance-Risk-and-Compliance) |
| [soc2](skills/soc2/) | Trust Services Criteria, Tipo I/II, matriz de controles, evidencias, políticas, riesgo de proveedores | same |
| [gdpr-compliance](skills/gdpr-compliance/) | Auditoría de código y flujos con PII, base legal, derechos de los titulares, DPA, aviso de privacidad, DPIA, transferencias | same |
| [iso27701](skills/iso27701/) | Sistema de gestión de privacidad (PIMS) 2019/2025, controles de responsable y encargado, SoA de privacidad, mapeo a GDPR | same |
| [iso42001](skills/iso42001/) | Sistema de gestión de IA (AIMS), evaluación de impacto y riesgos de IA, controles del Anexo A, ruta de certificación | same |
| [eu-ai-act](skills/eu-ai-act/) | Ley de IA de la UE: clasificación por riesgo, prácticas prohibidas, obligaciones de proveedor y usuario, transparencia de chatbots, plazos y multas | same |

> Información general de cumplimiento, no asesoría legal: la certificación ISO la emite un organismo acreditado, el informe SOC 2 una firma CPA, y GDPR y EU AI Act son leyes sin certificación oficial.

### Engineering — Matt Pocock (vendored)

De [mattpocock/skills](https://github.com/mattpocock/skills) (`skills/engineering/*`):

| Skill | Skill | Skill |
|-------|-------|-------|
| [ask-matt](skills/ask-matt/) | [code-review](skills/code-review/) | [codebase-design](skills/codebase-design/) |
| [diagnosing-bugs](skills/diagnosing-bugs/) | [domain-modeling](skills/domain-modeling/) | [grill-with-docs](skills/grill-with-docs/) |
| [implement](skills/implement/) | [implement-spec](skills/implement-spec/) | [improve-codebase-architecture](skills/improve-codebase-architecture/) |
| [pr](skills/pr/) | [prototype](skills/prototype/) | [research](skills/research/) |
| [retro](skills/retro/) | [tdd](skills/tdd/) | [to-spec](skills/to-spec/) |
| [to-tickets](skills/to-tickets/) | [triage](skills/triage/) | [wayfinder](skills/wayfinder/) |
| [wizard](skills/wizard/) | | |

### Email (Resend)

| Skill | Skill |
|-------|-------|
| [agent-email-inbox](skills/agent-email-inbox/) | [email-best-practices](skills/email-best-practices/) |
| [react-email](skills/react-email/) | [resend](skills/resend/) |
| [resend-cli](skills/resend-cli/) | |

## Also recommended

Todavía no vendored (o son MCP/productos). Detalle: [docs/recommended-skills.md](docs/recommended-skills.md).

- [obra/superpowers](https://github.com/obra/superpowers) · [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) · [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser)
- MCP: [Chrome DevTools](https://github.com/ChromeDevTools/chrome-devtools-mcp) · [Infisical](https://github.com/Infisical/infisical) · [cursor/plugins](https://github.com/cursor/plugins)

No catalogamos bundles ofensivos de red-team ni hunters OSINT.

## Layout

```text
skills/<name>/SKILL.md   # + LICENSE (vendored), references/, scripts/, assets/…
other/                   # borradores, no publicados
scripts/validate_skills.py
docs/
.mcp.json.example
```

## Contributing

1. Añade `skills/<nombre>/SKILL.md` (borradores en [`other/`](other/))  
2. Actualiza este catálogo  
3. `python3 scripts/validate_skills.py`  
4. PR  

Ver [CONTRIBUTING.md](CONTRIBUTING.md).

## Attribution

Vendored skills llevan sección **Attribution** en su `SKILL.md`, `metadata.source` y el `LICENSE` del upstream en su carpeta. Preferir upstream para updates frescos.

- Resend · nextlevelbuilder/ui-ux-pro-max-skill · cathrynlavery/diagram-design · mjmirza/app-store-compliance · mattpocock/skills · kajisho5/ffmpeg-skill

## License

[MIT](LICENSE) para contenido Flurix. Cada skill vendored conserva la licencia de su upstream (`license` en el frontmatter + `LICENSE` en su carpeta); las de app-store usan ORA-2.3.

---

<p align="center">
  <sub>Hecho para compartir oficio · sistemas responsables, limpios y seguros</sub>
</p>
