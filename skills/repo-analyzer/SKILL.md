---
name: repo-analyzer
description: >-
  Run and interpret Repo Analyzer (emanriquez/code-analyzer): Python CLI that
  scans a git repo and builds a standardized evidence pack — stack detection,
  dependencies, SAST/SCA, tests/coverage, LOC metrics, AI docs/diagrams, and a
  VC-Ready Engineering Score (0–100). Use when the user mentions code-analyzer,
  repo-analyzer, evidence pack, due diligence técnica, engineering score,
  compliance pack, C4 Mermaid from a repo, or auditing a codebase for investors.
license: MIT
metadata:
  author: flurix
  version: "1.0.0"
  last-reviewed: "2026-12-04"
---

# Repo Analyzer (code-analyzer)

Operate **[emanriquez/code-analyzer](https://github.com/emanriquez/code-analyzer)** — CLI `repo-analyzer` / `python repo_analyzer.py` that produces an **evidence pack** for technical DD, compliance, or internal audits.

MIT-licensed. Python 3.8+.

## When to use

- Generate an evidence pack for a repo  
- VC / investor engineering diligence  
- Security + dependency snapshot (Snyk Code, npm audit, safety, pip-audit)  
- Engineering maturity score 0–100  
- AI README / runbook / architecture + C4 Mermaid  

## Install

```bash
git clone https://github.com/emanriquez/code-analyzer.git
cd code-analyzer
pip install -e .
```

Requires **Git** on PATH. Optional: `SNYK_TOKEN`, `OPENAI_API_KEY` / `GEMINI_API_KEY`, upload env vars.

## Quick commands

```bash
# Minimal
python repo_analyzer.py --repo /path/to/repo --out ./evidence

# Security + AI docs (Spanish)
export SNYK_TOKEN=...
export OPENAI_API_KEY=sk-...
python repo_analyzer.py \
  --repo /path/to/repo \
  --out ./evidence \
  --snyk-token "$SNYK_TOKEN" \
  --openai-token "$OPENAI_API_KEY" \
  --language es \
  --verbose

# Gemini instead of OpenAI
python repo_analyzer.py --repo . --out ./evidence \
  --gemini-token "$GEMINI_API_KEY" --ai-provider gemini --language es

# Upload pack
python repo_analyzer.py --repo . --out ./evidence \
  --upload-url https://api.example.com \
  --upload-token "$EVIDENCE_UPLOAD_TOKEN" \
  --upload-method zip
```

Equivalent entrypoint after install: `repo-analyzer ...`.

## Pipeline (order)

1. `StackDetector` — language, frameworks, package manager, TS/mobile  
2. `DependencyParser` — manifests + lockfiles  
3. `RepoFactsCollector` — git name, SHA, remote, tags  
4. `SecurityAnalyzer` — SAST (Snyk) + SCA  
5. `QualityAnalyzer` — tests + coverage when detectable  
6. `MetricsCollector` — LOC / languages  
7. `EvidenceGenerator` → pack on disk  
8. Optional: `AIDocGenerator`, `ScoringSystem`, `EvidenceUploader`  

## Evidence pack layout

```text
evidence/
├── summary.json
├── dependencies.json
├── repo_facts.json
├── score.json              # VC-Ready Engineering Score
├── SHA256SUMS
├── metrics/                # cloc, languages
├── quality/                # tests, coverage
├── security/               # deps-sca
├── change/                 # commits, changelog
├── docs/                   # README.enriched, runbook, architecture
├── diagrams/               # c4_*.mmd, sequence.puml
└── build/build.json
```

## Score model

Defined in repo root [`metrica.json`](https://github.com/emanriquez/code-analyzer/blob/main/metrica.json) — edit weights without code changes.

Dimensions (default weights): velocity 0.2 · stability 0.15 · scalability 0.15 · security 0.15 · maintainability 0.15 · bus_factor 0.1 · governance 0.1.

Output: `score.json` (0–100). Missing inputs lower/omit metrics — interpret with gaps, don’t invent deploy history.

## Flags cheat sheet

| Area | Flags / env |
|------|-------------|
| Core | `--repo` / `-r`, `--out` / `-o`, `--verbose` |
| Build meta | `--repo-name`, `--commit-sha`, `--build-id` (+ CI env) |
| Security | `--snyk-token` / `SNYK_TOKEN` |
| AI | `--openai-token`, `--gemini-token`, `--ai-provider`, `--language`, `--no-cache` |
| Upload | `--upload-url`, `--upload-token`, `--upload-method` zip\|individual, `--upload-auth-type` |

Tokens: never log values; verbose only shows “configured”. No hardcoded secrets in the tool.

## Agent workflow

```
Repo Analyzer progress:
- [ ] 1. Confirm target repo path + git checkout
- [ ] 2. Install CLI if missing (pip install -e .)
- [ ] 3. Decide depth: metrics-only vs +security vs +AI docs vs +upload
- [ ] 4. Set env tokens only as needed (never commit them)
- [ ] 5. Run analyzer → inspect summary.json + score.json
- [ ] 6. Summarize stack, risk (SCA/SAST), score gaps, next fixes
- [ ] 7. Point humans to docs/ and diagrams/ for narrative DD
```

## Agent rules

1. Prefer this CLI over ad-hoc “scan the repo” scripts when an evidence pack or score is the goal.  
2. Do not claim a full security audit if Snyk/SCA tools were skipped.  
3. Treat AI docs as **drafts** — verify against real architecture.  
4. When summarizing for VC/compliance, cite pack files (`score.json`, `security/deps-sca.json`).  
5. Source of truth: https://github.com/emanriquez/code-analyzer  

## CI sketch

Wire in GitHub Actions / Azure DevOps with repo path, `SNYK_TOKEN`, optional OpenAI, artifact upload of `--out`. Prefer env vars over inline secrets. See upstream README for a fuller Actions example.
