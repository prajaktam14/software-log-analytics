import sqlite3

def init_db():
    conn = sqlite3.connect("logs.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        Timestamp TEXT,
        Service TEXT,
        Severity TEXT,
        Error_Code TEXT,
        Message TEXT
    )
    """)
    conn.commit()
    conn.close()

def insert_logs(df):
    conn = sqlite3.connect("logs.db")
    df.to_sql("logs", conn, if_exists="append", index=False)
    conn.close()

def query_errors(limit=5):
    conn = sqlite3.connect("logs.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM logs LIMIT ?", (limit,))
    rows = cursor.fetchall()
    conn.close()
    return rows