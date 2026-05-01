# SPECTRE CODEX v2 — Complete Design System Export
> Production-accurate. Reverse-engineered from source. For use with any AI builder (Claude, Lovable, Bolt, v0, Replit).
> Paste the globals.css block first. Everything else follows from it.

---

## 1. TECH STACK (LOCKED — do not substitute)

```
React 19 + Vite
Tailwind CSS v4 — CSS-first @theme (NO tailwind.config.js)
shadcn/ui — style: "new-york"
lucide-react icons (only — no other icon library)
tw-animate-css plugin
class-variance-authority + tailwind-merge + clsx (cn() utility)
```

---

## 2. FONTS — load via Google Fonts `<link>` tags

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
```

**Rules:**
- `Space Grotesk` — ALL display text, hero numerics, content titles, body
- `JetBrains Mono` — ALL UI chrome: labels, buttons, nav, badge text, monospace numbers
- **NO Anton. NO Geist. NO Inter. NO other fonts.**

---

## 3. globals.css — PASTE THIS IN ITS ENTIRETY

```css
@import "tailwindcss" source(none);
@source "../src";
@import "tw-animate-css";

@custom-variant dark (&:is(.dark *));

@theme inline {
  --radius-sm: calc(var(--radius) - 4px);
  --radius-md: calc(var(--radius) - 2px);
  --radius-lg: var(--radius);
  --radius-xl: calc(var(--radius) + 4px);
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --color-card: var(--card);
  --color-card-foreground: var(--card-foreground);
  --color-popover: var(--popover);
  --color-popover-foreground: var(--popover-foreground);
  --color-primary: var(--primary);
  --color-primary-foreground: var(--primary-foreground);
  --color-secondary: var(--secondary);
  --color-secondary-foreground: var(--secondary-foreground);
  --color-muted: var(--muted);
  --color-muted-foreground: var(--muted-foreground);
  --color-accent: var(--accent);
  --color-accent-foreground: var(--accent-foreground);
  --color-destructive: var(--destructive);
  --color-destructive-foreground: var(--destructive-foreground);
  --color-border: var(--border);
  --color-input: var(--input);
  --color-ring: var(--ring);
  --color-toxic: var(--toxic);
  --color-toxic-foreground: var(--toxic-foreground);
  --color-toxic-glow: var(--toxic-glow);
  --color-danger: var(--danger);
  --color-warning: var(--warning);
  --color-surface: var(--surface);
  --color-surface-elevated: var(--surface-elevated);
  --font-display: "Space Grotesk", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
}

:root,
.dark {
  --radius: 0.75rem;

  /* ── BACKGROUNDS ───────────────────────────────────────────── */
  --background:        oklch(0.12 0.015 160);   /* #020704  deepest void */
  --foreground:        oklch(0.96 0.02 145);    /* #EAF6EA  near-white green tint */
  --surface:           oklch(0.16 0.02 160);    /* #06100A  cards / sheets */
  --surface-elevated:  oklch(0.20 0.025 160);   /* #0B1A12  modals / popovers */

  /* ── CARD / POPOVER (mirrors surface) ──────────────────────── */
  --card:              oklch(0.16 0.02 160);
  --card-foreground:   oklch(0.96 0.02 145);
  --popover:           oklch(0.16 0.02 160);
  --popover-foreground:oklch(0.96 0.02 145);

  /* ── BRAND / PRIMARY = TOXIC GREEN ─────────────────────────── */
  --toxic:             oklch(0.88 0.28 142);    /* #40FF2F  the signature color */
  --toxic-foreground:  oklch(0.10 0.02 160);    /* #000502  text ON toxic bg */
  --toxic-glow:        oklch(0.92 0.30 140);    /* #54FF00  hover/glow variant */
  --primary:           oklch(0.88 0.28 142);    /* alias for shadcn compat */
  --primary-foreground:oklch(0.10 0.02 160);

  /* ── SECONDARY / MUTED ─────────────────────────────────────── */
  --secondary:         oklch(0.22 0.03 160);    /* #0D1F16 */
  --secondary-foreground: oklch(0.96 0.02 145);
  --muted:             oklch(0.20 0.02 160);    /* #0E1913 */
  --muted-foreground:  oklch(0.65 0.04 150);    /* #7E9682  subdued text */
  --accent:            oklch(0.30 0.08 145);    /* #0D3811 */
  --accent-foreground: oklch(0.96 0.02 145);

  /* ── SEMANTIC ───────────────────────────────────────────────── */
  --destructive:       oklch(0.65 0.28 25);     /* #FF0022  danger red */
  --destructive-foreground: oklch(0.98 0 0);
  --danger:            oklch(0.65 0.28 25);     /* alias */
  --warning:           oklch(0.82 0.22 75);     /* #FFA900  amber */

  /* ── BORDERS / INPUTS ──────────────────────────────────────── */
  --border:            oklch(0.28 0.04 150 / 60%);
  --input:             oklch(0.22 0.03 160);
  --ring:              oklch(0.88 0.28 142);

  /* ── GRADIENTS ─────────────────────────────────────────────── */
  --gradient-toxic: linear-gradient(135deg, oklch(0.88 0.28 142), oklch(0.78 0.25 160));
  --gradient-burn:  linear-gradient(90deg, oklch(0.88 0.28 142) 0%, oklch(0.85 0.22 95) 50%, oklch(0.65 0.28 25) 100%);
  --gradient-bg:    radial-gradient(ellipse at top, oklch(0.18 0.05 150 / 80%), transparent 60%),
                    radial-gradient(ellipse at bottom, oklch(0.15 0.04 160 / 60%), transparent 70%);

  /* ── SHADOWS / GLOWS ───────────────────────────────────────── */
  --shadow-toxic:    0 0 40px -8px oklch(0.88 0.28 142 / 60%), 0 0 80px -20px oklch(0.88 0.28 142 / 40%);
  --shadow-toxic-sm: 0 0 20px -4px oklch(0.88 0.28 142 / 50%);
  --shadow-danger:   0 0 30px -6px oklch(0.65 0.28 25 / 60%);
}

@layer base {
  * { border-color: var(--color-border); }
  html { color-scheme: dark; }
  body {
    background-color: var(--color-background);
    color: var(--color-foreground);
    background-image: var(--gradient-bg);
    background-attachment: fixed;
    font-family: var(--font-display);
    -webkit-font-smoothing: antialiased;
  }
  /* Global scanline overlay — mandatory atmosphere effect */
  body::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    background: repeating-linear-gradient(
      0deg,
      transparent 0,
      transparent 3px,
      oklch(0.88 0.28 142 / 2%) 3px,
      oklch(0.88 0.28 142 / 2%) 4px
    );
    z-index: 100;
    mix-blend-mode: overlay;
  }
}

@layer utilities {
  /* Text glows */
  .text-glow {
    text-shadow:
      0 0 10px oklch(0.88 0.28 142 / 80%),
      0 0 30px oklch(0.88 0.28 142 / 50%),
      0 0 60px oklch(0.88 0.28 142 / 30%);
  }
  .text-glow-sm {
    text-shadow:
      0 0 8px oklch(0.88 0.28 142 / 70%),
      0 0 16px oklch(0.88 0.28 142 / 40%);
  }
  .text-glow-danger {
    text-shadow:
      0 0 10px oklch(0.65 0.28 25 / 80%),
      0 0 30px oklch(0.65 0.28 25 / 50%);
  }

  /* Box glow */
  .border-glow { box-shadow: var(--shadow-toxic-sm); }

  /* Grid background texture */
  .bg-grid {
    background-image:
      linear-gradient(oklch(0.88 0.28 142 / 6%) 1px, transparent 1px),
      linear-gradient(90deg, oklch(0.88 0.28 142 / 6%) 1px, transparent 1px);
    background-size: 32px 32px;
  }

  /* Font shortcuts */
  .font-mono    { font-family: var(--font-mono); }
  .font-display { font-family: var(--font-display); }
}

/* ═══ KEYFRAME ANIMATIONS (all five required) ═══════════════════════ */

/* 1. Destruction — triggered on delete, 600ms then element removed */
@keyframes glitch {
  0%,100% { transform: translate(0); filter: hue-rotate(0deg); opacity: 1; }
  10%  { transform: translate(-4px,2px) skewX(8deg); filter: hue-rotate(90deg); clip-path: polygon(0 10%, 100% 10%, 100% 30%, 0 30%); }
  20%  { transform: translate(6px,-2px) skewX(-6deg); filter: hue-rotate(-60deg) saturate(2); clip-path: polygon(0 60%, 100% 60%, 100% 80%, 0 80%); }
  35%  { transform: translate(-2px,4px); filter: invert(1) hue-rotate(180deg); }
  50%  { transform: translate(8px,0) scale(1.05,0.9); filter: hue-rotate(120deg); opacity: 0.7; }
  70%  { transform: translate(-6px,-3px) skewY(4deg); filter: contrast(2); opacity: 0.4; }
  85%  { transform: translate(2px,8px) scale(0.8); opacity: 0.2; }
  100% { transform: translate(0) scale(0); opacity: 0; }
}
.animate-glitch-out { animation: glitch 0.6s steps(8, end) forwards; }

/* 2. Hero numerics — BREATHING glow (mandatory on all hero numbers) */
@keyframes pulse-glow {
  0%,100% {
    text-shadow: 0 0 10px oklch(0.88 0.28 142 / 80%), 0 0 30px oklch(0.88 0.28 142 / 50%), 0 0 60px oklch(0.88 0.28 142 / 30%);
  }
  50% {
    text-shadow: 0 0 20px oklch(0.92 0.30 140 / 100%), 0 0 50px oklch(0.92 0.30 140 / 70%), 0 0 100px oklch(0.92 0.30 140 / 50%);
  }
}
.animate-pulse-glow { animation: pulse-glow 3s ease-in-out infinite; }

/* 3. Ghost icon — hovering float */
@keyframes float {
  0%,100% { transform: translateY(0); }
  50%     { transform: translateY(-6px); }
}
.animate-float { animation: float 4s ease-in-out infinite; }

/* 4. Hero numerics — FLICKER (mandatory alongside pulse-glow) */
@keyframes flicker {
  0%,100% { opacity: 1; }
  50%     { opacity: 0.92; }
  52%     { opacity: 0.7; }
  54%     { opacity: 1; }
}
.animate-flicker { animation: flicker 6s infinite; }

/* 5. Burn meter sweep highlight */
@keyframes scan {
  0%   { transform: translateY(-100%); }
  100% { transform: translateY(100vh); }
}
.animate-scan { animation: scan 8s linear infinite; }
```

---

## 4. COLOR REFERENCE TABLE

| Token | OKLCH | Hex | Usage |
|---|---|---|---|
| `--background` | `oklch(0.12 0.015 160)` | `#020704` | Page background |
| `--foreground` | `oklch(0.96 0.02 145)` | `#EAF6EA` | Body text |
| `--surface` | `oklch(0.16 0.02 160)` | `#06100A` | Cards, sheets |
| `--surface-elevated` | `oklch(0.20 0.025 160)` | `#0B1A12` | Modals, popovers |
| `--toxic` | `oklch(0.88 0.28 142)` | `#40FF2F` | **Primary brand — the signature color** |
| `--toxic-foreground` | `oklch(0.10 0.02 160)` | `#000502` | Text ON toxic backgrounds |
| `--toxic-glow` | `oklch(0.92 0.30 140)` | `#54FF00` | Hover states, intensified glow |
| `--muted-foreground` | `oklch(0.65 0.04 150)` | `#7E9682` | Subdued / secondary text |
| `--danger` | `oklch(0.65 0.28 25)` | `#FF0022` | Destructive actions |
| `--warning` | `oklch(0.82 0.22 75)` | `#FFA900` | Alerts, caution |
| `--border` | `oklch(0.28 0.04 150 / 60%)` | — | Subtle borders |

**Color interaction rules:**
- Hover = increased chroma (element punches forward)
- Active = increased lightness + glow shadow
- Disabled = decreased chroma + reduced opacity (50–60%)
- Danger states: swap all green glows to `--danger` equivalents + `text-glow-danger`

---

## 5. TYPOGRAPHY RULES

| Role | Font | Size | Weight | Tracking | Use |
|---|---|---|---|---|---|
| Hero Numerics | Space Grotesk | `text-7xl` / `text-8xl` | `font-bold` | `tracking-tighter` | Stats, burn rates, big numbers |
| Display Titles | Space Grotesk | `text-lg` – `text-2xl` | `font-semibold` | `tracking-tight` | App names, card headers |
| Body / Content | Space Grotesk | `text-sm` – `text-base` | `font-normal` | default | Descriptions, paragraphs |
| UI Chrome | JetBrains Mono | `text-[10px]` – `text-xs` | `font-medium` | `tracking-[0.3em]` | Nav, labels, badges, buttons |
| Mono Numbers | JetBrains Mono | `text-sm` – `text-lg` | `font-normal` | `tracking-widest` | Prices, counts, IDs |

**Hard rules:**
- JetBrains Mono is ALWAYS `uppercase` when used as UI chrome
- Hero numerics MUST have `animate-pulse-glow animate-flicker text-glow` — all three classes, always
- Dollar/currency prefix: `text-3xl align-top text-toxic/70`
- Cents/decimal suffix: `font-mono text-2xl text-toxic/60`

---

## 6. THE 4 SIGNATURE COMPONENTS

### 6.1 — HERO CARD (the centerpiece number display)

```jsx
<section className="relative mb-8 overflow-hidden rounded-3xl border border-toxic/30 bg-surface/40 p-6 backdrop-blur-sm">
  {/* Grid texture */}
  <div className="bg-grid absolute inset-0 opacity-40 pointer-events-none" />
  {/* Glow orbs */}
  <div className="absolute -left-16 -top-16 size-56 rounded-full bg-toxic/20 blur-3xl pointer-events-none" />
  <div className="absolute -bottom-20 -right-10 size-48 rounded-full bg-toxic/15 blur-3xl pointer-events-none" />

  <div className="relative z-10">
    {/* Section label */}
    <div className="flex items-center gap-2 font-mono text-[10px] uppercase tracking-[0.3em] text-toxic/80">
      <Activity className="size-3" />
      CURRENT BURN
    </div>

    {/* HERO NUMBER — triple glow is non-negotiable */}
    <div className="mt-4 font-display text-7xl font-bold leading-none tracking-tighter text-toxic animate-pulse-glow animate-flicker text-glow">
      <span className="text-3xl align-top text-toxic/70">$</span>
      142
      <span className="font-mono text-2xl text-toxic/60 font-normal tracking-normal">.04</span>
    </div>

    {/* Meta row */}
    <div className="mt-4 flex items-center gap-3 font-mono text-[11px] uppercase tracking-widest text-muted-foreground">
      <span className="rounded-full bg-toxic/10 px-2 py-0.5 text-toxic">6 GHOSTS</span>
      <span>·</span>
      <span>$1,704 / YR</span>
    </div>

    {/* Burn Meter */}
    <BurnMeter pct={47} />
  </div>
</section>
```

---

### 6.2 — BURN METER (segmented gradient progress bar with sweep)

```jsx
function BurnMeter({ pct }: { pct: number }) {
  const isCritical = pct >= 75;
  return (
    <div className="mt-5">
      <div className="flex items-center justify-between font-mono text-xs uppercase tracking-widest mb-2">
        <span className="flex items-center gap-1.5 text-muted-foreground">
          <Flame className={`size-3 ${isCritical ? 'text-danger' : 'text-toxic'}`} />
          Burn Meter
        </span>
        <span className={`font-bold ${isCritical ? 'text-danger text-glow-danger' : 'text-toxic'}`}>
          {pct}%
        </span>
      </div>
      <div className="relative h-3 overflow-hidden rounded-full border border-toxic/20 bg-background/80">
        {/* Grid backing */}
        <div
          className="absolute inset-0 opacity-15"
          style={{ backgroundImage: 'repeating-linear-gradient(90deg, transparent 0 8px, var(--color-toxic) 8px 9px)' }}
        />
        {/* Colored fill */}
        <div
          className="relative h-full rounded-full transition-[width] duration-700"
          style={{
            width: `${pct}%`,
            background: isCritical
              ? 'var(--color-danger)'
              : 'var(--gradient-burn)',
            boxShadow: isCritical
              ? '0 0 16px var(--color-danger), inset 0 0 8px rgba(255,255,255,0.3)'
              : '0 0 16px var(--color-toxic), inset 0 0 8px rgba(255,255,255,0.3)',
          }}
        />
        {/* Sweep highlight */}
        <div
          className="pointer-events-none absolute inset-y-0 w-12 -skew-x-12 bg-gradient-to-r from-transparent via-white/30 to-transparent animate-scan"
        />
      </div>
    </div>
  );
}
```

---

### 6.3 — LIST ITEM / GHOST CARD (the killable row)

```jsx
function GhostCard({ name, amount, freq, active, onKill }) {
  const [dying, setDying] = useState(false);

  const handleKill = () => {
    setDying(true);
    setTimeout(onKill, 600); // matches glitch animation duration
  };

  return (
    <div className={`relative overflow-hidden rounded-xl border border-toxic/20 bg-surface/80 p-4 backdrop-blur-sm
                     transition-all hover:border-toxic/60 hover:shadow-[0_0_25px_-8px_var(--color-toxic)]
                     ${dying ? 'animate-glitch-out' : ''}`}>
      {/* Top scanline accent */}
      <div className="absolute left-0 right-0 top-0 h-px bg-gradient-to-r from-transparent via-toxic to-transparent opacity-60" />

      <div className="flex items-center gap-4">
        {/* Left chip */}
        <div className="relative size-12 shrink-0 rounded-lg bg-toxic/10 ring-1 ring-toxic/30 flex items-center justify-center">
          {/* Active ping dot */}
          {active && (
            <span className="absolute -right-1 -top-1 size-3">
              <span className="absolute inset-0 rounded-full bg-toxic/50 animate-ping" />
              <span className="absolute inset-0 rounded-full bg-toxic" />
            </span>
          )}
          <Ghost className="size-5 text-toxic animate-float text-glow-sm" />
        </div>

        {/* Content */}
        <div className="flex-1 min-w-0">
          <p className="font-display text-base font-semibold text-foreground tracking-tight truncate">{name}</p>
          <p className="font-mono text-xs text-muted-foreground uppercase tracking-widest mt-0.5">
            ${amount} / {freq}
          </p>
        </div>

        {/* Kill button — Skull = destructive ONLY */}
        <button
          onClick={handleKill}
          className="size-10 rounded-lg border border-danger/30 bg-danger/5 text-danger flex items-center justify-center
                     transition-all hover:border-danger hover:bg-danger/20 hover:shadow-[0_0_20px_-4px_var(--color-danger)]"
        >
          <Skull className="size-4" />
        </button>
      </div>
    </div>
  );
}
```

---

### 6.4 — PRIMARY CTA BUTTON (the giant pill)

```jsx
<button className="h-14 w-full rounded-xl bg-toxic font-mono text-base font-bold uppercase tracking-widest
                   text-toxic-foreground shadow-[0_0_30px_-4px_var(--color-toxic)] transition-all
                   hover:bg-toxic-glow hover:scale-[1.02] hover:shadow-[0_0_50px_-4px_var(--color-toxic-glow)]
                   flex items-center justify-center gap-2 group">
  <Plus className="size-5 transition-transform group-hover:rotate-90" />
  SUMMON GHOST
</button>
```

---

## 7. HEADER PATTERN

```jsx
<header className="flex items-center justify-between gap-3 mb-8">
  {/* Brand */}
  <div className="flex items-center gap-2">
    <div className="size-9 rounded-lg border border-toxic/40 bg-toxic/10 flex items-center justify-center">
      <Ghost className="size-5 text-toxic text-glow-sm" />
    </div>
    <div>
      <p className="font-display text-sm font-bold tracking-tight text-foreground">AppName</p>
      <p className="font-mono text-[10px] uppercase tracking-[0.3em] text-toxic">TAGLINE</p>
    </div>
  </div>

  {/* Live pill */}
  <div className="flex items-center gap-1.5 rounded-full border border-toxic/30 bg-surface/60
                  px-2.5 py-1 backdrop-blur-sm font-mono text-[10px] uppercase tracking-widest text-muted-foreground">
    <Radio className="size-3 text-toxic animate-pulse" />
    Live
  </div>
</header>
```

---

## 8. SECTION HEADER PATTERN

```jsx
<div className="flex items-center justify-between mb-3 font-mono text-[10px] uppercase tracking-[0.3em]">
  <span className="text-muted-foreground">Active Ghosts</span>
  <span className="text-toxic">[06]</span>  {/* zero-padded in brackets */}
</div>
```

---

## 9. MOBILE LAYOUT WRAPPER (mandatory)

```jsx
<main className="relative mx-auto flex min-h-screen w-full max-w-md flex-col px-5 pb-32 pt-8">
  {/* content */}
</main>
```

**Rules:**
- Always `max-w-md` — this is a mobile PWA first
- Always `pb-32` — safe area for bottom actions
- Always `px-5 pt-8`

---

## 10. PWA MANIFEST

```json
{
  "display": "standalone",
  "theme_color": "#020704",
  "background_color": "#020704",
  "color_scheme": "dark"
}
```

---

## 11. ICON SYSTEM (NON-NEGOTIABLE)

| Icon | Usage | Rule |
|---|---|---|
| `Ghost` | Brand mark, list items | **ALWAYS the brand icon. Never swap.** |
| `Skull` | Destructive actions ONLY | **ONLY for delete/kill/banish. Nothing else.** |
| `Activity` | Data / metric labels | Pulse-line graphs, stats |
| `Flame` | Burn / consumption | Burn meters, spend trackers |
| `Radio` | "Live" indicator | Header live pill |
| `Zap` | Active / derived stats | Computed values |
| `TrendingDown` | Negative trend | Warning cards |
| `Sparkles` | Insight / highlight | LifeLeak-style callout cards |
| `Plus` | Add / create | Rotates 90° on hover |

**Source:** `lucide-react` exclusively. No other icon library. No custom SVGs.

---

## 12. COPY / VOICE SYSTEM

Every app speaks in the "Spectre" vocabulary. Do not use generic UI copy.

| Generic | Spectre Translation |
|---|---|
| "Add Item" | "Summon [Thing]" / "+ ADD GHOST" |
| "Active Items" | "Active [theme noun]" — Ghosts, Haunts, Vigils, Wails, Sigils |
| "Progress Bar" | "[Theme] Meter" — Burn / Haunt / Void / Rest / Power / Curse Strength |
| "Delete" | "Banish" / "Kill" / "Break Curse" / "Exorcise" |
| "Settings" | "The Lair" / "The Crypt" |
| "Profile" | "Your Spectre" |
| "Submit" | "Bind [Thing]" |
| "Dashboard" | "The Void" |
| "Stats" | "Readings" / "Omens" |

**Footer signature format:** `AppName v1.NNN // tagline` (e.g. "Ghostly v1.039 // Hunt your ghosts")

**Pluralization:** always conditional — "1 ghost, 2 ghosts" (not "1 ghosts")

---

## 13. ANIMATION STACKING RULES

Hero numerics MUST have **all three** of these classes simultaneously:
```
animate-pulse-glow   ← breathing glow (3s ease-in-out infinite)
animate-flicker      ← subtle opacity flicker (6s infinite)
text-glow            ← persistent colored shadow layer
```

Missing even one = generic. All three = "alive."

Ghost icons in list items: `animate-float text-glow-sm`

Deletion: `animate-glitch-out` triggered on click, element removed after 600ms

---

## 14. INTERACTIVE STATE SYSTEM

```
Default:  border-toxic/20  bg-surface/80
Hover:    border-toxic/60  shadow-[0_0_25px_-8px_var(--color-toxic)]
Active:   border-toxic     bg-toxic/10   shadow-[var(--shadow-toxic-sm)]
Disabled: opacity-50       cursor-not-allowed  (no hover effects)

Danger default:  border-danger/30  bg-danger/5   text-danger
Danger hover:    border-danger     bg-danger/20  shadow-[0_0_20px_-4px_var(--color-danger)]
```

---

## 15. DESIGN PRINCIPLES (what makes this system work)

1. **OKLCH first.** Hex is fallback only. OKLCH gives the "alive" electric quality. If your builder doesn't render OKLCH, the design will look flat.

2. **Triple-glow is the heartbeat.** The `animate-pulse-glow + animate-flicker + text-glow` stack is what makes numbers feel live. It's the visual signature of the campaign.

3. **Backdrop blur is the atmosphere.** All cards use `backdrop-blur-sm` + semi-transparent backgrounds. This creates depth.

4. **Scanlines are mandatory.** The `body::before` scanline overlay and the top-of-card gradient line (`h-px bg-gradient-to-r`) are what make it feel like a CRT/terminal.

5. **Ghost = brand. Skull = death. No exceptions.** These two icons are load-bearing. Swapping them breaks the visual language.

6. **Pre-populate with realistic data.** AI builders generate dead-looking empty apps. Always seed 5–10 realistic data points in your prompt.

7. **Day 1 (Ghostly) is the reference.** Every app should feel like it belongs next to Ghostly. If a new app looks different, iterate before publishing.

---

## 16. QUICK-START CHECKLIST FOR ANY NEW APP

```
[ ] Google Fonts <link> tags added (Space Grotesk + JetBrains Mono)
[ ] globals.css block pasted in full
[ ] max-w-md layout wrapper applied
[ ] Header pattern used (Ghost chip + brand text + Live pill)
[ ] Hero card with triple-glow numerics present
[ ] Burn Meter component included
[ ] List items use GhostCard pattern
[ ] CTA button matches spec
[ ] All icons from lucide-react only
[ ] Copy translated to Spectre vocabulary
[ ] Realistic sample data seeded in prompt
[ ] OKLCH loading (not hex fallback) — verify in dev tools
[ ] PWA manifest set (standalone, dark, #020704)
[ ] Mobile responsive (max-w-md tested)
[ ] Footer signature present (AppName vX.NNN // tagline)
```

---

*Spectre Codex v2 · Dead Pixel Design · Build daily. Ship nightly. Stay consistent.*
