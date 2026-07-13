import socket
from urllib.parse import urlparse

def get_dns_info(url: str) -> dict:
    """
    Get DNS information for a given URL.

    Args:
        url (str): The URL to look up.
    """
    from utils.url_utils import normalize_url
    url = normalize_url(url)
    
    hostname = urlparse(url).hostname
    
    if not hostname:
        return {
            "domain": None,
            "hostname": None,
            "ip_address": None,
            "error": "Invalid URL"
        }
    try:
        ip_address = socket.gethostbyname(hostname)
        return {
            "domain": hostname,
            "hostname": hostname,
            "ip_address": ip_address,
            "error": None
            }   
    
    except socket.gaierror as e:
        return {
            "domain": hostname,
            "hostname": hostname,
            "ip_address": None,
            "error": str(e)
    }
    