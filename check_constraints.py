import tomllib
import mysql.connector

with open(".streamlit/secrets.toml", "rb") as f:
    config = tomllib.load(f)["mysql"]

conn = mysql.connector.connect(**config)
cursor = conn.cursor()

print("\n========== PRIMARY KEYS ==========")
cursor.execute("""
    SELECT TABLE_NAME, COLUMN_NAME
    FROM information_schema.KEY_COLUMN_USAGE
    WHERE TABLE_SCHEMA = DATABASE()
      AND CONSTRAINT_NAME = 'PRIMARY'
    ORDER BY TABLE_NAME, ORDINAL_POSITION
""")

for row in cursor.fetchall():
    print(f"{row[0]}.{row[1]}")

print("\n========== FOREIGN KEYS ==========")
cursor.execute("""
    SELECT
        TABLE_NAME,
        COLUMN_NAME,
        REFERENCED_TABLE_NAME,
        REFERENCED_COLUMN_NAME,
        CONSTRAINT_NAME
    FROM information_schema.KEY_COLUMN_USAGE
    WHERE TABLE_SCHEMA = DATABASE()
      AND REFERENCED_TABLE_NAME IS NOT NULL
    ORDER BY TABLE_NAME, CONSTRAINT_NAME
""")

foreign_keys = cursor.fetchall()

if foreign_keys:
    for row in foreign_keys:
        print(f"{row[0]}.{row[1]} -> {row[2]}.{row[3]} ({row[4]})")
else:
    print("No foreign keys found.")

print("\n========== UNIQUE CONSTRAINTS ==========")
cursor.execute("""
    SELECT TABLE_NAME, CONSTRAINT_NAME, COLUMN_NAME
    FROM information_schema.KEY_COLUMN_USAGE
    WHERE TABLE_SCHEMA = DATABASE()
      AND CONSTRAINT_NAME != 'PRIMARY'
      AND REFERENCED_TABLE_NAME IS NULL
      AND CONSTRAINT_NAME IN (
          SELECT CONSTRAINT_NAME
          FROM information_schema.TABLE_CONSTRAINTS
          WHERE TABLE_SCHEMA = DATABASE()
            AND CONSTRAINT_TYPE = 'UNIQUE'
      )
    ORDER BY TABLE_NAME, CONSTRAINT_NAME
""")

for row in cursor.fetchall():
    print(f"{row[0]}.{row[1]}: {row[2]}")

cursor.close()
conn.close()
