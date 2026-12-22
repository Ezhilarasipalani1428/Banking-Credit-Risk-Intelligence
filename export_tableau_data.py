
import csv
import tomllib
from pathlib import Path
import mysql.connector

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "tableau_data"
OUTPUT_DIR.mkdir(exist_ok=True)

with open(BASE_DIR / ".streamlit" / "secrets.toml", "rb") as f:
    config = tomllib.load(f)["mysql"]

connection = mysql.connector.connect(
    host=config["host"],
    user=config["user"],
    password=config["password"],
    database=config["database"]
)

cursor = connection.cursor()
cursor.execute("SHOW TABLES")
tables = [row[0] for row in cursor.fetchall()]

for table in tables:
    cursor.execute(f"SELECT * FROM `{table}`")
    columns = [item[0] for item in cursor.description]
    rows = cursor.fetchall()

    with open(OUTPUT_DIR / f"{table}.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(rows)

    print(f"EXPORTED: {table} ({len(rows):,} rows)")

cursor.close()
connection.close()

print("\nSUCCESS: All tables exported.")
