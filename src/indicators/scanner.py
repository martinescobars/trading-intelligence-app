import pandas as pd
from src.data.market_data import load_price_data
from src.indicators.technicals import compute_indicator


def compute_latest_indicator(tickers, indicator):

    results = []

    for ticker in tickers:

        try:

            data = load_price_data(ticker, "2023-01-01", "2026-01-01")

            data = compute_indicator(data, indicator)

            latest_value = data["indicator"].dropna().iloc[-1]

            results.append({
                "ticker": ticker,
                "indicator_value": latest_value
            })

        except Exception:
            continue

    return pd.DataFrame(results)