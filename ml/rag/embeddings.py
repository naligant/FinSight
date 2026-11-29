"""Embed new chunks and upsert them into pgvector.

The table DDL is in schema.sql. Its vector dimension has to match EMBEDDING_MODEL,
so the table is not created until that model is chosen.
"""

from ml.rag.chunking import FilingChunk


def embed_chunks(chunks: list[FilingChunk]) -> int:
    """Embed the given chunks. Returns how many rows were written."""
    raise NotImplementedError(f"Chunk embedder is not implemented yet ({len(chunks)} chunks).")
