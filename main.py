import sqlite3
from logger import log_incident
from db import create_table
from export import export_csv, export_json

def view_logs():
    conn = sqlite3.connect("incidents.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM incidents")
    rows = cursor.fetchall()
    
    headers = ["ID", "Timestamp", "IP", "Event Type", "Severity", "Description"]
    print(",".join(headers))
    for row in rows:
        print(",".join(str(item) for item in row))

def main():
    create_table()
    while True:
        print("\n--- Cyber Incident Logger ---")
        print("1. Log New Incident")
        print("2. View Logs")
        print("3. Export to CSV")
        print("4. Export to JSON")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            ip = input("Enter IP Address: ")
            event_type = input("Event Type (e.g., Login Failure, Port Scan): ")
            severity = input("Severity (Low/Medium/High): ")
            description = input("Description: ")
            log_incident(ip, event_type, severity, description)

        elif choice == "2":
            view_logs()

        elif choice == "3":
            export_csv()

        elif choice == "4":
            export_json()

        elif choice == "5":
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
