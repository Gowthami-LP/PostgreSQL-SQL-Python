"""DML: DELETE rows safely with a WHERE condition."""
from database.connection import get_connection

if __name__ == "__main__":
    email_to_delete = "temporary@example.com"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM employees WHERE email = %s;", (email_to_delete,))
            print("Rows deleted:", cur.rowcount)
