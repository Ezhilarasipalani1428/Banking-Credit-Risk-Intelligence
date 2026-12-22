import tomllib
import mysql.connector

with open(".streamlit/secrets.toml", "rb") as f:
    config = tomllib.load(f)["mysql"]

conn = mysql.connector.connect(**config)
cursor = conn.cursor()

cursor.execute("""
    SELECT COUNT(*)
    FROM loan_outcomes lo
    JOIN loans l ON lo.loan_id = l.loan_id
    WHERE lo.customer_id <> l.customer_id
""")

mismatches = cursor.fetchone()[0]

print("========== LOAN OWNERSHIP VALIDATION ==========")
print("Customer ID mismatches:", mismatches)
print("Status:", "PASS" if mismatches == 0 else "REVIEW REQUIRED")

cursor.close()
conn.close()
