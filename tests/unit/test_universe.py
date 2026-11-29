from ingestion.universe import FRED_SERIES, TICKERS


def test_universe_is_unique_and_small() -> None:
    assert len(TICKERS) == len(set(TICKERS))
    assert 40 <= len(TICKERS) <= 60
    assert set(FRED_SERIES) == {"CPIAUCSL", "FEDFUNDS", "DGS10", "UNRATE"}
