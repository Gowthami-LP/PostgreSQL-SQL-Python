"""DML: INSERT one row and multiple rows using parameters."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO departments (department_name, location) VALUES (%s, %s) "
                "ON CONFLICT (department_name) DO NOTHING;",
                ("Engineering", "Bengaluru"),
            )
            cur.execute(
                "INSERT INTO departments (department_name, location) VALUES (%s, %s) "
                "ON CONFLICT (department_name) DO NOTHING;",
                ("Human Resources", "Hyderabad"),
            )
            cur.execute("SELECT department_id FROM departments WHERE department_name = %s;",
                        ("Engineering",))
            engineering_id = cur.fetchone()[0]
            cur.execute("""
                INSERT INTO employees (employee_name, email, salary, department_id)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (email) DO NOTHING;
            """, ("Asha", "asha@example.com", 65000, engineering_id))
    print("Sample rows inserted (duplicates safely skipped).")
