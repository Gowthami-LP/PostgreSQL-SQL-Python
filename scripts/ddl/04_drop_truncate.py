"""DDL practice: DROP TABLE and TRUNCATE examples.

These statements remove data/schema. Uncomment and run only when you
understand the effect. TRUNCATE removes rows; DROP removes the table.
"""
from database.connection import get_connection

if __name__ == "__main__":
    print("Read the examples before enabling them.")
    # with get_connection() as conn:
    #     with conn.cursor() as cur:
    #         cur.execute("TRUNCATE TABLE employees RESTART IDENTITY CASCADE;")
    #         cur.execute("DROP TABLE IF EXISTS projects;")
