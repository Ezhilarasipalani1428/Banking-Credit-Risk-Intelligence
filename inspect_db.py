import streamlit as st
import mysql.connector

st.title("Database Structure Inspection")

conn = mysql.connector.connect(
    host=st.secrets["mysql"]["host"],
    user=st.secrets["mysql"]["user"],
    password=st.secrets["mysql"]["password"],
    database=st.secrets["mysql"]["database"]
)

cursor = conn.cursor()

tables = [
    "customers", "accounts", "loans",
    "repayments", "transactions",
    "loan_outcomes", "customer_outcomes"
]

for table in tables:
    st.subheader(table.upper())
    cursor.execute(f"DESCRIBE `{table}`")
    rows = cursor.fetchall()
    st.table([
        {"Column": row[0], "Type": row[1]}
        for row in rows
    ])

cursor.close()
conn.close()
