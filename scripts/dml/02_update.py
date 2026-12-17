"""DML: UPDATE rows. Always test the WHERE condition first."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT employee_id, employee_name, salary FROM employees WHERE email = %s;",
                        ("asha@example.com",))
            print("Before:", cur.fetchone())
            cur.execute("UPDATE employees SET salary = %s WHERE email = %s;",
                        (70000, "asha@example.com"))
            print("Rows updated:", cur.rowcount)
