import streamlit as st
import pandas as pd
from utils.model_loader import loan_model, loan_metadata

st.set_page_config(
    page_title="Loan Default Prediction",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Loan Default Risk Prediction")
st.write("Application-time credit risk assessment")

st.subheader("Applicant Information")

col1, col2 = st.columns(2)

with col1:
    loan_amount = st.number_input(
        "Loan Amount (INR)",
        min_value=10000,
        max_value=10000000,
        value=300000,
        step=10000
    )

    interest_rate = st.number_input(
        "Interest Rate (%)",
        min_value=1.0,
        max_value=40.0,
        value=12.0,
        step=0.5
    )

with col2:
    credit_score = st.number_input(
        "Credit Score",
        min_value=300,
        max_value=850,
        value=680
    )

    monthly_income = st.number_input(
        "Monthly Income (INR)",
        min_value=1000,
        max_value=1000000,
        value=45000,
        step=1000
    )

if st.button("Predict Loan Default Risk", type="primary"):

    applicant = pd.DataFrame([{
        "loan_amount": loan_amount,
        "interest_rate": interest_rate,
        "credit_score": credit_score,
        "monthly_income": monthly_income
    }])

    probability = loan_model.predict_proba(applicant)[0][1]

    threshold = loan_metadata["threshold"]
    prediction = int(probability >= threshold)

    risk_category = (
        "Higher Predicted Default Risk"
        if prediction == 1
        else "Lower Predicted Default Risk"
    )

    st.divider()
    st.subheader("Prediction Results")

    st.metric(
        "Default Probability",
        f"{probability * 100:.2f}%"
    )

    st.metric(
        "Selected Threshold",
        f"{threshold:.4f}"
    )

    if prediction == 1:
        st.error(risk_category)
    else:
        st.success(risk_category)

    st.write("Predicted Class:", prediction)

    report = applicant.copy()
    report["default_probability"] = probability
    report["selected_threshold"] = threshold
    report["predicted_class"] = prediction
    report["risk_category"] = risk_category

    st.download_button(
        label="Download Prediction Report (CSV)",
        data=report.to_csv(index=False).encode("utf-8"),
        file_name="loan_default_prediction_report.csv",
        mime="text/csv"
    )