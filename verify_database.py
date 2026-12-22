import tomllib
import mysql.connector

with open(".streamlit/secrets.toml", "rb") as f:
    config = tomllib.load(f)["mysql"]

conn = mysql.connector.connect(**config)
cursor = conn.cursor()

print("\n========== PRIMARY KEYS ==========")
cursor.execute("""
    SELECT TABLE_NAME, COLUMN_NAME
    FROM information_schema.KEY_COLUMN_USAGE
    WHERE TABLE_SCHEMA = DATABASE()
      AND CONSTRAINT_NAME = 'PRIMARY'
    ORDER BY TABLE_NAME
""")

for row in cursor.fetchall():
    print(f"{row[0]}.{row[1]}")

print("\n========== FOREIGN KEYS ==========")
cursor.execute("""
    SELECT
        TABLE_NAME,
        COLUMN_NAME,
        REFERENCED_TABLE_NAME,
        REFERENCED_COLUMN_NAME
    FROM information_schema.KEY_COLUMN_USAGE
    WHERE TABLE_SCHEMA = DATABASE()
      AND REFERENCED_TABLE_NAME IS NOT NULL
    ORDER BY TABLE_NAME
""")

for row in cursor.fetchall():
    print(f"{row[0]}.{row[1]} -> {row[2]}.{row[3]}")

print("\n========== DATA INTEGRITY ==========")

checks = [
    ("Accounts to Customers", """
        SELECT COUNT(*) FROM accounts a
        LEFT JOIN customers c ON a.customer_id = c.customer_id
        WHERE c.customer_id IS NULL
    """),
    ("Loans to Customers", """
        SELECT COUNT(*) FROM loans l
        LEFT JOIN customers c ON l.customer_id = c.customer_id
        WHERE c.customer_id IS NULL
    """),
    ("Loan Outcomes to Loans", """
        SELECT COUNT(*) FROM loan_outcomes o
        LEFT JOIN loans l ON o.loan_id = l.loan_id
        WHERE l.loan_id IS NULL
    """),
    ("Repayments to Loans", """
        SELECT COUNT(*) FROM repayments r
        LEFT JOIN loans l ON r.loan_id = l.loan_id
        WHERE l.loan_id IS NULL
    """),
    ("Transactions to Accounts", """
        SELECT COUNT(*) FROM transactions t
        LEFT JOIN accounts a ON t.account_id = a.account_id
        WHERE a.account_id IS NULL
    """)
]

for name, query in checks:
    cursor.execute(query)
    count = cursor.fetchone()[0]
    print(f"{name}: {count} unmatched | {'PASS' if count == 0 else 'FAIL'}")

cursor.close()
conn.close()
