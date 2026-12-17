"""Subquery in WHERE: employees earning above average salary."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT employee_name, salary FROM employees
                WHERE salary > (SELECT AVG(salary) FROM employees);
            """)
            print(cur.fetchall())
