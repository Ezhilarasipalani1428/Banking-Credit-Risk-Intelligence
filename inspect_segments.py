import sys
sys.path.insert(0, "app")
from utils.database import get_db_connection

conn = get_db_connection()
cursor = conn.cursor()

queries = {
    "Regions": "SELECT DISTINCT region FROM customers",
    "Employment Types": "SELECT DISTINCT employment_type FROM customers",
    "Age Range": "SELECT MIN(age), MAX(age) FROM customers",
    "Credit Score Range": "SELECT MIN(credit_score), MAX(credit_score) FROM customers"
}

for title, query in queries.items():
    cursor.execute(query)
    print("\n" + title + ":")
    for row in cursor.fetchall():
        print(row)

cursor.close()
conn.close()
