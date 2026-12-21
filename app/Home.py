import streamlit as st

st.set_page_config(
    page_title="Banking Intelligence System",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Banking Credit Risk & Customer Churn Intelligence")
st.markdown("### Banking Analytics and Machine Learning Dashboard")

st.divider()

st.subheader("Welcome")

st.write(
    "This application provides banking analytics, "
    "loan default risk prediction, and customer churn prediction."
)

col1, col2 = st.columns(2)

with col1:
    st.info("Credit Risk Analysis")
    st.write("Predict loan default probability using applicant information.")

with col2:
    st.info("Customer Churn Analysis")
    st.write("Identify customers who may churn based on historical activity.")

st.divider()

