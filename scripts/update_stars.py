#!/usr/bin/env python3
"""Refresh star counts and metadata for every curated repository.

Usage:
    GITHUB_TOKEN=ghp_xxx python scripts/update_stars.py
    python scripts/update_stars.py --check   # fail if any repo is unreachable

The GitHub REST API is used directly (stdlib only), so the script also works in
GitHub Actions with the default `GITHUB_TOKEN`.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_data import DATA, ROOT, build, read_curation  # noqa: E402

META = DATA / "repos_meta.json"
API = "https://api.github.com/repos/{repo}"
UA = "awesome-agent-interview/1.0 (+https://github.com/Serennity007/awesome-agent-interview)"


def fetch(repo: str, token: str | None) -> dict:
    req = urllib.request.Request(
        API.format(repo=repo),
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": UA,
            "X-GitHub-Api-Version": "2022-11-28",
            **({"Authorization": f"Bearer {token}"} if token else {}),
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def load_old() -> dict[str, dict]:
    if not META.exists():
        return {}
    try:
        payload = json.loads(META.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    return {item["repo"]: item for item in payload.get("repos", []) if item.get("repo")}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="exit non-zero when a repo cannot be fetched")
    args = parser.parse_args()

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    rows = read_curation()
    old = load_old()
    out: list[dict] = []
    failures: list[str] = []

    for index, row in enumerate(rows, 1):
        repo = row["repo"]
        try:
            data = fetch(repo, token)
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                failures.append(f"{repo}: 404")
                if repo in old:
                    out.append(old[repo])
                continue
            if exc.code in (403, 429):
                reset = exc.headers.get("X-RateLimit-Reset")
                hint = f" (rate limit resets at {reset})" if reset else ""
                print(f"rate limited at {repo}{hint}", file=sys.stderr)
                if repo in old:
                    out.append(old[repo])
                failures.append(f"{repo}: {exc.code}")
                continue
            failures.append(f"{repo}: HTTP {exc.code}")
            if repo in old:
                out.append(old[repo])
            continue
        except (urllib.error.URLError, TimeoutError) as exc:
            failures.append(f"{repo}: {exc}")
            if repo in old:
                out.append(old[repo])
            continue

        out.append(
            {
                "repo": repo,
                "canonical": data.get("full_name", repo),
                "url": data.get("html_url", f"https://github.com/{repo}"),
                "stars": int(data.get("stargazers_count", 0)),
                "forks": int(data.get("forks_count", 0)),
                "language": data.get("language") or "",
                "description": (data.get("description") or "").strip(),
                "license": ((data.get("license") or {}).get("spdx_id") or ""),
                "pushed_at": data.get("pushed_at") or "",
                "archived": bool(data.get("archived", False)),
            }
        )
        if index % 20 == 0:
            print(f"  {index}/{len(rows)} fetched")

    payload = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "repos": out,
    }
    META.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {META.relative_to(ROOT)} ({len(out)} repos)")

    if failures:
        print("\nfailures:", file=sys.stderr)
        for failure in failures:
            print(f"  - {failure}", file=sys.stderr)
    if args.check and failures:
        return 1

    build()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
