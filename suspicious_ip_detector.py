# suspicious_ip_detector.py

# List of known suspicious IPs (fake sample)
blacklist = ["192.168.1.100", "10.0.0.50", "172.16.0.66"]

# Fake network log entries
logs = [
    "User login from 192.168.1.2",
    "Failed login from 10.0.0.50",
    "Connection attempt from 172.16.0.66",
    "User login from 192.168.1.10"
]

# Scan logs
for entry in logs:
    for bad_ip in blacklist:
        if bad_ip in entry:
            print(f"[ALERT] Suspicious activity detected: {entry}")
