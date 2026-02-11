import psycopg2
from app.core import config


def extract_schema():
    """
    Extract tables and foreign-key relationships from PostgreSQL.
    Returns:
    {
        "tables": [table1, table2, ...],
        "relationships": [
            {
                "from_table": "...",
                "from_column": "...",
                "to_table": "...",
                "to_column": "..."
            }
        ]
    }
    """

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
        # ----------------------------
        # Get all tables
        # ----------------------------
        cur.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
              AND table_type = 'BASE TABLE';
        """)

        tables = [row[0] for row in cur.fetchall()]

        # ----------------------------
        # Get foreign key relationships
        # ----------------------------
        cur.execute("""
            SELECT
                tc.table_name AS from_table,
                kcu.column_name AS from_column,
                ccu.table_name AS to_table,
                ccu.column_name AS to_column
            FROM information_schema.table_constraints AS tc
            JOIN information_schema.key_column_usage AS kcu
                ON tc.constraint_name = kcu.constraint_name
                AND tc.table_schema = kcu.table_schema
            JOIN information_schema.constraint_column_usage AS ccu
                ON ccu.constraint_name = tc.constraint_name
                AND ccu.table_schema = tc.table_schema
            WHERE tc.constraint_type = 'FOREIGN KEY'
              AND tc.table_schema = 'public';
        """)

        relationships = []

        for row in cur.fetchall():
            relationships.append({
                "from_table": row[0],
                "from_column": row[1],
                "to_table": row[2],
                "to_column": row[3]
            })

        return {
            "tables": tables,
            "relationships": relationships
        }

    finally:
        cur.close()
        conn.close()

