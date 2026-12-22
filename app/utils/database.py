
import streamlit as st
import mysql.connector


def get_db_connection():
    """Create and return a secure MySQL-compatible database connection."""

    return mysql.connector.connect(
        host=st.secrets["mysql"]["host"],
        port=st.secrets["mysql"]["port"],
        user=st.secrets["mysql"]["user"],
        password=st.secrets["mysql"]["password"],
        database=st.secrets["mysql"]["database"],
        ssl_ca=st.secrets["mysql"]["ssl_ca"],
        ssl_verify_cert=True
    )


def get_table_count(table_name):
    """Return the number of rows in a database table."""

    allowed_tables = {
        "customers",
        "accounts",
        "loans",
        "repayments",
        "transactions",
        "loan_outcomes",
        "customer_outcomes"
    }

    if table_name not in allowed_tables:
        raise ValueError("Invalid table name")

    conn = get_db_connection()

    try:
        cursor = conn.cursor()
        cursor.execute(f"SELECT COUNT(*) FROM `{table_name}`")
        return cursor.fetchone()[0]

    finally:
        cursor.close()
        conn.close()
