import json
import random


class APIError(Exception):
    """Base class for every error raised by the mock API."""


class APITimeoutError(APIError):
    """Raised when the server does not reply in time."""


class DataFormatError(APIError):
    """Raised when the reply is not valid JSON."""


def fetch_data(url):
    """Pretend to call an API: randomly time out, send bad JSON or send good JSON."""
    outcome = random.choice(["ok", "timeout", "bad_format"])
    if outcome == "timeout":
        raise APITimeoutError(f"No response from {url} after 5 seconds")
    reply = '{"id": 1, "name": "Asha"}' if outcome == "ok" else "{'id': 1, name: Asha}"
    try:
        return json.loads(reply)
    except json.JSONDecodeError as err:
        raise DataFormatError(f"Invalid JSON from {url}: {err.msg}") from err


if __name__ == "__main__":
    random.seed(42)  # same output on every run
    counts = {"success": 0, "timeout": 0, "format_error": 0}
    for i in range(1, 31):
        try:
            data = fetch_data("https://api.example.com/users/1")
            counts["success"] += 1
            print(f"Request {i:2}: OK          -> {data}")
        except APITimeoutError as err:
            counts["timeout"] += 1
            print(f"Request {i:2}: TIMEOUT     -> {err}")
        except DataFormatError as err:
            counts["format_error"] += 1
            print(f"Request {i:2}: BAD FORMAT  -> {err}")
    print("Summary:", counts)
