import plotly.graph_objects as go
from plotly.subplots import make_subplots


def price_indicator_chart(data, ticker, indicator):

    if indicator == "RSI":

        fig = make_subplots(
            rows=2,
            cols=1,
            shared_xaxes=True,
            vertical_spacing=0.12,
            row_heights=[0.65, 0.35]
        )

        fig.add_trace(
            go.Candlestick(
                x=data.index,
                open=data["Open"],
                high=data["High"],
                low=data["Low"],
                close=data["Close"],
                name="Price"
            ),
            row=1, col=1
        )

        fig.add_trace(
            go.Scatter(
                x=data.index,
                y=data["indicator"],
                mode="lines",
                name="RSI"
            ),
            row=2, col=1
        )

        fig.update_yaxes(range=[0,100], row=2, col=1)

    else:

        fig = go.Figure()

        fig.add_trace(
            go.Candlestick(
                x=data.index,
                open=data["Open"],
                high=data["High"],
                low=data["Low"],
                close=data["Close"],
                name="Price"
            )
        )

        fig.add_trace(
            go.Scatter(
                x=data.index,
                y=data["indicator"],
                mode="lines",
                name=indicator
            )
        )

    fig.update_layout(
        height=750,
        template="plotly_dark"
    )

    return fig


def yoy_chart(data, ticker):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["yoy_return"],
            mode="lines",
            name="YoY Return"
        )
    )

    fig.update_layout(
        title=f"{ticker} Year-over-Year Return",
        template="plotly_dark"
    )

    return fig


def yoy_zscore_chart(data, ticker):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["yoy_return_z"],
            mode="lines",
            name="YoY Return Z-Score"
        )
    )

    fig.update_layout(
        title=f"{ticker} YoY Return Z-Score",
        template="plotly_dark"
    )

    return fig