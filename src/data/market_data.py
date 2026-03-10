import pandas as pd
import yfinance as yf


def load_price_data(ticker, start, end):

    data = yf.download(
        tickers=ticker,
        start=start,
        end=end,
        progress=False,
        group_by="ticker",
        auto_adjust=False,
        threads=False
    )

    # handle yfinance multiindex format safely
    if isinstance(data.columns, pd.MultiIndex):

        if ticker in data.columns.get_level_values(0):
            data = data[ticker]

        else:
            data = data.droplevel(0, axis=1)

    data = data.rename(columns=str)

    numeric_cols = ["Open", "High", "Low", "Close", "Volume"]

    for col in numeric_cols:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce")

    data = data.sort_index()

    data = data.dropna(subset=["Close"])

    return data