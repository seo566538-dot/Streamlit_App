import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta

st.set_page_config(
    page_title="Global Market Cap Top10 Dashboard",
    layout="wide"
)

st.title("📈 Global Market Cap TOP10 Stock Dashboard")
st.write("최근 1년간 글로벌 시가총액 Top10 기업의 주가를 확인합니다.")

# 시가총액 Top10 기업 (2025 기준)
stocks = {
    "Apple": "AAPL",
    "Microsoft": "MSFT",
    "NVIDIA": "NVDA",
    "Amazon": "AMZN",
    "Alphabet": "GOOGL",
    "Meta": "META",
    "Saudi Aramco": "2222.SR",
    "Broadcom": "AVGO",
    "Tesla": "TSLA",
    "Berkshire Hathaway": "BRK-B"
}

selected = st.multiselect(
    "종목 선택",
    list(stocks.keys()),
    default=["Apple", "Microsoft", "NVIDIA"]
)

end = datetime.today()
start = end - timedelta(days=365)

fig = go.Figure()

for company in selected:

    ticker = stocks[company]

    data = yf.download(
        ticker,
        start=start,
        end=end,
        progress=False,
        auto_adjust=True
    )

    if not data.empty:

        fig.add_trace(
            go.Scatter(
                x=data.index,
                y=data["Close"],
                mode="lines",
                name=company
            )
        )

fig.update_layout(
    title="최근 1년 주가 변화",
    xaxis_title="Date",
    yaxis_title="Price",
    hovermode="x unified",
    template="plotly_white",
    height=700
)

st.plotly_chart(fig, use_container_width=True)

# 현재 가격 테이블

rows = []

for company in selected:

    ticker = stocks[company]

    info = yf.Ticker(ticker)

    hist = info.history(period="2d")

    if len(hist) >= 2:

        current = hist["Close"].iloc[-1]
        prev = hist["Close"].iloc[-2]

        change = (current - prev) / prev * 100

        rows.append({
            "Company": company,
            "Ticker": ticker,
            "Price": round(current,2),
            "Daily Change (%)": round(change,2)
        })

df = pd.DataFrame(rows)

st.subheader("현재 주가")

st.dataframe(
    df,
    use_container_width=True
)
