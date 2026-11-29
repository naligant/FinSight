"""Publish live trades onto the Kafka topic.

Locally the broker is Redpanda. The topic is created by docker compose
(`market.trades` unless KAFKA_TRADES_TOPIC is set).
"""

from ingestion.config import get_settings
from ingestion.prices.extractor import require_vendor


def produce_trades() -> None:
    """Read the vendor websocket and publish one JSON trade per message."""
    require_vendor()
    settings = get_settings()
    if not settings.market_data_ws_url.strip():
        raise RuntimeError("Set MARKET_DATA_WS_URL to the vendor trades websocket.")
    raise NotImplementedError(
        f"Trade producer is not implemented yet (topic {settings.kafka_trades_topic})."
    )
