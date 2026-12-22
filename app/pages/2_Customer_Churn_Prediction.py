
import streamlit as st
import pandas as pd
from utils.model_loader import churn_model, churn_metadata

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="B",
    layout="wide"
)

# -------------------- GLOBAL STYLING --------------------

st.html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #0b1019;
    --panel: #131c29;
    --panel2: #182434;
    --border: rgba(190,174,139,.17);
    --gold: #c7ae7b;
    --gold-light: #e1cea4;
    --white: #f2f1ed;
    --muted: #929eae;
}

.stApp {
    background:
        radial-gradient(ellipse at 80% 5%, rgba(46,66,91,.22), transparent 38%),
        radial-gradient(ellipse at 5% 60%, rgba(112,91,57,.08), transparent 35%),
        var(--bg);
    color: var(--white);
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #0e1621;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: #dce1e7;
}

[data-testid="stSidebarNav"] {
    padding-top: 20px;
}

.block-container {
    max-width: 1450px;
    padding-top: 2.5rem;
    padding-bottom: 4rem;
}

/* SIDEBAR IDENTITY */

.sidebar-brand {
    padding: 20px 5px 28px;
}

.sidebar-brand h3 {
    font-family: 'Manrope', sans-serif;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 2px;
    color: var(--white);
    margin: 0;
}

.sidebar-brand p {
    font-size: 9px;
    letter-spacing: 2px;
    color: #8996a5;
    margin-top: 7px;
}

/* HERO */

.page-hero {
    position: relative;
    overflow: hidden;
    min-height: 270px;
    padding: 48px 50px;
    border: 1px solid var(--border);
    border-radius: 18px;
    background: linear-gradient(
        110deg,
        #182638 0%,
        #111c2a 55%,
        #172435 100%
    );
    display: flex;
    align-items: center;
    animation: appear .8s ease both;
}

.page-hero:after {
    content: "";
    position: absolute;
    width: 340px;
    height: 340px;
    right: -90px;
    top: -130px;
    border-radius: 50%;
    border: 1px solid rgba(199,174,123,.13);
    box-shadow:
        0 0 0 40px rgba(199,174,123,.025),
        0 0 0 80px rgba(199,174,123,.018);
}

.eyebrow {
    color: var(--gold-light);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 3px;
    margin-bottom: 20px;
}

.page-hero h1 {
    font-family: 'Manrope', sans-serif;
    color: var(--white);
    font-size: clamp(36px,4vw,52px);
    font-weight: 700;
    line-height: 1.15;
    letter-spacing: -1.7px;
    margin: 0;
}

.page-hero h1 span {
    color: var(--gold-light);
}

.page-hero p {
    color: #aeb9c7;
    font-size: 14px;
    line-height: 1.8;
    max-width: 600px;
    margin-top: 18px;
}

/* SECTION HEADINGS */

.section-heading {
    margin-top: 38px;
    margin-bottom: 20px;
}

.section-heading span {
    color: var(--gold);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2.5px;
}

.section-heading h2 {
    color: var(--white);
    font-family: 'Manrope', sans-serif;
    font-size: 23px;
    margin: 7px 0 0;
    font-weight: 600;
}

/* INPUT FIELDS */

div[data-testid="stNumberInput"] label {
    color: #c3cbd5 !important;
    font-size: 12px !important;
    font-weight: 500 !important;
}

div[data-testid="stNumberInput"] input {
    background: #131e2c !important;
    color: var(--white) !important;
    border: 1px solid rgba(190,174,139,.23) !important;
    border-radius: 7px !important;
}

div[data-testid="stNumberInput"] input:focus {
    border-color: var(--gold) !important;
    box-shadow: 0 0 0 1px var(--gold) !important;
}

div[data-testid="stNumberInput"] button {
    background: #1b2a3c !important;
    color: var(--gold-light) !important;
    border: none !important;
}

/* PRIMARY BUTTON */

.stButton > button {
    background: linear-gradient(110deg,#c7ae7b,#dfc99b) !important;
    color: #111923 !important;
    border: none !important;
    border-radius: 7px !important;
    padding: 12px 24px !important;
    font-weight: 700 !important;
    font-size: 13px !important;
    transition: all .25s ease;
}

.stButton > button:hover {
    background: #ead9b5 !important;
    transform: translateY(-2px);
    box-shadow: 0 5px 20px rgba(199,174,123,.15);
}

/* RESULT CARDS */

.result-card {
    background: linear-gradient(145deg,#172332,#111b28);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 23px;
    min-height: 125px;
}

.result-label {
    color: #99a7b8;
    font-size: 11px;
    letter-spacing: 1px;
}

.result-value {
    color: var(--white);
    font-family: 'Manrope',sans-serif;
    font-size: 29px;
    font-weight: 700;
    margin-top: 12px;
}

.result-line {
    width: 30px;
    height: 2px;
    background: var(--gold);
    margin-top: 12px;
}

/* RISK RESULT - RED AND GREEN */

.risk-box {
    padding: 21px 24px;
    border-radius: 11px;
    margin-top: 20px;
    animation: appear .5s ease both;
}

.risk-box.high {
    background: rgba(190,55,55,.13);
    border: 1px solid rgba(235,85,85,.45);
}

.risk-box.high h3 {
    color: #ff7777;
}

.risk-box.low {
    background: rgba(45,155,100,.13);
    border: 1px solid rgba(75,190,125,.45);
}

.risk-box.low h3 {
    color: #70d69b;
}

.risk-box h3 {
    font-family: 'Manrope',sans-serif;
    font-size: 18px;
    margin: 0 0 8px;
}

.risk-box p {
    color: #b7c1cd;
    font-size: 12px;
    margin: 0;
}

/* DOWNLOAD BUTTON */

div[data-testid="stDownloadButton"] button {
    background: #1b2a3c !important;
    color: var(--gold-light) !important;
    border: 1px solid rgba(199,174,123,.35) !important;
    border-radius: 7px !important;
    font-weight: 600 !important;
}

div[data-testid="stDownloadButton"] button:hover {
    border-color: var(--gold) !important;
    background: #23344a !important;
}

/* FOOTER */

.footer {
    border-top: 1px solid var(--border);
    margin-top: 60px;
    padding-top: 23px;
    display: flex;
    justify-content: space-between;
    color: #778596;
    font-size: 10px;
    letter-spacing: 1.7px;
}

/* ANIMATIONS */

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(16px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media(max-width:850px) {
    .page-hero {
        padding: 35px 27px;
    }

    .page-hero h1 {
        font-size: 36px;
    }

    .footer {
        flex-wrap: wrap;
        gap: 12px;
    }
}
</style>
""")

# -------------------- SIDEBAR IDENTITY --------------------

st.html("""
<div class="sidebar-brand">
    <h3>BANKING INTELLIGENCE</h3>
    <p>ANALYTICS PLATFORM</p>
</div>
""")

# -------------------- HERO SECTION --------------------

st.html("""
<div class="page-hero">
    <div style="position:relative;z-index:2;">
        <div class="eyebrow">BANKING · CUSTOMER · INTELLIGENCE</div>

        <h1>
            Customer Churn<br>
            <span>Risk Prediction.</span>
        </h1>

        <p>
            Customer retention risk assessment using predictive
            modelling to evaluate customer activity and transaction
            behaviour through historical financial indicators.
        </p>
    </div>
</div>
""")

# -------------------- CUSTOMER ACTIVITY --------------------

st.html("""
<div class="section-heading">
    <span>01 / CUSTOMER DETAILS</span>
    <h2>Customer Activity</h2>
</div>
""")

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

st.write("")

# -------------------- PREDICTION --------------------

if st.button("Predict Customer Churn  →", type="primary"):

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

        risk_style = "high" if prediction == 1 else "low"

        # -------------------- PREDICTION RESULTS --------------------

        st.html("""
        <div class="section-heading">
            <span>02 / MODEL OUTPUT</span>
            <h2>Prediction Results</h2>
        </div>
        """)

        col1, col2 = st.columns(2)

        with col1:
            st.html(f"""
            <div class="result-card">
                <div class="result-label">CHURN PROBABILITY</div>
                <div class="result-value">{probability * 100:.2f}%</div>
                <div class="result-line"></div>
            </div>
            """)

        with col2:
            st.html(f"""
            <div class="result-card">
                <div class="result-label">SELECTED THRESHOLD</div>
                <div class="result-value">{threshold:.4f}</div>
                <div class="result-line"></div>
            </div>
            """)

        # -------------------- COLOURED RISK RESULT --------------------

        st.html(f"""
        <div class="risk-box {risk_style}">
            <h3>{risk_category}</h3>
            <p>
                Predicted Class: {prediction}
                &nbsp; | &nbsp;
                Classification based on the selected model threshold.
            </p>
        </div>
        """)

        if prediction == 1:
            st.write("Retention review recommended.")

        # -------------------- DOWNLOAD REPORT --------------------

        report = applicant.copy()
        report["churn_probability"] = probability
        report["selected_threshold"] = threshold
        report["predicted_class"] = prediction
        report["risk_category"] = risk_category

        st.write("")

        st.download_button(
            label="Download Churn Prediction Report (CSV)  ↓",
            data=report.to_csv(index=False).encode("utf-8"),
            file_name="customer_churn_prediction_report.csv",
            mime="text/csv"
        )

# -------------------- FOOTER --------------------

st.html("""
<div class="footer">
    <span>BANKING INTELLIGENCE & ANALYTICS</span>
    <span>DATA-DRIVEN FINANCIAL INSIGHTS</span>
</div>
""")