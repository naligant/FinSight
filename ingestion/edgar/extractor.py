"""Pull 10-K and 10-Q filings from SEC EDGAR.

EDGAR has no API key. Requests must send a descriptive User-Agent that
includes a contact email, and they must stay under the fair-access limit
of 10 requests per second.
"""

from datetime import date

from ingestion.config import Settings, get_settings
from ingestion.universe import TICKERS

COMPANY_TICKERS_URL = "https://www.sec.gov/files/company_tickers.json"
SUBMISSIONS_URL = "https://data.sec.gov/submissions/CIK{cik}.json"
COMPANY_FACTS_URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"


def require_user_agent(settings: Settings | None = None) -> str:
    settings = settings or get_settings()
    agent = settings.sec_user_agent.strip()
    if "@" not in agent:
        raise RuntimeError(
            "Set SEC_USER_AGENT to a descriptive string that includes a contact email. "
            "SEC EDGAR blocks requests without one."
        )
    return agent


def extract_filings(
    tickers: tuple[str, ...] = TICKERS,
    landing_date: date | None = None,
) -> list[str]:
    """Land submissions, filing text, and XBRL facts. Returns keys written."""
    require_user_agent()
    raise NotImplementedError(
        f"EDGAR extractor is not implemented yet ({len(tickers)} tickers, landing {landing_date})."
    )
