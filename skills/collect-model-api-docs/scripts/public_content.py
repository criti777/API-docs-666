"""Public snapshot policy: keep documentation text, omit page internals."""
import re
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

PUBLIC_VERSION = '1'
EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
URL = re.compile(r'https?://[^\s<>\"\x27`]+')
SENSITIVE = re.compile(r'(?i)(signature|credential|security.?token|access.?token|authorization|^token$|^sig$|^key$|^api.?key$)')


def redact(text):
    def clean(match):
        value = match.group(0)
        parts = urlsplit(value)
        if 'private' in parts.netloc.lower() or '/private/' in parts.path.lower():
            return '[redacted-private-url]'
        query = parse_qsl(parts.query, keep_blank_values=True)
        if any(SENSITIVE.search(key) for key, _ in query):
            query = [(key, 'REDACTED' if SENSITIVE.search(key) else val) for key, val in query]
            return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(query), parts.fragment))
        return value
    return EMAIL.sub('[redacted-email]', URL.sub(clean, text))


def redact_values(value):
    if isinstance(value, str):
        return redact(value)
    if isinstance(value, list):
        return [redact_values(item) for item in value]
    if isinstance(value, dict):
        return {key: redact_values(item) for key, item in value.items()}
    return value
