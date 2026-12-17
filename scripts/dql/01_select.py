"""DQL: SELECT, DISTINCT, column aliases."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT employee_id, employee_name AS name, salary FROM employees;")
            for row in cur.fetchall():
                print(row)
            cur.execute("SELECT DISTINCT location FROM departments;")
            print("Locations:", cur.fetchall())
