# Contribuir a Flurix Skills

Gracias por ayudar a crecer un catálogo público de Agent Skills para **Cursor** y **Claude Code**.

## Qué cabe aquí

Skills reutilizables para **developers en general**: workflows, APIs, seguridad, email, testing, DevOps, etc. Priorizamos oficio propio nacido de experiencia real; las skills de terceros se copian (vendored) solo si las usamos a diario.

Inspirado en [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates), pero este repo se centra en skills (no es un CLI/marketplace completo).

## Idioma

| Dónde | Idioma |
|-------|--------|
| `README.md`, `CONTRIBUTING.md`, `docs/` | Español |
| `SKILL.md` y `references/` | Inglés (lo leen los agentes) |
| `description` | Inglés + términos disparadores en español cuando ayuden (p. ej. “migración post-cuántica”) |

## Ruta rápida

1. Fork / clone de `emanriquez/flurix-skills`
2. Añade `skills/<skill-name>/SKILL.md` (layout plano — ver [docs/adding-a-skill.md](docs/adding-a-skill.md))
3. Actualiza la tabla del catálogo en [README.md](README.md) en la sección correcta
4. Ejecuta `python3 scripts/validate_skills.py`
5. Abre un PR con una skill (o un set pequeño relacionado)

## Nivel de calidad

- `description` clara (qué + cuándo)
- Ejemplos concretos cuando la calidad depende del estilo
- `license` en el frontmatter; skills propias con `metadata.author`, `version` y `last-reviewed`
- Sin API keys, tokens, nombres de clientes ni datos privados
- Skills de terceros: sección **Attribution**, `metadata.source` y el `LICENSE` del upstream dentro de la carpeta

## Borradores

Usa [`other/`](other/) para borradores. Promuévelos a `skills/` cuando estén listos.

## Licencia

Las contribuciones son MIT salvo que la skill declare otra licencia en su frontmatter.
