import sqlite3
from pathlib import Path

# Find the current database folder
BASE_DIR = Path(__file__).resolve().parent

# Define database and schema file locations
DB_PATH = BASE_DIR / "enterprise_desk.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"


def initialize_database():
    connection = sqlite3.connect(DB_PATH)

    try:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as schema_file:
            schema = schema_file.read()

        connection.executescript(schema)
        connection.commit()

        print("EnterpriseDesk database initialized successfully!")

    except Exception as error:
        print(f"Database initialization failed: {error}")
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()