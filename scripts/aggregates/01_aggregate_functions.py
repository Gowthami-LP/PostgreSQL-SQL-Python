"""COUNT, SUM, AVG, MIN, MAX and GROUP BY."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT COUNT(*) AS employee_count,
                       SUM(salary), AVG(salary), MIN(salary), MAX(salary)
                FROM employees;
            """)
            print("Overall:", cur.fetchone())
            cur.execute("""
                SELECT department_id, COUNT(*), ROUND(AVG(salary), 2)
                FROM employees
                GROUP BY department_id
                HAVING COUNT(*) >= %s
                ORDER BY department_id;
            """, (1,))
            print("By department:", cur.fetchall())
