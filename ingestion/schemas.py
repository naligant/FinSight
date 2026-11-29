"""Pydantic contracts for raw records.

Extractors validate every payload with these models. Invalid records are
quarantined instead of landing in the lake.
"""

from datetime import date, datetime
from typing import Any, Literal, Self, TypeVar

from pydantic import BaseModel, Field, ValidationError, field_validator, model_validator

ModelT = TypeVar("ModelT", bound=BaseModel)

FormType = Literal["10-K", "10-Q"]
FiscalPeriod = Literal["FY", "Q1", "Q2", "Q3", "Q4"]
FredSeriesId = Literal["CPIAUCSL", "FEDFUNDS", "DGS10", "UNRATE"]


class FilingSubmission(BaseModel):
    accession_number: str = Field(pattern=r"^\d{10}-\d{2}-\d{6}$")
    ticker: str
    cik: str = Field(pattern=r"^\d{10}$")
    form_type: FormType
    filed_date: date
    fiscal_year: int
    primary_document_url: str


class CompanyFact(BaseModel):
    ticker: str
    cik: str = Field(pattern=r"^\d{10}$")
    taxonomy: str
    concept: str
    unit: str
    fiscal_year: int
    fiscal_period: FiscalPeriod
    filed_date: date
    value: float


class FredObservation(BaseModel):
    series_id: FredSeriesId
    observation_date: date
    value: float


class DailyBar(BaseModel):
    ticker: str
    trade_date: date
    open: float
    high: float
    low: float
    close: float
    volume: int

    @field_validator("open", "high", "low", "close")
    @classmethod
    def must_be_positive(cls, value: float) -> float:
        if value <= 0:
            raise ValueError("prices must be > 0")
        return value

    @field_validator("volume")
    @classmethod
    def volume_non_negative(cls, value: int) -> int:
        if value < 0:
            raise ValueError("volume must be >= 0")
        return value

    @model_validator(mode="after")
    def high_low_consistency(self) -> Self:
        if self.high < max(self.open, self.close, self.low):
            raise ValueError("high must be >= open, close, and low")
        if self.low > min(self.open, self.close, self.high):
            raise ValueError("low must be <= open, close, and high")
        return self


class Trade(BaseModel):
    ticker: str
    price: float
    size: int
    exchanged_at: datetime

    @field_validator("price")
    @classmethod
    def price_positive(cls, value: float) -> float:
        if value <= 0:
            raise ValueError("price must be > 0")
        return value

    @field_validator("size")
    @classmethod
    def size_positive(cls, value: int) -> int:
        if value <= 0:
            raise ValueError("size must be > 0")
        return value


def split_valid(
    model: type[ModelT],
    records: list[dict[str, Any]],
) -> tuple[list[ModelT], list[dict[str, Any]]]:
    """Accept records that match the contract and quarantine the rest."""
    valid: list[ModelT] = []
    rejected: list[dict[str, Any]] = []
    for record in records:
        try:
            valid.append(model.model_validate(record))
        except ValidationError as exc:
            rejected.append({"record": record, "errors": exc.errors()})
    return valid, rejected
