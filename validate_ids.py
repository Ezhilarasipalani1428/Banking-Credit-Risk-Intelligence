import tomllib
import mysql.connector

with open(".streamlit/secrets.toml", "rb") as f:
    config = tomllib.load(f)["mysql"]

conn = mysql.connector.connect(**config)
cursor = conn.cursor()

cursor.execute("""
    SELECT TABLE_NAME, COLUMN_NAME, DATA_TYPE
    FROM information_schema.COLUMNS
    WHERE TABLE_SCHEMA = DATABASE()
      AND (
          COLUMN_NAME LIKE '%\\_id'
          OR COLUMN_NAME = 'id'
      )
    ORDER BY TABLE_NAME, ORDINAL_POSITION
""")

columns = cursor.fetchall()

print("\n========== ID COLUMN VALIDATION ==========")

for table, column, data_type in columns:
    cursor.execute(f"""
        SELECT
            COUNT(*),
            COUNT(`{column}`),
            COUNT(DISTINCT `{column}`)
        FROM `{table}`
    """)

    total, non_null, distinct_count = cursor.fetchone()
    duplicates = non_null - distinct_count
    nulls = total - non_null

    print(f"\nTable: {table}")
    print(f"Column: {column}")
    print(f"Rows: {total}")
    print(f"NULL values: {nulls}")
    print(f"Duplicate values: {duplicates}")
    print(f"Unique and non-null: {'YES' if nulls == 0 and duplicates == 0 else 'NO'}")

cursor.close()
conn.close()
