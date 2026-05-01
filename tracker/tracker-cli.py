#!/usr/bin/env python3
"""
tracker-cli.py — Unified CLI for the 30 Apps · 30 Days tracker.

One command to rule them all. Subcommands:

  status     — Show overall progress (X/30, next up, recent commits)
  list       — Show all 30 apps with their status
  next       — Show only the next pending app (handy for "what do I ship today?")
  sync       — Run fetch-state + render-artifact (refresh from GitHub)
  finish     — Mark a day done (wraps finish-day.py)
  share      — Generate a PNG share card for a day (wraps share-card.py)
  open       — Print the path to the live artifact

Examples:
  python3 tracker-cli.py status
  python3 tracker-cli.py list --pending
  python3 tracker-cli.py next
  python3 tracker-cli.py sync
  python3 tracker-cli.py finish 3 vespers-sleep-tracker --homepage https://vespers.lovable.app --auto-description
  python3 tracker-cli.py share 1
"""
from __future__ import annotations
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STATE_PATH = ROOT / "tracker-state.json"
ARTIFACT_PATH = ROOT / "artifact.html"

# ANSI color codes (degrade gracefully on non-TTYs)
def _color_supported() -> bool:
    return sys.stdout.isatty()

if _color_supported():
    TOXIC = "\033[38;5;47m"   # bright green
    DIM = "\033[38;5;240m"    # gray
    BOLD = "\033[1m"
    RESET = "\033[0m"
    YELLOW = "\033[38;5;220m"
    RED = "\033[38;5;197m"
else:
    TOXIC = DIM = BOLD = RESET = YELLOW = RED = ""


def load_state():
    if not STATE_PATH.exists():
        sys.exit(f"ERROR: state file missing. Run: tracker-cli sync")
    return json.load(open(STATE_PATH, encoding="utf-8"))


def status_glyph(status):
    return {
        "done": f"{TOXIC}✓{RESET}",
        "next": f"{YELLOW}▸{RESET}",
        "pending": f"{DIM}·{RESET}",
    }.get(status, "?")


def cmd_status(args):
    s = load_state()
    completed = s["completed"]
    total = s["total"]
    pct = round(completed / total * 100) if total else 0
    bar_w = 40
    fill = int(bar_w * completed / total) if total else 0
    bar = TOXIC + "█" * fill + DIM + "░" * (bar_w - fill) + RESET

    print()
    print(f"  {BOLD}30 APPS · 30 DAYS{RESET}")
    print(f"  {DIM}@wretcher · spectre tracker{RESET}")
    print()
    print(f"  Progress:  {bar}  {TOXIC}{BOLD}{completed:02d}/{total}{RESET}  {DIM}({pct}%){RESET}")
    print(f"  Last sync: {DIM}{s['last_synced'][:19].replace('T', ' ')} UTC{RESET}")
    print()

    # Done apps
    done = [a for a in s["apps"] if a["status"] == "done"]
    if done:
        print(f"  {TOXIC}✓ Done{RESET} ({len(done)}):")
        for a in done:
            commits = a.get("commits")
            extra = f"  {DIM}· {commits} commits{RESET}" if commits else ""
            print(f"    {status_glyph('done')} Day {a['day']:02d}  {BOLD}{a['name']}{RESET}{extra}")
        print()

    # Next app
    nxt = next((a for a in s["apps"] if a["status"] == "next"), None)
    if nxt:
        print(f"  {YELLOW}▸ Up next:{RESET}")
        print(f"    {status_glyph('next')} Day {nxt['day']:02d}  {BOLD}{nxt['name']}{RESET}  {DIM}({nxt['builder']}){RESET}")
        print(f"      {DIM}{nxt['tagline']}{RESET}")
        print()


def cmd_list(args):
    s = load_state()
    apps = s["apps"]
    if args.pending:
        apps = [a for a in apps if a["status"] != "done"]
    elif args.done:
        apps = [a for a in apps if a["status"] == "done"]
    print()
    for a in apps:
        glyph = status_glyph(a["status"])
        name = f"{BOLD}{a['name']:12s}{RESET}"
        builder = f"{DIM}{a['builder']:8s}{RESET}"
        category = f"{DIM}{a['category']:8s}{RESET}"
        tag = a.get("tagline", "")[:50]
        print(f"  {glyph} Day {a['day']:02d}  {name}  {builder}  {category}  {DIM}{tag}{RESET}")
    print()


def cmd_next(args):
    s = load_state()
    nxt = next((a for a in s["apps"] if a["status"] == "next"), None)
    if not nxt:
        print(f"\n  {TOXIC}All 30 done. The campaign is complete.{RESET}\n")
        return
    print()
    print(f"  {YELLOW}▸ Day {nxt['day']:02d}: {BOLD}{nxt['name']}{RESET}")
    print(f"  {DIM}Builder:{RESET}  {nxt['builder']}")
    print(f"  {DIM}Category:{RESET} {nxt['category']}")
    print(f"  {DIM}Tagline:{RESET}  {nxt['tagline']}")
    print(f"  {DIM}Why:{RESET}      {nxt.get('why', '—')}")
    print()
    print(f"  Suggested repo name: {TOXIC}{nxt['name'].lower()}-{nxt['category']}{RESET}")
    print(f"  After shipping, run:")
    print(f"    {DIM}python3 tracker-cli.py finish {nxt['day']} {nxt['name'].lower()}-<slug> --homepage <url> --auto-description{RESET}")
    print()


def cmd_sync(args):
    print(f"\n  {DIM}--- Fetching from GitHub ---{RESET}")
    subprocess.run([sys.executable, str(ROOT / "fetch-state.py")], check=True)
    print(f"\n  {DIM}--- Rendering artifact HTML ---{RESET}")
    subprocess.run([sys.executable, str(ROOT / "render-artifact.py")], check=True)
    # Refresh landing site if it already exists (don't auto-create on first sync)
    if (ROOT / "landing" / "index.html").exists():
        print(f"\n  {DIM}--- Regenerating landing site ---{RESET}")
        subprocess.run([sys.executable, str(ROOT / "render-landing.py")], check=True)
    print(f"\n  {TOXIC}Done.{RESET} Ask Claude to refresh the tracker artifact.\n")


def cmd_finish(args):
    forwarded = [str(args.day)]
    if args.repo:
        forwarded.append(args.repo)
    if args.homepage:
        forwarded += ["--homepage", args.homepage]
    if args.description:
        forwarded += ["--description", args.description]
    if args.auto_description:
        forwarded += ["--auto-description"]
    if args.topics:
        forwarded += ["--topics", args.topics]
    if args.no_auto_topics:
        forwarded += ["--no-auto-topics"]
    if args.language:
        forwarded += ["--language", args.language]
    if args.notes:
        forwarded += ["--notes", args.notes]
    if args.manual:
        forwarded += ["--manual"]
    if args.dry_run:
        forwarded += ["--dry-run"]
    subprocess.run([sys.executable, str(ROOT / "finish-day.py"), *forwarded], check=False)


def cmd_share(args):
    forwarded = [str(args.day)]
    if args.output:
        forwarded += ["--output", args.output]
    subprocess.run([sys.executable, str(ROOT / "share-card.py"), *forwarded], check=False)


def cmd_open(args):
    print(f"\n  Workspace HTML: {ARTIFACT_PATH}")
    cowork_path = Path("C:/Users/david/Documents/Claude/Artifacts/30-apps-tracker/index.html")
    print(f"  Cowork artifact: {cowork_path}")
    landing = ROOT / "landing" / "index.html"
    if landing.exists():
        print(f"  Landing site:    {landing}")
    print(f"  {DIM}(Open the artifact from your Cowork sidebar to see the live version.){RESET}\n")


def cmd_landing(args):
    """Generate the public-facing static landing site."""
    print(f"\n  {DIM}--- Generating landing site ---{RESET}")
    subprocess.run([sys.executable, str(ROOT / "render-landing.py")], check=True)
    landing = ROOT / "landing" / "index.html"
    print(f"\n  {TOXIC}Done.{RESET}")
    print(f"  Local preview: {landing}")
    print(f"  Drag the {DIM}landing/{RESET} folder onto {TOXIC}https://app.netlify.com/drop{RESET} to deploy instantly.")
    print(f"  Or run: {DIM}tracker-cli deploy{RESET}\n")


def cmd_deploy(args):
    """Deploy the landing/ folder to Netlify if the CLI is available."""
    landing = ROOT / "landing"
    if not landing.exists() or not (landing / "index.html").exists():
        print(f"\n  {RED}No landing site yet.{RESET} Run: {DIM}tracker-cli landing{RESET} first.\n")
        return 1
    import shutil as _sh
    if not _sh.which("netlify"):
        print(f"\n  {YELLOW}Netlify CLI not installed.{RESET}")
        print(f"  Two options:\n")
        print(f"  1. {TOXIC}Drag-and-drop deploy:{RESET} go to {TOXIC}https://app.netlify.com/drop{RESET}")
        print(f"     and drag the {DIM}{landing}{RESET} folder onto the page.")
        print(f"  2. {TOXIC}Install Netlify CLI:{RESET}")
        print(f"     {DIM}npm install -g netlify-cli && netlify login && netlify deploy --prod --dir=tracker/landing{RESET}\n")
        return 0
    cmd = ["netlify", "deploy", "--prod", "--dir", str(landing)]
    print(f"\n  {DIM}Running: {' '.join(cmd)}{RESET}\n")
    subprocess.run(cmd, check=False)


def main():
    p = argparse.ArgumentParser(
        description="Unified CLI for the 30 Apps · 30 Days tracker.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    sp = p.add_subparsers(dest="cmd", required=True, metavar="<command>")

    sp.add_parser("status", help="Show overall progress")

    pl = sp.add_parser("list", help="Show all apps with their status")
    pl.add_argument("--pending", action="store_true", help="Only show pending apps")
    pl.add_argument("--done", action="store_true", help="Only show completed apps")

    sp.add_parser("next", help="Show the next pending app")
    sp.add_parser("sync", help="Refresh state from GitHub + regenerate artifact")

    pf = sp.add_parser("finish", help="Mark a day done (wraps finish-day.py)")
    pf.add_argument("day", type=int)
    pf.add_argument("repo", nargs="?")
    pf.add_argument("--homepage")
    pf.add_argument("--description")
    pf.add_argument("--auto-description", action="store_true")
    pf.add_argument("--topics", default="")
    pf.add_argument("--no-auto-topics", action="store_true")
    pf.add_argument("--language")
    pf.add_argument("--notes")
    pf.add_argument("--manual", action="store_true")
    pf.add_argument("--dry-run", action="store_true")

    ps = sp.add_parser("share", help="Generate a PNG share card for a day")
    ps.add_argument("day", type=int)
    ps.add_argument("--output")

    sp.add_parser("open", help="Print artifact path locations")
    sp.add_parser("landing", help="Generate the public landing site (tracker/landing/)")
    sp.add_parser("deploy", help="Deploy the landing site to Netlify")

    args = p.parse_args()
    handlers = {
        "status": cmd_status,
        "list": cmd_list,
        "next": cmd_next,
        "sync": cmd_sync,
        "finish": cmd_finish,
        "share": cmd_share,
        "open": cmd_open,
        "landing": cmd_landing,
        "deploy": cmd_deploy,
    }
    return handlers[args.cmd](args) or 0


if __name__ == "__main__":
    sys.exit(main())
d", "--dir", str(landing)]
    print(f"\n  {DIM}Running: {' '.join(cmd)}{RESET}\n")
    subprocess.run(cmd, check=False)


def main():
    p = argparse.ArgumentParser(
        description="Unified CLI for the 30 Apps · 30 Days tracker.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    sp = p.add_subparsers(dest="cmd", required=True, metavar="<command>")

    sp.add_parser("status", help="Show overall progress")

    pl = sp.add_parser("list", help="Show all apps with their status")
    pl.add_argument("--pending", action="store_true", help="Only show pending apps")
    pl.add_argument("--done", action="store_true", help="Only show completed apps")

    sp.add_parser("next", help="Show the next pending app")
    sp.add_parser("sync", help="Refresh state from GitHub + regenerate artifact")

    pf = sp.add_parser("finish", help="Mark a day done (wraps finish-day.py)")
    pf.add_argument("day", type=int)
    pf.add_argument("repo", nargs="?")
    pf.add_argument("--homepage")
    pf.add_argument("--description")
    pf.add_argument("--auto-description", action="store_true")
    pf.add_argument("--topics", default="")
    pf.add_argument("--no-auto-topics", action="store_true")
    pf.add_argument("--language")
    pf.add_argument("--notes")
    pf.add_argument("--manual", action="store_true")
    pf.add_argument("--dry-run", action="store_true")

    ps = sp.add_parser("share", help="Generate a PNG share card for a day")
    ps.add_argument("day", type=int)
    ps.add_argument("--output")

    sp.add_parser("open", help="Print artifact path locations")
    sp.add_parser("landing", help="Generate the public landing site (tracker/landing/)")
    sp.add_parser("deploy", help="Deploy the landing site to Netlify")

    args = p.parse_args()
    handlers = {
        "status": cmd_status,
        "list": cmd_list,
        "next": cmd_next,
        "sync": cmd_sync,
        "finish": cmd_finish,
        "share": cmd_share,
        "open": cmd_open,
        "landing": cmd_landing,
        "deploy": cmd_deploy,
    }
    return handlers[args.cmd](args) or 0


if __name__ == "__main__":
    sys.exit(main())
