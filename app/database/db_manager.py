import sqlite3

def create_connection():
    conn = sqlite3.connect("travel.db")
    return conn

def create_tables():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS trips (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        source TEXT,
        destination TEXT,
        days INTEGER,
        budget INTEGER
    )
    ''')

    conn.commit()
    conn.close()
