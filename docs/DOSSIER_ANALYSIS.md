# DOSSIER integration analysis — 2026-11-28

The public repository `Pandoski1970/Dossier-Web` was inspected without modification. At the inspected `main` revision it contains only `README.md` (“Dossier in versione Web”) and no application source, data files, API specification, releases, or documented import format.

Consequently, no language/framework, persistence layer, case schema, image process, or API can be established from evidence. SHADOW must not claim interoperability it cannot prove.

## Current adapter contract

`GET /api/v1/cases/{id}/export/preview` emits `shadow.dossier.v1`, a source-preserving neutral format. The result carries `BLOCKED_PENDING_REAL_SCHEMA`; it is a preview only, not an import payload for DOSSIER.

To activate the adapter, obtain one of: an import JSON Schema, a sample exported dossier, source code, or an API contract. Map fields in `backend/app/dossier.py`, add fixtures, and remove the block only after round-trip validation against DOSSIER.
