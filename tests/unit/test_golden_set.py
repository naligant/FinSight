from ml.rag.evals.run_eval import load_golden_set


def test_golden_set_shape() -> None:
    rows = load_golden_set()
    assert len(rows) >= 2
    for row in rows:
        assert {"id", "ticker", "question", "expected_sections"} <= row.keys()
        assert row["expected_sections"]
