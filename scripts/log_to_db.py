# scripts/log_to_db.py
import sqlite3
import os
import sys
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(ROOT, 'metrics.db')

def ensure_table():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('''
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        event TEXT,
        status TEXT,
        duration REAL,
        ts TEXT
    )
    ''')
    conn.commit()
    conn.close()

def add_log(event, status, duration):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("INSERT INTO logs (event, status, duration, ts) VALUES (?,?,?,?)",
                (event, status, duration, datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()

if __name__ == '__main__':
    ensure_table()
    # expects: event status duration
    if len(sys.argv) >= 4:
        add_log(sys.argv[1], sys.argv[2], float(sys.argv[3]))
    else:
        print("Usage: python log_to_db.py <event> <status> <duration>")
