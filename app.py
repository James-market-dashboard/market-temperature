import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="市場溫度計 Pro",
    page_icon="🌎",
    layout="wide"
)

# =====================
# Header
# =====================

st.title("🌎 市場溫度計 Pro")

col1,col2,col3=st.columns(3)

with col1:
    st.metric(
        "市場溫度",
        "74",
        "+4"
    )

with col2:
    st.metric(
        "建議持股",
        "80%"
    )

with col3:
    st.metric(
        "更新日期",
        "2026-06-14"
    )

st.success("🟢 盛夏（51~75分）")

st.divider()

# =====================
# 四大構面
# =====================

st.subheader("四大構面")

c1,c2,c3,c4=st.columns(4)

c1.metric("總經環境","22/30")
c2.metric("市場結構","31/40")
c3.metric("風險情緒","10/15")
c4.metric("資金流向","11/15")

st.divider()

# =====================
# 歷史市場溫度
# =====================

st.subheader("📈 歷史市場溫度")

temperature_df=pd.DataFrame({
    "Date":[
        "2020",
        "2021",
        "2022",
        "2023",
        "2024",
        "2025",
        "2026"
    ],
    "Score":[
        25,
        82,
        27,
        58,
        81,
        76,
        74
    ]
})

fig=px.line(
    temperature_df,
    x="Date",
    y="Score",
    markers=True
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================
# 持股建議歷史
# =====================

st.subheader("💼 持股建議歷史")

position_df=pd.DataFrame({
    "Date":[
        "2020",
        "2021",
        "2022",
        "2023",
        "2024",
        "2025",
        "2026"
    ],
    "Position":[
        20,
        100,
        20,
        60,
        100,
        80,
        80
    ]
})

fig2=px.line(
    position_df,
    x="Date",
    y="Position",
    markers=True
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# =====================
# 指數疊圖
# =====================

st.subheader("📊 指數疊加比較")

chart_df=pd.DataFrame({
    "Date":[
        "2020",
        "2021",
        "2022",
        "2023",
        "2024",
        "2025",
        "2026"
    ],
    "市場溫度":[25,82,27,58,81,76,74],
    "S&P500":[100,135,110,145,180,195,205],
    "Nasdaq":[100,160,95,150,220,250,270],
    "台股加權":[100,145,120,155,210,230,245]
})

selected=st.multiselect(
    "選擇要顯示的曲線",
    [
        "市場溫度",
        "S&P500",
        "Nasdaq",
        "台股加權"
    ],
    default=[
        "市場溫度",
        "S&P500"
    ]
)

fig3=go.Figure()

for item in selected:

    fig3.add_trace(
        go.Scatter(
            x=chart_df["Date"],
            y=chart_df[item],
            mode="lines+markers",
            name=item
        )
    )

st.plotly_chart(
    fig3,
    use_container_width=True
)

# =====================
# 展開明細
# =====================

with st.expander("🏦 總經環境"):

    st.write("流動性 8/10")
    st.write("利率 4/5")
    st.write("通膨 3/5")
    st.write("景氣 4/5")
    st.write("就業 3/5")

with st.expander("📈 市場結構"):

    st.write("S&P500 8/10")
    st.write("Nasdaq 10/10")
    st.write("台灣50 8/10")
    st.write("中100 5/10")

with st.expander("😨 風險情緒"):

    st.write("VIX 7/10")
    st.write("DXY 3/5")

with st.expander("💰 資金流向"):

    st.write("AI 5/5")
    st.write("半導體 4/5")
    st.write("機器人 2/5")
