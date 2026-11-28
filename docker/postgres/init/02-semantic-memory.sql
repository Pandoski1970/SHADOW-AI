-- Application tables are created after the container init hook, so source_id is
-- intentionally a logical reference; application deletion removes embeddings.
CREATE TABLE IF NOT EXISTS source_embeddings (
  source_id BIGINT PRIMARY KEY,
  embedding vector(1536) NOT NULL,
  model TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS source_embeddings_hnsw_cosine
  ON source_embeddings USING hnsw (embedding vector_cosine_ops);
