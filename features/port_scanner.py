import socket
from urllib.parse import urlparse

from config import (
    COMMON_PORTS,
    PORT_SCAN_TIMEOUT,
)
from utils.url_utils import normalize_url

def scan_ports(url: str) -> dict:
    url = normalize_url(url)
    parsed_url = urlparse(url)
    hostname = parsed_url.hostname

    if not hostname:
        return {
            "url": url,
            "hostname": None,
            "ip_address": None,
            "open_ports": [],
            "error": "Invalid URL or hostname could not be extracted.",
        }

    try:
        ip_address = socket.gethostbyname(hostname)
    except socket.gaierror as e:
        return {
            "url": url,
            "hostname": hostname,
            "ip_address": None,
            "open_ports": [],
            "error": str(e),
        }

    open_ports = []
    for port, service in COMMON_PORTS.items():
        try:
            with socket.create_connection(
                (hostname, port),
                timeout=PORT_SCAN_TIMEOUT
            ):
                open_ports.append({
                    "port": port,
                    "service": service,
                    "status": "Open",
                })
        except (
            socket.timeout,
            ConnectionRefusedError,
            OSError,
        ):
            continue

    return {
        "url": url,
        "hostname": hostname,
        "ip_address": ip_address,
        "open_ports": open_ports,
        "error": None,
    }