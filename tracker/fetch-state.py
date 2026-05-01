#!/usr/bin/env python3
"""GitHub state fetcher for 30 Apps · 30 Days tracker."""
from __future__ import annotations
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

GITHUB_USER = "wretcher207"
WORKSPACE = Path(__file__).resolve().parent.parent
STATE_PATH = WORKSPACE / "tracker" / "tracker-state.json"
CODEX_PATH = WORKSPACE / "tracker" / "codex-apps.json"
OVERRIDES_PATH = WORKSPACE / "tracker" / "manual-overrides.json"


def gh(path):
    url = f"https://api.github.com{path}"
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "spectre-tracker/1.0",
    })
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def commit_count(repo_name):
    try:
        url = f"https://api.github.com/repos/{GITHUB_USER}/{repo_name}/commits?per_page=1"
        req = urllib.request.Request(url, headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "spectre-tracker/1.0",
        })
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req, timeout=15) as resp:
            link = resp.headers.get("Link", "")
            import re
            m = re.search(r'page=(\d+)>;\s*rel="last"', link)
            if m:
                return int(m.group(1))
            data = json.loads(resp.read().decode("utf-8"))
            return len(data) if isinstance(data, list) else 0
    except Exception:
        return 0


def match_repo(app_name, repos):
    needle = app_name.lower()
    for r in repos:
        rn = r["name"].lower()
        if rn == needle or rn.startswith(needle + "-") or rn.startswith(needle + "_"):
            return r
    return None


def main():
    if not CODEX_PATH.exists():
        print(f"ERROR: codex file missing at {CODEX_PATH}", file=sys.stderr)
        sys.exit(1)
    with CODEX_PATH.open("r", encoding="utf-8") as f:
        codex = json.load(f)

    print(f"Fetching repos for {GITHUB_USER}...")
    repos = gh(f"/users/{GITHUB_USER}/repos?per_page=100&sort=updated")
    print(f"  found {len(repos)} repos")

    overrides_by_day = {}
    if OVERRIDES_PATH.exists():
        try:
            with OVERRIDES_PATH.open("r", encoding="utf-8") as f:
                ov = json.load(f)
            for entry in ov.get("overrides", []):
                if "day" in entry:
                    overrides_by_day[entry["day"]] = entry
            print(f"  loaded {len(overrides_by_day)} manual override(s)")
        except Exception as e:
            print(f"  warning: failed to load overrides: {e}", file=sys.stderr)

    apps_state = []
    for app in codex["apps"]:
        repo = match_repo(app["name"], repos)
        override = overrides_by_day.get(app["day"], {})
        clean_override = {k: v for k, v in override.items() if not k.startswith("_") and k != "day"}

        if repo:
            commits = commit_count(repo["name"])
            entry = {
                **app,
                "status": "done",
                "repo_url": repo["html_url"],
                "repo_name": repo["name"],
                "homepage": repo.get("homepage"),
                "description": repo.get("description"),
                "language": repo.get("language"),
                "topics": repo.get("topics", []),
                "pushed_at": repo["pushed_at"],
                "created_at": repo["created_at"],
                "commits": commits,
                "stars": repo.get("stargazers_count", 0),
            }
            entry.update(clean_override)
            apps_state.append(entry)
        elif clean_override.get("status") == "done":
            entry = {**app, **clean_override}
            apps_state.append(entry)
        else:
            entry = {**app, "status": "pending"}
            entry.update(clean_override)
            apps_state.append(entry)

    pending = [a for a in apps_state if a["status"] == "pending"]
    if pending:
        next_day = min(a["day"] for a in pending)
        for a in apps_state:
            if a["day"] == next_day:
                a["status"] = "next"

    state = {
        "last_synced": datetime.now(timezone.utc).isoformat(),
        "user": GITHUB_USER,
        "total": len(apps_state),
        "completed": sum(1 for a in apps_state if a["status"] == "done"),
        "apps": apps_state,
        "builders": codex.get("builders", []),
        "honorable_mentions": codex.get("honorable_mentions", []),
        "palette": codex.get("palette", []),
        "filters": codex.get("filters", []),
        "master_dna": codex.get("master_dna", ""),
    }

    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with STATE_PATH.open("w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False)
    print(f"State written: {STATE_PATH}")
    print(f"  done: {state['completed']}/{state['total']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
