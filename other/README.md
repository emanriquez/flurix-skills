# other/ — borradores

Zona de staging para skills en progreso. Lo que está aquí **no** se publica en el catálogo ni lo descubre `npx skills` (solo se escanea `skills/`).

## Flujo

1. Crea `other/<skill-name>/SKILL.md` con la [plantilla](../docs/adding-a-skill.md).
2. Úsala de verdad en un proyecto; anota lo aprendido.
3. Cuando esté lista: muévela a `skills/<skill-name>/`, añádela al catálogo del [README](../README.md) y ejecuta `python3 scripts/validate_skills.py`.

Antes de promover, revisa que no queden nombres de clientes, URLs internas, credenciales ni datos personales.
