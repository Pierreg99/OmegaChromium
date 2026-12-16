"""Fail-closed top-level navigation policy for the first HTTPS-only slice."""
from urllib.parse import urlsplit

def navigation_allowed(value: str) -> bool:
    if not value or any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in value) or "\\" in value:
        return False
    try:
        parts = urlsplit(value)
        return bool(parts.scheme.lower() == "https" and parts.hostname and
                    parts.username is None and parts.password is None and
                    "%" not in parts.netloc and parts.port != 0)
    except ValueError:
        return False

def address_target(value: str) -> str:
    value = value.strip()
    if "://" not in value and ":" not in value:
        value = "https://" + value
    if not navigation_allowed(value):
        raise ValueError("Only valid HTTPS addresses without credentials are supported.")
    return value
