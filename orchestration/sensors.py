"""Sensors. The data-quality sensor is a placeholder for failure alerts."""

from dagster import DefaultSensorStatus, SensorEvaluationContext, SkipReason, sensor

from orchestration.schedules import daily_ingestion_job


@sensor(
    job=daily_ingestion_job,
    default_status=DefaultSensorStatus.STOPPED,
    description="Placeholder. Failed checks should block downstream assets and alert.",
)
def data_quality_alert(_context: SensorEvaluationContext) -> SkipReason:
    return SkipReason("Data-quality alerting is not implemented yet.")
