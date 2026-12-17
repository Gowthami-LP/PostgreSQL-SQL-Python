"""LEFT, RIGHT and FULL OUTER JOIN examples."""
from database.connection import get_connection

QUERIES = {
    "LEFT": """SELECT d.department_name, e.employee_name
               FROM departments d LEFT JOIN employees e
               ON d.department_id = e.department_id;""",
    "RIGHT": """SELECT d.department_name, e.employee_name
                FROM departments d RIGHT JOIN employees e
                ON d.department_id = e.department_id;""",
    "FULL": """SELECT d.department_name, e.employee_name
               FROM departments d FULL OUTER JOIN employees e
               ON d.department_id = e.department_id;""",
}
if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            for join_name, query in QUERIES.items():
                cur.execute(query)
                print(join_name, cur.fetchall())
