"""DQL: CASE expressions and CAST."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT employee_name,
                       CAST(salary AS INTEGER) AS salary_integer,
                       CASE WHEN salary >= 70000 THEN 'High'
                            WHEN salary >= 40000 THEN 'Medium'
                            ELSE 'Entry' END AS salary_band
                FROM employees;
            """)
            print(cur.fetchall())
