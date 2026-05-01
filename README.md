<div align="center">

```
  ██████  ██████  ███████  ██████ ████████ ██████  ███████ 
  ██     ██    ██ ██      ██         ██    ██   ██ ██      
  ███████ ██████  █████   ██         ██    ██████  █████   
       ██ ██      ██      ██         ██    ██   ██ ██      
  ██████  ██      ███████  ██████    ██    ██   ██ ███████ 
```

# 30 APPS IN 30 DAYS

**One complete, production-grade PWA. Every single day. For 30 days.**

[![Campaign](https://img.shields.io/badge/STATUS-IN%20PROGRESS-40FF2F?style=for-the-badge&labelColor=020704&color=40FF2F)](https://github.com/wretcher207/30-apps-in-30-days)
[![Design System](https://img.shields.io/badge/DESIGN-SPECTRE%20CODEX%20v2-40FF2F?style=for-the-badge&labelColor=020704)](./SPECTRE-DESIGN-SYSTEM.md)
[![Builder](https://img.shields.io/badge/PRIMARY%20BUILDER-LOVABLE-40FF2F?style=for-the-badge&labelColor=020704)](https://lovable.dev)

</div>

---

## WHAT IS THIS

A 30-day public build challenge. One fully functional, visually polished web app ships every day — no exceptions. Every app shares the same design DNA, so Day 30 looks like it belongs next to Day 1.

This repo is the **war room**: the design system, the app roster, the one-shot prompts, the campaign tracker, and all the tooling behind the build.

**Follow along:** watch the commits, clone the design system, steal the prompts. Everything is open.

---

## THE SPECTRE CODEX

Every app is built on **Spectre Codex v2** — a production-accurate design system with a dead-of-night aesthetic. Electric green glows. JetBrains Mono chrome. Space Grotesk numerics. Scanline overlays. OKLCH color space.

```
Background:  oklch(0.12 0.015 160)  →  #020704  (the void)
Primary:     oklch(0.88 0.28 142)   →  #40FF2F  (toxic green)
Danger:      oklch(0.65 0.28 25)    →  #FF0022  (blood red)
Type:        Space Grotesk + JetBrains Mono
```

The triple-glow stack on hero numerics (`animate-pulse-glow + animate-flicker + text-glow`) is non-negotiable. It's what makes the numbers feel alive.

→ **[Full Design System Export](./SPECTRE-DESIGN-SYSTEM.md)** — paste into any AI builder and go  
→ **[One-Shot Prompt Templates](./PROMPT-TEMPLATES.md)** — fill-in-the-blank for all 5 app categories  
→ **[Interactive Codex](./spectre-codex-v2.html)** — open in browser for the full visual reference

---

## THE 30 APPS

| Day | App | Category | Tagline |
|-----|-----|----------|---------|
| 01 | **Ghostly** | Utility | Subscription burn tracker — the genesis |
| 02 | **Phantom** | Utility | The habits that haunt you |
| 03 | **Vespers** | Utility | Sleep tracker for the unrested |
| 04 | **Hollow** | Utility | Calorie & macro void tracker |
| 05 | **Wraith** | Utility | Workout logger for the shadow self |
| 06 | **Vapor** | Utility | Mood tracker for misty minds |
| 07 | **Witching** | Utility | Cycle tracker by moon phase |
| 08 | **Liminal** | Utility | Pomodoro for the threshold-walker |
| 09 | **Crypt** | Utility | Notes sealed in the dark |
| 10 | **Banshee** | Utility | Reminders that scream |
| 11 | **Hex** | Utility | Password vault under a curse |
| 12 | **Vigil** | Utility | Birthdays & anniversaries — kept watch |
| 13 | **Threshold** | Utility | Goal tracker — the doorway counts |
| 14 | **Trace** | Utility | Travel trail — every footstep recorded |
| 15 | **Reaper** | Utility | Debt payoff — collecting souls |
| 16 | **Ouija** | Game | Decision oracle — let the spirits choose |
| 17 | **Glyph** | Game | Daily rune puzzle — decode the symbol |
| 18 | **Possessed** | Game | Idle haunted house — your spirits work for you |
| 19 | **Catacomb** | Game | Text adventure dungeon crawler |
| 20 | **Vestige** | Game | Memory match — pair the apparitions |
| 21 | **Séance** | Social | Anonymous group chat — gather the circle |
| 22 | **Whisper** | Social | Anonymous confessions feed |
| 23 | **Echo** | Social | Voice notes social — speak into the void |
| 24 | **Apparition** | Social | Photo journal — fleeting visions |
| 25 | **Arcana** | AI | AI tarot reader — the cards know |
| 26 | **Augur** | AI | AI horoscope — read the omens daily |
| 27 | **Haunting** | AI | AI ghost story generator |
| 28 | **Medium** | AI | AI dream interpreter — channel the night |
| 29 | **Geist** | Weird | Fake EMF ghost detector |
| 30 | **Requiem** | Weird | Tombstone & epitaph generator |

---

## REPO STRUCTURE

```
30-apps-in-30-days/
│
├── README.md                          ← you are here
├── 30-APPS-WIKI.md                    ← full campaign wiki & obsidian import
├── spectre-codex-v2.html              ← interactive design system explorer
│
├── SPECTRE-DESIGN-SYSTEM.md          ← complete design system for AI builders
├── PROMPT-TEMPLATES.md               ← one-shot prompt templates (all 5 categories)
├── MORTIS-GROOVE-GENERATOR-PROMPT.md ← bonus: MIDI drum app prompt
│
└── tracker/                           ← campaign engine
    ├── codex-apps.json                ← all 30 app specs
    ├── tracker-state.json             ← live campaign state
    ├── landing/                       ← auto-deployed campaign tracker site
    │   ├── index.html                 ← main tracker page
    │   └── day-NN-appname.html        ← per-app landing pages (all 30)
    ├── share-cards/                   ← social media cards (PNG)
    └── *.py                           ← build scripts
```

---

## USING THE DESIGN SYSTEM

Want to build something with this aesthetic? It's three steps:

**1. Grab the DNA**
Copy the full `globals.css` block from [`SPECTRE-DESIGN-SYSTEM.md`](./SPECTRE-DESIGN-SYSTEM.md) into your project's CSS file.

**2. Load the fonts**
```html
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
```

**3. Follow the rules**
- Space Grotesk → content, display, hero numbers
- JetBrains Mono → all UI chrome (labels, buttons, badges)
- Hero numbers MUST have `animate-pulse-glow animate-flicker text-glow` — all three
- Ghost icon = brand. Skull icon = destructive. No exceptions.
- OKLCH colors only. Hex is fallback.

For AI builders: paste the entire DNA block at the top of your prompt. The [`PROMPT-TEMPLATES.md`](./PROMPT-TEMPLATES.md) has fill-in-the-blank structures for every app type.

---

## STACK

```
React 19 + Vite
Tailwind CSS v4 (CSS-first @theme — no tailwind.config.js)
shadcn/ui (style: new-york)
lucide-react (only — no other icon library)
tw-animate-css
```

Primary builder: **Lovable** (100% design fidelity)  
Secondary: Bolt, Replit, v0

---

## WHO

**David Russell** — [Dead Pixel Design](https://deadpixeldesign.com)  
Building in public. Shipping daily. Maine.

---

<div align="center">

```
Spectre Codex v2 · Build daily. Ship nightly. Stay consistent.
```

</div>
