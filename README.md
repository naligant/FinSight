# FinSight

**An end-to-end financial data platform with an AI layer on top.**

FinSight ingests public financial data (SEC filings, macroeconomic series and market prices), models it into tested warehouse tables, and serves two AI features from those tables:

- **Filing Q&A assistant:** ask questions about 10-K and 10-Q filings and get answers that cite the filing section they came from.
- **Forecasting / anomaly detection:** a model that is tracked, served behind an API and monitored for drift.

The project is built the way a production platform would be: orchestrated pipelines, data quality checks, automated tests, CI/CD, infrastructure as code and monitoring.

> **Status:** 🚧 In progress. See the [Roadmap](#roadmap) for what's done and what's next.

<!-- Add once available:
**Live demo:** [link] · **Video walkthrough (3 min):** [link]
-->

---

## Table of contents

- [Architecture](#architecture)
- [Tech stack](#tech-stack)
- [Data sources](#data-sources)
- [AI features](#ai-features)
- [Data quality and testing](#data-quality-and-testing)
- [CI/CD and infrastructure](#cicd-and-infrastructure)
- [Repository structure](#repository-structure)
- [Getting started](#getting-started)
- [Roadmap](#roadmap)
- [Design decisions](#design-decisions)
- [Cost management](#cost-management)

---

## Architecture

```mermaid
flowchart LR
    subgraph Sources
        EDGAR[SEC EDGAR<br/>filings, XBRL]
        FRED[FRED<br/>macro series]
        PRICES[Market prices<br/>daily + live]
    end

    subgraph Ingestion
        BATCH[Batch jobs<br/>Python, daily]
        STREAM[Kafka stream<br/>live trades]
    end

    subgraph Lake[S3 lakehouse]
        RAW[Raw JSON]
        ICE[Iceberg tables]
        SPARK[Spark jobs]
    end

    subgraph Warehouse
        DBT[Snowflake + dbt<br/>staging → marts<br/>tests, feature tables]
    end

    subgraph Serving[AI and serving]
        RAG[Filing Q&A<br/>RAG, pgvector]
        FC[Forecast API<br/>MLflow, FastAPI]
        APP[Demo app<br/>Streamlit]
    end

    EDGAR --> BATCH
    FRED --> BATCH
    PRICES --> BATCH
    PRICES --> STREAM
    BATCH --> RAW
    STREAM --> ICE
    RAW --> DBT
    ICE --> DBT
    SPARK --> DBT
    DBT --> RAG
    DBT --> FC
    RAG --> APP
    FC --> APP
```

Data moves left to right. Batch jobs and a stream land raw data in S3, dbt turns it into tested warehouse models, and both AI features read only from those models.

- **Dagster** schedules, retries and backfills every step.
- **GitHub Actions**, **Terraform** and **Evidently** cover CI/CD, infrastructure and monitoring across the whole platform.

---

## Tech stack

| Layer | Tool | Why |
|---|---|---|
| Language | Python 3.11+, SQL | Core of every pipeline and model |
| Cloud | AWS (S3, IAM, ECS/Lambda) | Storage, compute and permissions |
| Infrastructure as code | Terraform | Repeatable environments that can be torn down |
| Orchestration | Dagster | Asset-based scheduling, retries, backfills and lineage |
| Streaming | Kafka (Redpanda locally) | Real-time trade ingestion |
| Lakehouse | S3 + Apache Iceberg | Open table format with partitioning and schema evolution |
| Warehouse | Snowflake | Analytical modeling |
| Transformation | dbt Core | Layered SQL models with tests and docs |
| Large-scale compute | PySpark | Parsing filing text at scale |
| Data quality | dbt tests + Great Expectations | Contracts and checks that block bad data |
| ML tracking | MLflow | Experiment tracking and model registry |
| Model serving | FastAPI + Docker on ECS | Model behind a versioned API |
| LLM / RAG | LLM API + pgvector | Retrieval over embedded filing chunks |
| Monitoring | Evidently + CloudWatch | Drift reports and alerts |
| CI/CD | GitHub Actions | Automated tests and deploys |
| Front end | Streamlit | Interactive demo |

---

## Data sources

| Source | Data | Format | Cadence |
|---|---|---|---|
| [SEC EDGAR](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) | 10-K and 10-Q filings, XBRL company facts, submissions index | JSON + HTML/text | Daily batch |
| [FRED](https://fred.stlouisfed.org/docs/api/fred/) | CPI, Fed funds rate, 10Y Treasury yield, unemployment | JSON | Daily batch |
| Market data API | Daily OHLCV for ~50 large-cap tickers; live trades for a subset | REST + WebSocket | Daily batch + streaming |

The ticker universe is kept small on purpose. The focus is on incremental loads, backfills and schema handling, not on volume.

> SEC EDGAR requires a descriptive `User-Agent` header with a contact email and enforces a request rate limit. The extractors respect both.

---

## AI features

### Filing Q&A assistant (RAG)

Ask a question such as *"What new risk factors did Apple add in its latest 10-K?"* and get an answer with citations to the filing section.

1. **Chunking:** filings are split by Item (1A Risk Factors, 7 MD&A, etc.), then into ~500–800 token chunks tagged with ticker, form type, fiscal year and section.
2. **Embedding:** a Dagster asset embeds new chunks incrementally and writes them to pgvector.
3. **Retrieval:** hybrid search (vector + BM25 keyword) filtered by ticker and year, with optional reranking.
4. **Generation:** the LLM answers using only the retrieved chunks and returns citations.
5. **Evaluation:**
   - A hand-written golden set of questions with expected answers and source sections
   - Metrics: retrieval recall@k, answer faithfulness and correctness (LLM-as-judge plus manual spot checks)
   - Evals run in CI, so any prompt or chunking change shows a before/after score
6. **Operations:** query, latency and token-cost logging, with caching for repeated questions.

<!-- Add eval results here once available:
| Version | Recall@5 | Faithfulness | Correctness |
|---|---|---|---|
| Baseline (vector only) | | | |
| Hybrid + rerank | | | |
-->

### Forecasting / anomaly detection

<!-- Keep the option you build and delete the other. -->

- **Anomaly detection:** flags unusual price/volume moves and abnormal changes in reported fundamentals.
- **Forecasting:** predicts next-week volatility from price history and FRED macro features.

The full model lifecycle:

- Point-in-time correct feature tables built in dbt, so no future data leaks into training
- A simple baseline first (rolling z-score / historical volatility), then a gradient-boosted model (LightGBM)
- MLflow experiment tracking and model registry with staging → production promotion
- FastAPI endpoint in Docker on ECS (or batch scoring written back to the warehouse)
- Scheduled Evidently drift reports, with retraining triggered by drift or monthly
- A [model card](ml/forecasting/MODEL_CARD.md) covering data, metrics against the baseline and known limitations

---

## Data quality and testing

**Data quality**

- Schema contracts on raw data (Pydantic) reject or quarantine bad records
- dbt tests on every mart: unique keys, not-null, accepted values, relationships, source freshness
- Business-rule checks: prices > 0, no duplicate ticker-days, daily filing counts within an expected range
- Failed checks block downstream Dagster assets and send an alert

**Testing**

- Unit tests for extractors and transforms (pytest with mocked HTTP responses)
- An integration test that runs a small end-to-end pipeline against DuckDB
- The RAG eval suite and model metric checks run as CI gates

---

## CI/CD and infrastructure

GitHub Actions runs on every change:

| Trigger | Steps |
|---|---|
| Pull request | Lint (`ruff`) → type check (`mypy`) → unit tests → `dbt build` against dev → `terraform plan` |
| Merge to `main` | Build and push Docker images → `terraform apply` → deploy Dagster code and the API |

- All infrastructure is defined in Terraform, with separate `dev` and `prod` workspaces.
- Secrets live in GitHub Actions secrets and AWS Secrets Manager, never in the repo.

---

## Repository structure

```
finsight/
├── infra/              # Terraform (dev, prod)
├── ingestion/          # EDGAR, FRED, prices extractors + streaming producer/consumer
├── orchestration/      # Dagster assets, schedules, sensors
├── transform/          # dbt project (staging, intermediate, marts)
├── spark_jobs/         # PySpark jobs
├── ml/
│   ├── rag/            # chunking, embedding, retrieval, evals
│   └── forecasting/    # features, training, MLflow, model card
├── serving/            # FastAPI app + Dockerfile
├── app/                # Streamlit demo
├── tests/
├── docs/               # architecture diagram, decision log
├── .github/workflows/
├── Makefile
└── README.md
```

---

## Getting started

<!-- Update these steps as the project takes shape. -->

### Prerequisites

- Docker and Docker Compose
- Python 3.11+
- A free [FRED API key](https://fred.stlouisfed.org/docs/api/api_key.html)
- (Optional, for cloud deployment) An AWS account and Terraform

### Run locally

```bash
git clone https://github.com/<your-username>/finsight.git
cd finsight

cp .env.example .env        # add your FRED key and SEC contact email
make up                     # starts Dagster, Postgres + pgvector, Redpanda, MinIO
```

Then open the Dagster UI at `http://localhost:3000` and materialize the assets.

### Tear down

```bash
make down
```

---

## Roadmap

### Phase 1: Foundation
- [ ] Repo, README and project board
- [ ] Terraform for S3, IAM and a budget alert
- [ ] Python extractors for EDGAR, FRED and daily prices, landing raw JSON in S3 partitioned by source and date
- [ ] Unit tests and a GitHub Actions workflow for lint + tests

### Phase 2: Orchestration and modeling
- [ ] Extractors as Dagster assets with daily schedules, retries and backfills
- [ ] Raw data loaded into the warehouse
- [ ] dbt layers: staging → intermediate → marts (fundamentals, price history, macro calendar, company-day fact table)
- [ ] dbt tests and published dbt docs

### Phase 3: Streaming and scale
- [ ] Live trades streamed into Kafka
- [ ] Consumer writing to Iceberg with 1-minute aggregates
- [ ] PySpark job parsing filing text into sections
- [ ] Data quality alerting on failures

### Phase 4: AI layer
- [ ] Filing Q&A assistant with an evaluation suite
- [ ] Forecasting / anomaly model with MLflow, a served API and drift monitoring
- [ ] Retraining job orchestrated in Dagster

### Phase 5: Polish
- [ ] Design decision log
- [ ] Streamlit demo with a public link
- [ ] 3-minute demo video

---

## Design decisions

<!-- Fill these in as you build. Reviewers read this section closely. -->

| Decision | Choice | Alternatives considered | Reasoning |
|---|---|---|---|
| Orchestrator | Dagster | Airflow | |
| Table format | Iceberg | Delta Lake | |
| Model serving | Real-time API | Batch scoring | |
| Vector store | pgvector | Qdrant, LanceDB | |

A fuller log lives in [`docs/decisions.md`](docs/decisions.md).

---

## Cost management

The platform is designed to run for free or a few dollars a month:

- **Local-first development:** Docker Compose runs Dagster, Postgres + pgvector, Redpanda, MinIO (an S3 stand-in) and DuckDB at no cost.
- **Budget alert:** an AWS budget alert is provisioned through Terraform.
- **Tear down when idle:** `make down` removes ECS services and streaming clusters; only S3 storage stays.
- **LLM costs:** embeddings and answers are cached, evals use a small model, and tokens per request are capped.

---

## License

MIT
