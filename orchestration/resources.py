"""Dagster resources."""

from dagster import InitResourceContext, resource

from ingestion.config import Settings, get_settings


@resource
def app_settings(_context: InitResourceContext) -> Settings:
    return get_settings()
