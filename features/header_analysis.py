import requests
from config import REQUEST_TIMEOUT
from utils.url_utils import normalize_url

def analyze_headers(url: str) -> dict:
    """
    Retrieve important HTTP response headers.
    """
    normalized_url = normalize_url(url)
    try:
        response = requests.get(normalized_url, timeout=REQUEST_TIMEOUT)
        headers = response.headers
        return {
            "url": response.url,
            "status_code": response.status_code,
            "server": headers.get("Server", "Not Present"),
            "content_type": headers.get("Content-Type", "Not Present"),
            "strict_transport_security": headers.get(
                "Strict-Transport-Security",
                "Not Present",
            ),
            "x_frame_options": headers.get(
                "X-Frame-Options",
                "Not Present",
            ),
            "x_content_type_options": headers.get(
                "X-Content-Type-Options",
                "Not Present",
            ),
            "error": None,
        }
    except requests.RequestException as error:
        return {
            "url": normalized_url,
            "status_code": None,
            "server": None,
            "content_type": None,
            "strict_transport_security": None,
            "x_frame_options": None,
            "x_content_type_options": None,
            "error": str(error),
        }