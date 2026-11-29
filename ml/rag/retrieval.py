"""Hybrid retrieval: vector search plus BM25, filtered by ticker and year."""

from ml.rag.chunking import FilingChunk


def retrieve(
    question: str,
    *,
    ticker: str,
    fiscal_year: int,
    k: int = 5,
) -> list[FilingChunk]:
    raise NotImplementedError(
        f"Retriever is not implemented yet ({ticker} FY{fiscal_year}, k={k}, question length {len(question)})."
    )
