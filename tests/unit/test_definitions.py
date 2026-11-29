from dagster import Definitions

from orchestration.definitions import defs


def test_code_location_loads() -> None:
    assert isinstance(defs, Definitions)
    graph = defs.resolve_asset_graph()
    keys = {key.to_user_string() for key in graph.get_all_asset_keys()}
    assert {
        "raw_edgar_filings",
        "raw_fred_series",
        "raw_prices_daily",
        "filing_chunk_embeddings",
        "forecast_model",
        "forecast_drift_report",
    } <= keys
