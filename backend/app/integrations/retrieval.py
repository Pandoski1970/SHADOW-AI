"""Haystack-backed, in-process source retrieval with no external model requirement."""
import os
# Disable anonymous framework telemetry before Haystack is imported.
os.environ.setdefault("HAYSTACK_TELEMETRY_ENABLED", "false")
from haystack import Document
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever
from haystack.document_stores.in_memory import InMemoryDocumentStore

def retrieve(query: str, documents: list[dict], top_k: int = 5) -> list[dict]:
    store = InMemoryDocumentStore()
    store.write_documents([Document(content=d["text"], meta={"source_id": d["source_id"]}) for d in documents])
    results = InMemoryBM25Retriever(document_store=store).run(query=query, top_k=top_k)["documents"]
    return [{"text": d.content, "source_id": d.meta["source_id"], "score": d.score} for d in results]
