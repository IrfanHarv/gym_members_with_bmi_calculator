
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "gym_dutabangsa"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS member (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama TEXT,
        alamat TEXT,
        no_telp TEXT,
        paket TEXT,
        tanggal_mulai TEXT,
        umur INTEGER,
        berat REAL,
        tinggi REAL
    )""")
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
