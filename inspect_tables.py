import tomllib
import mysql.connector

with open(".streamlit/secrets.toml", "rb") as f:
    config = tomllib.load(f)["mysql"]

conn = mysql.connector.connect(**config)
cursor = conn.cursor()

cursor.execute("""
    SELECT
        TABLE_NAME,
        ENGINE,
        TABLE_COLLATION
    FROM information_schema.TABLES
    WHERE TABLE_SCHEMA = DATABASE()
      AND TABLE_TYPE = 'BASE TABLE'
    ORDER BY TABLE_NAME
""")

print("\n========== TABLE SETTINGS ==========")

for table, engine, collation in cursor.fetchall():
    print(f"{table} | Engine: {engine} | Collation: {collation}")

cursor.close()
conn.close()
