"""DDL: CREATE TABLE."""
from database.connection import get_connection

SQL = """
CREATE TABLE IF NOT EXISTS departments (
    department_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE,
    location VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS employees (
    employee_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    employee_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    salary NUMERIC(10, 2) CHECK (salary >= 0),
    hire_date DATE DEFAULT CURRENT_DATE,
    department_id INTEGER REFERENCES departments(department_id)
);
"""

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            # Psycopg execute accepts one statement at a time in extended mode.
            cur.execute("""
                CREATE TABLE IF NOT EXISTS departments (
                    department_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                    department_name VARCHAR(100) NOT NULL UNIQUE,
                    location VARCHAR(100)
                );
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    employee_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                    employee_name VARCHAR(100) NOT NULL,
                    email VARCHAR(150) UNIQUE NOT NULL,
                    salary NUMERIC(10, 2) CHECK (salary >= 0),
                    hire_date DATE DEFAULT CURRENT_DATE,
                    department_id INTEGER REFERENCES departments(department_id)
                );
            """)
    print("Departments and employees tables are ready.")
