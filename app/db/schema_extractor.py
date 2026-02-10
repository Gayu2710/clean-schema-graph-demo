import psycopg2
from app.core import config

def extract_schema():
    try:
        conn = psycopg2.connect(
            host=config.POSTGRES_HOST,
            database=config.POSTGRES_DB,
            user=config.POSTGRES_USER,
            password=config.POSTGRES_PASSWORD
        )
    except Exception as e:
        print("❌ Postgres connection failed:", e)
        raise

    cur = conn.cursor()
    try:
        # Get tables
        cur.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public';
        """)
        tables = [row[0] for row in cur.fetchall()]

        # Get foreign keys
        cur.execute("""
            SELECT
                tc.table_name AS source_table,
                kcu.column_name AS source_column,
                ccu.table_name AS target_table,
                ccu.column_name AS target_column
            FROM
                information_schema.table_constraints AS tc
                JOIN information_schema.key_column_usage AS kcu
                  ON tc.constraint_name = kcu.constraint_name
                JOIN information_schema.constraint_column_usage AS ccu
                  ON ccu.constraint_name = tc.constraint_name
            WHERE constraint_type = 'FOREIGN KEY';
        """)
        relationships = [
            f"{row[0]}({row[1]}) -> {row[2]}({row[3]})"
            for row in cur.fetchall()
        ]
    except Exception as e:
        print("❌ Postgres query failed:", e)
        raise
    finally:
        cur.close()
        conn.close()

    return {"tables": tables, "relationships": relationships}

