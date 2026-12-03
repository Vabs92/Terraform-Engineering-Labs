import os
import time
from flask import Flask, jsonify
import psycopg

app = Flask(__name__)
DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("POSTGRES_DB", "appdb")
DB_USER = os.getenv("POSTGRES_USER", "appuser")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "")

def connect():
    return psycopg.connect(
        host=DB_HOST, dbname=DB_NAME, user=DB_USER,
        password=DB_PASSWORD, connect_timeout=3
    )

def initialize():
    for attempt in range(1, 16):
        try:
            with connect() as conn:
                conn.execute("CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY, message TEXT NOT NULL)")
                conn.execute("INSERT INTO visits (message) VALUES (%s)",
                             ("Hello from the web container",))
            print("Database initialized")
            return
        except Exception as exc:
            print(f"Database not ready ({attempt}/15): {exc}")
            time.sleep(2)
    raise RuntimeError("Database did not become ready")

@app.get("/")
def home():
    return jsonify(service="MZ-UCA multi-container demo",
                   status="running", database_host=DB_HOST)

@app.get("/health")
def health():
    try:
        with connect() as conn:
            conn.execute("SELECT 1")
        return jsonify(status="healthy", database="reachable"), 200
    except Exception as exc:
        return jsonify(status="unhealthy", detail=str(exc)), 503

@app.get("/visits")
def visits():
    with connect() as conn:
        rows = conn.execute("SELECT id, message FROM visits ORDER BY id").fetchall()
    return jsonify(rows)

if __name__ == "__main__":
    initialize()
    app.run(host="0.0.0.0", port=5000)
import time
from flask import Flask, jsonify
import psycopg

app = Flask(_name_)
DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("POSTGRES_DB", "appdb")
DB_USER = os.getenv("POSTGRES_USER", "appuser")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "")

def connect():
    return psycopg.connect(
        host=DB_HOST, dbname=DB_NAME, user=DB_USER,
        password=DB_PASSWORD, connect_timeout=3
    )

def initialize():
    for attempt in range(1, 16):
        try:
            with connect() as conn:
                conn.execute("CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY, message TEXT NOT NULL)")
                conn.execute("INSERT INTO visits (message) VALUES (%s)",
                             ("Hello from the web container",))
            print("Database initialized")
            return
        except Exception as exc:
            print(f"Database not ready ({attempt}/15): {exc}")
            time.sleep(2)
    raise RuntimeError("Database did not become ready")

@app.get("/")
def home():
    return jsonify(service="MZ-UCA multi-container demo",
                   status="running", database_host=DB_HOST)

@app.get("/health")
def health():
    try:
        with connect() as conn:
            conn.execute("SELECT 1")
        return jsonify(status="healthy", database="reachable"), 200
    except Exception as exc:
        return jsonify(status="unhealthy", detail=str(exc)), 503

@app.get("/visits")
def visits():
    with connect() as conn:
        rows = conn.execute("SELECT id, message FROM visits ORDER BY id").fetchall()
    return jsonify(rows)

if _name_ == "_main_":
    initialize()
    app.run(host="0.0.0.0", port=5000)
