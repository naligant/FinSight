"""Land raw JSON in the lake, partitioned by source and date.

Keys look like raw/edgar/dt=2026-01-15/submissions.json. Batch jobs write
through this module. The stream writes Iceberg, not these keys.
"""

import json
from datetime import date
from typing import Any

import boto3

from ingestion.config import Settings, get_settings

LAKE_SOURCES = frozenset({"edgar", "fred", "prices"})


def raw_object_key(source: str, landing_date: date, name: str) -> str:
    if source not in LAKE_SOURCES:
        raise ValueError(f"unknown source: {source}")
    if not name or "/" in name or "\\" in name or name.startswith("."):
        raise ValueError("object name must be a single path segment")
    return f"raw/{source}/dt={landing_date.isoformat()}/{name}.json"


def put_json(
    payload: Any,
    *,
    source: str,
    landing_date: date,
    name: str,
    settings: Settings | None = None,
) -> str:
    """Write one JSON object and return its key."""
    settings = settings or get_settings()
    key = raw_object_key(source, landing_date, name)
    client = boto3.client(
        "s3",
        endpoint_url=settings.s3_endpoint_url or None,
        aws_access_key_id=settings.s3_access_key_id or None,
        aws_secret_access_key=settings.s3_secret_access_key or None,
        region_name=settings.aws_region,
    )
    body = json.dumps(payload).encode()
    client.put_object(
        Bucket=settings.s3_bucket,
        Key=key,
        Body=body,
        ContentType="application/json",
    )
    return key
