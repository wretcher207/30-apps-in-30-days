#!/usr/bin/env python3
"""
share-card.py — Generate a 1200x675 PNG share card for a completed day.

Spectre-themed: dark bg, toxic green accents, scanlines, big day number,
app name + tagline, builder badge, progress bar, repo URL.

Output dimensions are Twitter/X / Bluesky / Threads optimal (1.78:1).

Usage:
  python3 share-card.py <day>
  python3 share-card.py 1                          # → tracker/share-cards/day-01-ghostly.png
  python3 share-card.py 1 --output /tmp/foo.png    # custom path

Run after fetch-state.py so the state has the latest GitHub data.
"""
from __future__ import annotations
import argparse
import json
import sys
import urllib.request
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
except ImportError:
    sys.exit("ERROR: Pillow not installed. Run: pip install Pillow")

ROOT = Path(__file__).resolve().parent
STATE_PATH = ROOT / "tracker-state.json"
OUT_DIR = ROOT / "share-cards"
FONT_DIR = ROOT / "fonts"

# Spectre palette (RGB tuples — sRGB equivalents of the OKLCH values)
BACKGROUND = (2, 7, 4)
SURFACE = (10, 22, 14)
SURFACE_2 = (16, 28, 20)
FOREGROUND = (234, 246, 234)
TOXIC = (64, 255, 47)
TOXIC_DIM = (54, 200, 40)
TOXIC_GLOW = (84, 255, 0)
MUTED = (126, 150, 130)
DANGER = (255, 0, 34)
BORDER = (40, 80, 50)

# Google Fonts URLs (TTF, latin subset, individual weights)
FONT_URLS = {
    "SpaceGrotesk-Bold.ttf": "https://raw.githubusercontent.com/floriankarsten/space-grotesk/master/fonts/ttf/static/SpaceGrotesk-Bold.ttf",
    "SpaceGrotesk-Medium.ttf": "https://raw.githubusercontent.com/floriankarsten/space-grotesk/master/fonts/ttf/static/SpaceGrotesk-Medium.ttf",
    "SpaceGrotesk-Regular.ttf": "https://raw.githubusercontent.com/floriankarsten/space-grotesk/master/fonts/ttf/static/SpaceGrotesk-Regular.ttf",
    "JetBrainsMono-Bold.ttf": "https://raw.githubusercontent.com/JetBrains/JetBrainsMono/master/fonts/ttf/JetBrainsMono-Bold.ttf",
    "JetBrainsMono-Regular.ttf": "https://raw.githubusercontent.com/JetBrains/JetBrainsMono/master/fonts/ttf/JetBrainsMono-Regular.ttf",
}


def ensure_fonts():
    """Download fonts to tracker/fonts/ if missing."""
    FONT_DIR.mkdir(parents=True, exist_ok=True)
    for fname, url in FONT_URLS.items():
        target = FONT_DIR / fname
        if target.exists():
            continue
        print(f"Downloading {fname}...")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "spectre-tracker/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                target.write_bytes(resp.read())
        except Exception as e:
            print(f"  WARNING: could not download {fname}: {e}")
            print(f"  Falling back to system fonts.")
            return False
    return True


def load_font(name, size):
    """Load a font from tracker/fonts/ or fall back to a system font."""
    paths_to_try = [
        FONT_DIR / name,
        Path("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf") if "Bold" in name else
            Path("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") if "Bold" in name else
            Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
        Path("C:/Windows/Fonts/segoeuib.ttf") if "Bold" in name else
            Path("C:/Windows/Fonts/segoeui.ttf"),
    ]
    if "Mono" in name:
        paths_to_try = [
            FONT_DIR / name,
            Path("/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf") if "Bold" in name else
                Path("/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf"),
            Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf") if "Bold" in name else
                Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"),
            Path("C:/Windows/Fonts/consolab.ttf") if "Bold" in name else
                Path("C:/Windows/Fonts/consola.ttf"),
        ]
    for p in paths_to_try:
        try:
            if p.exists():
                return ImageFont.truetype(str(p), size)
        except Exception:
            continue
    return ImageFont.load_default()


def text_width(draw, text, font):
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0]


def draw_scanlines(img, alpha=8):
    """Overlay subtle horizontal scanlines."""
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for y in range(0, img.size[1], 4):
        od.line([(0, y), (img.size[0], y)], fill=(*TOXIC, alpha), width=1)
    img.alpha_composite(overlay)


def draw_grid(img, spacing=40, alpha=10):
    """Subtle grid background."""
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for x in range(0, img.size[0], spacing):
        od.line([(x, 0), (x, img.size[1])], fill=(*TOXIC, alpha), width=1)
    for y in range(0, img.size[1], spacing):
        od.line([(0, y), (img.size[0], y)], fill=(*TOXIC, alpha), width=1)
    img.alpha_composite(overlay)


def draw_radial_glow(img, center, radius, color, intensity=80):
    """Soft glow blob via blurred circle."""
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.ellipse(
        [center[0] - radius, center[1] - radius, center[0] + radius, center[1] + radius],
        fill=(*color, intensity),
    )
    blurred = overlay.filter(ImageFilter.GaussianBlur(radius=radius // 3))
    img.alpha_composite(blurred)


def render_card(state, app, output_path):
    W, H = 1200, 675
    img = Image.new("RGBA", (W, H), color=(*BACKGROUND, 255))

    # Background atmosphere — radial glows + grid
    draw_radial_glow(img, (180, 100), 280, TOXIC, intensity=22)
    draw_radial_glow(img, (1050, 600), 320, TOXIC, intensity=18)
    draw_grid(img, spacing=40, alpha=8)
    draw_scanlines(img, alpha=6)

    draw = ImageDraw.Draw(img)

    # === Fonts ===
    f_xl = load_font("SpaceGrotesk-Bold.ttf", 220)         # giant day number
    f_lg = load_font("SpaceGrotesk-Bold.ttf", 72)          # app name
    f_md = load_font("SpaceGrotesk-Medium.ttf", 28)        # tagline
    f_sm = load_font("SpaceGrotesk-Medium.ttf", 20)        # body
    f_mono_lg = load_font("JetBrainsMono-Bold.ttf", 22)    # labels
    f_mono_md = load_font("JetBrainsMono-Bold.ttf", 16)    # small labels
    f_mono_sm = load_font("JetBrainsMono-Regular.ttf", 14) # url/progress

    # === Header strip ===
    pad_x = 56
    pad_y = 44
    # Brand chip + text
    chip_size = 44
    draw.rounded_rectangle([pad_x, pad_y, pad_x + chip_size, pad_y + chip_size],
                           radius=10, outline=(*TOXIC, 110), width=2,
                           fill=(*TOXIC, 26))
    # Stylized ghost glyph (arc + 2 dots — keeps it on-brand without an SVG)
    cx, cy = pad_x + chip_size // 2, pad_y + chip_size // 2
    draw.arc([cx - 14, cy - 14, cx + 14, cy + 14], start=180, end=360, fill=TOXIC, width=3)
    draw.line([(cx - 14, cy), (cx - 14, cy + 12)], fill=TOXIC, width=3)
    draw.line([(cx + 14, cy), (cx + 14, cy + 12)], fill=TOXIC, width=3)
    draw.ellipse([cx - 8, cy - 4, cx - 3, cy + 1], fill=TOXIC)
    draw.ellipse([cx + 3, cy - 4, cx + 8, cy + 1], fill=TOXIC)

    draw.text((pad_x + chip_size + 14, pad_y + 4), "30 APPS · 30 DAYS",
              font=f_mono_lg, fill=FOREGROUND)
    draw.text((pad_x + chip_size + 14, pad_y + 28), "@WRETCHER · SPECTRE TRACKER",
              font=f_mono_sm, fill=TOXIC)

    # Live pill on right
    live_text = "● LIVE"
    lw = text_width(draw, live_text, f_mono_md)
    lx = W - pad_x - lw - 28
    draw.rounded_rectangle([lx - 14, pad_y + 4, lx + lw + 14, pad_y + 38],
                           radius=20, outline=(*TOXIC, 100), width=1, fill=(*SURFACE, 200))
    draw.text((lx, pad_y + 12), live_text, font=f_mono_md, fill=TOXIC)

    # === Big day chip on left ===
    chip_top = 180
    chip_size2 = 280
    chip_left = pad_x + 16
    # Outer glow
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.rounded_rectangle([chip_left - 8, chip_top - 8, chip_left + chip_size2 + 8, chip_top + chip_size2 + 8],
                         radius=32, fill=(*TOXIC, 70))
    blurred = glow.filter(ImageFilter.GaussianBlur(radius=22))
    img.alpha_composite(blurred)
    # Chip
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([chip_left, chip_top, chip_left + chip_size2, chip_top + chip_size2],
                           radius=24, outline=TOXIC, width=3,
                           fill=(*BACKGROUND, 240))
    # "DAY" label
    day_lbl = "DAY"
    dw = text_width(draw, day_lbl, f_mono_lg)
    draw.text((chip_left + (chip_size2 - dw) // 2, chip_top + 30), day_lbl,
              font=f_mono_lg, fill=TOXIC)
    # Big number — vertically centered in the chip below the DAY label
    num = f"{app['day']:02d}"
    bbox = draw.textbbox((0, 0), num, font=f_xl)
    nw = bbox[2] - bbox[0]
    nh = bbox[3] - bbox[1]
    # Center within the chip area below the DAY label
    num_y = chip_top + (chip_size2 - nh) // 2 + 20
    draw.text((chip_left + (chip_size2 - nw) // 2, num_y),
              num, font=f_xl, fill=TOXIC)

    # === Right column: app name, tagline, meta ===
    rx = chip_left + chip_size2 + 56
    ry = chip_top + 28

    # "JUST SHIPPED" label with arrow
    draw.text((rx, ry), "▸ JUST SHIPPED", font=f_mono_lg, fill=TOXIC)
    ry += 36

    # App name (huge)
    draw.text((rx, ry), app["name"].upper(), font=f_lg, fill=FOREGROUND)
    ry += 88

    # Tagline (italic feel via medium weight)
    tagline = app.get("tagline", "")
    # Wrap if too long
    max_tagline_w = W - rx - pad_x
    words = tagline.split()
    line = ""
    lines = []
    for w in words:
        test = (line + " " + w).strip()
        if text_width(draw, test, f_md) > max_tagline_w:
            lines.append(line)
            line = w
        else:
            line = test
    if line:
        lines.append(line)
    for ln in lines[:2]:
        draw.text((rx, ry), ln, font=f_md, fill=FOREGROUND)
        ry += 38
    ry += 6

    # Meta chips: builder + category
    chip_y = ry
    builder = app.get("builder", "").upper()
    category = app.get("category", "").upper()
    chips_to_draw = []
    if builder:
        chips_to_draw.append((builder, TOXIC, BACKGROUND))
    if category:
        chips_to_draw.append((category, BACKGROUND, TOXIC))
    cx = rx
    for label, bg, fg in chips_to_draw:
        cw = text_width(draw, label, f_mono_md)
        draw.rounded_rectangle([cx, chip_y, cx + cw + 24, chip_y + 32],
                               radius=16, fill=bg, outline=TOXIC, width=2)
        draw.text((cx + 12, chip_y + 8), label, font=f_mono_md, fill=fg)
        cx += cw + 36

    # === Bottom bar: progress meter + URL ===
    bar_y = H - 142
    bar_x = pad_x
    bar_w = W - 2 * pad_x

    # Progress label
    completed = state.get("completed", 0)
    total = state.get("total", 30)
    pct = round(completed / total * 100) if total else 0

    progress_label = f"CAMPAIGN PROGRESS · {completed:02d}/{total} · {pct}%"
    draw.text((bar_x, bar_y), progress_label, font=f_mono_lg, fill=TOXIC)

    # Progress bar
    bar_h = 14
    track_y = bar_y + 36
    draw.rounded_rectangle([bar_x, track_y, bar_x + bar_w, track_y + bar_h],
                           radius=7, fill=SURFACE_2, outline=(*TOXIC, 80), width=1)
    fill_w = int(bar_w * completed / total) if total else 0
    if fill_w > 0:
        # Gradient fill simulated with multiple colored bands
        for i in range(fill_w):
            t = i / max(fill_w, 1)
            # Toxic green → yellow-ish → red, mimicking the gradient-burn
            if t < 0.5:
                r = int(64 + (255 - 64) * (t * 2) * 0.5)
                g = int(255 * (1 - t * 0.2))
                b = int(47 - 47 * t)
            else:
                r = 255
                g = int(255 - (255 - 0) * ((t - 0.5) * 2) * 0.6)
                b = 0
            draw.line([(bar_x + i, track_y + 1), (bar_x + i, track_y + bar_h - 1)],
                      fill=(r, g, b))

    # Repo URL
    if app.get("repo_url"):
        url = app["repo_url"].replace("https://", "")
        draw.text((bar_x, track_y + bar_h + 18), url, font=f_mono_sm, fill=MUTED)

    # Topics row at the very bottom
    if app.get("topics"):
        topic_y = H - 56
        topic_x = bar_x
        for t in app["topics"][:6]:
            label = f"#{t}"
            tw = text_width(draw, label, f_mono_sm)
            draw.rounded_rectangle([topic_x, topic_y, topic_x + tw + 18, topic_y + 26],
                                   radius=4, outline=(*TOXIC, 60), width=1, fill=(*TOXIC, 14))
            draw.text((topic_x + 9, topic_y + 6), label, font=f_mono_sm, fill=(*TOXIC, 220))
            topic_x += tw + 28
            if topic_x > W - pad_x - 100:
                break

    # Save (convert to RGB for PNG without alpha)
    final = Image.new("RGB", img.size, color=BACKGROUND)
    final.paste(img.convert("RGB"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    final.save(output_path, "PNG", optimize=True)
    return output_path


def main():
    p = argparse.ArgumentParser(description="Generate a Spectre share-card PNG for a day.")
    p.add_argument("day", type=int, help="Day number (1-30)")
    p.add_argument("--output", help="Output path (default: tracker/share-cards/day-XX-name.png)")
    p.add_argument("--no-download-fonts", action="store_true",
                   help="Skip font auto-download (use system fonts)")
    args = p.parse_args()

    if not args.no_download_fonts:
        ensure_fonts()

    if not STATE_PATH.exists():
        sys.exit(f"ERROR: state file missing. Run fetch-state.py first.")
    state = json.load(open(STATE_PATH, encoding="utf-8"))
    app = next((a for a in state["apps"] if a["day"] == args.day), None)
    if not app:
        sys.exit(f"ERROR: day {args.day} not found in state.")

    if args.output:
        out = Path(args.output)
    else:
        slug = app["name"].lower().replace(" ", "-")
        out = OUT_DIR / f"day-{args.day:02d}-{slug}.png"

    print(f"Rendering share card for Day {args.day:02d}: {app['name']}...")
    render_card(state, app, out)
    print(f"  → {out}")
    print(f"  size: {out.stat().st_size:,} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
,} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
ate, app, out)
    print(f"  → {out}")
    print(f"  size: {out.stat().st_size:,} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
