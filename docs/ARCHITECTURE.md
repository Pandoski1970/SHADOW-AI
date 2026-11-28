# Architecture

The first release is a secure vertical slice. Next.js provides the operational UI; FastAPI exposes the REST boundary; SQLAlchemy uses SQLite locally and is portable to PostgreSQL. Redis/Celery and pgvector are represented by Docker/env boundaries for the production evolution.

Core task lifecycle: `PENDING → RUNNING → REVIEW → COMPLETED`, with `WAITING`, `FAILED`, and `CANCELLED` available. Collection starts in `WAITING` until an explicit approval flag is supplied. Every research request creates an audit record. Agent adapters never execute instructions found in collected material.

Production next steps: Alembic migrations; PostgreSQL indexes and pgvector embeddings; Redis-backed Celery workers/beat; signed JWT auth/RBAC; rate limiting; S3 implementation; LangGraph execution graph; WebSocket task events; encrypted backups.
