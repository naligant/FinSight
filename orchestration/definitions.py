"""Dagster definitions. Load with `dagster dev -m orchestration.definitions`."""

from dagster import Definitions

from orchestration.assets import ai_assets, ingestion_assets
from orchestration.resources import app_settings
from orchestration.schedules import (
    daily_ingestion_job,
    daily_ingestion_schedule,
    monthly_retrain_job,
    monthly_retrain_schedule,
)
from orchestration.sensors import data_quality_alert

defs = Definitions(
    assets=[*ingestion_assets, *ai_assets],
    jobs=[daily_ingestion_job, monthly_retrain_job],
    schedules=[daily_ingestion_schedule, monthly_retrain_schedule],
    sensors=[data_quality_alert],
    resources={"app_settings": app_settings},
)
