"""CROSS JOIN and SELF JOIN examples."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT d.department_name, e.employee_name FROM departments d CROSS JOIN employees e;")
            print("CROSS JOIN:", cur.fetchall())
            # SELF JOIN needs a relationship column, e.g. employees.manager_id
            # SELECT e.employee_name, m.employee_name AS manager
            # FROM employees e LEFT JOIN employees m ON e.manager_id = m.employee_id;
