from datetime import date

import pytest

from ingestion.storage import raw_object_key


def test_raw_object_key_partitions_by_source_and_date() -> None:
    key = raw_object_key("edgar", date(2026, 1, 15), "submissions")
    assert key == "raw/edgar/dt=2026-01-15/submissions.json"


def test_raw_object_key_rejects_unknown_source_and_path_segments() -> None:
    with pytest.raises(ValueError):
        raw_object_key("trades", date(2026, 1, 15), "batch")
    with pytest.raises(ValueError):
        raw_object_key("edgar", date(2026, 1, 15), "a/b")
