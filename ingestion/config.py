"""Runtime settings. Values come from the environment or a local .env file."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    sec_user_agent: str = ""
    fred_api_key: str = ""

    market_data_provider: str = ""
    market_data_api_key: str = ""
    market_data_ws_url: str = ""

    # Empty endpoint means real AWS. Local .env points this at MinIO.
    s3_endpoint_url: str = ""
    s3_bucket: str = "finsight-raw"
    s3_access_key_id: str = ""
    s3_secret_access_key: str = ""
    aws_region: str = "us-east-1"

    database_url: str = "postgresql://finsight:finsight@localhost:5432/finsight"
    kafka_bootstrap_servers: str = "localhost:19092"
    kafka_trades_topic: str = "market.trades"

    snowflake_account: str = ""
    snowflake_user: str = ""
    snowflake_password: str = ""
    snowflake_role: str = ""
    snowflake_warehouse: str = ""
    snowflake_database: str = ""
    snowflake_schema: str = "PUBLIC"

    llm_api_key: str = ""
    llm_base_url: str = ""
    llm_model: str = ""
    embedding_model: str = ""

    mlflow_tracking_uri: str = "http://localhost:5000"


@lru_cache
def get_settings() -> Settings:
    return Settings()
