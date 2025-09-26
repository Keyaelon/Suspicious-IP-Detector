# port_scan_detector.py

# Simulated network traffic (IP:Port)
traffic = [
    "192.168.1.5:22",
    "192.168.1.5:23",
    "192.168.1.5:25",
    "192.168.1.5:80",
    "192.168.1.5:443",
    "10.0.0.5:80"
]

scan_activity = {}

for packet in traffic:
    ip, port = packet.split(":")
    if ip not in scan_activity:
        scan_activity[ip] = set()
    scan_activity[ip].add(port)

# Flag IPs scanning too many ports
for ip, ports in scan_activity.items():
    if len(ports) > 4:
        print(f"[ALERT] Port scan detected from {ip} (scanned {len(ports)} ports)")
