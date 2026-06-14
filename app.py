import streamlit as st

st.set_page_config(
    page_title="市場溫度計",
    page_icon="📈",
    layout="wide"
)

st.title("🌎 市場溫度計")

st.metric(
    "市場溫度",
    "74",
    "+4"
)

st.metric(
    "建議持股",
    "80%"
)

st.success("🟢 盛夏")

st.subheader("四大構面")

col1, col2 = st.columns(2)

with col1:
    st.metric("總經環境", "22 / 30")
    st.metric("市場結構", "31 / 40")

with col2:
    st.metric("風險情緒", "10 / 15")
    st.metric("資金流向", "11 / 15")
