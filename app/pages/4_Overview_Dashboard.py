import streamlit as st
import pandas as pd
from utils.database import get_db_connection

st.set_page_config(
    page_title="Overview Dashboard",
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
.stMarkdown p, .stMarkdown strong, div[data-testid="stSelectbox"] label p { color: #e1cea4; }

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
    <small>BANKING · ANALYTICS · INTELLIGENCE</small>
    <h1>Banking Overview<br><span>Dashboard.</span></h1>
    <p>Banking Analytics and Intelligence</p>
</div>
""")


def fetch_data(query, params=None):
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(query, params or ())
        rows = cursor.fetchall()
        columns = [item[0] for item in cursor.description]

        return pd.DataFrame(rows, columns=columns)

    finally:
        cursor.close()
        conn.close()


def fetch_count(query):
    data = fetch_data(query)
    return int(data.iloc[0, 0])


# ---------------- KPI CALCULATIONS ----------------

total_customers = fetch_count(
    "SELECT COUNT(*) FROM customers"
)

total_accounts = fetch_count(
    "SELECT COUNT(*) FROM accounts"
)

total_loans = fetch_count(
    "SELECT COUNT(*) FROM loans"
)

total_transactions = fetch_count(
    "SELECT COUNT(*) FROM transactions"
)

default_summary = fetch_data("""
    SELECT
        COUNT(*) AS total,
        SUM(default_flag) AS defaults
    FROM loan_outcomes
""")

outcome_total = int(default_summary.iloc[0]["total"])
default_total = int(default_summary.iloc[0]["defaults"] or 0)

default_rate = (
    default_total / outcome_total * 100
    if outcome_total > 0 else 0
)


# ---------------- KPI DISPLAY ----------------

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Total Accounts", f"{total_accounts:,}")
col3.metric("Total Loans", f"{total_loans:,}")
col4.metric("Total Transactions", f"{total_transactions:,}")
col5.metric("Default Flag Rate", f"{default_rate:.2f}%")


# ---------------- BUSINESS KPI CALCULATIONS ----------------

business_kpis = fetch_data("""
    SELECT
        SUM(loan_amount) AS loan_exposure,
        AVG(loan_amount) AS average_loan,
        (SELECT SUM(account_balance) FROM accounts) AS account_balance,
        (SELECT COUNT(*) FROM loan_outcomes WHERE default_flag = 1) AS defaulted_loans,
        (SELECT COUNT(*) FROM customer_outcomes WHERE active_accounts > 0) AS active_customers
    FROM loans
""")

kpi = business_kpis.iloc[0]

st.subheader("Business Performance KPIs")

b1, b2, b3, b4, b5 = st.columns(5)

b1.metric("Loan Exposure", f"INR {kpi['loan_exposure']/10000000:.2f} Cr")
b2.metric("Average Loan", f"INR {kpi['average_loan']/100000:.2f} L")
b3.metric("Account Balance", f"INR {kpi['account_balance']/10000000:.2f} Cr")
b4.metric("Defaulted Loans", f"{int(kpi['defaulted_loans']):,}")
b5.metric("Active Customers", f"{int(kpi['active_customers']):,}")

st.divider()


# ---------------- LOAN ANALYSIS ----------------

st.subheader("Loan Portfolio Analysis")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Loans by Type**")

    loan_types = fetch_data("""
        SELECT loan_type, COUNT(*) AS loan_count
        FROM loans
        GROUP BY loan_type
        ORDER BY loan_count DESC
    """)

    st.bar_chart(loan_types.set_index("loan_type"))

with col2:
    st.markdown("**Loan Status Distribution**")

    loan_status = fetch_data("""
        SELECT loan_status, COUNT(*) AS loan_count
        FROM loans
        GROUP BY loan_status
        ORDER BY loan_count DESC
    """)

    st.bar_chart(loan_status.set_index("loan_status"))

st.divider()


# ---------------- TRANSACTION ANALYSIS ----------------

st.subheader("Transaction Trends")

years_data = fetch_data("""
    SELECT DISTINCT transaction_year
    FROM transactions
    ORDER BY transaction_year
""")

years = years_data["transaction_year"].tolist()

selected_year = st.selectbox(
    "Select Transaction Year",
    ["All"] + years
)

if selected_year == "All":

    transaction_trend = fetch_data("""
        SELECT
            transaction_year,
            transaction_month,
            COUNT(*) AS transaction_count,
            SUM(transaction_amount) AS total_amount
        FROM transactions
        GROUP BY transaction_year, transaction_month
        ORDER BY transaction_year, transaction_month
    """)

else:

    transaction_trend = fetch_data("""
        SELECT
            transaction_year,
            transaction_month,
            COUNT(*) AS transaction_count,
            SUM(transaction_amount) AS total_amount
        FROM transactions
        WHERE transaction_year = %s
        GROUP BY transaction_year, transaction_month
        ORDER BY transaction_month
    """, (selected_year,))

transaction_trend["Period"] = (
    transaction_trend["transaction_year"].astype(str)
    + "-"
    + transaction_trend["transaction_month"].astype(str).str.zfill(2)
)

st.markdown("**Monthly Transaction Count**")

st.line_chart(
    transaction_trend.set_index("Period")["transaction_count"]
)

st.markdown("**Monthly Transaction Amount**")

st.line_chart(
    transaction_trend.set_index("Period")["total_amount"]
)

st.divider()


# ---------------- ACCOUNT ANALYSIS ----------------

st.subheader("Account Analysis")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Account Status Distribution**")

    account_status = fetch_data("""
        SELECT account_status, COUNT(*) AS account_count
        FROM accounts
        GROUP BY account_status
        ORDER BY account_count DESC
    """)

    st.bar_chart(account_status.set_index("account_status"))

with col2:
    st.markdown("**Account Type Distribution**")

    account_types = fetch_data("""
        SELECT account_type, COUNT(*) AS account_count
        FROM accounts
        GROUP BY account_type
        ORDER BY account_count DESC
    """)

    st.bar_chart(account_types.set_index("account_type"))

st.divider()


# ---------------- CUSTOMER SEGMENTATION ----------------

st.divider()
st.subheader("Customer Segmentation Analysis")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Customers by Region**")

    region_data = fetch_data("""
        SELECT region, COUNT(*) AS customer_count
        FROM customers
        GROUP BY region
        ORDER BY customer_count DESC
    """)

    st.bar_chart(region_data.set_index("region"))

with col2:
    st.markdown("**Customers by Employment Type**")

    employment_data = fetch_data("""
        SELECT employment_type, COUNT(*) AS customer_count
        FROM customers
        GROUP BY employment_type
        ORDER BY customer_count DESC
    """)

    st.bar_chart(employment_data.set_index("employment_type"))


col1, col2 = st.columns(2)

with col1:
    st.markdown("**Customers by Age Group**")

    age_data = fetch_data("""
        SELECT
            CASE
                WHEN age BETWEEN 21 AND 30 THEN '21-30'
                WHEN age BETWEEN 31 AND 40 THEN '31-40'
                WHEN age BETWEEN 41 AND 50 THEN '41-50'
                WHEN age BETWEEN 51 AND 60 THEN '51-60'
                ELSE '61-69'
            END AS age_group,
            COUNT(*) AS customer_count
        FROM customers
        GROUP BY age_group
        ORDER BY MIN(age)
    """)

    st.bar_chart(age_data.set_index("age_group"))

with col2:
    st.markdown("**Customers by Credit Score Category**")

    credit_data = fetch_data("""
        SELECT
            CASE
                WHEN credit_score < 500 THEN 'Low (300-499)'
                WHEN credit_score < 700 THEN 'Medium (500-699)'
                ELSE 'High (700-850)'
            END AS credit_category,
            COUNT(*) AS customer_count
        FROM customers
        GROUP BY credit_category
        ORDER BY MIN(credit_score)
    """)

    st.bar_chart(credit_data.set_index("credit_category"))


st.markdown("**Average Monthly Income by Region**")

income_region = fetch_data("""
    SELECT
        region,
        AVG(monthly_income) AS average_income
    FROM customers
    GROUP BY region
    ORDER BY average_income DESC
""")

income_region["average_income"] = income_region["average_income"].astype(float).round(0)

st.bar_chart(
    income_region.set_index("region"),
    y="average_income"
)


# ---------------- LOAN RISK ANALYSIS ----------------

st.divider()
st.subheader("Loan Risk Analysis")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Default Rate by Credit Score Category**")
    credit_risk = fetch_data("""
        SELECT
            CASE
                WHEN c.credit_score < 500 THEN 'Low (300-499)'
                WHEN c.credit_score < 700 THEN 'Medium (500-699)'
                ELSE 'High (700-850)'
            END AS credit_category,
            ROUND(AVG(o.default_flag) * 100, 2) AS default_rate
        FROM loans l
        JOIN customers c ON l.customer_id = c.customer_id
        JOIN loan_outcomes o ON l.loan_id = o.loan_id
        GROUP BY credit_category
        ORDER BY MIN(c.credit_score)
    """)
    credit_risk["default_rate"] = credit_risk["default_rate"].astype(float)
    st.bar_chart(credit_risk.set_index("credit_category"), y="default_rate")

with col2:
    st.markdown("**Default Rate by Loan Type**")
    loan_type_risk = fetch_data("""
        SELECT
            l.loan_type,
            ROUND(AVG(o.default_flag) * 100, 2) AS default_rate
        FROM loans l
        JOIN loan_outcomes o ON l.loan_id = o.loan_id
        GROUP BY l.loan_type
        ORDER BY default_rate DESC
    """)
    loan_type_risk["default_rate"] = loan_type_risk["default_rate"].astype(float)
    st.bar_chart(loan_type_risk.set_index("loan_type"), y="default_rate")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Default Rate by Interest Rate Category**")
    interest_risk = fetch_data("""
        SELECT
            CASE
                WHEN l.interest_rate <= 10 THEN 'Up to 10%'
                WHEN l.interest_rate <= 15 THEN '10%-15%'
                ELSE 'Above 15%'
            END AS interest_category,
            ROUND(AVG(o.default_flag) * 100, 2) AS default_rate
        FROM loans l
        JOIN loan_outcomes o ON l.loan_id = o.loan_id
        GROUP BY interest_category
        ORDER BY MIN(l.interest_rate)
    """)
    interest_risk["default_rate"] = interest_risk["default_rate"].astype(float)
    st.bar_chart(interest_risk.set_index("interest_category"), y="default_rate")

with col2:
    st.markdown("**Loan Exposure by Default Status**")
    exposure_risk = fetch_data("""
        SELECT
            CASE
                WHEN o.default_flag = 1 THEN 'Defaulted'
                ELSE 'Not Defaulted'
            END AS default_status,
            ROUND(SUM(l.loan_amount) / 10000000, 2) AS exposure_crore
        FROM loans l
        JOIN loan_outcomes o ON l.loan_id = o.loan_id
        GROUP BY o.default_flag
        ORDER BY o.default_flag
    """)
    exposure_risk["exposure_crore"] = exposure_risk["exposure_crore"].astype(float)
    st.bar_chart(exposure_risk.set_index("default_status"), y="exposure_crore")


# ---------------- DELINQUENCY ANALYSIS ----------------

st.divider()
st.subheader("Delinquency Analysis")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Repayment Delinquency Buckets**")

    delinquency = fetch_data("""
        SELECT
            CASE
                WHEN days_past_due = 0 THEN 'On Time'
                WHEN days_past_due BETWEEN 1 AND 30 THEN '1-30 Days'
                WHEN days_past_due BETWEEN 31 AND 60 THEN '31-60 Days'
                WHEN days_past_due BETWEEN 61 AND 90 THEN '61-90 Days'
                ELSE 'Above 90 Days'
            END AS delinquency_bucket,
            COUNT(*) AS repayment_count
        FROM repayments
        GROUP BY delinquency_bucket
        ORDER BY MIN(days_past_due)
    """)

    st.bar_chart(delinquency.set_index("delinquency_bucket"))

with col2:
    st.markdown("**Average Days Past Due by Loan Type**")

    delay_by_type = fetch_data("""
        SELECT
            l.loan_type,
            ROUND(AVG(o.avg_days_past_due), 2) AS average_days_past_due
        FROM loans l
        JOIN loan_outcomes o ON l.loan_id = o.loan_id
        GROUP BY l.loan_type
        ORDER BY average_days_past_due DESC
    """)

    delay_by_type["average_days_past_due"] = (
        delay_by_type["average_days_past_due"].astype(float)
    )

    st.bar_chart(
        delay_by_type.set_index("loan_type"),
        y="average_days_past_due"
    )


st.markdown("**Missed Payment Rate by Loan Type**")

missed_by_type = fetch_data("""
    SELECT
        l.loan_type,
        ROUND(AVG(o.missed_payment_rate) * 100, 2) AS missed_payment_percentage
    FROM loans l
    JOIN loan_outcomes o ON l.loan_id = o.loan_id
    GROUP BY l.loan_type
    ORDER BY missed_payment_percentage DESC
""")

missed_by_type["missed_payment_percentage"] = (
    missed_by_type["missed_payment_percentage"].astype(float)
)

st.bar_chart(
    missed_by_type.set_index("loan_type"),
    y="missed_payment_percentage"
)


# CUSTOMER RISK SEGMENTATION

st.header("Customer Risk Segmentation")

risk_query = """
SELECT
    c.customer_id,
    COUNT(l.loan_id) AS total_loans,
    COALESCE(AVG(o.credit_score), c.credit_score) AS credit_score,
    COALESCE(AVG(o.missed_payment_rate), 0) AS missed_payment_rate,
    COALESCE(AVG(o.avg_days_past_due), 0) AS avg_days_past_due,
    COALESCE(AVG(o.default_flag), 0) * 100 AS default_rate,
    COALESCE(SUM(l.loan_amount), 0) AS loan_exposure
FROM customers c
LEFT JOIN loans l ON c.customer_id = l.customer_id
LEFT JOIN loan_outcomes o ON l.loan_id = o.loan_id
GROUP BY c.customer_id, c.credit_score
"""

risk_df = fetch_data(risk_query)

risk_df["risk_score"] = 0

risk_df.loc[risk_df["credit_score"] < 500, "risk_score"] += 2
risk_df.loc[
    (risk_df["credit_score"] >= 500) &
    (risk_df["credit_score"] < 700), "risk_score"
] += 1

risk_df.loc[risk_df["missed_payment_rate"] >= 0.30, "risk_score"] += 2
risk_df.loc[
    (risk_df["missed_payment_rate"] >= 0.10) &
    (risk_df["missed_payment_rate"] < 0.30), "risk_score"
] += 1

risk_df.loc[risk_df["avg_days_past_due"] > 60, "risk_score"] += 2
risk_df.loc[
    (risk_df["avg_days_past_due"] > 30) &
    (risk_df["avg_days_past_due"] <= 60), "risk_score"
] += 1

risk_df["risk_category"] = "Low Risk"
risk_df.loc[risk_df["risk_score"].between(2, 3), "risk_category"] = "Medium Risk"
risk_df.loc[risk_df["risk_score"] >= 4, "risk_category"] = "High Risk"
risk_df.loc[risk_df["total_loans"] == 0, "risk_category"] = "No Loan History"

st.subheader("Customer Risk Distribution")

risk_distribution = risk_df["risk_category"].value_counts().reset_index()
risk_distribution.columns = ["Risk Category", "Customers"]

st.bar_chart(risk_distribution, x="Risk Category", y="Customers")

st.subheader("Historical Default Rate by Risk Group")

default_summary = (
    risk_df[risk_df["total_loans"] > 0]
    .groupby("risk_category", as_index=False)["default_rate"]
    .mean()
)

default_summary.columns = ["Risk Category", "Average Default Rate (%)"]

st.bar_chart(
    default_summary,
    x="Risk Category",
    y="Average Default Rate (%)"
)

st.subheader("Loan Amount Exposure by Risk Group")

exposure_summary = (
    risk_df[risk_df["total_loans"] > 0]
    .groupby("risk_category", as_index=False)["loan_exposure"]
    .sum()
)

exposure_summary["loan_exposure"] = (
    exposure_summary["loan_exposure"].astype(float) / 10000000
).round(2)

exposure_summary.columns = ["Risk Category", "Loan Exposure (INR Crore)"]

st.bar_chart(
    exposure_summary,
    x="Risk Category",
    y="Loan Exposure (INR Crore)"
)

st.subheader("High-Risk Customer Summary")

high_risk = risk_df[risk_df["risk_category"] == "High Risk"]

col1, col2 = st.columns(2)

col1.metric("High-Risk Customers", f"{len(high_risk):,}")

col2.metric(
    "High-Risk Loan Exposure",
    f"INR {high_risk['loan_exposure'].sum() / 10000000:.2f} Cr"
)