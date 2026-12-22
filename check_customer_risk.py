import sys
sys.path.insert(0, "app")
from utils.database import get_db_connection

conn = get_db_connection()
cursor = conn.cursor()

for table in ["customers", "loans", "loan_outcomes"]:
    print("\n" + table.upper())
    cursor.execute(f"DESCRIBE {table}")
    for row in cursor.fetchall():
        print(row[0], row[1])

cursor.close()
conn.close()
