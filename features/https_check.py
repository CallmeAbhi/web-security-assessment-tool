from urllib.parse import urlparse
import requests
from config import REQUEST_TIMEOUT

def verify_https(url: str) -> dict:
    
    from utils.url_utils import normalize_url
    url = normalize_url(url)

    try:
        response = requests.get(url, timeout=REQUEST_TIMEOUT, allow_redirects=True)
        final_url = response.url
        protocol = urlparse(final_url).scheme.upper()
        secure = protocol == "HTTPS"
        return {
            "url": final_url,
            "protocol": protocol,
            "secure": secure,
            "error": None,
        }
    except requests.RequestException as error:
        return {
            "url": url,
            "protocol": None,
            "secure": False,
            "error": str(error),
        }