#!/usr/bin/env python3
"""Submit published toolkits.paxtechnologyservices.com URLs to IndexNow."""
from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOST = "toolkits.paxtechnologyservices.com"
BASE = f"https://{HOST}"
KEY_FILE = ROOT / "site" / "indexnow.key"
ENDPOINT = "https://api.indexnow.org/indexnow"


def urls() -> list[str]:
    sm = ROOT / "docs" / "sitemap.xml"
    found = re.findall(r"<loc>([^<]+)</loc>", sm.read_text(encoding="utf-8"))
    return found or [f"{BASE}/"]


def post(url: str, data: bytes, content_type: str) -> tuple[int, str]:
    headers = {
        "User-Agent": "PTS-IndexNow/1.0",
        "Content-Type": content_type,
    }
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")[:500]
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")[:500]


def main() -> int:
    key = KEY_FILE.read_text(encoding="utf-8").strip()
    if not (8 <= len(key) <= 128):
        print("bad IndexNow key", file=sys.stderr)
        return 1
    url_list = urls()
    payload = {
        "host": HOST,
        "key": key,
        "keyLocation": f"{BASE}/{key}.txt",
        "urlList": url_list,
    }
    raw = json.dumps(payload).encode("utf-8")
    status, body = post(ENDPOINT, raw, "application/json; charset=utf-8")
    print(f"IndexNow POST {ENDPOINT} ({len(url_list)} URLs) -> {status}")
    if body:
        print(body)
    return 0 if status in (200, 202) else 1


if __name__ == "__main__":
    raise SystemExit(main())
