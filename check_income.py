import sys
sys.path.insert(0, "app")
from utils.database import get_db_connection

conn = get_db_connection()
cursor = conn.cursor()

cursor.execute("""
    SELECT
        region,
        AVG(monthly_income),
        MIN(monthly_income),
        MAX(monthly_income)
    FROM customers
    GROUP BY region
""")

for row in cursor.fetchall():
    print(row)

cursor.close()
conn.close()
