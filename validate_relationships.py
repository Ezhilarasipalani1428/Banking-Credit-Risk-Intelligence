import tomllib
import mysql.connector

with open(".streamlit/secrets.toml", "rb") as f:
    config = tomllib.load(f)["mysql"]

conn = mysql.connector.connect(**config)
cursor = conn.cursor()

columns = [
    ("customers", "customer_id"),
    ("accounts", "account_id"),
    ("accounts", "customer_id"),
    ("loans", "loan_id"),
    ("loans", "customer_id"),
    ("customer_outcomes", "customer_id"),
    ("loan_outcomes", "loan_id"),
    ("loan_outcomes", "customer_id"),
    ("repayments", "repayment_id"),
    ("repayments", "loan_id"),
    ("transactions", "transaction_id"),
    ("transactions", "account_id"),
]

print("\n========== ID LENGTH CHECKS ==========")

for table, column in columns:
    cursor.execute(f"""
        SELECT
            MAX(CHAR_LENGTH(`{column}`)),
            SUM(`{column}` = ''),
            SUM(`{column}` IS NULL)
        FROM `{table}`
    """)
    max_length, empty_count, null_count = cursor.fetchone()

    print(
        f"{table}.{column} | "
        f"Max length: {max_length} | "
        f"Empty strings: {empty_count or 0} | "
        f"NULLs: {null_count or 0}"
    )

relationships = [
    ("accounts", "customer_id", "customers", "customer_id"),
    ("loans", "customer_id", "customers", "customer_id"),
    ("customer_outcomes", "customer_id", "customers", "customer_id"),
    ("loan_outcomes", "loan_id", "loans", "loan_id"),
    ("repayments", "loan_id", "loans", "loan_id"),
    ("transactions", "account_id", "accounts", "account_id"),
]

print("\n========== FOREIGN KEY VALIDATION ==========")

for child_table, child_col, parent_table, parent_col in relationships:
    cursor.execute(f"""
        SELECT COUNT(*)
        FROM `{child_table}` c
        LEFT JOIN `{parent_table}` p
          ON c.`{child_col}` = p.`{parent_col}`
        WHERE p.`{parent_col}` IS NULL
    """)

    unmatched = cursor.fetchone()[0]

    print(
        f"{child_table}.{child_col} -> "
        f"{parent_table}.{parent_col} | "
        f"Unmatched rows: {unmatched}"
    )

cursor.close()
conn.close()
