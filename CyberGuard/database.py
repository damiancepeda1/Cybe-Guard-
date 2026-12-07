import sqlite3


def initialize_database():
    connection = sqlite3.connect("cyberguard.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            result TEXT
        )
    """)

    connection.commit()
    connection.close()