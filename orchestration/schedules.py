"""Schedules. Both start stopped so a fresh Dagster load does not fire jobs."""

from dagster import AssetSelection, DefaultScheduleStatus, ScheduleDefinition, define_asset_job

daily_ingestion_job = define_asset_job(
    name="daily_ingestion",
    selection=AssetSelection.groups("ingestion"),
)

daily_ingestion_schedule = ScheduleDefinition(
    job=daily_ingestion_job,
    cron_schedule="0 6 * * *",
    default_status=DefaultScheduleStatus.STOPPED,
)

monthly_retrain_job = define_asset_job(
    name="monthly_retrain",
    selection=AssetSelection.groups("ml"),
)

monthly_retrain_schedule = ScheduleDefinition(
    job=monthly_retrain_job,
    cron_schedule="0 7 1 * *",
    default_status=DefaultScheduleStatus.STOPPED,
)
