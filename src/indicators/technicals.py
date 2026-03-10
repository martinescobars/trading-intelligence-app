import talib
import pandas as pd


def compute_indicator(data, indicator):

    close = data["Close"].values

    if indicator == "SMA":
        data["indicator"] = talib.SMA(close, timeperiod=20)

    elif indicator == "EMA":
        data["indicator"] = talib.EMA(close, timeperiod=20)

    elif indicator == "RSI":
        data["indicator"] = talib.RSI(close, timeperiod=14)

    data["indicator"] = pd.Series(data["indicator"], index=data.index)

    return data