# Decision log

The short table in the README is the index. Put the write-up here when a choice is hard to reverse.

## Template

- Status: proposed | accepted | superseded
- Date:
- Context:
- Decision:
- Consequences:

## Open choices

The README names these already. The reasoning is still yours to write.

| Decision | Choice | Alternatives | Reasoning |
|---|---|---|---|
| Orchestrator | Dagster | Airflow | |
| Table format | Iceberg | Delta Lake | |
| Model serving | Real-time API | Batch scoring | |
| Vector store | pgvector | Qdrant, LanceDB | |
| Forecasting vs anomaly detection | Unchosen | Either, not both | Pick one before Phase 4 |
| Market data vendor | Unchosen | Polygon, Alpaca | Needs daily bars and a trades websocket |
| LLM provider | Unchosen | Any OpenAI-compatible API | Needs chat and embeddings |
