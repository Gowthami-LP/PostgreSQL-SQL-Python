"""DQL: WHERE, AND, OR, NOT, IN, BETWEEN, LIKE, IS NULL."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT employee_name, salary FROM employees
                WHERE salary BETWEEN %s AND %s
                  AND employee_name ILIKE %s
                  AND department_id IN (%s, %s);
            """, (30000, 100000, "a%", 1, 2))
            print(cur.fetchall())
            # NULL example: WHERE department_id IS NULL
