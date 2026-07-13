import requests
import time

def check_availability(url: str) -> dict:
    """
    Check whether a website is reachable.

    Args:
        url (str): Website URL.

    Returns:
        dict: Website availability information.
    """
    from utils.url_utils import normalize_url
    url = normalize_url(url)
    try:
        start_time = time.perf_counter()
        response = requests.get(url, timeout=5)
        response_time = round(time.perf_counter() - start_time, 3)
        status_code = response.status_code
        status_message = response.reason

        return {
            "url": url,
            "reachable": True,
            "status_code": status_code,
            "status_message": status_message,
            "response_time": response_time,
            "error": None,
        }

    except requests.RequestException as error:

        return {
            "url": url,
            "reachable": False,
            "status_code": None,
            "status_message": None,
            "response_time": None,
            "error": str(error),
        }