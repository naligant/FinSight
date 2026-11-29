"""Request and response models for the forecast API."""

from pydantic import BaseModel, Field


class ForecastRequest(BaseModel):
    ticker: str = Field(min_length=1)
    horizon_days: int = Field(default=5, ge=1, le=30)


class ForecastResponse(BaseModel):
    ticker: str
    horizon_days: int
    prediction: float
    model_version: str
