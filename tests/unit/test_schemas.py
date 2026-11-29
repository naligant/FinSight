from datetime import date

import pytest
from pydantic import ValidationError

from ingestion.schemas import DailyBar, FilingSubmission, split_valid


def test_daily_bar_rejects_negative_close() -> None:
    with pytest.raises(ValidationError):
        DailyBar(
            ticker="AAPL",
            trade_date=date(2024, 1, 2),
            open=10,
            high=11,
            low=9,
            close=-1,
            volume=100,
        )


def test_daily_bar_rejects_high_below_close() -> None:
    with pytest.raises(ValidationError):
        DailyBar(
            ticker="AAPL",
            trade_date=date(2024, 1, 2),
            open=10,
            high=10,
            low=9,
            close=12,
            volume=100,
        )


def test_split_valid_quarantines_bad_records() -> None:
    records = [
        {
            "accession_number": "0000320193-24-000123",
            "ticker": "AAPL",
            "cik": "0000320193",
            "form_type": "10-K",
            "filed_date": "2024-11-01",
            "fiscal_year": 2024,
            "primary_document_url": "https://www.sec.gov/Archives/example",
        },
        {
            "accession_number": "not-an-accession",
            "ticker": "AAPL",
            "cik": "320193",
            "form_type": "8-K",
            "filed_date": "2024-11-01",
            "fiscal_year": 2024,
            "primary_document_url": "https://www.sec.gov/Archives/example",
        },
    ]
    valid, rejected = split_valid(FilingSubmission, records)
    assert len(valid) == 1
    assert valid[0].ticker == "AAPL"
    assert len(rejected) == 1
