# Instalar skills en Cursor y Claude Code

Este repo sigue el formato [Agent Skills](https://agentskills.io/): cada skill es una carpeta con un `SKILL.md`.

## Opción A — Skills CLI (recomendada)

Funciona con Cursor y otros agentes del ecosistema abierto de skills:

```bash
# Todo el catálogo
npx skills add emanriquez/flurix-skills

# O una skill (nombre de carpeta)
npx skills add emanriquez/flurix-skills@post-quantum-crypto
npx skills add emanriquez/flurix-skills@resend
```

Explora el ecosistema: [skills.sh](https://skills.sh/)

## Opción B — Cursor (skill de proyecto)

Copia una skill al proyecto para que todo el equipo del repo la tenga:

```bash
mkdir -p .cursor/skills
cp -R path/to/flurix-skills/skills/post-quantum-crypto .cursor/skills/
```

Personal (todos los proyectos de tu máquina):

```bash
mkdir -p ~/.cursor/skills
cp -R path/to/flurix-skills/skills/resend ~/.cursor/skills/
```

## Opción C — Claude Code

```bash
mkdir -p .claude/skills
cp -R path/to/flurix-skills/skills/react-email .claude/skills/
```

O personal:

```bash
mkdir -p ~/.claude/skills
cp -R path/to/flurix-skills/skills/post-quantum-crypto ~/.claude/skills/
```

## Catálogo Claude Code Templates (opcional)

Si también usas [claude-code-templates](https://github.com/davila7/claude-code-templates), replica la skill en su layout `cli-tool/components/skills/{category}/{name}/` cuando la quieras en aitmpl.com.

## Verificar

Tras instalar, pide al agente algo que coincida con la `description` de la skill (por ejemplo “audita PQC” o “envía un email con Resend”). El agente debería cargar el `SKILL.md` correspondiente.
