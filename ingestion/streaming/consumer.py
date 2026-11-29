"""Consume live trades and write 1-minute aggregates to an Iceberg table.

The stream does not land raw JSON in the batch prefix. Aggregates belong in
the Iceberg table `trades_1m`, partitioned by trade date.
"""

from ingestion.config import get_settings


def consume_trades() -> None:
    settings = get_settings()
    raise NotImplementedError(
        "Trade consumer is not implemented yet "
        f"(brokers {settings.kafka_bootstrap_servers}, topic {settings.kafka_trades_topic}, "
        "sink iceberg.trades_1m)."
    )
