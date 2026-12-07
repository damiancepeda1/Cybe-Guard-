import socket
from history import save_scan

def security_alerts():
    risky_ports = {
        21: "FTP - May transmit data without encryption",
        23: "Telnet - Unencrypted remote access",
        3306: "MySQL - Check database access restrictions",
        3389: "RDP - Check remote desktop security"
    }

    target = "127.0.0.1"
    alerts = 0

    for port, warning in risky_ports.items():
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            result = s.connect_ex((target, port))

            if result == 0:
                print(f"WARNING: Port {port} is open")
                print(warning)
                save_scan(f"Security Alert: {warning}")
                alerts += 1

    if alerts == 0:
        print("No security alerts detected on tested ports.")

    print("Security check completed!")