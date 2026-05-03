#!/usr/bin/env python3
"""
Render the 30-Apps tracker artifact HTML from tracker-state.json.

This is run by the scheduled task after fetch-state.py refreshes the state.
The output is written to tracker/artifact.html which is then registered as
a Cowork artifact via mcp__cowork__update_artifact.
"""
from __future__ import annotations
import html
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STATE_PATH = ROOT / "tracker-state.json"
OUT_PATH = ROOT / "artifact.html"


def esc(s) -> str:
    if s is None:
        return ""
    return html.escape(str(s), quote=True)


def fmt_relative(iso: str) -> str:
    if not iso:
        return ""
    try:
        # Pad-strip Z if needed
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    except Exception:
        return iso
    now = datetime.now(timezone.utc)
    diff = now - dt
    secs = int(diff.total_seconds())
    if secs < 60:
        return "just now"
    if secs < 3600:
        return f"{secs // 60}m ago"
    if secs < 86400:
        return f"{secs // 3600}h ago"
    if secs < 86400 * 7:
        return f"{secs // 86400}d ago"
    return dt.strftime("%b %d")


def render(state: dict) -> str:
    apps = state["apps"]
    completed = state["completed"]
    total = state["total"]
    pct = round((completed / total) * 100) if total else 0
    last_synced = state["last_synced"]
    last_synced_human = fmt_relative(last_synced)

    total_commits = sum(a.get("commits", 0) for a in apps)
    languages = sorted({a["language"] for a in apps if a.get("language")})

    # Category breakdown
    categories = {}
    for a in apps:
        cat = a["category"]
        categories.setdefault(cat, {"done": 0, "total": 0})
        categories[cat]["total"] += 1
        if a["status"] == "done":
            categories[cat]["done"] += 1

    # Builder breakdown
    builders_progress = {}
    for a in apps:
        b = a["builder"]
        builders_progress.setdefault(b, {"done": 0, "total": 0})
        builders_progress[b]["total"] += 1
        if a["status"] == "done":
            builders_progress[b]["done"] += 1

    # Find next app
    next_app = next((a for a in apps if a["status"] == "next"), None)

    # Embed full state for client-side filtering
    state_json_b64 = json.dumps(state, ensure_ascii=False)

    # Category color hints (for the stat dots)
    cat_color_hint = {
        "utility": "var(--toxic)",
        "game": "var(--warning)",
        "social": "oklch(0.78 0.25 200)",
        "ai": "oklch(0.78 0.22 320)",
        "weird": "var(--danger)",
    }

    # Render
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>30 Apps · 30 Days · Spectre Tracker</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.5.0/dist/chart.umd.js" integrity="sha384-iU8HYtnGQ8Cy4zl7gbNMOhsDTTKX02BTXptVP/vqAWIaTfM7isw76iyZCsjL2eVi" crossorigin="anonymous"></script>
<style>
:root {{
  color-scheme: dark;
  --background: oklch(0.12 0.015 160);
  --foreground: oklch(0.96 0.02 145);
  --surface: oklch(0.16 0.02 160);
  --surface-elevated: oklch(0.20 0.025 160);
  --toxic: oklch(0.88 0.28 142);
  --toxic-foreground: oklch(0.10 0.02 160);
  --toxic-glow: oklch(0.92 0.30 140);
  --muted-fg: oklch(0.65 0.04 150);
  --danger: oklch(0.65 0.28 25);
  --warning: oklch(0.82 0.22 75);
  --border: oklch(0.28 0.04 150 / 60%);
  --gradient-burn: linear-gradient(90deg, oklch(0.88 0.28 142) 0%, oklch(0.85 0.22 95) 50%, oklch(0.65 0.28 25) 100%);
  --gradient-bg: radial-gradient(ellipse at top, oklch(0.18 0.05 150 / 80%), transparent 60%), radial-gradient(ellipse at bottom, oklch(0.15 0.04 160 / 60%), transparent 70%);
  --shadow-toxic-sm: 0 0 20px -4px oklch(0.88 0.28 142 / 50%);
}}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; padding: 0; background: var(--background); color: var(--foreground); font-family: 'Space Grotesk', system-ui, sans-serif; -webkit-font-smoothing: antialiased; }}
body {{
  background-image: var(--gradient-bg);
  background-attachment: fixed;
  padding: 24px 16px 80px;
  max-width: 920px;
  margin: 0 auto;
  min-height: 100vh;
  position: relative;
}}
body::before {{
  content: ""; position: fixed; inset: 0; pointer-events: none;
  background: repeating-linear-gradient(0deg, transparent 0, transparent 3px, oklch(0.88 0.28 142 / 2%) 3px, oklch(0.88 0.28 142 / 2%) 4px);
  z-index: 100; mix-blend-mode: overlay;
}}
.font-mono {{ font-family: 'JetBrains Mono', ui-monospace, monospace; }}
.text-toxic {{ color: var(--toxic); }}
.text-muted {{ color: var(--muted-fg); }}
.text-danger {{ color: var(--danger); }}
.text-glow {{ text-shadow: 0 0 10px oklch(0.88 0.28 142 / 80%), 0 0 30px oklch(0.88 0.28 142 / 50%), 0 0 60px oklch(0.88 0.28 142 / 30%); }}
.text-glow-sm {{ text-shadow: 0 0 8px oklch(0.88 0.28 142 / 70%), 0 0 16px oklch(0.88 0.28 142 / 40%); }}

.bg-grid {{ background-image: linear-gradient(oklch(0.88 0.28 142 / 6%) 1px, transparent 1px), linear-gradient(90deg, oklch(0.88 0.28 142 / 6%) 1px, transparent 1px); background-size: 32px 32px; }}

@keyframes pulse-glow {{
  0%,100% {{ text-shadow: 0 0 10px oklch(0.88 0.28 142 / 80%), 0 0 30px oklch(0.88 0.28 142 / 50%), 0 0 60px oklch(0.88 0.28 142 / 30%); }}
  50% {{ text-shadow: 0 0 20px oklch(0.92 0.30 140 / 100%), 0 0 50px oklch(0.92 0.30 140 / 70%), 0 0 100px oklch(0.92 0.30 140 / 50%); }}
}}
.animate-pulse-glow {{ animation: pulse-glow 3s ease-in-out infinite; }}
@keyframes flicker {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.92; }} 52% {{ opacity: 0.7; }} 54% {{ opacity: 1; }} }}
.animate-flicker {{ animation: flicker 6s infinite; }}
@keyframes scan-sweep {{ 0% {{ left: -10%; }} 100% {{ left: 110%; }} }}
@keyframes ping {{ 75%,100% {{ transform: scale(2); opacity: 0; }} }}
@keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.5; }} }}
@keyframes float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-4px); }} }}

/* HEADER */
.head {{ display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-bottom: 28px; flex-wrap: wrap; }}
.brand {{ display: flex; align-items: center; gap: 10px; }}
.ghost-chip {{ width: 40px; height: 40px; border-radius: 8px; border: 1px solid oklch(0.88 0.28 142 / 40%); background: oklch(0.88 0.28 142 / 10%); display: flex; align-items: center; justify-content: center; }}
.brand-name {{ font-size: 16px; font-weight: 700; letter-spacing: -0.025em; line-height: 1; }}
.brand-sub {{ font-family: 'JetBrains Mono', monospace; font-size: 10px; text-transform: uppercase; letter-spacing: 0.3em; color: var(--toxic); margin-top: 4px; }}
.head-right {{ display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }}
.live-pill {{ display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; border: 1px solid oklch(0.88 0.28 142 / 30%); background: oklch(0.16 0.02 160 / 60%); backdrop-filter: blur(8px); border-radius: 999px; font-family: 'JetBrains Mono', monospace; font-size: 10px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.15em; color: var(--muted-fg); }}
.live-pill .radio {{ width: 8px; height: 8px; border-radius: 50%; background: var(--toxic); animation: pulse 2s infinite; }}
.sync-pill {{ font-family: 'JetBrains Mono', monospace; font-size: 9px; text-transform: uppercase; letter-spacing: 0.15em; color: var(--muted-fg); padding: 6px 10px; border: 1px solid var(--border); border-radius: 999px; }}

/* HERO */
.hero {{ position: relative; overflow: hidden; border: 1px solid oklch(0.88 0.28 142 / 30%); background: oklch(0.16 0.02 160 / 60%); backdrop-filter: blur(8px); border-radius: 24px; padding: 28px; margin-bottom: 24px; }}
.hero .grid-bg {{ position: absolute; inset: 0; opacity: 0.4; pointer-events: none; }}
.hero .blur1 {{ position: absolute; top: -64px; left: -64px; width: 240px; height: 240px; border-radius: 50%; background: oklch(0.88 0.28 142 / 22%); filter: blur(48px); pointer-events: none; }}
.hero .blur2 {{ position: absolute; bottom: -80px; right: -40px; width: 200px; height: 200px; border-radius: 50%; background: oklch(0.88 0.28 142 / 18%); filter: blur(48px); pointer-events: none; }}
.hero-body {{ position: relative; z-index: 1; }}
.hero-label {{ display: flex; align-items: center; gap: 8px; font-family: 'JetBrains Mono', monospace; font-size: 10px; text-transform: uppercase; letter-spacing: 0.3em; color: oklch(0.88 0.28 142 / 80%); }}
.hero-num {{ margin-top: 14px; font-size: 88px; font-weight: 700; line-height: 1; letter-spacing: -0.03em; color: var(--toxic); }}
.hero-num .slash {{ font-size: 36px; vertical-align: top; color: oklch(0.88 0.28 142 / 70%); margin: 0 6px 0 4px; }}
.hero-num .total {{ font-family: 'JetBrains Mono', monospace; font-size: 28px; color: oklch(0.88 0.28 142 / 65%); font-weight: 400; letter-spacing: 0; }}
.hero-meta {{ margin-top: 16px; display: flex; align-items: center; gap: 10px; font-family: 'JetBrains Mono', monospace; font-size: 11px; text-transform: uppercase; letter-spacing: 0.15em; color: var(--muted-fg); flex-wrap: wrap; }}
.count-pill {{ padding: 4px 10px; border-radius: 999px; background: oklch(0.88 0.28 142 / 12%); color: var(--toxic); }}

.burn-wrap {{ margin-top: 22px; }}
.burn-head {{ display: flex; align-items: center; justify-content: space-between; font-family: 'JetBrains Mono', monospace; font-size: 12px; text-transform: uppercase; letter-spacing: 0.15em; margin-bottom: 8px; }}
.burn-head .left {{ display: flex; align-items: center; gap: 6px; color: var(--muted-fg); }}
.burn-head .pct {{ font-weight: 700; color: var(--toxic); }}
.burn-bar {{ position: relative; height: 14px; overflow: hidden; border-radius: 999px; border: 1px solid oklch(0.88 0.28 142 / 20%); background: oklch(0.12 0.015 160 / 80%); }}
.burn-bar .grid-back {{ position: absolute; inset: 0; background-image: repeating-linear-gradient(90deg, transparent 0 8px, var(--toxic) 8px 9px); opacity: 0.15; }}
.burn-bar .fill {{ position: relative; height: 100%; border-radius: 999px; background: var(--gradient-burn); box-shadow: 0 0 16px oklch(0.88 0.28 142 / 80%), inset 0 0 8px oklch(1 0 0 / 30%); transition: width 0.7s ease-out; }}
.burn-bar .sweep {{ pointer-events: none; position: absolute; top: 0; bottom: 0; width: 48px; transform: skewX(-12deg); background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent); animation: scan-sweep 2.5s linear infinite; }}

/* NEXT-UP CALLOUT */
.next-up {{ margin-top: 18px; padding: 14px; border-radius: 14px; border: 1px solid oklch(0.88 0.28 142 / 30%); background: oklch(0.20 0.025 160 / 60%); display: flex; align-items: center; gap: 14px; }}
.next-up-day {{ width: 52px; height: 52px; border-radius: 10px; background: oklch(0.88 0.28 142 / 12%); border: 1px solid oklch(0.88 0.28 142 / 40%); display: flex; flex-direction: column; align-items: center; justify-content: center; }}
.next-up-day .d {{ font-size: 20px; font-weight: 700; color: var(--toxic); line-height: 1; }}
.next-up-day .l {{ font-family: 'JetBrains Mono', monospace; font-size: 8px; letter-spacing: 0.18em; color: oklch(0.88 0.28 142 / 60%); margin-top: 2px; }}
.next-up-body {{ flex: 1; min-width: 0; }}
.next-up-label {{ font-family: 'JetBrains Mono', monospace; font-size: 10px; text-transform: uppercase; letter-spacing: 0.3em; color: var(--toxic); }}
.next-up-name {{ font-size: 18px; font-weight: 600; margin-top: 2px; letter-spacing: -0.01em; }}
.next-up-tag {{ font-size: 12px; color: var(--muted-fg); font-family: 'JetBrains Mono', monospace; margin-top: 2px; }}

/* STATS */
.stats {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin-bottom: 24px; }}
.stat {{ background: oklch(0.16 0.02 160 / 80%); border: 1px solid oklch(0.88 0.28 142 / 20%); border-radius: 14px; padding: 14px; }}
.stat-label {{ font-family: 'JetBrains Mono', monospace; font-size: 9px; text-transform: uppercase; letter-spacing: 0.3em; color: var(--muted-fg); }}
.stat-value {{ font-size: 28px; font-weight: 700; color: var(--toxic); margin-top: 6px; line-height: 1; letter-spacing: -0.02em; }}
.stat-sub {{ font-family: 'JetBrains Mono', monospace; font-size: 10px; color: var(--muted-fg); margin-top: 4px; }}
@media (max-width: 640px) {{ .stats {{ grid-template-columns: repeat(2, 1fr); }} }}

/* DAY GRID */
.day-grid-wrap {{ background: oklch(0.16 0.02 160 / 60%); border: 1px solid oklch(0.88 0.28 142 / 20%); border-radius: 16px; padding: 18px; margin-bottom: 24px; }}
.day-grid {{ display: grid; grid-template-columns: repeat(15, 1fr); gap: 6px; margin-top: 12px; }}
@media (max-width: 640px) {{ .day-grid {{ grid-template-columns: repeat(10, 1fr); }} }}
.day-cell {{ aspect-ratio: 1; border-radius: 6px; display: flex; align-items: center; justify-content: center; font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 600; cursor: pointer; transition: all 0.18s; position: relative; border: 1px solid oklch(0.88 0.28 142 / 18%); background: oklch(0.20 0.025 160 / 50%); color: var(--muted-fg); }}
.day-cell:hover {{ border-color: var(--toxic); transform: translateY(-1px); }}
.day-cell.done {{ background: var(--toxic); color: var(--toxic-foreground); border-color: var(--toxic); box-shadow: 0 0 12px -2px var(--toxic); }}
.day-cell.next {{ background: oklch(0.88 0.28 142 / 18%); border-color: var(--toxic); color: var(--toxic); animation: pulse 2s ease-in-out infinite; }}
.day-cell.next::before {{ content: ""; position: absolute; inset: -3px; border-radius: 8px; border: 1px solid var(--toxic); animation: ping 1.6s infinite; }}

/* CHARTS */
.chart-row {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 24px; }}
@media (max-width: 640px) {{ .chart-row {{ grid-template-columns: 1fr; }} }}
.chart-card {{ background: oklch(0.16 0.02 160 / 80%); border: 1px solid oklch(0.88 0.28 142 / 20%); border-radius: 14px; padding: 16px; }}
.chart-card h3 {{ font-family: 'JetBrains Mono', monospace; font-size: 10px; text-transform: uppercase; letter-spacing: 0.3em; color: var(--muted-fg); margin: 0 0 12px; }}
.bar-row {{ margin-bottom: 10px; }}
.bar-row:last-child {{ margin-bottom: 0; }}
.bar-row-head {{ display: flex; justify-content: space-between; font-family: 'JetBrains Mono', monospace; font-size: 10px; text-transform: uppercase; letter-spacing: 0.15em; margin-bottom: 4px; color: var(--foreground); }}
.bar-row-head .count {{ color: var(--toxic); }}
.bar-track {{ height: 8px; border-radius: 999px; background: oklch(0.20 0.025 160); border: 1px solid oklch(0.88 0.28 142 / 15%); overflow: hidden; }}
.bar-fill {{ height: 100%; background: var(--gradient-burn); box-shadow: 0 0 10px var(--toxic); border-radius: 999px; transition: width 0.6s ease-out; }}

/* SECTIONS */
section {{ margin-bottom: 28px; }}
.sec-head {{ display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px; font-family: 'JetBrains Mono', monospace; font-size: 10px; text-transform: uppercase; letter-spacing: 0.3em; color: var(--muted-fg); }}
.sec-head .right {{ color: var(--toxic); }}

/* FILTERS */
.filters {{ display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 12px; }}
.filter-btn {{ padding: 6px 12px; border-radius: 999px; border: 1px solid oklch(0.88 0.28 142 / 30%); background: transparent; color: var(--toxic); font-family: 'JetBrains Mono', monospace; font-size: 10px; font-weight: 700; letter-spacing: 0.15em; text-transform: uppercase; cursor: pointer; transition: all 0.16s; }}
.filter-btn:hover {{ border-color: var(--toxic); }}
.filter-btn.active {{ background: var(--toxic); color: var(--toxic-foreground); border-color: var(--toxic); }}

/* APP CARDS */
.app-list {{ display: flex; flex-direction: column; gap: 10px; }}
.app {{ position: relative; overflow: hidden; background: oklch(0.16 0.02 160 / 80%); border: 1px solid oklch(0.88 0.28 142 / 20%); border-radius: 16px; padding: 16px; backdrop-filter: blur(4px); transition: all 0.2s; }}
.app::before {{ content: ""; position: absolute; left: 0; right: 0; top: 0; height: 1px; background: linear-gradient(90deg, transparent, var(--toxic), transparent); opacity: 0.6; }}
.app:hover {{ border-color: oklch(0.88 0.28 142 / 60%); }}
.app.done {{ border-color: oklch(0.88 0.28 142 / 50%); }}
.app.expanded {{ border-color: var(--toxic); box-shadow: 0 0 25px -8px var(--toxic); }}
.app.next {{ border-color: var(--toxic); }}
.app.next::after {{ content: ""; position: absolute; inset: 0; border-radius: 16px; pointer-events: none; box-shadow: 0 0 25px -10px var(--toxic); }}
.app-row {{ display: flex; align-items: center; gap: 14px; }}
.day-chip {{ position: relative; min-width: 52px; width: 52px; height: 52px; border-radius: 10px; background: oklch(0.88 0.28 142 / 10%); border: 1px solid oklch(0.88 0.28 142 / 30%); display: flex; flex-direction: column; align-items: center; justify-content: center; }}
.day-chip.done {{ background: var(--toxic); border-color: var(--toxic); }}
.day-chip.done .num {{ color: var(--toxic-foreground); }}
.day-chip.done .lbl {{ color: oklch(0.10 0.02 160 / 60%); }}
.day-chip.next .live-dot-out {{ position: absolute; top: -4px; right: -4px; width: 12px; height: 12px; }}
.day-chip.next .live-dot-out::before {{ content: ""; position: absolute; inset: 0; border-radius: 50%; background: var(--toxic); opacity: 0.5; animation: ping 1.6s infinite; }}
.day-chip.next .live-dot-out::after {{ content: ""; position: absolute; inset: 0; border-radius: 50%; background: var(--toxic); }}
.day-chip .num {{ font-size: 20px; font-weight: 700; color: var(--toxic); line-height: 1; letter-spacing: -0.02em; }}
.day-chip .lbl {{ font-family: 'JetBrains Mono', monospace; font-size: 8px; letter-spacing: 0.18em; text-transform: uppercase; color: oklch(0.88 0.28 142 / 60%); margin-top: 3px; }}
.app-body {{ flex: 1; min-width: 0; }}
.app-title-row {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }}
.app-title-row h3 {{ font-size: 17px; font-weight: 600; margin: 0; letter-spacing: -0.01em; }}
.status-pill {{ font-family: 'JetBrains Mono', monospace; font-size: 9px; text-transform: uppercase; letter-spacing: 0.18em; padding: 3px 8px; border-radius: 999px; font-weight: 700; }}
.status-pill.done {{ background: var(--toxic); color: var(--toxic-foreground); }}
.status-pill.next {{ background: oklch(0.88 0.28 142 / 12%); color: var(--toxic); border: 1px solid var(--toxic); }}
.status-pill.pending {{ background: oklch(0.20 0.025 160); color: var(--muted-fg); border: 1px solid var(--border); }}
.app-tagline {{ font-family: 'JetBrains Mono', monospace; font-size: 10px; color: var(--muted-fg); margin: 4px 0 8px; text-transform: uppercase; letter-spacing: 0.1em; }}
.app-meta {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }}
.cat-chip {{ padding: 2px 8px; border-radius: 999px; background: oklch(0.88 0.28 142 / 10%); color: var(--toxic); font-family: 'JetBrains Mono', monospace; font-size: 9px; text-transform: uppercase; letter-spacing: 0.15em; font-weight: 600; }}
.builder-chip {{ padding: 2px 8px; border-radius: 999px; border: 1px solid oklch(0.88 0.28 142 / 30%); color: var(--toxic); font-family: 'JetBrains Mono', monospace; font-size: 9px; text-transform: uppercase; letter-spacing: 0.15em; font-weight: 600; }}
.lang-chip {{ padding: 2px 8px; border-radius: 999px; background: oklch(0.20 0.025 160); color: var(--muted-fg); font-family: 'JetBrains Mono', monospace; font-size: 9px; letter-spacing: 0.1em; font-weight: 600; border: 1px solid var(--border); }}
.app-desc {{ font-family: 'Space Grotesk', sans-serif; font-size: 13px; color: var(--foreground); margin: 8px 0 6px; line-height: 1.45; font-style: italic; opacity: 0.85; }}
.topic-row {{ display: flex; gap: 4px; flex-wrap: wrap; margin-top: 8px; }}
.topic-chip {{ padding: 2px 8px; border-radius: 4px; background: oklch(0.88 0.28 142 / 6%); color: oklch(0.88 0.28 142 / 80%); font-family: 'JetBrains Mono', monospace; font-size: 9px; letter-spacing: 0.05em; font-weight: 500; border: 1px solid oklch(0.88 0.28 142 / 15%); }}

.app-actions {{ margin-top: 14px; display: flex; gap: 8px; flex-wrap: wrap; }}
.btn {{ display: inline-flex; align-items: center; gap: 6px; padding: 8px 14px; border-radius: 999px; border: 1px solid oklch(0.88 0.28 142 / 30%); background: transparent; color: var(--toxic); font-family: 'JetBrains Mono', monospace; font-size: 10px; font-weight: 700; letter-spacing: 0.15em; text-transform: uppercase; cursor: pointer; transition: all 0.18s; white-space: nowrap; text-decoration: none; }}
.btn:hover {{ border-color: var(--toxic); box-shadow: var(--shadow-toxic-sm); }}
.btn.copied {{ background: var(--toxic); color: var(--toxic-foreground); border-color: var(--toxic); }}
.btn-primary {{ background: var(--toxic); color: var(--toxic-foreground); border-color: var(--toxic); box-shadow: 0 0 30px -4px var(--toxic); }}
.btn-primary:hover {{ background: var(--toxic-glow); box-shadow: 0 0 50px -4px var(--toxic-glow); }}

.app-detail {{ margin-top: 12px; padding: 12px; border-radius: 10px; background: oklch(0.20 0.025 160 / 50%); border: 1px solid oklch(0.88 0.28 142 / 15%); }}
.app-detail-row {{ display: flex; justify-content: space-between; gap: 8px; font-family: 'JetBrains Mono', monospace; font-size: 11px; padding: 4px 0; }}
.app-detail-row .k {{ color: var(--muted-fg); text-transform: uppercase; letter-spacing: 0.15em; font-size: 9px; }}
.app-detail-row .v {{ color: var(--foreground); }}
.app-detail-row .v a {{ color: var(--toxic); text-decoration: none; border-bottom: 1px dotted oklch(0.88 0.28 142 / 50%); }}

.expanded-content {{ margin-top: 14px; display: none; }}
.app.expanded .expanded-content {{ display: block; }}
pre {{ background: oklch(0.12 0.015 160 / 80%); border: 1px solid oklch(0.88 0.28 142 / 20%); border-radius: 12px; padding: 14px; font-family: 'JetBrains Mono', monospace; font-size: 11px; line-height: 1.65; white-space: pre-wrap; word-break: break-word; margin: 8px 0 0; max-height: 380px; overflow: auto; }}

details.dna {{ background: oklch(0.16 0.02 160 / 80%); border: 1px solid oklch(0.88 0.28 142 / 20%); border-radius: 16px; padding: 16px; }}
details.dna summary {{ font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700; letter-spacing: 0.2em; color: var(--toxic); cursor: pointer; list-style: none; text-transform: uppercase; }}
details.dna summary::-webkit-details-marker {{ display: none; }}
details.dna summary::after {{ content: ' [+]'; }}
details.dna[open] summary::after {{ content: ' [−]'; }}
details.dna .summary-tag {{ color: var(--muted-fg); margin-left: 12px; font-weight: 400; letter-spacing: 0.15em; }}

footer {{ margin-top: 32px; text-align: center; font-family: 'JetBrains Mono', monospace; font-size: 10px; color: oklch(0.65 0.04 150 / 70%); letter-spacing: 0.3em; text-transform: uppercase; }}
.icn {{ width: 14px; height: 14px; stroke: currentColor; fill: none; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; flex-shrink: 0; }}
</style>
</head>
<body>

<header class="head">
  <div class="brand">
    <div class="ghost-chip">
      <svg class="icn" style="stroke:var(--toxic);width:22px;height:22px;" viewBox="0 0 24 24" stroke-width="1.5"><path d="M9 10h.01M15 10h.01M12 2a8 8 0 0 0-8 8v12l3-3 2 2 3-3 3 3 2-2 3 3V10a8 8 0 0 0-8-8z"/></svg>
    </div>
    <div>
      <div class="brand-name">30 Apps · 30 Days</div>
      <div class="brand-sub">@wretcher · Spectre Tracker</div>
    </div>
  </div>
  <div class="head-right">
    <span class="sync-pill">Last sync · {esc(last_synced_human)}</span>
    <div class="live-pill"><span class="radio"></span>Live</div>
  </div>
</header>

<!-- HERO -->
<section class="hero">
  <div class="bg-grid grid-bg"></div>
  <div class="blur1"></div>
  <div class="blur2"></div>
  <div class="hero-body">
    <div class="hero-label">
      <svg class="icn" style="width:12px;height:12px;" viewBox="0 0 24 24"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>
      Campaign Progress
    </div>
    <div class="hero-num animate-pulse-glow animate-flicker">{completed:02d}<span class="slash">/</span><span class="total">{total}</span></div>
    <div class="hero-meta">
      <span class="count-pill">{completed} ghost{'' if completed==1 else 's'} bound</span>
      <span>Day {(next_app['day']-1) if next_app else total} of {total}</span>
      <span>· {total - completed} remaining</span>
    </div>
    <div class="burn-wrap">
      <div class="burn-head">
        <span class="left"><svg class="icn" style="width:12px;height:12px;color:var(--toxic);" viewBox="0 0 24 24"><path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z"/></svg>Burn Meter</span>
        <span class="pct">{pct}%</span>
      </div>
      <div class="burn-bar">
        <div class="grid-back"></div>
        <div class="fill" style="width:{pct}%;"></div>
        <div class="sweep"></div>
      </div>
    </div>
    {render_next_up(next_app) if next_app else ''}
  </div>
</section>

<!-- STATS -->
<div class="stats">
  <div class="stat">
    <div class="stat-label">Done</div>
    <div class="stat-value">{completed:02d}</div>
    <div class="stat-sub">of {total} total</div>
  </div>
  <div class="stat">
    <div class="stat-label">Commits</div>
    <div class="stat-value">{total_commits}</div>
    <div class="stat-sub">across all apps</div>
  </div>
  <div class="stat">
    <div class="stat-label">Languages</div>
    <div class="stat-value">{len(languages)}</div>
    <div class="stat-sub font-mono">{', '.join(languages) if languages else 'TBD'}</div>
  </div>
  <div class="stat">
    <div class="stat-label">Streak</div>
    <div class="stat-value">{completed}</div>
    <div class="stat-sub">days · keep shipping</div>
  </div>
</div>

<!-- DAY GRID -->
<section class="day-grid-wrap">
  <div class="sec-head">
    <span style="color:var(--toxic);">★ The 30-Day Ghost Map</span>
    <span class="right">{completed:02d}/{total}</span>
  </div>
  <div class="day-grid" id="day-grid">
    {render_day_grid(apps)}
  </div>
</section>

<!-- BREAKDOWN CHARTS -->
<div class="chart-row">
  <div class="chart-card">
    <h3>By Category</h3>
    {render_category_bars(categories)}
  </div>
  <div class="chart-card">
    <h3>By Builder</h3>
    {render_builder_bars(builders_progress)}
  </div>
</div>

<!-- FILTERS -->
<section>
  <div class="sec-head">
    <span style="color:var(--toxic);">The Apps</span>
    <span class="right" id="count-display">[{total:02d}]</span>
  </div>
  <div class="filters" id="filters">
    {render_filters(state['filters'], apps)}
  </div>
  <div class="app-list" id="app-list">
    {''.join(render_app_card(a) for a in apps)}
  </div>
</section>

<!-- DNA REFERENCE -->
<section>
  <details class="dna">
    <summary>Master Design DNA <span class="summary-tag">· paste at top of every one-shot prompt</span></summary>
    <p style="font-size:13px;color:var(--muted-fg);line-height:1.55;font-family:'Space Grotesk';margin:12px 0 8px;">Reverse-engineered from production code. Includes OKLCH color system, Tailwind v4 CSS-first <code style="background:oklch(0.88 0.28 142 / 10%);padding:1px 4px;border-radius:3px;color:var(--toxic);font-size:11px;font-family:'JetBrains Mono',monospace;">@theme</code> block, exact font stack, all keyframes, and the four production components verbatim.</p>
    <button class="btn" id="copy-dna">⎘ Copy DNA</button>
    <pre id="dna-pre"></pre>
  </details>
</section>

<footer>
  <div>30 Apps · 30 Days · Spectre Tracker</div>
  <div style="margin-top:6px;color:oklch(0.65 0.04 150 / 50%);">Auto-syncs daily · Last sync {esc(last_synced_human)}</div>
</footer>

<script>
const STATE = {state_json_b64};
let currentFilter = 'all';
let expandedDay = null;

function copyText(text, btn) {{
  const fallback = () => {{
    const ta = document.createElement('textarea');
    ta.value = text;
    ta.style.position = 'fixed'; ta.style.opacity = '0'; ta.style.left = '-9999px';
    document.body.appendChild(ta); ta.focus(); ta.select();
    try {{ document.execCommand('copy'); }} catch(e) {{}}
    document.body.removeChild(ta);
  }};
  const promise = (navigator.clipboard && window.isSecureContext)
    ? navigator.clipboard.writeText(text).catch(fallback)
    : Promise.resolve(fallback());
  promise.then(() => {{
    btn.classList.add('copied');
    const orig = btn.innerHTML;
    btn.innerHTML = '✓ Copied';
    setTimeout(() => {{ btn.classList.remove('copied'); btn.innerHTML = orig; }}, 1500);
  }}).catch(() => {{ btn.innerHTML = '⚠ Try again'; }});
}}

document.getElementById('dna-pre').textContent = STATE.master_dna;
document.getElementById('copy-dna').onclick = function() {{ copyText(STATE.master_dna, this); }};

document.querySelectorAll('[data-filter]').forEach(btn => {{
  btn.onclick = () => {{
    currentFilter = btn.dataset.filter;
    document.querySelectorAll('[data-filter]').forEach(b => b.classList.toggle('active', b.dataset.filter === currentFilter));
    document.querySelectorAll('.app').forEach(card => {{
      const cat = card.dataset.category;
      const status = card.dataset.status;
      let show = false;
      if (currentFilter === 'all') show = true;
      else if (currentFilter === 'done') show = status === 'done';
      else if (currentFilter === 'pending') show = status !== 'done';
      else show = cat === currentFilter;
      card.style.display = show ? '' : 'none';
    }});
    const visible = document.querySelectorAll('.app').length - document.querySelectorAll('.app[style*="display: none"]').length;
    document.getElementById('count-display').textContent = '[' + String(visible).padStart(2,'0') + ']';
  }};
}});

document.querySelectorAll('[data-toggle]').forEach(btn => {{
  btn.onclick = () => {{
    const day = parseInt(btn.dataset.toggle);
    const card = document.querySelector('.app[data-day="' + day + '"]');
    card.classList.toggle('expanded');
    btn.innerHTML = card.classList.contains('expanded') ? '▲ Collapse' : '▼ View Prompt';
  }};
}});

document.querySelectorAll('[data-copy-full]').forEach(btn => {{
  btn.onclick = () => {{
    const day = parseInt(btn.dataset.copyFull);
    const app = STATE.apps.find(a => a.day === day);
    // layout now has the full Spectre DNA embedded at the top — copy as-is
    copyText(app.layout, btn);
  }};
}});
document.querySelectorAll('[data-copy-layout]').forEach(btn => {{
  btn.onclick = () => {{
    const day = parseInt(btn.dataset.copyLayout);
    const app = STATE.apps.find(a => a.day === day);
    copyText(app.layout, btn);
  }};
}});

document.querySelectorAll('[data-copy-hook]').forEach(btn => {{
  btn.onclick = () => {{
    const day = parseInt(btn.dataset.copyHook);
    const app = STATE.apps.find(a => a.day === day);
    copyText(app.hook || '', btn);
  }};
}});
document.querySelectorAll('[data-copy-caption]').forEach(btn => {{
  btn.onclick = () => {{
    const day = parseInt(btn.dataset.copyCaption);
    const app = STATE.apps.find(a => a.day === day);
    copyText(app.caption || '', btn);
  }};
}});
document.querySelectorAll('[data-copy-pinned]').forEach(btn => {{
  btn.onclick = () => {{
    const day = parseInt(btn.dataset.copyPinned);
    const app = STATE.apps.find(a => a.day === day);
    copyText(app.pinned || '', btn);
  }};
}});
// Day-grid cells scroll to corresponding app
document.querySelectorAll('.day-cell').forEach(cell => {{
  cell.onclick = () => {{
    const day = cell.dataset.day;
    const target = document.querySelector('.app[data-day="' + day + '"]');
    if (target) {{ target.scrollIntoView({{behavior:'smooth', block:'center'}}); target.classList.add('expanded'); const tbtn = target.querySelector('[data-toggle]'); if(tbtn) tbtn.innerHTML = '▲ Collapse'; }}
  }};
}});
</script>
</body>
</html>"""


def render_next_up(app: dict) -> str:
    return f"""    <div class="next-up">
      <div class="next-up-day">
        <div class="d">{app['day']:02d}</div>
        <div class="l">NEXT</div>
      </div>
      <div class="next-up-body">
        <div class="next-up-label">Up Next</div>
        <div class="next-up-name">{esc(app['name'])} <span style="color:var(--muted-fg);font-weight:400;font-size:13px;font-family:'JetBrains Mono';">· {esc(app['builder'])}</span></div>
        <div class="next-up-tag">{esc(app['tagline'])}</div>
      </div>
    </div>"""


def render_day_grid(apps: list[dict]) -> str:
    cells = []
    for a in apps:
        status = a["status"]
        cls = f"day-cell {status}"
        title = f"Day {a['day']} · {a['name']} · {status.upper()}"
        cells.append(f'<div class="{cls}" data-day="{a["day"]}" title="{esc(title)}">{a["day"]:02d}</div>')
    return "".join(cells)


def render_category_bars(categories: dict) -> str:
    rows = []
    order = ["utility", "game", "social", "ai", "weird"]
    for cat in order:
        if cat not in categories:
            continue
        d = categories[cat]
        pct = round((d["done"] / d["total"]) * 100) if d["total"] else 0
        rows.append(f"""    <div class="bar-row">
      <div class="bar-row-head"><span>{cat}</span><span class="count">{d['done']}/{d['total']}</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:{pct}%"></div></div>
    </div>""")
    return "\n".join(rows)


def render_builder_bars(builders: dict) -> str:
    rows = []
    order = ["Lovable", "v0", "Bolt", "Replit"]
    for b in order:
        if b not in builders:
            continue
        d = builders[b]
        pct = round((d["done"] / d["total"]) * 100) if d["total"] else 0
        rows.append(f"""    <div class="bar-row">
      <div class="bar-row-head"><span>{esc(b)}</span><span class="count">{d['done']}/{d['total']}</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:{pct}%"></div></div>
    </div>""")
    return "\n".join(rows)


def render_filters(filters: list[dict], apps: list[dict]) -> str:
    btns = []
    btns.append(f'<button class="filter-btn active" data-filter="all">All [{len(apps):02d}]</button>')
    done_count = sum(1 for a in apps if a["status"] == "done")
    pending_count = len(apps) - done_count
    btns.append(f'<button class="filter-btn" data-filter="done">Done [{done_count:02d}]</button>')
    btns.append(f'<button class="filter-btn" data-filter="pending">Pending [{pending_count:02d}]</button>')
    for f in filters:
        if f["k"] == "all":
            continue
        cnt = sum(1 for a in apps if a["category"] == f["k"])
        btns.append(f'<button class="filter-btn" data-filter="{esc(f["k"])}">{esc(f["label"])} [{cnt:02d}]</button>')
    return "".join(btns)


def render_github_desc(a: dict) -> str:
    """Show the GitHub repo description if it exists and adds new info beyond the codex tagline."""
    desc = (a.get("description") or "").strip()
    if not desc:
        return ""
    # Suppress if it's redundant with the tagline
    tagline = (a.get("tagline") or "").strip().lower()
    if desc.lower() == tagline:
        return ""
    return f'<div class="app-desc">"{esc(desc)}"</div>'


def render_topics(a: dict) -> str:
    """Render GitHub topics as small chips."""
    topics = a.get("topics") or []
    if not topics:
        return ""
    chips = "".join(f'<span class="topic-chip">#{esc(t)}</span>' for t in topics)
    return f'<div class="topic-row">{chips}</div>'


def render_app_card(a: dict) -> str:
    status = a["status"]
    day = a["day"]
    chip_cls = f"day-chip {status}"
    next_dot = '<div class="live-dot-out"></div>' if status == "next" else ""

    # Status pill
    pill_label = {"done": "Done", "next": "Up Next", "pending": "Pending"}.get(status, status)
    status_pill = f'<span class="status-pill {status}">{pill_label}</span>'

    # Detail block (only if done)
    detail_block = ""
    if status == "done" and (a.get("repo_url") or a.get("notes")):
        rows = []
        if a.get("repo_url"):
            rows.append(f'<div class="app-detail-row"><span class="k">Repo</span><span class="v"><a href="{esc(a["repo_url"])}" target="_blank" rel="noopener">{esc(a.get("repo_name") or a["repo_url"])}</a></span></div>')
        if a.get("homepage"):
            rows.append(f'<div class="app-detail-row"><span class="k">Demo</span><span class="v"><a href="{esc(a["homepage"])}" target="_blank" rel="noopener">{esc(a["homepage"])}</a></span></div>')
        if a.get("language"):
            rows.append(f'<div class="app-detail-row"><span class="k">Language</span><span class="v">{esc(a["language"])}</span></div>')
        if "commits" in a:
            rows.append(f'<div class="app-detail-row"><span class="k">Commits</span><span class="v">{a.get("commits", 0)}</span></div>')
        if a.get("pushed_at"):
            rows.append(f'<div class="app-detail-row"><span class="k">Last Push</span><span class="v">{esc(fmt_relative(a["pushed_at"]))}</span></div>')
        if a.get("notes"):
            rows.append(f'<div class="app-detail-row"><span class="k">Notes</span><span class="v" style="color:var(--muted-fg);font-style:italic;">{esc(a["notes"])}</span></div>')
        detail_block = f'<div class="app-detail">{"".join(rows)}</div>'

    # Action buttons
    actions = []
    if status == "done" and a.get("repo_url"):
        actions.append(f'<a class="btn btn-primary" href="{esc(a["repo_url"])}" target="_blank" rel="noopener">▸ Open Repo</a>')
        if a.get("homepage"):
            actions.append(f'<a class="btn" href="{esc(a["homepage"])}" target="_blank" rel="noopener">▸ Live Demo</a>')
    actions.append(f'<button class="btn" data-toggle="{day}">▼ View Prompt</button>')
    actions.append(f'<button class="btn" data-copy-full="{day}">⎘ Copy Full Prompt</button>')

    # Build hook block (CapCut hook text + optional Bolt warning)
    if a.get('hook'):
        bolt_warning = (
            '<div style="margin-top:8px;font-size:11px;font-weight:700;'
            'letter-spacing:0.1em;color:oklch(0.88 0.28 80);text-transform:uppercase;">'
            '⚡ USE BOLT FOR THIS ONE</div>'
        ) if a.get('builder_note') == 'Bolt' else ''
        hook_block = (
            '<div style="background:oklch(0.88 0.28 142 / 8%);border:1px solid oklch(0.88 0.28 142 / 25%);'
            'border-radius:10px;padding:12px 14px;margin-bottom:12px;">'
            '<div style="font-family:\'JetBrains Mono\',monospace;font-size:10px;text-transform:uppercase;'
            'letter-spacing:0.18em;color:var(--muted-fg);display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">'
            '<span>📱 CapCut Hook Text</span>'
            f'<button class="btn" data-copy-hook="{day}">⎘ Copy Hook</button>'
            '</div>'
            f'<div style="font-size:14px;font-weight:600;color:oklch(0.88 0.28 142);line-height:1.5;">{esc(a["hook"])}</div>'
            f'{bolt_warning}'
            '</div>'
        )
    else:
        hook_block = ''

    # Build caption block (post caption + pinned comment)
    caption_parts = []
    if a.get('caption'):
        caption_parts.append(
            '<div style="background:oklch(0.6 0.18 260 / 8%);border:1px solid oklch(0.6 0.18 260 / 25%);'
            'border-radius:10px;padding:12px 14px;margin-bottom:8px;">'
            '<div style="font-family:\'JetBrains Mono\',monospace;font-size:10px;text-transform:uppercase;'
            'letter-spacing:0.18em;color:var(--muted-fg);display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">'
            '<span>\U0001f4dd Post Caption</span>'
            f'<button class="btn" data-copy-caption="{day}">\u2398 Copy</button>'
            '</div>'
            f'<div style="font-size:13px;color:var(--foreground);line-height:1.6;">{esc(a["caption"])}</div>'
            '</div>'
        )
    if a.get('pinned'):
        caption_parts.append(
            '<div style="background:oklch(0.6 0.18 260 / 8%);border:1px solid oklch(0.6 0.18 260 / 25%);'
            'border-radius:10px;padding:12px 14px;margin-bottom:12px;">'
            '<div style="font-family:\'JetBrains Mono\',monospace;font-size:10px;text-transform:uppercase;'
            'letter-spacing:0.18em;color:var(--muted-fg);display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">'
            '<span>\U0001f4ac Pinned Comment</span>'
            f'<button class="btn" data-copy-pinned="{day}">\u2398 Copy</button>'
            '</div>'
            f'<div style="font-size:13px;color:var(--foreground);line-height:1.6;">{esc(a["pinned"])}</div>'
            '</div>'
        )
    caption_block = ''.join(caption_parts)

    return f"""<div class="app {status}" data-day="{day}" data-category="{esc(a['category'])}" data-status="{status}">
  <div class="app-row">
    <div class="{chip_cls}">
      {next_dot}
      <div class="num">{day:02d}</div>
      <div class="lbl">DAY</div>
    </div>
    <div class="app-body">
      <div class="app-title-row">
        <h3>{esc(a['name'])}</h3>
        {status_pill}
      </div>
      <div class="app-tagline">{esc(a['tagline'])}</div>
      {render_github_desc(a)}
      <div class="app-meta">
        <span class="cat-chip">{esc(a['category'])}</span>
        <span class="builder-chip">{esc(a['builder'])}</span>
        {f'<span class="lang-chip">{esc(a["language"])}</span>' if a.get('language') else ''}
        <span style="font-family:'JetBrains Mono',monospace;font-size:9px;color:var(--muted-fg);letter-spacing:0.1em;">{esc(a.get('why',''))}</span>
      </div>
      {render_topics(a)}
    </div>
  </div>
  {detail_block}
  <div class="app-actions">
    {''.join(actions)}
  </div>
  {hook_block}
  {caption_block}
  <div class="expanded-content">
    <div style="font-family:'JetBrains Mono',monospace;font-size:10px;text-transform:uppercase;letter-spacing:0.18em;color:var(--muted-fg);display:flex;justify-content:space-between;align-items:center;">
      <span>Full one-shot prompt</span>
      <button class="btn" data-copy-layout="{day}">\u2398 Copy Prompt</button>
    </div>
    <pre>{esc(a['layout'])}</pre>
  </div>
</div>"""


def main():
    if not STATE_PATH.exists():
        print(f"ERROR: state file missing at {STATE_PATH}", file=sys.stderr)
        sys.exit(1)
    with STATE_PATH.open("r", encoding="utf-8") as f:
        state = json.load(f)
    out = render(state)
    OUT_PATH.write_text(out, encoding="utf-8")
    print(f"Wrote artifact: {OUT_PATH} ({len(out):,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
