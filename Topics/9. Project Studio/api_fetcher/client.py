"""APIClient: talks to a REST API with timeouts, retries and friendly errors."""
import time
from functools import wraps

import requests
from requests.exceptions import ConnectionError, HTTPError, Timeout


def retry(times=3, delay=1.0):
    """Decorator: retry a function on network errors before giving up."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, Timeout):
                    if attempt == times:
                        raise
                    print(f"Network problem, retrying ({attempt}/{times - 1})...")
                    time.sleep(delay)
        return wrapper
    return decorator


class APIClient:
    def __init__(self, base_url, timeout=10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    @retry(times=3, delay=1.0)
    def get(self, path, **params):
        r = requests.get(f"{self.base_url}/{path.lstrip('/')}",
                         params=params or None, timeout=self.timeout)
        r.raise_for_status()
        return r.json()


__all__ = ["APIClient", "retry", "ConnectionError", "HTTPError", "Timeout"]
