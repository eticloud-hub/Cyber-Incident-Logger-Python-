import sqlite3

def create_connection():
    return sqlite3.connect("incidents.db")

def create_table():
    with create_connection() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS incidents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                ip TEXT,
                event_type TEXT,
                severity TEXT,
                description TEXT
            )
        ''')

def insert_incident(timestamp, ip, event_type, severity, description):
    with create_connection() as conn:
        conn.execute('''
            INSERT INTO incidents (timestamp, ip, event_type, severity, description)
            VALUES (?, ?, ?, ?, ?)
        ''', (timestamp, ip, event_type, severity, description))
