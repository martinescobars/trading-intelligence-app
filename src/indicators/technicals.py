import pandas as pd
import talib


def compute_indicator(data, indicator):

    close = data["Close"].astype(float).values

    if indicator == "SMA":
        values = talib.SMA(close, timeperiod=20)

    elif indicator == "EMA":
        values = talib.EMA(close, timeperiod=20)

    elif indicator == "RSI":
        values = talib.RSI(close, timeperiod=14)

    else:
        raise ValueError("Unknown indicator")

    data["indicator"] = pd.Series(values, index=data.index)

    return data


def yoy_return(data):

    data["yoy_return"] = data["Close"].pct_change(252)

    return data


def yoy_return_zscore(data):

    returns = data["Close"].pct_change(252)

    z = (returns - returns.mean()) / returns.std()

    data["yoy_return_z"] = z

    return data