# Model card

Status: not trained. Pick volatility forecasting or anomaly detection before filling this in.

## Overview

- Question the model answers:
- Baseline it has to beat:
- Owner:

## Data

- Feature tables: `fct_company_day`, `fct_price_history`, `fct_macro_calendar`, `fct_fundamentals`
- Point-in-time rule: a row for day T uses only data that was public on day T
- Label:
- Training window:
- Tickers: the universe in `ingestion/universe.py`

## Metrics

| Model | Metric | Score | Compared with baseline |
|---|---|---|---|
| Baseline | | | |
| LightGBM | | | |

## Serving

- Endpoint: `POST /v1/forecast`
- Promotion: MLflow staging, then production
- Drift: scheduled Evidently report, retrain on drift or on the monthly Dagster job

## Limitations

- Universe is about 50 large-cap names
- Known failure modes:
- What this model should not be used for:
