import sqlite3

def connect():
    conn = sqlite3.connect("study.db")
    return conn

def create_table():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS records(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject TEXT,
        minutes INTEGER
    )
    """)

    conn.commit()
    conn.close()