FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DAGSTER_HOME=/opt/dagster/dagster_home

WORKDIR /app

COPY pyproject.toml README.md ./
COPY ingestion ./ingestion
COPY orchestration ./orchestration
COPY ml ./ml
COPY serving ./serving
COPY spark_jobs ./spark_jobs
COPY app ./app

RUN pip install --no-cache-dir .

RUN mkdir -p "${DAGSTER_HOME}"
COPY orchestration/dagster.yaml "${DAGSTER_HOME}/dagster.yaml"

EXPOSE 3000
CMD ["dagster", "dev", "--host", "0.0.0.0", "--port", "3000", "-m", "orchestration.definitions"]
