from datetime import datetime
from db import insert_incident

def log_incident(ip, event_type, severity, description):
    timestamp = datetime.now().isoformat()
    insert_incident(timestamp, ip, event_type, severity, description)
    print(f"[LOGGED] {timestamp} - {event_type} - {ip}")
