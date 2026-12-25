#!/usr/bin/env python3
"""Quickstart: fetch public Facebook profiles and Pages via Apify.

Usage:
    APIFY_TOKEN=your_token python3 examples/fetch_profiles.py zuck NASA Millyscommunitycafe
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request

ENDPOINT = (
    "https://api.apify.com/v2/acts/benthepythondev~facebook-profile-scraper/"
    "run-sync-get-dataset-items?clean=true&format=json"
)


def main() -> int:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        print("Set APIFY_TOKEN from https://console.apify.com/settings/integrations", file=sys.stderr)
        return 1
    profiles = sys.argv[1:] or [
        "https://www.facebook.com/zuck",
        "https://www.facebook.com/NASA",
        "https://www.facebook.com/Millyscommunitycafe",
    ]
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps({"profiles": profiles}).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        rows = json.loads(resp.read().decode("utf-8"))
    print(json.dumps(rows, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
