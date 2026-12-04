import sqlite3

connection = sqlite3.connect("database/enterprise_desk.db")

cursor = connection.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    AND name NOT LIKE 'sqlite_%'
    ORDER BY name
""")

tables = cursor.fetchall()

print("DATABASE TABLES:")
for table in tables:
    print("-", table[0])

print("\nTotal tables:", len(tables))

connection.close()