import re
from typing import Optional

import requests


CSRF_RE = re.compile(r'name="csrf_token" value="([^"]+)"')


def extract_csrf_token(html: str) -> Optional[str]:
    match = CSRF_RE.search(html)
    return match.group(1) if match else None


def get_csrf(session: requests.Session, url: str) -> str:
    response = session.get(url, timeout=10)
    response.raise_for_status()
    token = extract_csrf_token(response.text)
    if not token:
        raise RuntimeError(f'CSRF token not found at {url}')
    return token
