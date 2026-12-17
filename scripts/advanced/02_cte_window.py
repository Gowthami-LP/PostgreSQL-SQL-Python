"""CTE (WITH) and window functions."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                WITH department_pay AS (
                    SELECT department_id, AVG(salary) AS avg_salary
                    FROM employees GROUP BY department_id
                )
                SELECT e.employee_name, e.salary, dp.avg_salary,
                       RANK() OVER (PARTITION BY e.department_id ORDER BY e.salary DESC) AS salary_rank
                FROM employees e
                LEFT JOIN department_pay dp ON dp.department_id = e.department_id;
            """)
            print(cur.fetchall())
