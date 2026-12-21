import streamlit as st
import pandas as pd
from utils.model_loader import loan_metadata, churn_metadata

st.set_page_config(
    page_title="Model Information",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Model Information")
st.write("Details and evaluation results of the deployed machine learning models.")

st.divider()

# Loan Default Model
st.header("1. Loan Default Prediction")

col1, col2 = st.columns(2)

with col1:
    st.metric("Selected Model", "Calibrated XGBoost")
    st.metric(
        "Decision Threshold",
        f"{loan_metadata.get('threshold', 0):.4f}"
    )

with col2:
    st.metric("Evaluation F1 Score", "0.4479")
    st.metric("ROC-AUC", "0.6801")

st.subheader("Loan Model Features")
st.write(loan_metadata.get("features", []))

st.subheader("Loan Model Evaluation")

loan_metrics = {
    "Accuracy": 0.6025,
    "Precision": 0.3241,
    "Recall": 0.7247,
    "F1 Score": 0.4479,
    "ROC-AUC": 0.6801,
    "Brier Score": 0.1615
}

st.dataframe(
    pd.DataFrame(
        loan_metrics.items(),
        columns=["Metric", "Score"]
    ),
    use_container_width=True,
    hide_index=True
)

st.divider()

# Customer Churn Model
st.header("2. Customer Churn Prediction")

col1, col2 = st.columns(2)

with col1:
    st.metric("Selected Model", "Random Forest")
    st.metric(
        "Decision Threshold",
        f"{churn_metadata.get('threshold', 0):.4f}"
    )

with col2:
    st.metric("Evaluation F1 Score", "0.4228")
    st.metric("ROC-AUC", "0.7397")

st.subheader("Customer Churn Model Features")
st.write(churn_metadata.get("features", []))

st.subheader("Customer Churn Evaluation")

churn_metrics = {
    "Accuracy": 0.7283,
    "Precision": 0.3749,
    "Recall": 0.5696,
    "F1 Score": 0.4228,
    "ROC-AUC": 0.7397
}

st.dataframe(
    pd.DataFrame(
        churn_metrics.items(),
        columns=["Metric", "Score"]
    ),
    use_container_width=True,
    hide_index=True
)

st.divider()

# MLflow Tracking
st.subheader("Model Tracking")

st.success(
    "MLflow experiment tracking completed. "
    "Both models have been registered successfully."
)

st.write("**Loan Default Experiment:** Loan_Default_Prediction")
st.write("Registered Model: Loan_Default_Model (Version 1)")

st.write("**Customer Churn Experiment:** Customer_Churn_Prediction")
st.write("Registered Model: Customer_Churn_Model (Version 1)")
