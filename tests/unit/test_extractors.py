import pytest

from ingestion.config import Settings, get_settings
from ingestion.edgar.extractor import extract_filings, require_user_agent
from ingestion.fred.extractor import extract_series, require_api_key
from ingestion.prices.extractor import extract_daily_bars, require_vendor


def test_edgar_requires_contact_email() -> None:
    with pytest.raises(RuntimeError):
        require_user_agent(Settings(sec_user_agent="FinSight"))


def test_fred_requires_api_key() -> None:
    with pytest.raises(RuntimeError):
        require_api_key(Settings(fred_api_key=""))


def test_prices_require_a_vendor() -> None:
    with pytest.raises(RuntimeError):
        require_vendor(Settings(market_data_provider="", market_data_api_key=""))


def test_extractors_stop_at_the_stub(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SEC_USER_AGENT", "FinSight you@example.com")
    monkeypatch.setenv("FRED_API_KEY", "test-key")
    monkeypatch.setenv("MARKET_DATA_PROVIDER", "polygon")
    monkeypatch.setenv("MARKET_DATA_API_KEY", "test-key")
    get_settings.cache_clear()
    with pytest.raises(NotImplementedError):
        extract_filings()
    with pytest.raises(NotImplementedError):
        extract_series()
    with pytest.raises(NotImplementedError):
        extract_daily_bars()
