"""Batch ingestion assets. Materializing one calls the matching extractor."""

from dagster import asset

from ingestion.edgar.extractor import extract_filings
from ingestion.fred.extractor import extract_series
from ingestion.prices.extractor import extract_daily_bars


@asset(
    group_name="ingestion",
    description="SEC submissions, filing documents, and XBRL facts as raw JSON.",
)
def raw_edgar_filings() -> list[str]:
    return extract_filings()


@asset(
    group_name="ingestion",
    description="FRED CPI, fed funds, 10-year yield, and unemployment as raw JSON.",
)
def raw_fred_series() -> list[str]:
    return extract_series()


@asset(
    group_name="ingestion",
    description="Daily OHLCV bars as raw JSON.",
)
def raw_prices_daily() -> list[str]:
    return extract_daily_bars()


ingestion_assets = [raw_edgar_filings, raw_fred_series, raw_prices_daily]
