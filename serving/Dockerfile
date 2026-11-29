FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY pyproject.toml README.md ./
COPY ingestion ./ingestion
COPY ml ./ml
COPY serving ./serving
COPY spark_jobs ./spark_jobs

RUN pip install --no-cache-dir .

EXPOSE 8000
CMD ["uvicorn", "serving.main:app", "--host", "0.0.0.0", "--port", "8000"]
