from urllib.parse import urlparse


def normalize_url(url: str) -> str:
    """
    Normalize and validate a URL.

    Accepts:
    - google.com
    - https://google.com
    - http://google.com
    - google.com/search
    - 192.168.1.1
    - localhost
    """

    if not isinstance(url, str):
        raise ValueError("URL must be a string.")

    url = url.strip()

    if not url:
        raise ValueError("URL cannot be empty.")

    # Add HTTPS if the protocol is missing
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)

    if not parsed.hostname:
        raise ValueError("Invalid URL.")

    return url