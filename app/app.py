# app/app.py
from flask import Flask, jsonify
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'metrics.db')

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    return "DevOps Mini App - Hello!"

@app.route('/health')
def health():
    return jsonify({"status": "ok"})

@app.route('/metrics')
def metrics():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, event, status, duration, ts FROM logs ORDER BY ts DESC LIMIT 50;")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return jsonify(rows)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
