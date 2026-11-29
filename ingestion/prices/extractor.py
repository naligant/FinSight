"""Daily OHLCV for the ticker universe.

The vendor is selected with MARKET_DATA_PROVIDER. It needs a REST API for
daily bars. Live trades are a separate websocket path in ingestion.streaming.
"""

from datetime import date

from ingestion.config import Settings, get_settings
from ingestion.universe import TICKERS


def require_vendor(settings: Settings | None = None) -> tuple[str, str]:
    settings = settings or get_settings()
    provider = settings.market_data_provider.strip()
    api_key = settings.market_data_api_key.strip()
    if not provider or not api_key:
        raise RuntimeError(
            "Set MARKET_DATA_PROVIDER and MARKET_DATA_API_KEY. "
            "Polygon and Alpaca both offer daily bars and a trades websocket."
        )
    return provider, api_key


def extract_daily_bars(
    tickers: tuple[str, ...] = TICKERS,
    landing_date: date | None = None,
) -> list[str]:
    """Land one JSON object of daily bars. Returns keys written."""
    provider, _api_key = require_vendor()
    raise NotImplementedError(
        f"{provider} daily-bar extractor is not implemented yet "
        f"({len(tickers)} tickers, landing {landing_date})."
    )
