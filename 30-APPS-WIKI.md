# 30 Apps in 30 Days - Complete Project Wiki

**Status:** Campaign in Progress  
**Total Apps:** 30  
**Campaign Period:** April 2026  
**Project Lead:** David Russell / Dead Pixel Design  

---

## 📋 Project Overview

**30 Apps in 30 Days** is a social media campaign documenting the creation of 30 fully-functional web applications in one month. Each app is built with production-grade design consistency using the **Spectre Codex v2** design system—a reverse-engineered, production-accurate design language.

### Campaign Philosophy
- One complete, polished app launched every day for 30 days
- Strict visual and technical consistency across all apps
- Design system acts as the "glue" that makes 30 diverse apps feel cohesive
- Demonstrate rapid, professional-grade application development
- Leverage multiple AI builders while maintaining design fidelity

### Success Criteria
- All 30 apps launched on schedule
- 100% adherence to Spectre Codex v2 design system
- Each app fully functional and production-ready
- Visual consistency maintained across all apps
- No generic AI design patterns allowed

---

## 🎨 Design System: Spectre Codex v2

The **Spectre Codex v2** is the design DNA that binds all 30 apps together. Every pixel, color, animation, and interaction must follow this system strictly. No deviations.

### Color System (OKLCH)

**OKLCH** (Oklab Chroma Hue) is the primary color format—it provides a "psychologically uniform" color space that looks alive and vibrant.

**Core Palette:**
- **Toxic/Neon** (Primary brand): `oklch(70% 0.23 150)` — electric, energetic accent color
- **Surface Dark**: `oklch(18% 0.02 250)` — deep, dark background
- **Surface Mid**: `oklch(25% 0.01 250)` — elevated surface layer
- **Danger/Destructive**: Swaps to `var(--danger)` + `text-glow-danger`

**Color System Rules:**
1. OKLCH values always come first in code (live look)
2. Hex equivalents provided as fallback (older builders)
3. Interactive states use OKLCH with chroma/lightness adjustments
4. Hover = increased chroma (punches forward)
5. Active = increased lightness + glow effect
6. Disabled = decreased chroma + reduced opacity

### Typography Stack

**Golden Rule:** Space Grotesk for content/display, JetBrains Mono for UI chrome.

| Role | Font | Size | Weight | Tracking | Example |
|------|------|------|--------|----------|---------|
| **Hero Numerics** | Space Grotesk | 7xl/8xl | bold | -tighter | Daily stats, burn rate display |
| **UI Chrome/Labels** | JetBrains Mono | 10px | regular | [0.3em] | Navigation, buttons, system text |
| **Content Labels** | Space Grotesk | semibold | semibold | -0.01em | Subscription names, item titles |

### Animation System (Triple-Glow Mandatory)

Hero numerics MUST have all three animations stacked. Remove one = looks generic.

1. **animate-pulse-glow** — Breathing glow that pulses in and out
2. **animate-flicker** — Subtle flicker (1-2% opacity variation)
3. **text-glow** — Persistent colored glow layer beneath text

All three together = the "alive" look that defines this system.

### Icon System (Non-Negotiable)

**Lucide Icons Only.** Period.

- **Ghost Icon** = Brand identity (do NOT swap for anything else)
- **Skull Icon** = Destructive/danger actions exclusively
- All other icons sourced from Lucide library
- No creative icon substitutions allowed
- No remixing or custom variations

### Framework & CSS

**Tech Stack Locked:**
- **CSS Framework:** Tailwind CSS v4
- **Approach:** CSS-first with `@theme` block (not tailwind.config.js)
- **Color Priority:** OKLCH → Hex fallback
- **Build System:** Vite or Next.js (builder-dependent)

**Setup Instructions:**
1. Copy Master DNA block from `spectre-codex-v2.html`
2. Paste entire block into `globals.css`
3. NO additional tailwind.config.js needed
4. OKLCH colors load directly; hex available as fallback

### Core Components (Reusable, Production-Grade)

All 4 components available verbatim from Master DNA block:

1. **Burn Meter** — Subscription burn rate display with glow
2. **Hero Numeric Display** — Triple-glow number showcase
3. **Stat Card** — Standardized data presentation card
4. **Action Button** — State-aware button with glow variants

---

## 🏗️ Technical Stack & Builders

### Recommended Builders (Ranked by Fidelity)

#### 1. **Lovable** ⭐ Gold Standard
- **Fidelity:** 100% match to design system
- **Best For:** Any app type; primary builder choice
- **Why:** Original prototype built in Lovable; muscle memory transfers perfectly
- **Tailwind v4 Support:** Full CSS-first `@theme` support
- **Setup:** Paste Master DNA → globals.css → ship

#### 2. **Replit**
- **Fidelity:** 90-95% match
- **Best For:** AI apps, experimental features
- **Tailwind Support:** Full v4 support
- **Notes:** Used for Days 25-28 (AI category)

#### 3. **Bolt**
- **Fidelity:** 85-90% match
- **Best For:** Games, interactive apps
- **Tailwind Support:** v4 with minor workarounds
- **Notes:** Used for game apps (Days 16-20, 29-30)

#### 4. **v0**
- **Fidelity:** 80-85% match
- **Best For:** Utility apps needing rapid iteration
- **Tailwind Support:** v4 compatible
- **Notes:** Fallback/experimental builder

### Development Workflow

#### Pre-Build Checklist
- [ ] Read design codex entirely
- [ ] Master DNA block copied to clipboard
- [ ] Sample data prepared for the app
- [ ] Builder environment set up
- [ ] Day 1 reference screenshots available
- [ ] App feature list finalized

#### During Build
- [ ] Paste Master DNA into globals.css immediately
- [ ] Pre-populate with realistic sample data (critical!)
- [ ] Build → screenshot frequently (every 5-10 minutes)
- [ ] Compare against Day 1 continuously
- [ ] Correct drifts immediately (don't let them compound)
- [ ] Verify triple-glow on all hero numerics
- [ ] Confirm Lucide icons (ghost/skull/others)
- [ ] Check OKLCH colors loaded (not hex fallback)

#### Post-Build Verification
- [ ] Take final screenshot
- [ ] Full visual diff against Day 1
- [ ] Check mobile responsiveness
- [ ] Test all interactive states
- [ ] Verify animations play smoothly
- [ ] Confirm no loading/error states show generic patterns
- [ ] Deploy and test live URL
- [ ] Take final production screenshot
- [ ] Archive screenshots for social media

#### One-Shot Survival Tips

1. **Pre-populate with sample data**
   - AI builders output lifeless, empty apps
   - Always seed data in the prompt
   - Include 5-10 realistic examples in every request
   - Transforms perceived quality by 10x

2. **Build → Screenshot → Diff Cycle**
   - Build the feature/section
   - Take immediate screenshot
   - Diff against Day 1 side-by-side
   - Correct any drifts before moving on
   - Prevents compounding errors
   - If Day N drifts → campaign loses coherence

3. **Typography Verification**
   - Hero numerics: Space Grotesk 7xl/8xl bold
   - Labels: JetBrains Mono 10px uppercase
   - Content: Space Grotesk semibold
   - No other fonts allowed

4. **Animation Stacking**
   - All 3 animations required on hero numerics
   - Missing even one = looks generic
   - Verify in dev tools: `animate-pulse-glow animate-flicker text-glow`

5. **Diff Against Day 1**
   - Use Day 1 (Ghostly) as visual reference
   - Same colors, same fonts, same animations
   - If Day N looks different → iterate
   - Campaign's hook = visual consistency

---

## 📱 The 30 Apps (Complete Inventory)

### UTILITY (15 apps)
Purpose-built tools for productivity, tracking, and data management.

| Day | App Name | Builder | Tagline | Purpose |
|-----|----------|---------|---------|---------|
| 01 | **Ghostly** | Lovable | Subscription burn tracker — the genesis | Track SaaS spend & burn rate |
| 02 | **Phantom** | Lovable | The habits that haunt you | Habit tracking & monitoring |
| 03 | **Vespers** | Lovable | Sleep tracker for the unrested | Sleep quality & duration tracking |
| 04 | **Hollow** | Lovable | Calorie & macro void tracker | Nutrition & macro tracking |
| 05 | **Wraith** | Lovable | Workout logger for the shadow self | Exercise logging & analytics |
| 06 | **Vapor** | v0 | Mood tracker for misty minds | Daily mood & emotion tracking |
| 07 | **Witching** | v0 | Cycle tracker by moon phase | Period/cycle tracking by lunar calendar |
| 08 | **Liminal** | Bolt | Pomodoro for the threshold-walker | Pomodoro timer with tracking |
| 09 | **Crypt** | Lovable | Notes sealed in the dark | Encrypted notes/journaling |
| 10 | **Banshee** | Bolt | Reminders that scream | Alarm/reminder app with notifications |
| 11 | **Hex** | Lovable | Password vault under a curse | Password manager & secure storage |
| 12 | **Vigil** | v0 | Birthdays & anniversaries — kept watch | Birthday/anniversary reminder tracker |
| 13 | **Threshold** | v0 | Goal tracker — the doorway counts | Goal setting & progress tracking |
| 14 | **Trace** | v0 | Travel trail — every footstep recorded | Travel log & trip planning |
| 15 | **Reaper** | Lovable | Debt payoff — collecting souls | Debt payoff calculator & tracker |

### GAMES (5 apps)
Interactive games and game-like experiences.

| Day | App Name | Builder | Tagline | Game Type |
|-----|----------|---------|---------|-----------|
| 16 | **Ouija** | Bolt | Decision oracle — let the spirits choose | Decision-making oracle/game |
| 17 | **Glyph** | Bolt | Daily rune puzzle — decode the symbol | Rune puzzle/word game |
| 18 | **Possessed** | Bolt | Idle haunted house — your spirits work for you | Idle/incremental game |
| 19 | **Catacomb** | Replit | Text adventure dungeon crawler | Text-based adventure game |
| 20 | **Vestige** | v0 | Memory match — pair the apparitions | Memory/matching card game |

### AI (4 apps)
AI-powered applications leveraging machine learning & language models.

| Day | App Name | Builder | Tagline | AI Feature |
|-----|----------|---------|---------|-----------|
| 25 | **Arcana** | Replit | AI tarot reader — the cards know | AI-generated tarot readings |
| 26 | **Augur** | Replit | AI horoscope — read the omens daily | AI-generated daily horoscopes |
| 27 | **Haunting** | Replit | AI ghost story generator — write your own dread | AI story/content generation |
| 28 | **Medium** | Replit | AI dream interpreter — channel the night | AI dream interpretation engine |

### SOCIAL (4 apps)
Social networking, sharing, and community features.

| Day | App Name | Builder | Tagline | Social Feature |
|-----|----------|---------|---------|----------------|
| 21 | **Séance** | Replit | Anonymous group chat — gather the circle | Anonymous group chat |
| 22 | **Whisper** | Replit | Anonymous confessions feed | Anonymous confession sharing |
| 23 | **Echo** | Replit | Voice notes social — speak into the void | Voice note social platform |
| 24 | **Apparition** | v0 | Photo journal — fleeting visions | Photo sharing/journaling |

### WEIRD (2 apps)
Experimental, unconventional, and boundary-pushing applications.

| Day | App Name | Builder | Tagline | Concept |
|-----|----------|---------|---------|---------|
| 29 | **Geist** | Bolt | Fake EMF ghost detector — phone sensor party trick | Phone sensor novelty/party app |
| 30 | **Requiem** | Bolt | Tombstone & epitaph generator — write your own goodbye | Text generation/creativity tool |

---

## 🎯 Design Consistency Standards

### Visual Checklist (Every App, Every Day)

Before publishing, verify 100% compliance:

- [ ] **Colors:** All OKLCH values loaded (hex visible only on fallback)
- [ ] **Typography:** Space Grotesk (content), JetBrains Mono (UI) throughout
- [ ] **Hero Numerics:** Triple-glow animated (pulse + flicker + glow, all three)
- [ ] **Icons:** Lucide library exclusively; ghost/skull rules absolute
- [ ] **Animations:** All 4 keyframes present and smooth
- [ ] **Components:** Production components reused (Burn Meter, Hero Display, Stat Card, Button)
- [ ] **Spacing/Layout:** Consistent padding/margins with Day 1
- [ ] **States:** Hover/active/disabled all follow OKLCH rules
- [ ] **Sample Data:** Realistic content populated (no placeholders)
- [ ] **Mobile:** Responsive design verified across breakpoints
- [ ] **No Generic Patterns:** Zero default AI templates visible

### What Kills the Campaign

❌ One app that drifts visually breaks the coherence  
❌ Generic AI design patterns (default buttons, bland layouts)  
❌ Empty/placeholder content (dead-looking apps)  
❌ Fonts that don't match (wrong stack used)  
❌ Colors from wrong system (hex only, no OKLCH)  
❌ Missing animations (loss of "alive" feel)  
❌ Icons that aren't Lucide (custom/swapped icons)  
❌ Components that don't reuse (inconsistent design)  

---

## 📁 Project File Structure

```
30-apps-30-days/
├── 30-APPS-WIKI.md                # This wiki (complete reference)
├── spectre-codex-v2.html          # Interactive design system explorer
│
└── tracker/                        # Development & tracking tools
    ├── codex-apps.json            # Complete 30-app specification data
    ├── tracker-state.json          # Campaign progress & state
    ├── master_dna.css              # Complete Master DNA block (paste this)
    ├── artifact.html               # Campaign tracker dashboard
    ├── render-artifact.py          # Script: generate tracker artifact
    ├── tracker-cli.py              # CLI tool for tracker operations
    ├── finish-day.py               # Script: complete day workflow
    ├── render-landing.py           # Script: generate landing page
    ├── share-card.py               # Script: generate social media cards
    ├── fetch-state.py              # Script: fetch external state
    ├── manual-overrides.json        # Manual adjustments to apps
    │
    ├── fonts/                      # Font assets
    │   ├── space-grotesk.woff2
    │   └── jetbrains-mono.woff2
    │
    ├── landing/                    # Generated landing page assets
    │   ├── index.html
    │   └── styles/
    │
    └── share-cards/                # Generated social media cards (PNG)
        ├── day-01-ghostly.png
        ├── day-02-phantom.png
        └── ... (28 more)
```

---

## 🔗 Key Resources & Tools

**Main Design Reference:**
- `spectre-codex-v2.html` — Interactive codex explorer (open in browser)

**Data Sources:**
- `tracker/codex-apps.json` — Complete app specifications
- `tracker/tracker-state.json` — Current campaign progress
- `tracker/master_dna.css` — Copy-paste Master DNA block

**Automation Scripts:**
- `tracker/finish-day.py` — Automate day completion workflow
- `tracker/tracker-cli.py` — CLI for common operations
- `tracker/render-artifact.py` — Generate campaign tracker
- `tracker/share-card.py` — Generate social media cards

**Live Tracker:**
- `tracker/artifact.html` — Open in browser for live campaign dashboard

---

## ✅ Obsidian Integration

### Recommended Vault Structure

```
30-APPS-OBSIDIAN/
├── 00-INDEX.md                  # Main entry point (link to all)
├── 01-PROJECT-OVERVIEW.md       # Campaign goals & scope
├── 02-DESIGN-SYSTEM.md          # Spectre Codex deep dive
├── 03-TECHNICAL-STACK.md        # Builders & framework
├── 04-APP-INVENTORY.md          # All 30 apps (links to individual pages)
├── 05-DEVELOPMENT-GUIDE.md      # Workflow & checklists
│
├── APPS/                        # Individual app notes
│   ├── DAY-01-GHOSTLY.md
│   ├── DAY-02-PHANTOM.md
│   └── ... (28 more apps)
│
├── DESIGN/                      # Design reference docs
│   ├── COLOR-SYSTEM.md
│   ├── TYPOGRAPHY.md
│   ├── ANIMATIONS.md
│   └── COMPONENTS.md
│
└── TOOLS/                       # Reference & tools
    ├── CHECKLIST-PRE-BUILD.md
    ├── CHECKLIST-POST-BUILD.md
    └── DESIGN-VERIFICATION.md
```

### Useful Obsidian Links

Once in your vault, use these wiki-style links to connect everything:

```markdown
## Main Index
- [[01-PROJECT-OVERVIEW|Campaign Overview]]
- [[02-DESIGN-SYSTEM|Design System (Spectre Codex v2)]]
- [[03-TECHNICAL-STACK|Technical Stack & Builders]]
- [[04-APP-INVENTORY|All 30 Apps]]
- [[05-DEVELOPMENT-GUIDE|Development Workflow]]

## Design References
- [[COLOR-SYSTEM|Color System (OKLCH)]]
- [[TYPOGRAPHY|Typography Stack]]
- [[ANIMATIONS|Animation Rules]]
- [[COMPONENTS|Reusable Components]]

## Apps by Category
- [[APPS/UTILITY|Utility Apps (15)]]
- [[APPS/GAMES|Games (5)]]
- [[APPS/AI|AI Apps (4)]]
- [[APPS/SOCIAL|Social Apps (4)]]
- [[APPS/WEIRD|Weird (2)]]

## Development Tools
- [[CHECKLIST-PRE-BUILD|Pre-Build Checklist]]
- [[CHECKLIST-POST-BUILD|Post-Build Verification]]
- [[DESIGN-VERIFICATION|Design Verification Guide]]
```

### Import This Document

1. Copy this entire file: `30-APPS-WIKI.md`
2. Create new note in Obsidian vault
3. Paste content
4. Split into individual topic notes if desired
5. Create linked notes for each app
6. Set up folder structure as shown above

---

## 📊 Campaign Progress

| Metric | Status | Notes |
|--------|--------|-------|
| **Days Completed** | 0/30 | Campaign launching |
| **Apps Published** | 0/30 | Ready to begin |
| **Design System** | ✅ Complete | Spectre Codex v2 finalized |
| **Builders Tested** | 4 | Lovable, Replit, Bolt, v0 |
| **Total Lines of Code** | TBD | Tracking across campaign |

---

## 🔐 Non-Negotiable Rules

1. **Design System Adherence** — 100% Spectre Codex v2 compliance, zero exceptions
2. **Daily Launch** — One complete, functional app every single day
3. **No Generic AI** — Every app must feel designed and intentional
4. **Sample Data** — All apps must be pre-populated and feel real
5. **Visual Consistency** — Day 30 should look like it belongs next to Day 1
6. **Icon Rules** — Lucide library exclusively; ghost/skull rules absolute
7. **Color System** — OKLCH primary, hex fallback only
8. **Production Quality** — Every app is production-ready on launch

---

## 📝 Document Metadata

- **Created:** April 30, 2026
- **Last Updated:** April 30, 2026
- **Status:** Ready for campaign launch & Obsidian integration
- **Format:** Markdown (Obsidian-compatible)
- **Audience:** Developer/creator reference; wiki source of truth

---

**Campaign Motto:** *Build daily. Ship nightly. Stay consistent.*

🚀 **Ready to launch the 30-day sprint.**