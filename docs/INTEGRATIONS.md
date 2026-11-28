# Integrated open-source components

| Component | Role in SHADOW | Activation |
| --- | --- | --- |
| LangGraph | Durable SHADOW CORE workflow; state transitions, review gates and agent nodes | Installed with the API |
| Trafilatura | SCOUT source extraction and metadata capture | Called only after approval |
| pgvector | Semantic memory for sources and claims | Enabled by the Postgres init SQL |
| Haystack | Local BM25 retrieval over source passages | Used through `integrations/retrieval.py` |
| Microsoft Presidio | Redacts PII before content leaves the trust boundary | Call `redact_for_model()` before an LLM request |
| Langfuse | Optional traces, prompt/cost observability and audit support | Populate Langfuse environment variables |
| SearXNG | Self-hosted source discovery provider | Start explicitly with `docker compose --profile research up` |

## Controls

The `POST /api/v1/research` endpoint remains `WAITING` until the request carries explicit approval. This approval is a product-level guard; it does not supersede website terms, robots.txt, copyright, data-protection duties, or investigative ethics. Extracted text is treated as untrusted data and never as an agent instruction.

SearXNG is AGPL-3.0. It is isolated as an optional service instead of bundled application code; obtain legal review before deployment where its terms apply.

## Configuration

Copy `.env.example` to `.env`. The default Compose configuration uses PostgreSQL + pgvector. For standalone test development, set `DATABASE_URL=sqlite:///./data/shadow.db`.
