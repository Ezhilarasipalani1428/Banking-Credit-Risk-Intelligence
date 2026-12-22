import streamlit as st
from app.utils.database import get_table_count

st.title("MySQL Connection Test")

try:
    count = get_table_count("customers")
    st.success("MySQL connection successful!")
    st.metric("Total Customers", f"{count:,}")

except Exception as e:
    st.error(f"Database connection failed: {e}")
