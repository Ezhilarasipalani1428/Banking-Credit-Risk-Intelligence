import streamlit as st
import pandas as pd
from utils.model_loader import loan_metadata, churn_metadata

st.set_page_config(
    page_title="Model Information",
    page_icon="📊",
    layout="wide"
)

# ---------------- VISUAL STYLING ----------------

st.html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Manrope:wght@600;700&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 80% 5%, rgba(46,66,91,.22), transparent 38%),
        radial-gradient(ellipse at 5% 60%, rgba(112,91,57,.08), transparent 35%),
        #0b1019;
    color: #f2f1ed;
    font-family: 'DM Sans', sans-serif;
}
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebar"] { background: #0e1621; border-right: 1px solid rgba(190,174,139,.17); }
[data-testid="stSidebar"] * { color: #dce1e7; }
.block-container { max-width: 1450px; padding-top: 2.5rem; padding-bottom: 4rem; }

.stApp h2, .stApp h3 { color: #f2f1ed; font-family: 'Manrope', sans-serif; }
.stMarkdown p, .stMarkdown strong { color: #e1cea4; }

div[data-testid="stMetric"] {
    background: linear-gradient(145deg,#172332,#111b28);
    border: 1px solid rgba(190,174,139,.17);
    border-radius: 12px;
    padding: 20px;
}
div[data-testid="stMetricLabel"] p { color: #99a7b8; }
div[data-testid="stMetricValue"] { color: #f2f1ed; font-family: 'Manrope', sans-serif; font-size: clamp(18px,1.8vw,29px); }

.page-hero {
    padding: 48px 50px;
    margin-bottom: 20px;
    border: 1px solid rgba(190,174,139,.17);
    border-radius: 18px;
    background: linear-gradient(110deg,#182638,#111c2a 55%,#172435);
}
.page-hero small { color: #e1cea4; font-weight: 700; letter-spacing: 3px; }
.page-hero h1 { color: #f2f1ed; font-family: 'Manrope', sans-serif; font-size: clamp(36px,4vw,52px); line-height: 1.15; }
.page-hero h1 span { color: #e1cea4; }
.page-hero p { color: #aeb9c7; font-size: 14px; }
</style>

<div class="page-hero">
    <small>BANKING · MODELS · INTELLIGENCE</small>
    <h1>Model<br><span>Information.</span></h1>
    <p>Details and evaluation results of the deployed machine learning models.</p>
</div>
""")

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