import sqlite3
from datetime import datetime


def save_scan(results):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    connection = sqlite3.connect("cyberguard.db")
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO scans (timestamp, result) VALUES (?, ?)",
        (time, results)
    )

    connection.commit()
    connection.close()


def view_history():
    connection = sqlite3.connect("cyberguard.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM scans")
    records = cursor.fetchall()

    if not records:
        print("No scan history available.")
    else:
        for record in records:
            print(f"ID: {record[0]} | Time: {record[1]} | Result: {record[2]}")
    connection.close()