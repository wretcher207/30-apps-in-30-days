#!/usr/bin/env python3
"""
ship-day.py — End-of-day automation for the 30 Apps · 30 Days campaign.

Wraps the full daily workflow into a single command:
  1. Runs finish-day.py  → marks app done, updates GitHub repo metadata
  2. Runs render-landing.py → regenerates all landing pages
  3. Runs share-card.py  → generates today's social share card
  4. Git add + commit + push → ships the update to GitHub (triggers Pages deploy)

Usage:
  # GitHub-backed app (Lovable, Bolt, v0):
  python tracker/ship-day.py 3 vespers-sleep-tracker \\
      --homepage https://vespers.lovable.app

  # Replit / manual (no GitHub repo for the app itself):
  python tracker/ship-day.py 3 --manual \\
      --homepage https://replit.com/@wretcher207/vespers \\
      --language JavaScript

  # Dry run — shows every step without executing anything:
  python tracker/ship-day.py 3 vespers-sleep-tracker --homepage ... --dry-run

Run this from the repo root OR from the tracker/ folder — both work.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

# Always resolve to repo root regardless of where the script is called from
SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent if SCRIPT_DIR.name == "tracker" else SCRIPT_DIR
TRACKER_DIR = REPO_ROOT / "tracker"
GIT = Path(r"C:\Program Files\Git\cmd\git.exe")


# ─── helpers ──────────────────────────────────────────────────────────────────

def run(cmd: list, dry_run: bool = False, cwd=None) -> int:
    """Run a command, print it, return exit code. Skips if dry_run."""
    display = " ".join(str(c) for c in cmd)
    if dry_run:
        print(f"  [dry-run] {display}")
        return 0
    print(f"  $ {display}")
    result = subprocess.run(cmd, cwd=cwd or REPO_ROOT)
    return result.returncode


def git(*args, dry_run=False, cwd=None) -> int:
    return run([str(GIT), *args], dry_run=dry_run, cwd=cwd or REPO_ROOT)


def lookup_app(day: int) -> dict:
    state_path = TRACKER_DIR / "tracker-state.json"
    if not state_path.exists():
        sys.exit(f"ERROR: tracker-state.json not found at {state_path}")
    state = json.loads(state_path.read_text(encoding="utf-8"))
    for app in state["apps"]:
        if app["day"] == day:
            return app
    sys.exit(f"ERROR: day {day} not found in tracker-state.json")


def divider(label: str):
    print(f"\n{'─' * 50}")
    print(f"  {label}")
    print('─' * 50)


# ─── main ─────────────────────────────────────────────────────────────────────

def main():
    p = argparse.ArgumentParser(
        description="Ship a day: finish → render → share card → git push.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    p.add_argument("day", type=int, help="Day number (1–30)")
    p.add_argument("repo", nargs="?",
                   help="GitHub repo name for the app (e.g. vespers-sleep-tracker). Omit if --manual.")
    p.add_argument("--homepage", help="Live demo URL")
    p.add_argument("--manual", action="store_true",
                   help="No GitHub repo for this app (Replit, etc.)")
    p.add_argument("--language", default="",
                   help="Language label for manual apps (e.g. JavaScript)")
    p.add_argument("--notes", default="",
                   help="Free-text note for manual apps")
    p.add_argument("--topics", default="",
                   help="Extra GitHub topics (comma-separated)")
    p.add_argument("--skip-finish", action="store_true",
                   help="Skip finish-day.py (if you already ran it)")
    p.add_argument("--skip-render", action="store_true",
                   help="Skip render-landing.py and render-artifact.py")
    p.add_argument("--skip-card", action="store_true",
                   help="Skip share-card.py")
    p.add_argument("--skip-push", action="store_true",
                   help="Skip git commit + push (stage + print only)")
    p.add_argument("--dry-run", action="store_true",
                   help="Print every step without executing")
    args = p.parse_args()

    app = lookup_app(args.day)
    day_str = f"{args.day:02d}"
    name = app["name"]
    tagline = app.get("tagline", "")

    print(f"\n{'═' * 50}")
    print(f"  SHIPPING DAY {day_str}: {name.upper()}")
    print(f"  {tagline}")
    print(f"{'═' * 50}")

    # ── Step 1: finish-day.py ────────────────────────────────────────────────
    if not args.skip_finish:
        divider(f"Step 1/4 — finish-day.py (mark Day {day_str} done)")
        finish_cmd = [sys.executable, str(TRACKER_DIR / "finish-day.py"), str(args.day)]
        if args.manual:
            finish_cmd.append("--manual")
        elif args.repo:
            finish_cmd.append(args.repo)
        else:
            print("  WARNING: no repo name given and --manual not set. Skipping finish-day.")
            finish_cmd = None

        if finish_cmd:
            if args.homepage:
                finish_cmd += ["--homepage", args.homepage]
            if args.language:
                finish_cmd += ["--language", args.language]
            if args.notes:
                finish_cmd += ["--notes", args.notes]
            if args.topics:
                finish_cmd += ["--topics", args.topics]
            finish_cmd.append("--auto-description")
            finish_cmd.append("--skip-sync")   # we'll do the sync below

            rc = run(finish_cmd, dry_run=args.dry_run, cwd=REPO_ROOT)
            if rc != 0:
                print(f"  WARNING: finish-day.py exited {rc} — continuing anyway")
    else:
        print("\n  [skip] finish-day.py")

    # ── Step 2: render landing + artifact ───────────────────────────────────
    if not args.skip_render:
        divider("Step 2/4 — regenerate landing pages + tracker artifact")
        for script in ["fetch-state.py", "render-landing.py", "render-artifact.py"]:
            script_path = TRACKER_DIR / script
            if script_path.exists():
                rc = run([sys.executable, str(script_path)], dry_run=args.dry_run, cwd=TRACKER_DIR)
                if rc != 0:
                    print(f"  WARNING: {script} exited {rc} — continuing")
            else:
                print(f"  [skip] {script} (not found)")
    else:
        print("\n  [skip] render scripts")

    # ── Step 3: share card ───────────────────────────────────────────────────
    if not args.skip_card:
        divider(f"Step 3/4 — generate Day {day_str} share card")
        card_script = TRACKER_DIR / "share-card.py"
        if card_script.exists():
            rc = run(
                [sys.executable, str(card_script), str(args.day)],
                dry_run=args.dry_run,
                cwd=TRACKER_DIR,
            )
            if rc != 0:
                print(f"  WARNING: share-card.py exited {rc} — continuing")
        else:
            print("  [skip] share-card.py (not found)")
    else:
        print("\n  [skip] share card")

    # ── Step 4: git add, commit, push ────────────────────────────────────────
    divider("Step 4/4 — git commit + push")
    commit_msg = f"Day {day_str}: {name} shipped \U0001f525 — {tagline}"

    git("add", "-A", dry_run=args.dry_run)
    git("status", "--short", dry_run=args.dry_run)

    if not args.skip_push:
        rc = git("commit", "-m", commit_msg, dry_run=args.dry_run)
        if rc == 0 or args.dry_run:
            push_rc = git("push", "origin", "main", dry_run=args.dry_run)
            if push_rc == 0 or args.dry_run:
                print(f"\n  ✅ Pushed! GitHub Actions will deploy the tracker shortly.")
                print(f"  \U0001f517 https://github.com/wretcher207/30-apps-in-30-days")
            else:
                print(f"\n  ⚠️  Push failed (exit {push_rc}). Run: git push origin main")
        else:
            print(f"\n  ⚠️  Nothing to commit (exit {rc}) — tracker may already be up to date.")
    else:
        print("\n  [skip-push] Staged but not committed. Run manually:")
        print(f'  git commit -m "{commit_msg}"')
        print("  git push origin main")

    # ── Summary ──────────────────────────────────────────────────────────────
    state_path = TRACKER_DIR / "tracker-state.json"
    if state_path.exists() and not args.dry_run:
        state = json.loads(state_path.read_text(encoding="utf-8"))
        done = sum(1 for a in state["apps"] if a.get("status") == "done")
        remaining = 30 - done
        print(f"\n{'═' * 50}")
        print(f"  DAY {day_str} DONE  —  {done}/30 shipped  —  {remaining} remaining")
        nxt = next((a for a in state["apps"] if a.get("status") in ("next", "pending") and a["day"] > args.day), None)
        if nxt:
            print(f"  Up next →  Day {nxt['day']:02d}: {nxt['name']} ({nxt['builder']}) — {nxt['tagline']}")
        print('═' * 50)
    print()


if __name__ == "__main__":
    main()
