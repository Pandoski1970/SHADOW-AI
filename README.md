# SHADOW AI

An independent, source-first investigation workspace for true-crime research. It records claims with explicit epistemic status and never turns a hypothesis into a fact.

## Included vertical slice

- FastAPI REST service with cases, sourced claims, tasks, audit logging and export preview.
- SHADOW CORE task orchestration and six defined agents; SCOUT is operational in safe, provider-ready mode.
- Premium responsive Next.js Command Center.
- Human-approval gate for external collection; no external search runs by default.
- Docker Compose, local SQLite development, tests and Dossier integration analysis.
- LangGraph orchestration, Trafilatura extraction, pgvector memory, Haystack retrieval, Presidio PII redaction, Langfuse tracing and optional SearXNG discovery.

## Run locally

```bash
cp .env.example .env
docker compose up --build
```

Open `http://localhost:3000`; API docs are at `http://localhost:8000/docs`.

For backend-only development: `cd backend && python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt && uvicorn app.main:app --reload`.

## Test

```bash
cd backend && pytest -q
```

## Data integrity and autonomy

Claims use exactly `CONFIRMED`, `DOCUMENTED`, `TESTIMONY`, `HYPOTHESIS`, `DISPUTED`, or `UNVERIFIED`. Confirmed/documented claims must cite a source before a valid export. Publication, deletion and external distribution remain intentionally unimplemented pending authentication/RBAC and explicit human workflows.

## Dossier status

See [the evidence-based integration analysis](docs/DOSSIER_ANALYSIS.md). DOSSIER’s public repository currently has no observable technical contract, so the adapter is deliberately blocked from declaring compatibility.

## Open-source integrations

The integration boundaries, activation model and licence-sensitive SearXNG deployment are documented in [INTEGRATIONS.md](docs/INTEGRATIONS.md). To enable self-hosted discovery, use `docker compose --profile research up`; it is never started by default.

## Roadmap

1. Add PostgreSQL/pgvector migrations and repository layer.
2. Configure a vetted search provider and implement the SCOUT connector with domain policy, rate limits and deduplication.
3. Implement LangGraph workflows for Investigator through Auditor and WebSocket progress.
4. Add users, RBAC, approval queue, Celery/Beat scheduler and budgets.
5. Implement media licensing workflow, S3 storage, ZIP/CSV/Markdown exports after Dossier contract discovery.
