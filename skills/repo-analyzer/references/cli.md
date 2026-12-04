# Repo Analyzer — CLI & env reference

Upstream: https://github.com/emanriquez/code-analyzer

## Env vars

| Variable | Purpose |
|----------|---------|
| `SNYK_TOKEN` | Snyk Code SAST |
| `OPENAI_API_KEY` | AI docs/diagrams |
| `GEMINI_API_KEY` | Alternate AI provider |
| `EVIDENCE_UPLOAD_URL` | Upload base URL |
| `EVIDENCE_UPLOAD_TOKEN` | Upload auth |
| `BUILD_REPOSITORY_NAME` | Repo name override |
| `BUILD_SOURCEVERSION` | Commit SHA |
| `BUILD_BUILDID` | Build id |

## Supported stacks (detector)

- Node: NestJS, Express, React, Next.js, Vue, Angular; npm / yarn / pnpm  
- React Native  
- Python: Django, FastAPI, Flask; pip / pipenv / poetry  

## Interpreting results for humans

1. Start with `summary.json` + `score.json`  
2. Security: `security/deps-sca.json` — severity counts, not just “passed”  
3. Quality: coverage/tests may be empty if no runner detected — say so  
4. Docs/diagrams: label as AI-assisted; reconcile with `architecture.md`  
5. Checksums: `SHA256SUMS` for pack integrity when handing to third parties  

## Adjusting the score

Edit `metrica.json` in the code-analyzer checkout: change `final_score_weights` or per-metric thresholds. Re-run the CLI; no Python changes required for weight tweaks.
