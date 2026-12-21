import streamlit as st
import pandas as pd
from utils.model_loader import churn_model, churn_metadata

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📉",
    layout="wide"
)

st.title("📉 Customer Churn Prediction")
st.write("Predict customer churn using historical transaction activity.")

st.subheader("Customer Activity")

col1, col2 = st.columns(2)

with col1:
    total_transactions = st.number_input(
        "Total Transactions (Last 24 Months)",
        min_value=0, max_value=1000, value=100
    )

    avg_transactions = st.number_input(
        "Average Monthly Transactions",
        min_value=0.0, max_value=100.0, value=4.0
    )

    inactive_months = st.number_input(
        "Inactive Months (Last 24 Months)",
        min_value=0, max_value=24, value=2
    )

    transactions_last_3m = st.number_input(
        "Transactions (Last 3 Months)",
        min_value=0, max_value=300, value=12
    )

with col2:
    transactions_last_6m = st.number_input(
        "Transactions (Last 6 Months)",
        min_value=0, max_value=500, value=25
    )

    transactions_last_12m = st.number_input(
        "Transactions (Last 12 Months)",
        min_value=0, max_value=800, value=50
    )

    activity_trend = st.number_input(
        "Activity Trend",
        min_value=-100.0, max_value=100.0, value=0.0,
        help="Enter the activity trend value using the same calculation as the training dataset."
    )

if st.button("Predict Customer Churn", type="primary"):

    if not (
        transactions_last_3m <= transactions_last_6m
        <= transactions_last_12m <= total_transactions
    ):
        st.error(
            "Please check transaction counts. "
            "Last 3 months must not exceed last 6 months, "
            "last 6 months must not exceed last 12 months, "
            "and last 12 months must not exceed the 24-month total."
        )

    elif inactive_months > 24:
        st.error("Invalid inactive months.")

    else:
        customer = {
            "total_transactions_24m": total_transactions,
            "avg_transactions_24m": avg_transactions,
            "inactive_months_24m": inactive_months,
            "transactions_last_3m": transactions_last_3m,
            "transactions_last_6m": transactions_last_6m,
            "transactions_last_12m": transactions_last_12m,
            "activity_trend": activity_trend
        }

        applicant = pd.DataFrame(
            [customer],
            columns=churn_metadata["features"]
        )

        probability = churn_model.predict_proba(applicant)[0][1]
        threshold = churn_metadata["threshold"]
        prediction = int(probability >= threshold)

        risk_category = (
            "Higher Predicted Churn Risk"
            if prediction == 1
            else "Lower Predicted Churn Risk"
        )

        st.divider()
        st.subheader("Prediction Results")

        st.metric(
            "Churn Probability",
            f"{probability * 100:.2f}%"
        )

        st.metric(
            "Selected Threshold",
            f"{threshold:.4f}"
        )

        if prediction == 1:
            st.error(risk_category)
            st.write("Retention review recommended.")
        else:
            st.success(risk_category)

        st.write("Predicted Class:", prediction)

        report = applicant.copy()
        report["churn_probability"] = probability
        report["selected_threshold"] = threshold
        report["predicted_class"] = prediction
        report["risk_category"] = risk_category

        st.download_button(
            label="Download Churn Prediction Report (CSV)",
            data=report.to_csv(index=False).encode("utf-8"),
            file_name="customer_churn_prediction_report.csv",
            mime="text/csv"
        )