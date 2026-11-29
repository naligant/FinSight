"""FinSight demo. Both panels call services that are still stubs."""

import json
import urllib.error
import urllib.request

import streamlit as st

API_HEALTH_URL = "http://localhost:8000/health"


def forecast_api_health() -> str:
    try:
        with urllib.request.urlopen(API_HEALTH_URL, timeout=2) as response:
            payload = json.loads(response.read().decode())
    except (OSError, urllib.error.URLError, json.JSONDecodeError) as exc:
        return f"Forecast API is not reachable at {API_HEALTH_URL} ({exc})."
    return f"Forecast API health: {payload.get('status', 'unknown')}."


st.set_page_config(page_title="FinSight", layout="wide")
st.title("FinSight")
st.caption("Filing Q&A and the forecast API both read from the warehouse models.")

question_tab, forecast_tab = st.tabs(["Filing Q&A", "Forecast"])

with question_tab:
    st.text_input("Question", placeholder="What new risk factors did Apple add in its latest 10-K?")
    st.text_input("Ticker", value="AAPL")
    if st.button("Ask"):
        st.info("Retrieval and generation are not implemented yet. Answers will cite filing sections.")

with forecast_tab:
    st.text_input("Ticker", value="AAPL", key="forecast_ticker")
    st.slider("Horizon (days)", min_value=1, max_value=30, value=5)
    st.write(forecast_api_health())
    if st.button("Forecast"):
        st.info("The forecast route returns 501 until a model is registered in MLflow.")
