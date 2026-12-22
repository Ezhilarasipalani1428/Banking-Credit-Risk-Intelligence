import tomllib
import mysql.connector
from pathlib import Path

secrets_path = Path(".streamlit/secrets.toml")

with open(secrets_path, "rb") as f:
    config = tomllib.load(f)["mysql"]

connection = mysql.connector.connect(**config)
cursor = connection.cursor()

cursor.execute("""
    SELECT TABLE_NAME
    FROM information_schema.TABLES
    WHERE TABLE_SCHEMA = DATABASE()
      AND TABLE_TYPE = 'BASE TABLE'
    ORDER BY TABLE_NAME
""")

tables = [row[0] for row in cursor.fetchall()]

output = [
    "-- Banking Credit Risk Intelligence System",
    "-- Database schema export",
    "SET FOREIGN_KEY_CHECKS = 0;",
    ""
]

for table in tables:
    cursor.execute(f"SHOW CREATE TABLE `{table}`")
    create_statement = cursor.fetchone()[1]
    output.append(create_statement + ";")
    output.append("")

output.append("SET FOREIGN_KEY_CHECKS = 1;")

Path("sql").mkdir(exist_ok=True)
Path("sql/schema.sql").write_text(
    "\n".join(output),
    encoding="utf-8"
)

print("Schema exported successfully!")
print("Tables found:", len(tables))
for table in tables:
    print("-", table)
print("Saved to: sql/schema.sql")

cursor.close()
connection.close()
