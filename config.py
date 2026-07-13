# ==========================================
# Web Security Assessment Tool Configuration
# ==========================================

# Request timeout (seconds)
REQUEST_TIMEOUT = 5

# Port scan timeout (seconds)
PORT_SCAN_TIMEOUT = 0.5

# Common ports to scan
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "Remote Desktop",
}

# Report directory
REPORT_DIRECTORY = "reports"

# Report file prefix
REPORT_PREFIX = "security_report"