import sys
sys.path.insert(0, "app")

from utils.database import get_db_connection

conn = get_db_connection()
cursor = conn.cursor()

queries = {
    "Total Loan Exposure": "SELECT SUM(loan_amount) FROM loans",
    "Average Loan Amount": "SELECT AVG(loan_amount) FROM loans",
    "Total Account Balance": "SELECT SUM(account_balance) FROM accounts",
    "Defaulted Loan Count": "SELECT COUNT(*) FROM loan_outcomes WHERE default_flag = 1",
    "Active Customer Count": "SELECT COUNT(*) FROM customer_outcomes WHERE active_accounts > 0"
}

for name, query in queries.items():
    cursor.execute(query)
    print(name + ":", cursor.fetchone()[0])

cursor.close()
conn.close()
