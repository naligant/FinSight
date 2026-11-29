"""Answer from retrieved chunks only, and return citations."""

from pydantic import BaseModel

from ml.rag.chunking import FilingChunk


class Citation(BaseModel):
    ticker: str
    form_type: str
    fiscal_year: int
    section: str


class Answer(BaseModel):
    text: str
    citations: list[Citation]


def answer(question: str, chunks: list[FilingChunk]) -> Answer:
    raise NotImplementedError(
        f"Generation is not implemented yet ({len(chunks)} chunks, question length {len(question)})."
    )
