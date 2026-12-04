---
name: diagram-design
description: >-
  Create editorial architecture, sequence, quadrant, and other diagrams as
  self-contained HTML + SVG (no Mermaid slop). Use when the user asks for
  diagrams, system architecture drawings, sequence charts, impact/effort
  matrices, or diagram-design skill. Install cathrynlavery/diagram-design for
  the full type library; this hub explains when to use it vs ui-ux-pro-max.
license: MIT
metadata:
  upstream: https://github.com/cathrynlavery/diagram-design
---

# Diagram design (hub)

Hub for **[cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)** — agent skill that outputs **one HTML+SVG file** per diagram (54 types). Editorial quality: no shadows, no generic Mermaid defaults.

Gallery: [cathrynlavery.github.io/diagram-design](https://cathrynlavery.github.io/diagram-design/) · Site: [diagramdesign.dev](https://diagramdesign.dev)

## Install upstream

```bash
npx skills add cathrynlavery/diagram-design
# same as:
npx skills add cathrynlavery/diagram-design@diagram-design
```

Claude Code marketplace (optional updates):

```text
/plugin marketplace add cathrynlavery/diagram-design
/plugin install diagram-design@diagram-design
```

## When to use this vs other Flurix skills

| Need | Skill |
|------|--------|
| Architecture / sequence / quadrant diagrams as HTML+SVG | **diagram-design** (this hub → upstream) |
| Full UI design system (colors, type, landing patterns) | `ui-ux-pro-max` |
| Dense admin/CRM UX rules | `backoffice-best-practices` |

## Agent workflow

```
Diagram progress:
- [ ] 1. Confirm diagram-design skill is installed
- [ ] 2. Pick type (architecture, sequence, quadrant, …) or let skill choose
- [ ] 3. State plan briefly; ask brand tokens if onboarding to a site
- [ ] 4. Write one self-contained .html file
- [ ] 5. User opens by double-click; export PNG/SVG if needed (upstream docs)
```

Example prompts:

- “Architecture: web, API, DB, Redis cache”  
- “Sequence: bearer call + refresh on 401”  
- “Quadrant: Q2 projects by impact vs effort”  
- “Onboard diagram-design to https://example.com” (palette/fonts)

## Agent rules

1. Prefer this skill’s HTML+SVG over dumping Mermaid unless the user insists.  
2. Keep diagrams brand-aligned when tokens exist; don’t invent a third visual language mid-docs.  
3. Official builds only from `cathrynlavery/diagram-design` — see upstream PRIVACY.md for network behavior.  
4. Do not vendor the entire type library into Flurix; install upstream for updates.
