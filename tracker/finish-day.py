#!/usr/bin/env python3
"""
finish-day.py — one-shot day-completion helper for the 30 Apps · 30 Days tracker.

Usage examples:

  # GitHub-backed apps (Lovable / v0 / Bolt / any builder that pushes to GitHub):
  python3 finish-day.py 3 vespers-sleep-tracker \
      --homepage https://vespers.lovable.app \
      --topics lovable,pwa,utility,tailwind-v4

  # With auto-description from the codex tagline:
  python3 finish-day.py 3 vespers-sleep-tracker --homepage ... --auto-description

  # Manual mode (apps that DON'T live on GitHub — Replit no-Core, Bolt without repo, etc.):
  python3 finish-day.py 3 --manual \
      --homepage https://replit.com/@you/vespers \
      --language JavaScript \
      --notes "Built on Replit, no GitHub repo"

  # Dry run — shows what would happen without making changes:
  python3 finish-day.py 3 vespers-sleep-tracker --homepage ... --dry-run

After this runs successfully, ASK CLAUDE: "refresh the tracker" — the script
updates the workspace HTML but only Claude can push the new version to your
Cowork artifact via the cowork tool.
"""
from __future__ import annotations
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CODEX_PATH = ROOT / "codex-apps.json"
OVERRIDES_PATH = ROOT / "manual-overrides.json"
GITHUB_USER = "wretcher207"


def run(cmd, dry_run=False, **kwargs):
    """Run a shell command. Print and skip if dry_run."""
    pretty = " ".join(f'"{c}"' if " " in c else c for c in cmd)
    if dry_run:
        print(f"  [dry-run] would run: {pretty}")
        return None
    print(f"  $ {pretty}")
    return subprocess.run(cmd, check=True, **kwargs)


# Always-on tags + tech-keyword extraction map.
# Keys are case-insensitive substrings to scan for in the codex layout text;
# values are the GitHub topic to add when the keyword appears.
KEYWORD_TOPIC_MAP = {
    "pwa": "pwa",
    "tailwind v4": "tailwind-v4",
    "tailwind v3": "tailwind-v3",
    "shadcn/ui": "shadcn-ui",
    "shadcn": "shadcn-ui",
    "lucide": "lucide",
    "react 19": "react",
    "react +": "react",
    "next.js": "nextjs",
    "vite": "vite",
    "recharts": "recharts",
    "supabase": "supabase",
    "tanstack": "tanstack",
    "openai/anthropic": "llm",
    "anthropic api": "llm",
    "openai api": "llm",
    "llm api": "llm",
    "llm prompt": "llm",
    "llm streaming": "llm",
    "streaming llm": "llm",
    "ai api": "llm",
    "llm +": "llm",
    "mediarecorder": "web-audio",
    "web audio": "web-audio",
    "framer-motion": "framer-motion",
    "framer motion": "framer-motion",
    "devicemotion": "device-sensors",
    "deviceorientation": "device-sensors",
    "html2canvas": "canvas-export",
    "web share api": "web-share",
    "notification api": "notifications",
    "realtime": "realtime",
    "auth": "auth",
}


def derive_topics(app: dict, extra: list[str] | None = None) -> list[str]:
    """Build the GitHub topics list for an app from codex metadata + layout keywords.

    Always includes:  30-apps-in-30-days, the category, the builder.
    Adds tech tags by scanning the layout text for known keywords.
    User-supplied 'extra' topics merge in.
    Output is GitHub-compliant: lowercase, alphanumeric + hyphens, deduped, sorted.
    """
    topics: set[str] = set()
    topics.add("30-apps-in-30-days")
    if app.get("category"):
        topics.add(app["category"].lower())
    if app.get("builder"):
        topics.add(app["builder"].lower())

    # Scan both layout (the prompt body) and why (the elevator pitch describing tech needs)
    haystack = ((app.get("layout") or "") + " " + (app.get("why") or "")).lower()
    for keyword, topic in KEYWORD_TOPIC_MAP.items():
        if keyword in haystack:
            topics.add(topic)

    if extra:
        for t in extra:
            topics.add(t.strip().lower())

    cleaned = set()
    for t in topics:
        # GitHub topic rules: lowercase a-z, 0-9, hyphens; max 50 chars; max 50 topics per repo
        t = re.sub(r"[^a-z0-9-]", "-", t.lower())
        t = re.sub(r"-+", "-", t).strip("-")
        if t and len(t) <= 50:
            cleaned.add(t)

    # GitHub limits 20 topics per repo (was 20, then raised — sticking with 20 to be safe)
    return sorted(cleaned)[:20]


def lookup_codex_app(day: int):
    if not CODEX_PATH.exists():
        sys.exit(f"ERROR: codex file missing at {CODEX_PATH}")
    codex = json.load(open(CODEX_PATH, encoding="utf-8"))
    for a in codex["apps"]:
        if a["day"] == day:
            return a
    sys.exit(f"ERROR: day {day} not found in codex (valid: 1-30)")


def update_manual_override(day, fields, dry_run=False):
    """Add or update an entry in manual-overrides.json."""
    if OVERRIDES_PATH.exists():
        data = json.load(open(OVERRIDES_PATH, encoding="utf-8"))
    else:
        data = {"overrides": []}
    overrides = data.setdefault("overrides", [])
    # Replace existing entry for this day
    overrides = [o for o in overrides if o.get("day") != day]
    entry = {"day": day, "status": "done", **fields}
    overrides.append(entry)
    overrides.sort(key=lambda o: o.get("day", 0))
    data["overrides"] = overrides
    if dry_run:
        print(f"  [dry-run] would write override: {json.dumps(entry, indent=2)}")
        return
    json.dump(data, open(OVERRIDES_PATH, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print(f"  Override saved for day {day}")


def main():
    p = argparse.ArgumentParser(
        description="Finish a day in the 30-apps tracker.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    p.add_argument("day", type=int, help="Day number (1-30)")
    p.add_argument("repo", nargs="?", help="GitHub repo name (omit if --manual)")
    p.add_argument("--homepage", help="Live demo URL (Vercel, Netlify, Lovable, Replit, etc.)")
    p.add_argument("--description", help="Repo description text")
    p.add_argument("--auto-description", action="store_true",
                   help="Use the codex tagline as the description")
    p.add_argument("--topics", default="",
                   help="EXTRA topics to add beyond the auto-derived ones (comma-separated)")
    p.add_argument("--no-auto-topics", action="store_true",
                   help="Disable auto-deriving topics from codex metadata + layout. Only use --topics.")
    p.add_argument("--language", help="(Manual mode only) Language label to display, e.g. 'JavaScript'")
    p.add_argument("--notes", help="(Manual mode only) Free-text note shown on the card")
    p.add_argument("--manual", action="store_true",
                   help="Skip GitHub. Add a manual override instead (for Replit no-Core, etc.)")
    p.add_argument("--dry-run", action="store_true",
                   help="Show what would happen without making any changes")
    p.add_argument("--skip-sync", action="store_true",
                   help="Skip running fetch-state and render-artifact afterward")
    args = p.parse_args()

    app = lookup_codex_app(args.day)
    print(f"\n=== Day {args.day:02d}: {app['name']} ({app['builder']}) ===")
    print(f"    {app['tagline']}\n")

    description = args.description
    if args.auto_description and not description:
        description = app["tagline"]

    extra_topics = [t.strip() for t in args.topics.split(",") if t.strip()] if args.topics else []
    if args.no_auto_topics:
        topics = sorted({t.lower() for t in extra_topics})
    else:
        topics = derive_topics(app, extra=extra_topics)

    print(f"Topics → {', '.join(topics)}\n" if topics else "")

    if args.manual:
        print("Mode: MANUAL OVERRIDE (no GitHub)")
        fields = {}
        if args.homepage:
            fields["repo_url"] = args.homepage
            fields["homepage"] = args.homepage
        fields["repo_name"] = f"{app['name'].lower()} @ manual"
        if args.language:
            fields["language"] = args.language
        if description:
            fields["description"] = description
        if topics:
            fields["topics"] = topics
        if args.notes:
            fields["notes"] = args.notes
        update_manual_override(args.day, fields, dry_run=args.dry_run)
    else:
        if not args.repo:
            sys.exit("ERROR: repo name required (or use --manual). See --help.")
        print(f"Mode: GITHUB ({GITHUB_USER}/{args.repo})")

        if not shutil.which("gh"):
            print("\n  WARNING: 'gh' (GitHub CLI) is not installed.")
            print("  Install: https://cli.github.com/  (winget install GitHub.cli on Windows)")
            print("  Falling back: only running fetch + render. The repo's homepage/topics")
            print("  will stay whatever you've already set on github.com.")
        else:
            cmd = ["gh", "repo", "edit", f"{GITHUB_USER}/{args.repo}"]
            if args.homepage:
                cmd += ["--homepage", args.homepage]
            if description:
                cmd += ["--description", description]
            if topics:
                cmd += ["--add-topic", ",".join(topics)]
            if len(cmd) > 4:
                try:
                    run(cmd, dry_run=args.dry_run)
                except subprocess.CalledProcessError as e:
                    sys.exit(f"ERROR: gh repo edit failed (exit {e.returncode}). Check the repo name.")
            else:
                print("  (no field updates requested — skipping gh repo edit)")

    if args.skip_sync:
        print("\n  --skip-sync set, not regenerating artifact.")
        return 0

    print("\n--- Syncing state from GitHub ---")
    if not args.dry_run:
        try:
            subprocess.run([sys.executable, str(ROOT / "fetch-state.py")], check=True)
        except subprocess.CalledProcessError as e:
            sys.exit(f"ERROR: fetch-state failed (exit {e.returncode})")

    print("\n--- Rendering artifact HTML ---")
    if not args.dry_run:
        try:
            subprocess.run([sys.executable, str(ROOT / "render-artifact.py")], check=True)
        except subprocess.CalledProcessError as e:
            sys.exit(f"ERROR: render-artifact failed (exit {e.returncode})")

    # Summary
    if not args.dry_run:
        state = json.load(open(ROOT / "tracker-state.json", encoding="utf-8"))
        done_app = next((a for a in state["apps"] if a["day"] == args.day), None)
        if done_app:
            print(f"\n=== Day {args.day:02d} status ===")
            print(f"  {done_app['name']}: {done_app['status'].upper()}")
            if done_app.get("repo_url"):
                print(f"  Repo: {done_app['repo_url']}")
            if done_app.get("homepage"):
                print(f"  Demo: {done_app['homepage']}")
            if done_app.get("topics"):
                print(f"  Topics: {', '.join(done_app['topics'])}")
        print(f"\n  Total: {state['completed']}/{state['total']} done")
        nxt = next((a for a in state["apps"] if a["status"] == "next"), None)
        if nxt:
            print(f"  Up next: Day {nxt['day']:02d} {nxt['name']} ({nxt['builder']}) — {nxt['tagline']}")

    print("\n  >>> ASK CLAUDE TO REFRESH THE TRACKER <<<")
    print("  The workspace HTML is updated, but only Claude can push it to your Cowork artifact.")
    print("  Just say: \"refresh the tracker\" or \"push the tracker update\".")
    return 0


if __name__ == "__main__":
    sys.exit(main())
all GitHub.cli on Windows)")
            print("  Falling back: only running fetch + render. The repo's homepage/topics")
            print("  will stay whatever you've already set on github.com.")
        else:
            cmd = ["gh", "repo", "edit", f"{GITHUB_USER}/{args.repo}"]
            if args.homepage:
                cmd += ["--homepage", args.homepage]
            if description:
                cmd += ["--description", description]
            if topics:
                cmd += ["--add-topic", ",".join(topics)]
            if len(cmd) > 4:
                try:
                    run(cmd, dry_run=args.dry_run)
                except subprocess.CalledProcessError as e:
                    sys.exit(f"ERROR: gh repo edit failed (exit {e.returncode}). Check the repo name.")
            else:
                print("  (no field updates requested — skipping gh repo edit)")

    if args.skip_sync:
        print("\n  --skip-sync set, not regenerating artifact.")
        return 0

    print("\n--- Syncing state from GitHub ---")
    if not args.dry_run:
        try:
            subprocess.run([sys.executable, str(ROOT / "fetch-state.py")], check=True)
        except subprocess.CalledProcessError as e:
            sys.exit(f"ERROR: fetch-state failed (exit {e.returncode})")

    print("\n--- Rendering artifact HTML ---")
    if not args.dry_run:
        try:
            subprocess.run([sys.executable, str(ROOT / "render-artifact.py")], check=True)
        except subprocess.CalledProcessError as e:
            sys.exit(f"ERROR: render-artifact failed (exit {e.returncode})")

    if not args.dry_run:
        state = json.load(open(ROOT / "tracker-state.json", encoding="utf-8"))
        done_app = next((a for a in state["apps"] if a["day"] == args.day), None)
        if done_app:
            print(f"\n=== Day {args.day:02d} status ===")
            print(f"  {done_app['name']}: {done_app['status'].upper()}")
            if done_app.get("repo_url"):
                print(f"  Repo: {done_app['repo_url']}")
            if done_app.get("homepage"):
                print(f"  Demo: {done_app['homepage']}")
            if done_app.get("topics"):
                print(f"  Topics: {', '.join(done_app['topics'])}")
        print(f"\n  Total: {state['completed']}/{state['total']} done")
        nxt = next((a for a in state["apps"] if a["status"] == "next"), None)
        if nxt:
            print(f"  Up next: Day {nxt['day']:02d} {nxt['name']} ({nxt['builder']}) — {nxt['tagline']}")

    print("\n  >>> ASK CLAUDE TO REFRESH THE TRACKER <<<")
    print("  The workspace HTML is updated, but only Claude can push it to your Cowork artifact.")
    print("  Just say: \"refresh the tracker\" or \"push the tracker update\".")
    return 0


if __name__ == "__main__":
    sys.exit(main())
.exit(main())
.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
it to your Cowork artifact.")
    print("  Just say: \"refresh the tracker\" or \"push the tracker update\".")
    return 0


if __name__ == "__main__":
    sys.exit(main())
