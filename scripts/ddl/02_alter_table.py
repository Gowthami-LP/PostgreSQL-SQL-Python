"""DDL: ALTER TABLE - add, rename and alter a column."""
from database.connection import get_connection

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("ALTER TABLE employees ADD COLUMN IF NOT EXISTS phone VARCHAR(20);")
            # Rename only if the old column exists; this makes reruns safe.
            cur.execute("""
                DO $$
                BEGIN
                    IF EXISTS (
                        SELECT 1 FROM information_schema.columns
                        WHERE table_name = 'employees' AND column_name = 'phone'
                    ) AND NOT EXISTS (
                        SELECT 1 FROM information_schema.columns
                        WHERE table_name = 'employees' AND column_name = 'contact_number'
                    ) THEN
                        ALTER TABLE employees RENAME COLUMN phone TO contact_number;
                    END IF;
                END $$;
            """)
            cur.execute("ALTER TABLE employees ALTER COLUMN contact_number TYPE VARCHAR(30);")
    print("ALTER TABLE practice completed.")
    # DROP COLUMN example (destructive): ALTER TABLE employees DROP COLUMN contact_number;
