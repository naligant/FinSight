"""AI assets. Both read warehouse models only, once those models exist."""

from dagster import asset


@asset(
    group_name="ml",
    description="Embed new filing chunks and upsert them into pgvector.",
)
def filing_chunk_embeddings() -> None:
    raise NotImplementedError("Filing chunk embedding asset is not implemented yet.")


@asset(
    group_name="ml",
    description="Train or refresh the forecast / anomaly model and log it to MLflow.",
)
def forecast_model() -> None:
    raise NotImplementedError("Forecast training asset is not implemented yet.")


@asset(
    group_name="ml",
    description="Write an Evidently drift report for the served model.",
)
def forecast_drift_report() -> None:
    raise NotImplementedError("Drift report asset is not implemented yet.")


ai_assets = [filing_chunk_embeddings, forecast_model, forecast_drift_report]
