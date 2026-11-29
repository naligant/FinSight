"""Split a filing by Item, then into 500-800 token chunks."""

from typing import Literal

from pydantic import BaseModel, Field


class FilingChunk(BaseModel):
    ticker: str
    form_type: Literal["10-K", "10-Q"]
    fiscal_year: int
    section: str
    text: str
    token_count: int = Field(ge=1, le=800)


def chunk_filing(
    text: str,
    *,
    ticker: str,
    form_type: Literal["10-K", "10-Q"],
    fiscal_year: int,
) -> list[FilingChunk]:
    """Return chunks tagged with ticker, form, year, and section."""
    raise NotImplementedError(
        f"Filing chunker is not implemented yet ({ticker} {form_type} FY{fiscal_year}, {len(text)} chars)."
    )
