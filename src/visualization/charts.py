import plotly.graph_objects as go


def price_indicator_chart(data, ticker, indicator):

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

    if indicator != "RSI":

        fig.add_trace(
            go.Scatter(
                x=data.index,
                y=data["indicator"],
                mode="lines",
                name=indicator
            )
        )

    fig.update_layout(
        title=f"{ticker} Price with {indicator}",
        template="plotly_dark",
        height=600
    )

    return fig