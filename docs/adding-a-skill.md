# Añadir una skill

## Layout

Mantén las skills **planas** bajo `skills/` para que `npx skills` las descubra (igual que [resend-skills](https://github.com/resend/resend-skills) y [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)). Agrupa por tema solo en el README raíz.

```text
skills/<skill-name>/
├── SKILL.md          # obligatorio
├── LICENSE           # obligatorio si la skill viene de un upstream
├── references/       # opcional: docs profundas
├── scripts/          # opcional: helpers
└── examples.md       # opcional
```

- `skill-name` = kebab-case, máx. 64 caracteres, igual al `name` del frontmatter
- Una tarea por skill; divide temas grandes con progressive disclosure (`references/`)

## Plantilla de SKILL.md (skill propia)

```markdown
---
name: my-skill-name
description: >-
  What the skill does and when to use it. Include trigger terms the agent
  should match. Write in third person.
license: MIT
metadata:
  author: flurix
  version: "1.0.0"
  last-reviewed: "YYYY-MM-DD"
---

# My skill name

## Instructions
Step-by-step guidance.

## Examples
Concrete inputs and expected outcomes.
```

Skill de terceros: `metadata.author` y `metadata.source` (URL del upstream), la `license` del upstream, una sección `## Attribution` y el archivo `LICENSE` original en la carpeta.

## Reglas de la description

- Tercera persona (“Audits TLS…”, no “I audit…”)
- Incluye **qué** y **cuándo**
- Mantén `SKILL.md` bajo ~500 líneas; el detalle va en `references/`

## Secciones del catálogo (solo README)

Agrupa las skills nuevas en el README raíz bajo una sección como **email**, **security**, **devops**, **frontend**. **No** anides carpetas por categoría.

Puedes dejar trabajo sin terminar en [`other/`](../other/README.md) primero.

## Checklist

- [ ] `name` del frontmatter = nombre de la carpeta
- [ ] La description tiene términos disparadores
- [ ] `license` declarada (y `LICENSE` del upstream si es de terceros)
- [ ] Sin secretos, URLs privadas ni datos de clientes
- [ ] Contenido de terceros con atribución (`metadata.source` + `## Attribution`)
- [ ] Catálogo del `README.md` actualizado (sección correcta)
- [ ] `python3 scripts/validate_skills.py` pasa
- [ ] Probada al menos una vez en Cursor y/o Claude Code
