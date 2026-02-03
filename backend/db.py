import sqlite3
import os

def init_db(db_path):
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS processes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    arrival REAL,
                    burst REAL,
                    priority TEXT
                )''')
    conn.commit()
    conn.close()

def add_process(db_path, name, arrival, burst, priority=''):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('INSERT INTO processes (name, arrival, burst, priority) VALUES (?, ?, ?, ?)', (name, arrival, burst, priority))
    conn.commit()
    conn.close()

def get_processes(db_path):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('SELECT id, name, arrival, burst, priority FROM processes ORDER BY arrival, id')
    rows = c.fetchall()
    conn.close()
    return [{'id': r[0], 'name': r[1], 'arrival': r[2], 'burst': r[3], 'priority': r[4]} for r in rows]

def clear_processes(db_path):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('DELETE FROM processes')
    conn.commit()
    conn.close()


def delete_process(db_path, pid):
    """Delete a process by id."""
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('DELETE FROM processes WHERE id = ?', (pid,))
    conn.commit()
    conn.close()
