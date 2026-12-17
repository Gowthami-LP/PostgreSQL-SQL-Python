"""DDL: constraints - PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL, CHECK, DEFAULT."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS projects (
                    project_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                    project_name VARCHAR(100) NOT NULL,
                    budget NUMERIC(12, 2) DEFAULT 0 CHECK (budget >= 0),
                    department_id INTEGER REFERENCES departments(department_id)
                );
            """)
    print("Constraints table created. Inspect the definition in pgAdmin.")
