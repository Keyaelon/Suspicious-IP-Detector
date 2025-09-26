# failed_login_detector.py

# Sample log entries
logs = [
    "Failed login from 192.168.1.2",
    "Failed login from 192.168.1.2",
    "Failed login from 192.168.1.2",
    "Failed login from 10.0.0.5",
    "Login successful from 10.0.0.5",
    "Failed login from 192.168.1.2"
]

# Count failed logins per IP
failed_logins = {}

for entry in logs:
    if "Failed login" in entry:
        ip = entry.split()[-1]
        failed_logins[ip] = failed_logins.get(ip, 0) + 1

# Check threshold
for ip, count in failed_logins.items():
    if count > 3:
        print(f"[WARNING] Possible brute-force attack from {ip} ({count} failed logins)")
