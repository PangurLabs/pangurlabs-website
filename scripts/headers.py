#!/usr/bin/env python3
"""Keeps the security headers in firebase.json true to the pages.

The Content-Security-Policy lets a page run only this site's own script files, Cloudflare's counter, and the inline scripts
whose hashes it lists. An edited inline script no longer matches its hash and the browser would refuse it, so the form on
that page would stop working: the publish job runs this first and fails instead.

    python3 scripts/headers.py          fails when firebase.json and the pages differ
    python3 scripts/headers.py --write  rewrites the headers from the pages
"""

import base64
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COUNTER = "https://static.cloudflareinsights.com"


def inline_scripts() -> list[str]:
    found = set()
    for page in sorted(ROOT.rglob("*.html")):
        if "node_modules" in page.parts:
            continue
        text = page.read_bytes().decode()
        if re.search(r"<[^>]+\son[a-z]+\s*=", text):
            sys.exit(f"{page.relative_to(ROOT)}: an on...= attribute would be refused by the policy; use addEventListener")
        for attrs, body in re.findall(r"<script\b([^>]*)>(.*?)</script[^>]*>", text, re.S | re.I):
            if not re.search(r"\bsrc\s*=", attrs):
                found.add("'sha256-" + base64.b64encode(hashlib.sha256(body.encode()).digest()).decode() + "'")
    return sorted(found)


def headers() -> list[dict]:
    policy = "; ".join([
        "default-src 'self'",
        " ".join(["script-src 'self'", COUNTER, *inline_scripts()]),
        "style-src 'self' 'unsafe-inline'",
        "img-src 'self' data:",
        "connect-src 'self' https://cloudflareinsights.com",
        "object-src 'none'",
        "base-uri 'none'",
        "form-action 'self'",
        "frame-ancestors 'none'",
    ])
    return [{"source": "**", "headers": [
        {"key": "Content-Security-Policy", "value": policy},
        {"key": "X-Frame-Options", "value": "DENY"},
        {"key": "X-Content-Type-Options", "value": "nosniff"},
        {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"},
        {"key": "Permissions-Policy", "value": "camera=(), geolocation=(), microphone=(), payment=()"},
    ]}]


def main() -> int:
    path = ROOT / "firebase.json"
    config = json.loads(path.read_text())
    want = headers()
    if sys.argv[1:] == ["--write"]:
        config["hosting"]["headers"] = want
        path.write_text(json.dumps(config, indent=2) + "\n")
        return 0
    if config["hosting"].get("headers") != want:
        print("firebase.json's headers don't match the pages: run python3 scripts/headers.py --write")
        return 1
    print("headers: firebase.json matches the pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
