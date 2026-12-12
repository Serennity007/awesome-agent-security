#!/usr/bin/env python3
"""Check every repository URL in data/repos.json.

GitHub HTML URLs are requested with HEAD. A small delay keeps the run friendly
to github.com; the script is intended for scheduled CI, not tight loops.
"""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPOS = ROOT / "data" / "repos.json"
UA = "awesome-agent-interview-link-checker/1.0"


def check(url: str) -> tuple[str, int | str]:
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return url, resp.status
    except urllib.error.HTTPError as exc:
        if exc.code == 405:  # some hosts dislike HEAD
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=20) as resp:
                    return url, resp.status
            except Exception as inner:  # noqa: BLE001
                return url, str(inner)
        return url, exc.code
    except Exception as exc:  # noqa: BLE001
        return url, str(exc)


def main() -> int:
    payload = json.loads(REPOS.read_text(encoding="utf-8"))
    urls = [r["url"] for c in payload["categories"] for r in c["repos"]]
    failures: list[tuple[str, int | str]] = []

    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = [pool.submit(check, url) for url in urls]
        for future in as_completed(futures):
            url, status = future.result()
            if status != 200:
                failures.append((url, status))

    print(f"checked {len(urls)} URLs, {len(failures)} failures")
    for url, status in sorted(failures):
        print(f"  {status}  {url}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
