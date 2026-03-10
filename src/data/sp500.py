import pandas as pd
import requests


def get_sp500_components():
    url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"
    
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)

    tables = pd.read_html(response.text)

    df = tables[0]

    tickers = df["Symbol"].tolist()

    ticker_to_name = dict(zip(df["Symbol"], df["Security"]))

    return tickers, ticker_to_name