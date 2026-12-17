"""Reusable PostgreSQL connection utilities using Psycopg 3."""
import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    """Create and return a PostgreSQL connection using .env settings."""
    required = ["DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"]
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise RuntimeError(
            f"Missing environment variables: {', '.join(missing)}. "
            "Copy .env.example to .env and update the values."
        )

    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        connect_timeout=10,
    )

def test_connection():
    """Test connectivity and print PostgreSQL server version."""
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT version();")
            print("Connected successfully!")
            print(cur.fetchone()[0])
