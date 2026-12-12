#!/usr/bin/env python3
"""Validate curation data before committing.

Checks:
  - every row has the right number of fields
  - categories and levels are known
  - repositories are unique
  - every curated repo has metadata
  - generated stats are internally consistent
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CURATION = ROOT / "data" / "curation.psv"
REPOS = ROOT / "data" / "repos.json"
META = ROOT / "data" / "repos_meta.json"

REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
CATEGORIES = {
    "frameworks",
    "injection",
    "agent",
    "guardrails",
    "privacy",
    "supply",
    "bench",
    "ai4sec",
}
LEVELS = {"core", "advanced", "optional"}
LANGS = {"en", "zh", "ja", "multi"}


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    rows = []
    for lineno, raw in enumerate(CURATION.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("repo|"):
            continue
        parts = line.split("|")
        if len(parts) not in (5, 6):
            fail(f"curation.psv:{lineno}: expected 5 or 6 fields, got {len(parts)}")
        repo, category, level, lang, note = [p.strip() for p in parts[:5]]
        if not REPO_RE.match(repo):
            fail(f"curation.psv:{lineno}: invalid repo {repo!r}")
        if category not in CATEGORIES:
            fail(f"curation.psv:{lineno}: unknown category {category!r}")
        if level not in LEVELS:
            fail(f"curation.psv:{lineno}: unknown level {level!r}")
        if lang not in LANGS:
            fail(f"curation.psv:{lineno}: unknown lang {lang!r}")
        if not note:
            fail(f"curation.psv:{lineno}: empty note")
        rows.append(repo)

    if len(rows) != len(set(rows)):
        duplicates = sorted({r for r in rows if rows.count(r) > 1})
        fail(f"duplicate repositories: {duplicates}")

    meta = json.loads(META.read_text(encoding="utf-8"))["repos"]
    meta_names = {item["repo"] for item in meta}
    missing = sorted(set(rows) - meta_names)
    if missing:
        fail(f"missing metadata for {len(missing)} repos: {missing[:5]}")

    payload = json.loads(REPOS.read_text(encoding="utf-8"))
    stats = payload["stats"]
    if stats["repos"] != len(rows):
        fail(f"repos.json count {stats['repos']} != curation count {len(rows)}")
    if stats["stars"] != sum(r["stars"] for c in payload["categories"] for r in c["repos"]):
        fail("repos.json star total is inconsistent")
    if sum(c["count"] for c in payload["categories"]) != len(rows):
        fail("category counts do not add up")

    print(f"OK: {len(rows)} repositories, {stats['stars']:,} combined stars, {len(payload['categories'])} categories")


if __name__ == "__main__":
    main()
