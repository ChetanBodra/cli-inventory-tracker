import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    required =["DB_HOST","DB_NAME","DB_USER","DB_PASSWORD"]
    missing =[key for key in required if not os.getenv(key)]
    if missing:
        raise ValueError(
            f"Missing database configuration:{', '.join(missing)}"
        )
    return psycopg.connect(
        host =os.getenv("DB_HOST"),
        port =os.getenv("DB_PORT"),
        dbname =os.getenv("DB_NAME"),
        user =os.getenv("DB_USER"),
        password =os.getenv("DB_PASSWORD")
    )


def create_tables():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS items (
                item_id SERIAL PRIMARY KEY,
                name VARCHAR(100) UNIQUE NOT NULL,
                qty INTEGER NOT NULL CHECK (qty >= 0),
                reorder_level INTEGER NOT NULL
                    CHECK (reorder_level >= 0),
                created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                transaction_id SERIAL PRIMARY KEY,

                item_id INTEGER REFERENCES items(item_id)
                    ON DELETE SET NULL,

                item_name VARCHAR(100) NOT NULL,

                transaction_type VARCHAR(10) NOT NULL
                    CHECK (
                        transaction_type IN ('ADD', 'REMOVE', 'DELETE')
                    ),

                quantity_change INTEGER NOT NULL,
                previous_qty INTEGER NOT NULL,
                new_qty INTEGER NOT NULL,

                note TEXT,
                created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
            )
        """)

        print("Database tables are ready")

if __name__=="__main__":
    create_tables()