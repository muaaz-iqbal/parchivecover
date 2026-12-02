#!/usr/bin/env python3
"""Estimate Pull Shark progress from GitHub's merged-PR search."""

import argparse
import json
import re
import subprocess
import sys

# Community-reported thresholds; GitHub does not publish guaranteed counts.
TIERS = ((2, "base"), (16, "bronze"), (128, "silver"), (1024, "gold"))


def gh_json(*args):
    result = subprocess.run(
        ["gh", *args], capture_output=True, text=True, check=True
    )
    return json.loads(result.stdout)


def estimate(count):
    current = "none"
    for threshold, tier in TIERS:
        if count < threshold:
            return current, tier, threshold - count
        current = tier
    return current, None, 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("username", nargs="?", help="GitHub login (defaults to the authenticated user)")
    args = parser.parse_args(argv)
    try:
        login = args.username or gh_json("api", "user")["login"]
        if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?", login):
            parser.error("invalid GitHub login")
        result = gh_json(
            "api", "--method", "GET", "search/issues",
            "-f", f"q=author:{login} type:pr is:merged", "-f", "per_page=1",
        )
        count = result["total_count"]
        current, next_tier, remaining = estimate(count)
        print(f"@{login}: {count} merged pull requests visible to this account")
        print(f"Estimated tier: {current}")
        if next_tier:
            print(f"Estimated PRs to {next_tier}: {remaining}")
        else:
            print("Estimated highest tier reached")
        if result.get("incomplete_results"):
            print("Warning: GitHub returned incomplete search results; retry later.")
        print("Estimates only: GitHub determines achievement eligibility and awards.")
        return 0
    except (subprocess.CalledProcessError, FileNotFoundError, json.JSONDecodeError, KeyError) as exc:
        detail = getattr(exc, "stderr", "") or str(exc)
        print(f"Could not query GitHub: {detail.strip()}", file=sys.stderr)
        print("Install GitHub CLI and run 'gh auth login', then retry.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
