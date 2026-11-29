from pathlib import Path


REQUIRED = [
    "ingestion/edgar/extractor.py",
    "ingestion/fred/extractor.py",
    "ingestion/prices/extractor.py",
    "ingestion/streaming/producer.py",
    "ingestion/streaming/consumer.py",
    "orchestration/definitions.py",
    "transform/dbt_project.yml",
    "transform/profiles.yml",
    "spark_jobs/parse_filings.py",
    "ml/rag/chunking.py",
    "ml/rag/evals/golden_set.json",
    "ml/forecasting/MODEL_CARD.md",
    "serving/main.py",
    "serving/Dockerfile",
    "app/streamlit_app.py",
    "infra/main.tf",
    "docs/decisions.md",
    ".github/workflows/ci.yml",
    "Makefile",
    "docker-compose.yml",
]


def test_repository_layout() -> None:
    root = Path(__file__).resolve().parents[2]
    missing = [path for path in REQUIRED if not (root / path).exists()]
    assert missing == []


def test_dbt_project_name() -> None:
    root = Path(__file__).resolve().parents[2]
    text = (root / "transform" / "dbt_project.yml").read_text()
    assert "name: finsight" in text
    assert "profile: finsight" in text
