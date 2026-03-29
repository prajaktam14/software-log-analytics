from fastapi import FastAPI
import sqlite3

app = FastAPI()

def get_db():
    return sqlite3.connect("logs.db")

@app.get("/errors")
def get_errors(limit: int = 10):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT Timestamp, Service, Severity, Error_Code, Message FROM logs LIMIT ?", (limit,))
    rows = cursor.fetchall()
    conn.close()
    return {"errors": rows}

@app.get("/stats")
def get_stats():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT Severity, COUNT(*) FROM logs GROUP BY Severity")
    rows = cursor.fetchall()
    conn.close()
    return {"stats": rows}