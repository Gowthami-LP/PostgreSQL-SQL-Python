"""DQL: ORDER BY, LIMIT, OFFSET."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT employee_name, salary FROM employees
                ORDER BY salary DESC NULLS LAST
                LIMIT %s OFFSET %s;
            """, (5, 0))
            print(cur.fetchall())
