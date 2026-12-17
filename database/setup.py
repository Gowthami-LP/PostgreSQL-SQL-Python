"""Create the practice database.

Run this file using the PostgreSQL maintenance database (usually postgres).
Set DB_NAME to the database you want created. The target database must not
already be connected to by another session when it is created.
"""
import os
import psycopg
from psycopg import sql
from dotenv import load_dotenv

load_dotenv()

def create_database():
    db_name = os.getenv("DB_NAME")
    if not db_name:
        raise RuntimeError("Set DB_NAME in your .env file.")

    # Database identifiers cannot be passed as normal SQL parameters.
    # Identifier() safely quotes the database name.
    with psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_ADMIN_DB", "postgres"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        autocommit=True,
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT 1 FROM pg_database WHERE datname = %s;",
                (db_name,)
            )
            if cur.fetchone():
                print(f"Database '{db_name}' already exists.")
            else:
                cur.execute(
                    sql.SQL("CREATE DATABASE {}").format(
                        sql.Identifier(db_name)
                    )
                )
                print(f"Database '{db_name}' created successfully.")

if __name__ == "__main__":
    create_database()
