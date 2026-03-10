import sys
from pathlib import Path

# ensure project root is visible to Python
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

import streamlit as st
import pandas as pd

from src.data.sp500 import get_sp500_components
from src.data.market_data import load_price_data
from src.indicators.technicals import (
    compute_indicator,
    yoy_return,
    yoy_return_zscore
)
from src.visualization.charts import (
    price_indicator_chart,
    yoy_chart,
    yoy_zscore_chart
)
from src.indicators.scanner import compute_latest_indicator


# ---------------------------------------------------------
# STREAMLIT PAGE CONFIG
# ---------------------------------------------------------

st.set_page_config(
    page_title="Trading Intelligence Dashboard",
    layout="wide"
)

st.title("Trading Intelligence Dashboard")


# ---------------------------------------------------------
# LOAD TICKER UNIVERSE
# ---------------------------------------------------------

tickers, ticker_names = get_sp500_components()


# ---------------------------------------------------------
# SIDEBAR CONTROLS
# ---------------------------------------------------------

st.sidebar.header("Market Parameters")

ticker = st.sidebar.selectbox(
    "Select Ticker",
    tickers,
    format_func=ticker_names.get
)

start = st.sidebar.date_input(
    "Start Date",
    pd.Timestamp("2020-01-01")
)

end = st.sidebar.date_input(
    "End Date",
    pd.Timestamp.today()
)

indicator = st.sidebar.selectbox(
    "Indicator",
    ["SMA", "EMA", "RSI"]
)


# ---------------------------------------------------------
# LOAD MARKET DATA
# ---------------------------------------------------------

@st.cache_data
def cached_price_data(ticker, start, end):
    return load_price_data(ticker, start, end)

data = cached_price_data(ticker, start, end)

data = compute_indicator(data, indicator)

data = yoy_return(data)

data = yoy_return_zscore(data)


# ---------------------------------------------------------
# CHART SECTION
# ---------------------------------------------------------

st.header("Price and Indicator")

fig = price_indicator_chart(data, ticker, indicator)

st.plotly_chart(fig, use_container_width=True)


st.header("Year over Year Return")

fig_yoy = yoy_chart(data, ticker)

st.plotly_chart(fig_yoy, use_container_width=True)


st.header("Year over Year Return Z-Score")

fig_yoy_z = yoy_zscore_chart(data, ticker)

st.plotly_chart(fig_yoy_z, use_container_width=True)


# ---------------------------------------------------------
# RAW DATA TABLE
# ---------------------------------------------------------

st.header("Price Data")

st.dataframe(data)


# ---------------------------------------------------------
# MARKET SCANNER
# ---------------------------------------------------------

st.header("Market Scanner")

indicator_filter = st.number_input(
    "Show stocks where indicator is greater than:",
    value=50.0
)

scanner_df = compute_latest_indicator(tickers, indicator)

scanner_df = scanner_df[
    scanner_df["indicator_value"] > indicator_filter
]

st.dataframe(scanner_df)