"""Train a baseline, then a gradient-boosted model, and log both to MLflow.

The README keeps two product options. Implement one and delete the other:

- anomaly detection on price, volume, and reported fundamentals
- next-week volatility from price history and FRED features

Install the extra when you build this: pip install -e '.[ml]'
"""


def train_volatility_baseline() -> str:
    """Rolling historical-volatility baseline. Returns an MLflow run id."""
    raise NotImplementedError("Volatility baseline is not implemented yet.")


def train_anomaly_baseline() -> str:
    """Rolling z-score baseline. Returns an MLflow run id."""
    raise NotImplementedError("Anomaly baseline is not implemented yet.")


def train_lightgbm() -> str:
    """Gradient-boosted model promoted only after it beats the baseline."""
    raise NotImplementedError("LightGBM training is not implemented yet.")
