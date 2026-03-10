import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

import streamlit as st
import pandas as pd

from src.data.sp500 import get_sp500_components
from src.data.market_data import load_price_data
from src.indicators.technicals import compute_indicator
from src.visualization.charts import price_indicator_chart


st.set_page_config(
    page_title="Trading Intelligence Dashboard",
    layout="wide"
)

st.title("Trading Intelligence Dashboard")


tickers, ticker_names = get_sp500_components()


ticker = st.sidebar.selectbox(
    "Select Ticker",
    tickers,
    format_func=ticker_names.get
)


start = st.sidebar.date_input("Start Date", pd.Timestamp("2020-01-01"))
end = st.sidebar.date_input("End Date", pd.Timestamp.today())


indicator = st.sidebar.selectbox(
    "Indicator",
    ["SMA", "EMA", "RSI"]
)


data = load_price_data(ticker, start, end)

data = compute_indicator(data, indicator)


fig = price_indicator_chart(data, ticker, indicator)

st.plotly_chart(fig, use_container_width=True)


st.subheader("Raw Data")

st.dataframe(data)