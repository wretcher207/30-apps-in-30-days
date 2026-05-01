#!/usr/bin/env python3
"""
render-landing.py — Generate a public, deployable static site.

Output structure:
  tracker/landing/
    ├── index.html                 (campaign master page — all 30 apps)
    ├── day-01-ghostly.html        (per-day detail page)
    ├── day-02-phantom.html
    ├── ...
    ├── cards/
    │   ├── day-01-ghostly.png     (OG image for that day)
    │   └── ...
    ├── _redirects                 (Netlify URL prettifier)
    └── netlify.toml               (build config — none needed, just headers)

Each page has full Open Graph + Twitter card meta tags so links unfurl
beautifully on Twitter/Bluesky/Threads/LinkedIn/Slack.

Run after fetch-state.py + render-artifact.py + share-card.py for each done app.
"""
from __future__ import annotations
import html as _html
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STATE_PATH = ROOT / "tracker-state.json"
SHARE_CARDS_DIR = ROOT / "share-cards"
LANDING_DIR = ROOT / "landing"
CARDS_OUT_DIR = LANDING_DIR / "cards"

# Replace this with your final deployed URL once Netlify is wired up.
# Until then, paths still work locally; OG images use relative URLs.
SITE_URL = "https://wretcher-30apps.netlify.app"


def esc(s):
    if s is None:
        return ""
    return _html.escape(str(s), quote=True)


def slug(name):
    return name.lower().replace(" ", "-").replace("_", "-")


def app_filename(app):
    return f"day-{app['day']:02d}-{slug(app['name'])}.html"


def fmt_relative(iso):
    if not iso:
        return ""
    try:
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    except Exception:
        return iso
    diff = datetime.now(timezone.utc) - dt
    secs = int(diff.total_seconds())
    if secs < 60:
        return "just now"
    if secs < 3600:
        return f"{secs // 60}m ago"
    if secs < 86400:
        return f"{secs // 3600}h ago"
    if secs < 86400 * 7:
        return f"{secs // 86400}d ago"
    return dt.strftime("%b %d, %Y")


# ─────────────────────────── shared CSS (extracted) ───────────────────────────
SHARED_CSS = """
:root {
  color-scheme: dark;
  --background: oklch(0.12 0.015 160);
  --foreground: oklch(0.96 0.02 145);
  --surface: oklch(0.16 0.02 160);
  --surface-2: oklch(0.20 0.025 160);
  --toxic: oklch(0.88 0.28 142);
  --toxic-fg: oklch(0.10 0.02 160);
  --toxic-glow: oklch(0.92 0.30 140);
  --muted-fg: oklch(0.65 0.04 150);
  --danger: oklch(0.65 0.28 25);
  --warning: oklch(0.82 0.22 75);
  --border: oklch(0.28 0.04 150 / 60%);
  --gradient-burn: linear-gradient(90deg, oklch(0.88 0.28 142) 0%, oklch(0.85 0.22 95) 50%, oklch(0.65 0.28 25) 100%);
  --gradient-bg: radial-gradient(ellipse at top, oklch(0.18 0.05 150 / 80%), transparent 60%), radial-gradient(ellipse at bottom, oklch(0.15 0.04 160 / 60%), transparent 70%);
  --shadow-toxic: 0 0 40px -8px oklch(0.88 0.28 142 / 60%);
  --shadow-toxic-sm: 0 0 20px -4px oklch(0.88 0.28 142 / 50%);
}
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: var(--background); color: var(--foreground); font-family: 'Space Grotesk', system-ui, sans-serif; -webkit-font-smoothing: antialiased; }
body {
  background-image: var(--gradient-bg);
  background-attachment: fixed;
  padding: 32px 18px 80px;
  max-width: 920px;
  margin: 0 auto;
  min-height: 100vh;
  position: relative;
}
body::before {
  content: ""; position: fixed; inset: 0; pointer-events: none;
  background: repeating-linear-gradient(0deg, transparent 0, transparent 3px, oklch(0.88 0.28 142 / 2%) 3px, oklch(0.88 0.28 142 / 2%) 4px);
  z-index: 100; mix-blend-mode: overlay;
}
a { color: var(--toxic); text-decoration: none; border-bottom: 1px dotted oklch(0.88 0.28 142 / 50%); }
a:hover { color: var(--toxic-glow); border-bottom-color: var(--toxic-glow); }
.font-mono { font-family: 'JetBrains Mono', ui-monospace, monospace; }

/* Animations */
@keyframes pulse-glow {
  0%,100% { text-shadow: 0 0 10px oklch(0.88 0.28 142 / 80%), 0 0 30px oklch(0.88 0.28 142 / 50%), 0 0 60px oklch(0.88 0.28 142 / 30%); }
  50% { text-shadow: 0 0 20px oklch(0.92 0.30 140 / 100%), 0 0 50px oklch(0.92 0.30 140 / 70%), 0 0 100px oklch(0.92 0.30 140 / 50%); }
}
.animate-pulse-glow { animation: pulse-glow 3s ease-in-out infinite; }
@keyframes flicker { 0%,100% { opacity: 1; } 50% { opacity: 0.92; } 52% { opacity: 0.7; } 54% { opacity: 1; } }
.animate-flicker { animation: flicker 6s infinite; }
@keyframes pulse { 0%,100% { opacity: 1; } 50% { opacity: 0.5; } }
@keyframes scan-sweep { 0% { left: -10%; } 100% { left: 110%; } }
@keyframes ping { 75%,100% { transform: scale(2); opacity: 0; } }

/* Header */
.head { display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-bottom: 28px; flex-wrap: wrap; }
.brand { display: flex; align-items: center; gap: 10px; text-decoration: none; border: none; }
.brand:hover { text-decoration: none; }
.ghost-chip { width: 40px; height: 40px; border-radius: 8px; border: 1px solid oklch(0.88 0.28 142 / 40%); background: oklch(0.88 0.28 142 / 10%); display: flex; align-items: center; justify-content: center; }
.brand-name { color: var(--foreground); font-size: 16px; font-weight: 700; letter-spacing: -0.025em; line-height: 1; }
.brand-sub { font-family: 'JetBrains Mono', monospace; font-size: 10px; text-transform: uppercase; letter-spacing: 0.3em; color: var(--toxic); margin-top: 4px; }
.live-pill { display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; border: 1px solid oklch(0.88 0.28 142 / 30%); background: oklch(0.16 0.02 160 / 60%); backdrop-filter: blur(8px); border-radius: 999px; font-family: 'JetBrains Mono', monospace; font-size: 10px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.15em; color: var(--muted-fg); }
.live-pill .radio { width: 8px; height: 8px; border-radius: 50%; background: var(--toxic); animation: pulse 2s infinite; }

.icn { width: 14px; height: 14px; stroke: currentColor; fill: none; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; flex-shrink: 0; }

footer { margin-top: 40px; text-align: center; font-family: 'JetBrains Mono', monospace; font-size: 10px; color: oklch(0.65 0.04 150 / 70%); letter-spacing: 0.3em; text-transform: uppercase; }
"""


# ─────────────────────────── shared header HTML ───────────────────────────
def shared_head(title, description, og_image_url, canonical_url):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}" />
<link rel="canonical" href="{esc(canonical_url)}" />
<meta property="og:type" content="website" />
<meta property="og:title" content="{esc(title)}" />
<meta property="og:description" content="{esc(description)}" />
<meta property="og:image" content="{esc(og_image_url)}" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="675" />
<meta property="og:url" content="{esc(canonical_url)}" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{esc(title)}" />
<meta name="twitter:description" content="{esc(description)}" />
<meta name="twitter:image" content="{esc(og_image_url)}" />
<meta name="theme-color" content="#020704" />
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<style>
{SHARED_CSS}
</style>
</head>
<body>"""


def header_html():
    return """<header class="head">
  <a href="/" class="brand">
    <div class="ghost-chip">
      <svg class="icn" style="stroke:var(--toxic);width:22px;height:22px;" viewBox="0 0 24 24" stroke-width="1.5"><path d="M9 10h.01M15 10h.01M12 2a8 8 0 0 0-8 8v12l3-3 2 2 3-3 3 3 2-2 3 3V10a8 8 0 0 0-8-8z"/></svg>
    </div>
    <div>
      <div class="brand-name">30 Apps · 30 Days</div>
      <div class="brand-sub">@wretcher · spectre tracker</div>
    </div>
  </a>
  <div class="live-pill"><span class="radio"></span>Live</div>
</header>
"""


# ─────────────────────────── master index page ───────────────────────────
def render_master(state):
    completed = state["completed"]
    total = state["total"]
    pct = round(completed / total * 100) if total else 0
    apps = state["apps"]
    next_app = next((a for a in apps if a["status"] == "next"), None)

    title = f"30 Apps · 30 Days — {completed}/{total} shipped"
    desc = f"Following the Spectre design DNA across 30 apps in 30 days. {completed} done, {total - completed} remaining. {next_app['name'] if next_app else 'Campaign complete'} is up next."
    og = f"{SITE_URL}/cards/og-default.png"
    canonical = f"{SITE_URL}/"

    cards_html = ""
    for a in apps:
        status_pill = {
            "done": '<span style="background:var(--toxic);color:var(--toxic-fg);padding:3px 9px;border-radius:999px;font-family:JetBrains Mono,monospace;font-size:9px;font-weight:700;letter-spacing:0.18em;text-transform:uppercase;">Done</span>',
            "next": '<span style="background:oklch(0.88 0.28 142 / 12%);color:var(--toxic);border:1px solid var(--toxic);padding:3px 9px;border-radius:999px;font-family:JetBrains Mono,monospace;font-size:9px;font-weight:700;letter-spacing:0.18em;text-transform:uppercase;">Up Next</span>',
            "pending": '<span style="background:oklch(0.20 0.025 160);color:var(--muted-fg);border:1px solid var(--border);padding:3px 9px;border-radius:999px;font-family:JetBrains Mono,monospace;font-size:9px;font-weight:700;letter-spacing:0.18em;text-transform:uppercase;">Pending</span>',
        }.get(a["status"], "")
        chip_bg = "var(--toxic)" if a["status"] == "done" else "oklch(0.88 0.28 142 / 10%)"
        chip_fg = "var(--toxic-fg)" if a["status"] == "done" else "var(--toxic)"
        cards_html += f"""<a class="app-link" href="/{app_filename(a)}" style="text-decoration:none;border:none;display:block;">
  <div class="app-card" style="position:relative;overflow:hidden;background:oklch(0.16 0.02 160 / 80%);border:1px solid oklch(0.88 0.28 142 / 20%);border-radius:16px;padding:16px;backdrop-filter:blur(4px);transition:all 0.2s;display:flex;align-items:center;gap:14px;margin-bottom:10px;">
    <div style="position:absolute;left:0;right:0;top:0;height:1px;background:linear-gradient(90deg, transparent, var(--toxic), transparent);opacity:0.6;"></div>
    <div style="min-width:52px;width:52px;height:52px;border-radius:10px;background:{chip_bg};border:1px solid oklch(0.88 0.28 142 / 30%);display:flex;flex-direction:column;align-items:center;justify-content:center;">
      <div style="font-size:20px;font-weight:700;color:{chip_fg};line-height:1;letter-spacing:-0.02em;">{a['day']:02d}</div>
      <div style="font-family:JetBrains Mono,monospace;font-size:8px;letter-spacing:0.18em;text-transform:uppercase;color:{'oklch(0.10 0.02 160 / 60%)' if a['status']=='done' else 'oklch(0.88 0.28 142 / 60%)'};margin-top:3px;">DAY</div>
    </div>
    <div style="flex:1;min-width:0;">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;">
        <h3 style="font-size:17px;font-weight:600;color:var(--foreground);margin:0;letter-spacing:-0.01em;">{esc(a['name'])}</h3>
        {status_pill}
      </div>
      <div style="font-family:JetBrains Mono,monospace;font-size:10px;color:var(--muted-fg);margin:4px 0 8px;text-transform:uppercase;letter-spacing:0.1em;">{esc(a['tagline'])}</div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
        <span style="padding:2px 8px;border-radius:999px;background:oklch(0.88 0.28 142 / 10%);color:var(--toxic);font-family:JetBrains Mono,monospace;font-size:9px;text-transform:uppercase;letter-spacing:0.15em;font-weight:600;">{esc(a['category'])}</span>
        <span style="padding:2px 8px;border-radius:999px;border:1px solid oklch(0.88 0.28 142 / 30%);color:var(--toxic);font-family:JetBrains Mono,monospace;font-size:9px;text-transform:uppercase;letter-spacing:0.15em;font-weight:600;">{esc(a['builder'])}</span>
      </div>
    </div>
  </div>
</a>"""

    next_block = ""
    if next_app:
        next_block = f"""<a href="/{app_filename(next_app)}" style="text-decoration:none;border:none;color:inherit;">
  <div style="margin-top:18px;padding:14px;border-radius:14px;border:1px solid oklch(0.88 0.28 142 / 30%);background:oklch(0.20 0.025 160 / 60%);display:flex;align-items:center;gap:14px;">
    <div style="width:52px;height:52px;border-radius:10px;background:oklch(0.88 0.28 142 / 12%);border:1px solid oklch(0.88 0.28 142 / 40%);display:flex;flex-direction:column;align-items:center;justify-content:center;">
      <div style="font-size:20px;font-weight:700;color:var(--toxic);line-height:1;">{next_app['day']:02d}</div>
      <div style="font-family:JetBrains Mono,monospace;font-size:8px;letter-spacing:0.18em;color:oklch(0.88 0.28 142 / 60%);margin-top:2px;">NEXT</div>
    </div>
    <div style="flex:1;min-width:0;">
      <div style="font-family:JetBrains Mono,monospace;font-size:10px;text-transform:uppercase;letter-spacing:0.3em;color:var(--toxic);">Up Next</div>
      <div style="font-size:18px;font-weight:600;margin-top:2px;letter-spacing:-0.01em;">{esc(next_app['name'])} <span style="color:var(--muted-fg);font-weight:400;font-size:13px;font-family:JetBrains Mono,monospace;">· {esc(next_app['builder'])}</span></div>
      <div style="font-size:12px;color:var(--muted-fg);font-family:JetBrains Mono,monospace;margin-top:2px;">{esc(next_app['tagline'])}</div>
    </div>
  </div>
</a>"""

    return shared_head(title, desc, og, canonical) + f"""
{header_html()}

<section style="position:relative;overflow:hidden;border:1px solid oklch(0.88 0.28 142 / 30%);background:oklch(0.16 0.02 160 / 60%);backdrop-filter:blur(8px);border-radius:24px;padding:28px;margin-bottom:24px;">
  <div style="position:relative;z-index:1;">
    <div style="display:flex;align-items:center;gap:8px;font-family:JetBrains Mono,monospace;font-size:10px;text-transform:uppercase;letter-spacing:0.3em;color:oklch(0.88 0.28 142 / 80%);">▸ Campaign Progress</div>
    <div class="animate-pulse-glow animate-flicker" style="margin-top:14px;font-size:88px;font-weight:700;line-height:1;letter-spacing:-0.03em;color:var(--toxic);">{completed:02d}<span style="font-size:36px;color:oklch(0.88 0.28 142 / 70%);margin:0 6px 0 4px;">/</span><span style="font-family:JetBrains Mono,monospace;font-size:28px;color:oklch(0.88 0.28 142 / 65%);font-weight:400;">{total}</span></div>
    <div style="margin-top:16px;display:flex;align-items:center;gap:10px;font-family:JetBrains Mono,monospace;font-size:11px;text-transform:uppercase;letter-spacing:0.15em;color:var(--muted-fg);flex-wrap:wrap;">
      <span style="padding:4px 10px;border-radius:999px;background:oklch(0.88 0.28 142 / 12%);color:var(--toxic);">{completed} ghost{'' if completed==1 else 's'} bound</span>
      <span>· {total - completed} remaining</span>
    </div>
    <div style="margin-top:22px;">
      <div style="display:flex;align-items:center;justify-content:space-between;font-family:JetBrains Mono,monospace;font-size:12px;text-transform:uppercase;letter-spacing:0.15em;margin-bottom:8px;">
        <span style="color:var(--muted-fg);">Burn Meter</span>
        <span style="font-weight:700;color:var(--toxic);">{pct}%</span>
      </div>
      <div style="position:relative;height:14px;overflow:hidden;border-radius:999px;border:1px solid oklch(0.88 0.28 142 / 20%);background:oklch(0.12 0.015 160 / 80%);">
        <div style="position:relative;height:100%;border-radius:999px;background:var(--gradient-burn);width:{pct}%;box-shadow:0 0 16px oklch(0.88 0.28 142 / 80%), inset 0 0 8px oklch(1 0 0 / 30%);"></div>
      </div>
    </div>
    {next_block}
  </div>
</section>

<section>
  <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:12px;font-family:JetBrains Mono,monospace;font-size:10px;text-transform:uppercase;letter-spacing:0.3em;color:var(--muted-fg);">
    <span style="color:var(--toxic);">★ All 30 Apps</span>
    <span style="color:var(--toxic);">[{total:02d}]</span>
  </div>
  {cards_html}
</section>

<footer>
  <div>30 Apps · 30 Days · Spectre Tracker</div>
  <div style="margin-top:6px;color:oklch(0.65 0.04 150 / 50%);">Hunt your ghosts · Last sync {esc(fmt_relative(state.get('last_synced','')))}</div>
</footer>
</body>
</html>"""


# ─────────────────────────── per-day page ───────────────────────────
def render_day_page(state, app, prev_app, next_app, has_card):
    is_done = app["status"] == "done"
    title = f"Day {app['day']:02d}: {app['name']} — 30 Apps · 30 Days"
    desc = app.get("description") or app.get("tagline") or ""
    if is_done and app.get("repo_url"):
        desc += f" · Built on {app['builder']}. View the live demo + code."
    og = f"{SITE_URL}/cards/day-{app['day']:02d}-{slug(app['name'])}.png" if has_card else f"{SITE_URL}/cards/og-default.png"
    canonical = f"{SITE_URL}/{app_filename(app)}"

    # Live demo iframe
    demo_block = ""
    if is_done and app.get("homepage"):
        demo_block = f"""<section style="margin-bottom:24px;">
  <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:12px;font-family:JetBrains Mono,monospace;font-size:10px;text-transform:uppercase;letter-spacing:0.3em;color:var(--muted-fg);">
    <span style="color:var(--toxic);">▸ Live Demo</span>
    <a href="{esc(app['homepage'])}" target="_blank" rel="noopener" style="color:var(--toxic);font-size:9px;">Open in new tab ↗</a>
  </div>
  <div style="position:relative;border:1px solid oklch(0.88 0.28 142 / 30%);border-radius:16px;overflow:hidden;background:var(--surface);box-shadow:var(--shadow-toxic);">
    <iframe src="{esc(app['homepage'])}" sandbox="allow-same-origin allow-scripts allow-popups allow-forms"
            style="display:block;width:100%;height:640px;border:none;background:var(--background);"
            loading="lazy"
            title="{esc(app['name'])} live demo"></iframe>
  </div>
</section>"""

    # Repo / metadata block
    repo_block = ""
    if is_done and app.get("repo_url"):
        rows = []
        rows.append(f'<div class="r"><span class="k">Repo</span><span class="v"><a href="{esc(app["repo_url"])}" target="_blank" rel="noopener">{esc(app.get("repo_name") or app["repo_url"])}</a></span></div>')
        if app.get("homepage"):
            rows.append(f'<div class="r"><span class="k">Demo</span><span class="v"><a href="{esc(app["homepage"])}" target="_blank" rel="noopener">{esc(app["homepage"])}</a></span></div>')
        if app.get("language"):
            rows.append(f'<div class="r"><span class="k">Language</span><span class="v">{esc(app["language"])}</span></div>')
        if "commits" in app:
            rows.append(f'<div class="r"><span class="k">Commits</span><span class="v">{app.get("commits", 0)}</span></div>')
        if app.get("pushed_at"):
            rows.append(f'<div class="r"><span class="k">Last push</span><span class="v">{esc(fmt_relative(app["pushed_at"]))}</span></div>')
        if app.get("description"):
            rows.append(f'<div class="r"><span class="k">Description</span><span class="v" style="font-style:italic;">{esc(app["description"])}</span></div>')
        if app.get("notes"):
            rows.append(f'<div class="r"><span class="k">Notes</span><span class="v" style="font-style:italic;color:var(--muted-fg);">{esc(app["notes"])}</span></div>')
        topics_html = ""
        if app.get("topics"):
            chips = "".join(f'<span style="padding:2px 8px;border-radius:4px;background:oklch(0.88 0.28 142 / 6%);color:oklch(0.88 0.28 142 / 80%);font-family:JetBrains Mono,monospace;font-size:9px;letter-spacing:0.05em;font-weight:500;border:1px solid oklch(0.88 0.28 142 / 15%);margin-right:4px;margin-bottom:4px;display:inline-block;">#{esc(t)}</span>' for t in app["topics"])
            topics_html = f'<div class="r"><span class="k">Topics</span><span class="v">{chips}</span></div>'
            rows.append(topics_html)
        repo_block = f"""<section style="margin-bottom:24px;">
  <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:12px;font-family:JetBrains Mono,monospace;font-size:10px;text-transform:uppercase;letter-spacing:0.3em;color:var(--muted-fg);">
    <span style="color:var(--toxic);">▸ Repo & Demo</span>
  </div>
  <div style="background:oklch(0.16 0.02 160 / 80%);border:1px solid oklch(0.88 0.28 142 / 20%);border-radius:16px;padding:16px;">
    {''.join(rows)}
  </div>
</section>
<style>
.r {{ display:flex; gap:12px; padding:6px 0; font-family:JetBrains Mono,monospace; font-size:12px; border-bottom:1px solid oklch(0.88 0.28 142 / 8%); }}
.r:last-child {{ border-bottom:none; }}
.r .k {{ min-width:120px; color:var(--muted-fg); text-transform:uppercase; letter-spacing:0.15em; font-size:9px; padding-top:2px; }}
.r .v {{ color:var(--foreground); flex:1; word-break:break-word; }}
</style>"""

    # Codex prompt
    layout_text = app.get("layout") or ""
    prompt_block = f"""<section style="margin-bottom:24px;">
  <details style="background:oklch(0.16 0.02 160 / 80%);border:1px solid oklch(0.88 0.28 142 / 20%);border-radius:16px;padding:16px;">
    <summary style="font-family:JetBrains Mono,monospace;font-size:11px;font-weight:700;letter-spacing:0.2em;color:var(--toxic);cursor:pointer;list-style:none;text-transform:uppercase;">▸ Codex Prompt <span style="color:var(--muted-fg);margin-left:12px;font-weight:400;">· what built this app</span></summary>
    <p style="font-size:13px;color:var(--muted-fg);line-height:1.55;margin:12px 0 8px;">The exact one-shot prompt template used to build this app on {esc(app['builder'])}. Copy it, paste the Spectre DNA above it, and ship your own version.</p>
    <button onclick="copyPrompt(this)" style="display:inline-flex;align-items:center;gap:6px;padding:8px 14px;border-radius:999px;border:1px solid oklch(0.88 0.28 142 / 30%);background:transparent;color:var(--toxic);font-family:JetBrains Mono,monospace;font-size:10px;font-weight:700;letter-spacing:0.15em;text-transform:uppercase;cursor:pointer;">⎘ Copy Prompt</button>
    <pre id="prompt-text" style="background:oklch(0.12 0.015 160 / 80%);border:1px solid oklch(0.88 0.28 142 / 20%);border-radius:12px;padding:14px;font-family:JetBrains Mono,monospace;font-size:11px;line-height:1.65;color:var(--foreground);white-space:pre-wrap;word-break:break-word;margin:12px 0 0;max-height:480px;overflow:auto;">{esc(layout_text)}</pre>
  </details>
</section>
<script>
function copyPrompt(btn) {{
  const txt = document.getElementById('prompt-text').textContent;
  navigator.clipboard.writeText(txt).then(() => {{
    const orig = btn.innerHTML;
    btn.innerHTML = '✓ Copied';
    btn.style.background = 'var(--toxic)';
    btn.style.color = 'var(--toxic-fg)';
    setTimeout(() => {{ btn.innerHTML = orig; btn.style.background = 'transparent'; btn.style.color = 'var(--toxic)'; }}, 1500);
  }});
}}
</script>"""

    # Share card display
    card_block = ""
    if has_card:
        card_block = f"""<section style="margin-bottom:24px;">
  <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:12px;font-family:JetBrains Mono,monospace;font-size:10px;text-transform:uppercase;letter-spacing:0.3em;color:var(--muted-fg);">
    <span style="color:var(--toxic);">▸ Share Card</span>
    <a href="/cards/day-{app['day']:02d}-{slug(app['name'])}.png" download style="color:var(--toxic);font-size:9px;">Download PNG ↗</a>
  </div>
  <img src="/cards/day-{app['day']:02d}-{slug(app['name'])}.png" alt="Day {app['day']:02d} {esc(app['name'])} share card"
       style="display:block;width:100%;height:auto;border:1px solid oklch(0.88 0.28 142 / 30%);border-radius:16px;box-shadow:var(--shadow-toxic);">
</section>"""

    # Prev/next nav
    nav = '<nav style="display:flex;justify-content:space-between;gap:12px;margin-top:32px;">'
    if prev_app:
        nav += f'<a href="/{app_filename(prev_app)}" style="flex:1;padding:14px;border:1px solid oklch(0.88 0.28 142 / 30%);border-radius:14px;background:oklch(0.16 0.02 160 / 60%);text-decoration:none;border-bottom:1px solid oklch(0.88 0.28 142 / 30%);"><div style="font-family:JetBrains Mono,monospace;font-size:9px;color:var(--muted-fg);text-transform:uppercase;letter-spacing:0.18em;">← Prev · Day {prev_app["day"]:02d}</div><div style="font-size:15px;font-weight:600;color:var(--foreground);margin-top:4px;">{esc(prev_app["name"])}</div></a>'
    else:
        nav += '<div style="flex:1;"></div>'
    if next_app:
        nav += f'<a href="/{app_filename(next_app)}" style="flex:1;padding:14px;border:1px solid oklch(0.88 0.28 142 / 30%);border-radius:14px;background:oklch(0.16 0.02 160 / 60%);text-decoration:none;border-bottom:1px solid oklch(0.88 0.28 142 / 30%);text-align:right;"><div style="font-family:JetBrains Mono,monospace;font-size:9px;color:var(--muted-fg);text-transform:uppercase;letter-spacing:0.18em;">Next · Day {next_app["day"]:02d} →</div><div style="font-size:15px;font-weight:600;color:var(--foreground);margin-top:4px;">{esc(next_app["name"])}</div></a>'
    else:
        nav += '<div style="flex:1;"></div>'
    nav += '</nav>'

    status_label = {"done": "✓ Done", "next": "▸ Up Next", "pending": "· Pending"}[app["status"]]
    status_color = {"done": "var(--toxic)", "next": "var(--warning)", "pending": "var(--muted-fg)"}[app["status"]]

    return shared_head(title, desc, og, canonical) + f"""
{header_html()}

<section style="position:relative;overflow:hidden;border:1px solid oklch(0.88 0.28 142 / 30%);background:oklch(0.16 0.02 160 / 60%);backdrop-filter:blur(8px);border-radius:24px;padding:28px;margin-bottom:24px;">
  <div style="display:flex;align-items:flex-start;gap:24px;flex-wrap:wrap;">
    <div style="min-width:120px;">
      <div style="font-family:JetBrains Mono,monospace;font-size:10px;text-transform:uppercase;letter-spacing:0.3em;color:oklch(0.88 0.28 142 / 80%);">DAY</div>
      <div class="animate-pulse-glow animate-flicker" style="font-size:120px;font-weight:700;line-height:0.95;color:var(--toxic);letter-spacing:-0.04em;">{app['day']:02d}</div>
    </div>
    <div style="flex:1;min-width:240px;">
      <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:10px;">
        <span style="font-family:JetBrains Mono,monospace;font-size:10px;text-transform:uppercase;letter-spacing:0.18em;color:{status_color};font-weight:700;">{status_label}</span>
        <span style="padding:2px 8px;border-radius:999px;background:oklch(0.88 0.28 142 / 10%);color:var(--toxic);font-family:JetBrains Mono,monospace;font-size:9px;text-transform:uppercase;letter-spacing:0.15em;font-weight:600;">{esc(app['category'])}</span>
        <span style="padding:2px 8px;border-radius:999px;border:1px solid oklch(0.88 0.28 142 / 30%);color:var(--toxic);font-family:JetBrains Mono,monospace;font-size:9px;text-transform:uppercase;letter-spacing:0.15em;font-weight:600;">{esc(app['builder'])}</span>
      </div>
      <h1 style="font-size:56px;font-weight:700;letter-spacing:-0.025em;line-height:1.05;margin:0 0 10px;color:var(--foreground);">{esc(app['name'])}</h1>
      <p style="font-size:18px;color:var(--muted-fg);font-style:italic;margin:0 0 12px;line-height:1.45;">{esc(app['tagline'])}</p>
      <p style="font-family:JetBrains Mono,monospace;font-size:11px;color:var(--muted-fg);letter-spacing:0.1em;margin:0;">{esc(app.get('why', ''))}</p>
    </div>
  </div>
</section>

{demo_block}
{repo_block}
{prompt_block}
{card_block}

{nav}

<footer>
  <div>30 Apps · 30 Days · <a href="/" style="border-bottom:none;">Back to Campaign</a></div>
</footer>
</body>
</html>"""


# ─────────────────────────── share-card management ───────────────────────────
def ensure_share_cards(state):
    """Generate share cards for any done app that's missing one."""
    CARDS_OUT_DIR.mkdir(parents=True, exist_ok=True)
    SHARE_CARDS_DIR.mkdir(parents=True, exist_ok=True)
    for a in state["apps"]:
        if a["status"] != "done":
            continue
        fname = f"day-{a['day']:02d}-{slug(a['name'])}.png"
        src = SHARE_CARDS_DIR / fname
        if not src.exists():
            print(f"  generating share card for Day {a['day']}: {a['name']}")
            try:
                subprocess.run([sys.executable, str(ROOT / "share-card.py"), str(a["day"])], check=True)
            except Exception as e:
                print(f"    warning: {e}")
                continue
        if src.exists():
            shutil.copy2(src, CARDS_OUT_DIR / fname)


def write_meta_files():
    """Netlify config files."""
    netlify_toml = """[build]
  publish = "."

[[headers]]
  for = "/*"
  [headers.values]
    X-Frame-Options = "SAMEORIGIN"
    Referrer-Policy = "strict-origin-when-cross-origin"

[[headers]]
  for = "/cards/*.png"
  [headers.values]
    Cache-Control = "public, max-age=86400"
"""
    (LANDING_DIR / "netlify.toml").write_text(netlify_toml, encoding="utf-8")

    redirects = """# Pretty URLs
/day-:n  /day-0:n.html  301!
"""
    (LANDING_DIR / "_redirects").write_text(redirects, encoding="utf-8")

    robots = "User-agent: *\nAllow: /\n"
    (LANDING_DIR / "robots.txt").write_text(robots, encoding="utf-8")


def main():
    if not STATE_PATH.exists():
        sys.exit("ERROR: state file missing. Run fetch-state.py first.")
    state = json.load(open(STATE_PATH, encoding="utf-8"))

    LANDING_DIR.mkdir(parents=True, exist_ok=True)

    print("Generating share cards for done apps...")
    ensure_share_cards(state)

    print("Rendering master index page...")
    (LANDING_DIR / "index.html").write_text(render_master(state), encoding="utf-8")

    print("Rendering per-day pages...")
    apps = state["apps"]
    for i, a in enumerate(apps):
        prev_app = apps[i - 1] if i > 0 else None
        next_app = apps[i + 1] if i < len(apps) - 1 else None
        has_card = (CARDS_OUT_DIR / f"day-{a['day']:02d}-{slug(a['name'])}.png").exists()
        out = LANDING_DIR / app_filename(a)
        out.write_text(render_day_page(state, a, prev_app, next_app, has_card), encoding="utf-8")

    print("Writing Netlify config files...")
    write_meta_files()

    files = sorted(LANDING_DIR.iterdir())
    print(f"\nLanding site ready at: {LANDING_DIR}")
    print(f"  {len(files)} files generated")
    print(f"  Next: deploy with `tracker-cli deploy` or drag the landing/ folder to netlify.com/drop")
    return 0


if __name__ == "__main__":
    sys.exit(main())
