"""DML: RETURNING and UPSERT (INSERT ... ON CONFLICT)."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO departments (department_name, location)
                VALUES (%s, %s)
                ON CONFLICT (department_name)
                DO UPDATE SET location = EXCLUDED.location
                RETURNING department_id, department_name, location;
            """, ("Engineering", "Bengaluru"))
            print("Inserted/updated:", cur.fetchone())
