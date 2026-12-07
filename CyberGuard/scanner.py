import socket
from history import save_scan


def scan_network():
    hostname = socket.gethostname()
    ip_address = socket.gethostbyname(hostname)

    print("Hostname:", hostname)
    print("IP Address:", ip_address)

    save_scan(f"Hostname: {hostname}, IP: {ip_address}")

    print("Scan completed successfully!")


def scan_ports():
    target = "127.0.0.1"
    ports = [22, 80, 443, 3306, 8080]

    for port in ports:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            result = s.connect_ex((target, port))

            if result == 0:
                print(f"Port {port} is OPEN")
                save_scan(f"Port {port} is OPEN")
            else:
                print(f"Port {port} is CLOSED or unavailable")
                save_scan(f"Port {port} is CLOSED or unavailable")

    print("Port scan completed!")