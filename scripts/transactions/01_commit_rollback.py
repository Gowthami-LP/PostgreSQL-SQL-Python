"""Transactions: COMMIT and ROLLBACK using connection context managers."""
from database.connection import get_connection

if __name__ == "__main__":
    # Successful connection context commits when no exception occurs.
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM employees;")
            print("Employee count:", cur.fetchone()[0])
    # Rollback demonstration: an exception inside the connection context
    # causes the transaction to roll back. Do not use destructive examples
    # against important data.
