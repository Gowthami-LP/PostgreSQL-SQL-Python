"""Subquery in FROM and EXISTS."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT department_id, average_salary
                FROM (SELECT department_id, AVG(salary) AS average_salary
                      FROM employees GROUP BY department_id) AS dept_stats;
            """)
            print("FROM subquery:", cur.fetchall())
            cur.execute("""
                SELECT d.department_name FROM departments d
                WHERE EXISTS (
                    SELECT 1 FROM employees e
                    WHERE e.department_id = d.department_id
                );
            """)
            print("EXISTS:", cur.fetchall())
