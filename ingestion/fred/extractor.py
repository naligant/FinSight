"""Pull CPI, the fed funds rate, the 10-year Treasury yield, and unemployment."""

from datetime import date

from ingestion.config import Settings, get_settings
from ingestion.universe import FRED_SERIES

OBSERVATIONS_URL = "https://api.stlouisfed.org/fred/series/observations"


def require_api_key(settings: Settings | None = None) -> str:
    settings = settings or get_settings()
    if not settings.fred_api_key.strip():
        raise RuntimeError(
            "Set FRED_API_KEY. Create one at https://fred.stlouisfed.org/docs/api/api_key.html"
        )
    return settings.fred_api_key


def extract_series(landing_date: date | None = None) -> list[str]:
    """Land one JSON object per series in FRED_SERIES. Returns keys written."""
    require_api_key()
    raise NotImplementedError(
        f"FRED extractor is not implemented yet ({', '.join(FRED_SERIES)}, landing {landing_date})."
    )
