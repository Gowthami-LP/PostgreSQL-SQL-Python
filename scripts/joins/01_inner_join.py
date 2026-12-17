"""INNER JOIN: rows matching in both tables."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT e.employee_name, d.department_name
                FROM employees AS e
                INNER JOIN departments AS d
                    ON e.department_id = d.department_id;
            """)
            print(cur.fetchall())
