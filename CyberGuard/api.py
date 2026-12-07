
from fastapi import FastAPI
import sqlite3
import socket
from database import initialize_database
from scanner import scan_ports
from security import security_alerts

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI()

initialize_database()
app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")

from risk import classify_risk


@app.get("/")
def home():
    return {
        "application": "CyberGuard",
        "version": "1.0",
        "status": "Online"
    }


@app.get("/history")
def get_history():
    connection = sqlite3.connect("cyberguard.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM scans ORDER BY id DESC")
    records = cursor.fetchall()

    connection.close()

    history = []

    for record in records:
        history.append({
            "id": record[0],
            "timestamp": record[1],
            "result": record[2]
        })

    return history


@app.get("/network")
def get_network():
    hostname = socket.gethostname()
    ip_address = socket.gethostbyname(hostname)

    return {
        "hostname": hostname,
        "ip_address": ip_address
    }


@app.post("/scan")
def run_scan():
    scan_ports()

    return {
        "status": "completed",
        "message": "Port scan completed successfully"
    }

@app.post("/alerts")
def run_alerts():
    security_alerts()

    return {
        "status": "completed",
        "message": "Security check completed successfully"
    }


@app.get("/stats")
def get_stats():
    connection = sqlite3.connect("cyberguard.db")
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM scans")
    total_records = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM scans WHERE result LIKE 'Port % is OPEN'")
    open_ports = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM scans WHERE result LIKE 'Port % is CLOSED%'")
    closed_ports = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM scans WHERE result LIKE 'Security Alert:%'")
    alerts = cursor.fetchone()[0]

    connection.close()

    return {
        "total_records": total_records,
        "open_ports": open_ports,
        "closed_ports": closed_ports,
        "security_alerts": alerts
    }


@app.get("/dashboard")
def dashboard():
    return FileResponse("frontend/index.html")



@app.get("/ports")
def get_ports():
    connection = sqlite3.connect("cyberguard.db")
    cursor = connection.cursor()

    ports = {
        22: "SSH",
        80: "HTTP",
        443: "HTTPS",
        3306: "MySQL",
        8080: "HTTP Alternate"
    }

    results = []

    for port, service in ports.items():
        cursor.execute(
            "SELECT timestamp, result FROM scans "
            "WHERE result LIKE ? ORDER BY id DESC LIMIT 1",
            (f"Port {port} is %",)
        )

        record = cursor.fetchone()

        status = "Unknown"
        timestamp = None

        if record:
            timestamp = record[0]

            if record[1].endswith("is OPEN"):
                status = "Open"
            else:
                status = "Closed or unavailable"

        risk, recommendation = classify_risk(port, status)

        results.append({
            "port": port,
            "service": service,
            "status": status,
            "last_checked": timestamp,
            "risk": risk,
            "recommendation": recommendation
        })

    connection.close()

    return results

