import sys
sys.path.insert(0, "app")
from utils.database import get_db_connection

conn = get_db_connection()
cursor = conn.cursor()

queries = {
    "TOTAL LOANS AND OUTCOMES": """
        SELECT
            (SELECT COUNT(*) FROM loans),
            (SELECT COUNT(*) FROM loan_outcomes),
            (SELECT COUNT(DISTINCT loan_id) FROM loan_outcomes)
    """,
    "LOANS WITHOUT OUTCOMES": """
        SELECT COUNT(*)
        FROM loans l
        LEFT JOIN loan_outcomes o ON l.loan_id = o.loan_id
        WHERE o.loan_id IS NULL
    """,
    "OUTCOMES WITHOUT LOANS": """
        SELECT COUNT(*)
        FROM loan_outcomes o
        LEFT JOIN loans l ON o.loan_id = l.loan_id
        WHERE l.loan_id IS NULL
    """,
    "DUPLICATE OUTCOME RECORDS": """
        SELECT COUNT(*)
        FROM (
            SELECT loan_id
            FROM loan_outcomes
            GROUP BY loan_id
            HAVING COUNT(*) > 1
        ) duplicates
    """
}

for title, query in queries.items():
    cursor.execute(query)
    print(title + ":", cursor.fetchone())

cursor.close()
conn.close()
