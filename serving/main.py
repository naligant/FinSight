"""Forecast API. The model is not loaded yet; /health is the only live route."""

from fastapi import FastAPI, HTTPException

from serving.schemas import ForecastRequest, ForecastResponse

app = FastAPI(title="FinSight Forecast API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/forecast", response_model=ForecastResponse)
def forecast(_body: ForecastRequest) -> ForecastResponse:
    raise HTTPException(status_code=501, detail="Forecast model is not served yet.")
