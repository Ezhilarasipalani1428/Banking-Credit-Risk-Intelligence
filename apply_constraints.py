import tomllib
import mysql.connector
from pathlib import Path

with open(".streamlit/secrets.toml", "rb") as f:
    config = tomllib.load(f)["mysql"]

tables = [
    "customers",
    "accounts",
    "loans",
    "customer_outcomes",
    "loan_outcomes",
    "repayments",
    "transactions"
]

statements = [
    """ALTER TABLE customers
       MODIFY customer_id VARCHAR(20) NOT NULL,
       ADD PRIMARY KEY (customer_id)""",

    """ALTER TABLE accounts
       MODIFY account_id VARCHAR(20) NOT NULL,
       MODIFY customer_id VARCHAR(20) NOT NULL,
       ADD PRIMARY KEY (account_id),
       ADD CONSTRAINT fk_accounts_customer
       FOREIGN KEY (customer_id) REFERENCES customers(customer_id)""",

    """ALTER TABLE loans
       MODIFY loan_id VARCHAR(20) NOT NULL,
       MODIFY customer_id VARCHAR(20) NOT NULL,
       ADD PRIMARY KEY (loan_id),
       ADD CONSTRAINT fk_loans_customer
       FOREIGN KEY (customer_id) REFERENCES customers(customer_id)""",

    """ALTER TABLE customer_outcomes
       MODIFY customer_id VARCHAR(20) NOT NULL,
       ADD PRIMARY KEY (customer_id),
       ADD CONSTRAINT fk_customer_outcomes_customer
       FOREIGN KEY (customer_id) REFERENCES customers(customer_id)""",

    """ALTER TABLE loan_outcomes
       MODIFY loan_id VARCHAR(20) NOT NULL,
       MODIFY customer_id VARCHAR(20) NOT NULL,
       ADD PRIMARY KEY (loan_id),
       ADD CONSTRAINT fk_loan_outcomes_loan
       FOREIGN KEY (loan_id) REFERENCES loans(loan_id),
       ADD CONSTRAINT fk_loan_outcomes_customer
       FOREIGN KEY (customer_id) REFERENCES customers(customer_id)""",

    """ALTER TABLE repayments
       MODIFY repayment_id VARCHAR(20) NOT NULL,
       MODIFY loan_id VARCHAR(20) NOT NULL,
       ADD PRIMARY KEY (repayment_id),
       ADD CONSTRAINT fk_repayments_loan
       FOREIGN KEY (loan_id) REFERENCES loans(loan_id)""",

    """ALTER TABLE transactions
       MODIFY transaction_id VARCHAR(20) NOT NULL,
       MODIFY account_id VARCHAR(20) NOT NULL,
       ADD PRIMARY KEY (transaction_id),
       ADD CONSTRAINT fk_transactions_account
       FOREIGN KEY (account_id) REFERENCES accounts(account_id)"""
]

conn = mysql.connector.connect(**config)
cursor = conn.cursor()

backup_suffix = "_backup_20261220"

try:
    cursor.execute("SELECT DATABASE()")
    database = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM information_schema.TABLE_CONSTRAINTS
        WHERE CONSTRAINT_SCHEMA = DATABASE()
          AND CONSTRAINT_TYPE = 'PRIMARY KEY'
    """)

    if cursor.fetchone()[0] != 0:
        raise RuntimeError("Primary keys already exist. Migration stopped.")

    cursor.execute("""
        SELECT COUNT(*)
        FROM information_schema.TABLE_CONSTRAINTS
        WHERE CONSTRAINT_SCHEMA = DATABASE()
          AND CONSTRAINT_TYPE = 'FOREIGN KEY'
    """)

    if cursor.fetchone()[0] != 0:
        raise RuntimeError("Foreign keys already exist. Migration stopped.")

    print("========== CREATING TABLE BACKUPS ==========")

    for table in tables:
        backup = table + backup_suffix

        cursor.execute("""
            SELECT COUNT(*)
            FROM information_schema.TABLES
            WHERE TABLE_SCHEMA = DATABASE()
              AND TABLE_NAME = %s
        """, (backup,))

        if cursor.fetchone()[0] != 0:
            raise RuntimeError(
                f"Backup table {backup} already exists. Stopping safely."
            )

    for table in tables:
        backup = table + backup_suffix

        cursor.execute(f"CREATE TABLE `{backup}` LIKE `{table}`")
        cursor.execute(f"INSERT INTO `{backup}` SELECT * FROM `{table}`")

        cursor.execute(f"SELECT COUNT(*) FROM `{table}`")
        original_count = cursor.fetchone()[0]

        cursor.execute(f"SELECT COUNT(*) FROM `{backup}`")
        backup_count = cursor.fetchone()[0]

        if original_count != backup_count:
            raise RuntimeError(f"Backup row count mismatch: {table}")

        print(f"{table}: {backup_count} rows backed up successfully")

    conn.commit()

    print("\n========== APPLYING PRIMARY AND FOREIGN KEYS ==========")

    Path("sql").mkdir(exist_ok=True)

    with open("sql/constraints.sql", "w", encoding="utf-8") as f:
        f.write("-- Banking Credit Risk Intelligence System\n")
        f.write("-- Primary keys and foreign key constraints\n\n")
        for statement in statements:
            f.write(statement + ";\n\n")

    for statement in statements:
        cursor.execute(statement)
        print("SUCCESS:", statement.splitlines()[0].strip())

    print("\n========== VERIFYING CONSTRAINTS ==========")

    cursor.execute("""
        SELECT CONSTRAINT_TYPE, COUNT(*)
        FROM information_schema.TABLE_CONSTRAINTS
        WHERE CONSTRAINT_SCHEMA = DATABASE()
        GROUP BY CONSTRAINT_TYPE
    """)

    for constraint_type, count in cursor.fetchall():
        print(f"{constraint_type}: {count}")

    print("\n========== FINAL ROW COUNTS ==========")

    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM `{table}`")
        print(f"{table}: {cursor.fetchone()[0]}")

    print("\nMigration completed successfully!")
    print("Database:", database)
    print("Backups retained:", backup_suffix)
    print("SQL saved: sql/constraints.sql")

except Exception as error:
    print("\nMIGRATION ERROR:", error)
    print("Backups created so far have been retained.")
    raise

finally:
    cursor.close()
    conn.close()
