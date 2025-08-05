import sqlite3
import csv
import json

def export_csv(filename="incidents.csv"):
    conn = sqlite3.connect("incidents.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM incidents")
    rows = cursor.fetchall()

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Timestamp", "IP", "Event Type", "Severity", "Description"])
        writer.writerows(rows)

    print(f"Exported to {filename}")

def export_json(filename="incidents.json"):
    conn = sqlite3.connect("incidents.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM incidents")
    rows = cursor.fetchall()

    data = [
        {
            "id": row[0],
            "timestamp": row[1],
            "ip": row[2],
            "event_type": row[3],
            "severity": row[4],
            "description": row[5]
        }
        for row in rows
    ]

    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

    print(f"Exported to {filename}")
