import tomllib
import mysql.connector

with open(".streamlit/secrets.toml", "rb") as f:
    config = tomllib.load(f)["mysql"]

conn = mysql.connector.connect(**config)
cursor = conn.cursor()

cursor.execute("""
    SELECT
        TABLE_NAME,
        COLUMN_NAME,
        COLUMN_TYPE,
        IS_NULLABLE,
        EXTRA
    FROM information_schema.COLUMNS
    WHERE TABLE_SCHEMA = DATABASE()
      AND COLUMN_NAME IN (
          'customer_id',
          'account_id',
          'loan_id',
          'repayment_id',
          'transaction_id'
      )
    ORDER BY TABLE_NAME, ORDINAL_POSITION
""")

print("\n========== ID COLUMN DEFINITIONS ==========")

for row in cursor.fetchall():
    print(" | ".join(str(value) for value in row))

cursor.close()
conn.close()
