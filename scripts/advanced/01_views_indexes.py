"""Advanced SQL: CREATE VIEW, CREATE INDEX, EXPLAIN."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE OR REPLACE VIEW employee_department_view AS
                SELECT e.employee_id, e.employee_name, e.salary, d.department_name
                FROM employees e
                LEFT JOIN departments d ON e.department_id = d.department_id;
            """)
            cur.execute("CREATE INDEX IF NOT EXISTS idx_employees_salary ON employees(salary);")
            cur.execute("EXPLAIN SELECT * FROM employees WHERE salary > %s;", (50000,))
            print("\n".join(row[0] for row in cur.fetchall()))
