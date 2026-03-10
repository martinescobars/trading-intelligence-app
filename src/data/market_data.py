import pandas as pd
import yfinance as yf


def load_price_data(ticker, start, end):
    data = yf.download(
        ticker,
        start=start,
        end=end,
        progress=False
        )

    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    data = data.sort_index()

    return data