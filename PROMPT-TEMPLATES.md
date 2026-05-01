# SPECTRE ONE-SHOT PROMPT TEMPLATES
> Fill-in-the-blank prompt structures for every app category.  
> Step 1: Copy the Master DNA from `SPECTRE-DESIGN-SYSTEM.md`.  
> Step 2: Paste the DNA at the TOP of the prompt.  
> Step 3: Fill in `[ALL_CAPS_PLACEHOLDERS]`.  
> Step 4: Paste the whole thing into your builder. Ship.

---

## HOW TO USE THESE TEMPLATES

Every prompt follows the same anatomy:
1. **Stack declaration** — tells the builder what tech to use
2. **PAGE STRUCTURE** — every section of the UI, top to bottom, in order
3. **Sample data** — pre-populated, realistic content for every list/display
4. **THEMED COPY** — the Spectre vocabulary translations for this specific app
5. **Footer signature** — always last line

The DNA block (from `SPECTRE-DESIGN-SYSTEM.md`) goes **above** the prompt — paste it first, then the app-specific prompt below it.

---

---

## TEMPLATE 1 — UTILITY APP
> For: trackers, loggers, dashboards, managers, calculators, vaults

```
Build "[APP_NAME] — [TAGLINE]" using the SPECTRE DESIGN DNA above.
React + Vite + Tailwind v4 + shadcn/ui + Space Grotesk + JetBrains Mono + lucide-react.
Mobile-first PWA, max-w-md. Dark mode only.

PAGE STRUCTURE:
- HEADER: Ghost icon chip (brand) + "[APP_NAME]" / "[ALL_CAPS_SUBTITLE]" two-line brand. Right: Live pill with Radio icon.

- HERO CARD: [DATA_ICON] icon + "[TRACKING_LABEL]" uppercase label.
  Hero number "[HERO_VALUE]" (font-display text-7xl font-bold tracking-tighter text-toxic)
  with mono "[UNIT_SUFFIX]" suffix (text-2xl text-toxic/60).
  MANDATORY: animate-pulse-glow + animate-flicker + text-glow — all three.
  Pill row: "[PILL_STAT_1]" + "[PILL_STAT_2]".
  [THEME_METER_NAME] (BurnMeter component) at [PCT]%.

- PRIMARY CTA: h-14 w-full bg-toxic pill button. "+ [SUMMON_ACTION]" (Plus icon rotates 90° on hover).

- SECTION "[PLURAL_NOUN] [[ZERO_PADDED_COUNT]]" header pattern.

- LIST — use exact GhostCard pattern, Ghost icon animates with animate-float:
  1. [ITEM_NAME_1] — [DETAIL_1] — [STATUS_1]
  2. [ITEM_NAME_2] — [DETAIL_2] — [STATUS_2]
  3. [ITEM_NAME_3] — [DETAIL_3] — [STATUS_3]
  4. [ITEM_NAME_4] — [DETAIL_4] — [STATUS_4]
  5. [ITEM_NAME_5] — [DETAIL_5] — [STATUS_5]
  Skull button = "[KILL_LABEL]" (triggers animate-glitch-out on click, remove after 600ms).

- LIFELEAK WARNING CARD: TrendingDown + Sparkles icons + danger border/glow.
  "[CONSEQUENCE_LABEL]" — [DANGER_STAT_DESCRIPTION].
  Use text-glow-danger on the computed number.

- Footer: "[APP_NAME] v1.[NNN] // [TAGLINE]"

THEMED COPY: "[SUMMON_ACTION]", "[KILL_LABEL]", "[PLURAL_NOUN]", "[THEME_METER_NAME]".
```

### Filled example — "Reaper" (Debt Payoff):
```
Build "Reaper — Debt Payoff Tracker" using the SPECTRE DESIGN DNA above.
React + Vite + Tailwind v4 + shadcn/ui. Mobile-first PWA, max-w-md.

PAGE STRUCTURE:
- HEADER: Ghost icon chip + "Reaper" / "SOUL COLLECTOR". Right: Live pill.

- HERO CARD: Flame + "TOTAL DEBT OWED" uppercase.
  Hero "$24,840" (text-7xl font-bold text-toxic animate-pulse-glow animate-flicker text-glow).
  Pill row: "6 DEBTS" + "$1,240/MO MIN".
  SOUL METER (BurnMeter) at 62%.

- CTA: "+ Bind a Debt".

- SECTION "ACTIVE SOULS [06]":
  1. Credit Card A — $4,200 @ 24.9% APR — $180/mo min
  2. Personal Loan — $8,000 @ 12.5% APR — $240/mo min
  3. Credit Card B — $2,100 @ 19.9% APR — $90/mo min
  4. Car Loan — $7,500 @ 6.9% APR — $480/mo min
  5. Medical Bill — $1,800 @ 0% APR — $150/mo min
  6. Credit Card C — $1,240 @ 22.4% APR — $100/mo min
  Skull = "Collect Soul" (animate-glitch-out on click).

- LIFELEAK: "INTEREST BURNING MONTHLY" — $486/mo in danger color.

- Footer: "Reaper v1.030 // Collect what's owed"

THEMED COPY: "Bind a Debt", "Collect Soul", "Active Souls", "Soul Meter".
```

---

---

## TEMPLATE 2 — GAME APP
> For: puzzles, idle games, oracles, arcade, word games, card games

```
Build "[GAME_NAME] — [TAGLINE]" using the SPECTRE DESIGN DNA above.
React + Vite + Tailwind v4 + shadcn/ui + lucide-react. Mobile-first PWA, max-w-md. Dark mode only.

PAGE STRUCTURE:
- HEADER: Ghost icon chip + "[GAME_NAME]" / "[ALL_CAPS_GENRE_LABEL]". Right: Live pill.

- HERO GAME DISPLAY:
  [DESCRIBE_CENTRAL_GAME_ELEMENT — e.g. "a 4×4 grid of cards", "a spinning oracle wheel", "a dungeon text area"]
  Central score/state: font-display text-7xl text-toxic animate-pulse-glow animate-flicker text-glow.
  Pill row: "[STAT_1]" + "[STAT_2]" (e.g. "LEVEL 4" + "HIGH: 2,840").

- PRIMARY CTA: "[GAME_ACTION_VERB]" (e.g. "DRAW RUNE", "ROLL THE DICE", "CONSULT THE SPIRITS").

- SCORE / PROGRESS SECTION "[PROGRESS_LABEL]":
  [DESCRIBE_HOW_PROGRESS_IS_SHOWN — scoreboard, level bar, unlocked tiers, etc.]
  Use BurnMeter component for any progress bars. Label it "[THEME_METER]".

- GAME HISTORY / LOG SECTION "[HISTORY_LABEL] [[COUNT]]":
  (GhostCard pattern for each entry)
  1. [RESULT_1] — [DETAIL_1] — [TIMESTAMP_1]
  2. [RESULT_2] — [DETAIL_2] — [TIMESTAMP_2]
  3. [RESULT_3] — [DETAIL_3] — [TIMESTAMP_3]
  Skull = "[PURGE_LABEL]" (animate-glitch-out).

- [OPTIONAL] ORACLE/INSIGHT CARD: Sparkles + [GAME_FLAVOR_TEXT]. bg-surface border-toxic/30.

- Footer: "[GAME_NAME] v1.[NNN] // [TAGLINE]"

THEMED COPY: "[GAME_ACTION]", "[PURGE_LABEL]", "[HISTORY_LABEL]", "[THEME_METER]".
```

### Filled example — "Glyph" (Daily Rune Puzzle):
```
Build "Glyph — Daily Rune Puzzle" using the SPECTRE DESIGN DNA above.
React + Vite + Tailwind v4 + shadcn/ui. Mobile-first PWA, max-w-md.

PAGE STRUCTURE:
- HEADER: Ghost icon chip + "Glyph" / "RUNE DECODER". Right: Live pill.

- HERO: Activity + "TODAY'S CIPHER". Hero "ᚠᚢᚦ" in Space Grotesk, giant, text-toxic, animate-pulse-glow animate-flicker text-glow. Below: "DECODE THE SYMBOL". Pills: "ATTEMPT 2 / 5" + "STREAK: 14".

- 5-LETTER INPUT ROW: 5 bordered input boxes (border-toxic/30, bg-surface, JetBrains Mono text-xl text-toxic), auto-advance on input.

- CTA: "CAST YOUR ANSWER" (Skull icon — this one is valid as it's a destructive commit).

- SECTION "TODAY'S OMENS [03]":
  1. CORRECT — "WRATH" — 1 attempt — 100 pts
  2. CORRECT — "EMBER" — 3 attempts — 60 pts
  3. CLOSE — "STORM" — 5 attempts — 20 pts
  Skull = "Unsee".

- INSIGHT CARD: Sparkles + "FUTHARK RUNE: ᚠ (FEHU) — Wealth, cattle, abundance. First rune of the Elder Futhark."

- Footer: "Glyph v1.008 // Decode the ancient tongue"

THEMED COPY: "Cast Your Answer", "Unsee", "Today's Omens", "Rune Decoder".
```

---

---

## TEMPLATE 3 — AI APP
> For: generators, interpreters, readers, chatbots, AI-powered tools

```
Build "[APP_NAME] — [AI_TAGLINE]" using the SPECTRE DESIGN DNA above.
React + Vite + Tailwind v4 + shadcn/ui + lucide-react. Mobile-first PWA, max-w-md.
AI calls go through [OPENAI/ANTHROPIC] API — use environment variable VITE_[API_KEY_NAME].

PAGE STRUCTURE:
- HEADER: Ghost icon chip + "[APP_NAME]" / "[ALL_CAPS_AI_LABEL]". Right: Live pill.

- HERO DISPLAY:
  [DESCRIBE_AI_OUTPUT_AREA — e.g. "a large card where the AI reading appears", "a chat bubble area"]
  While loading: pulsing ghost icon (animate-float) + "[LOADING_COPY]" in mono uppercase.
  Result displayed: font-display text-base/lg text-foreground, inside bg-surface rounded-xl border border-toxic/20.
  Stat pill row: "[READING_TYPE]" + "[STAT]".
  ORACLE METER (BurnMeter) at [INTENSITY_PCT]%.

- INPUT SECTION:
  [DESCRIBE_USER_INPUT — e.g. "3 keyword inputs", "a text area", "date/time picker"]
  Input styling: border-toxic/30 bg-input text-foreground font-display focus:border-toxic focus:ring-toxic.

- CTA: "[AI_INVOKE_LABEL]" (e.g. "CONSULT THE VOID", "CHANNEL THE SIGNAL", "INVOKE THE ORACLE").

- SECTION "PAST [PLURAL_READING_NOUN] [[COUNT]]":
  (GhostCard pattern — truncated summary on left, timestamp right)
  1. "[READING_SUMMARY_1]" — [TIMESTAMP_1]
  2. "[READING_SUMMARY_2]" — [TIMESTAMP_2]
  3. "[READING_SUMMARY_3]" — [TIMESTAMP_3]
  Skull = "[PURGE_LABEL]" (animate-glitch-out).

- INSIGHT/WARNING CARD: Sparkles + "[AI_DISCLAIMER_THEMED]" in muted text. No danger styling.

- Footer: "[APP_NAME] v1.[NNN] // [TAGLINE]"

THEMED COPY: "[AI_INVOKE_LABEL]", "[PURGE_LABEL]", "[PLURAL_READING_NOUN]", "[ORACLE_METER_NAME]".
```

### Filled example — "Arcana" (AI Tarot):
```
Build "Arcana — AI Tarot Reader" using the SPECTRE DESIGN DNA above.
React + Vite + Tailwind v4 + shadcn/ui. Mobile-first PWA, max-w-md.
AI calls via OpenAI API — use env var VITE_OPENAI_KEY.

PAGE STRUCTURE:
- HEADER: Ghost icon chip + "Arcana" / "THE READING". Right: Live pill.

- HERO: 3 face-down tarot card slots (bg-surface/80 border-toxic/30 rounded-xl, aspect-[2/3]).
  On draw: cards flip with CSS 3D transform, front face shows card name in Space Grotesk + symbol.
  Below cards: AI reading text in bg-surface rounded-2xl border-toxic/20 p-4, font-display text-sm text-foreground.
  Loading state: animated ghost float + "CONSULTING THE VOID..."
  Pills: "3-CARD SPREAD" + "CELTIC CROSS". FATE METER at 78%.

- 3 INPUT CHIPS: Past | Present | Future (toggle bg-toxic active).

- CTA: "DRAW THE SPREAD".

- SECTION "PAST READINGS [05]":
  1. "Tower, Moon, Star — transformation approaching" — 2 hours ago
  2. "Fool, Magician, Empress — new beginnings" — Yesterday
  3. "Death, Hermit, Judgement — solitude brings clarity" — 3 days ago
  Skull = "Burn Reading".

- INSIGHT CARD: Sparkles + "For entertainment and reflection. The cards reveal patterns — you choose the path."

- Footer: "Arcana v1.019 // Consult the unseen"

THEMED COPY: "Draw the Spread", "Burn Reading", "Past Readings", "Fate Meter".
```

---

---

## TEMPLATE 4 — SOCIAL APP
> For: feeds, chats, sharing, confessions, voice notes, photo journals

```
Build "[APP_NAME] — [TAGLINE]" using the SPECTRE DESIGN DNA above.
React + Vite + Tailwind v4 + shadcn/ui + lucide-react. Mobile-first PWA, max-w-md.
[IF REAL-TIME]: Use [Supabase/Firebase] for real-time data — env var VITE_[DB_KEY].

PAGE STRUCTURE:
- HEADER: Ghost icon chip + "[APP_NAME]" / "[ALL_CAPS_SOCIAL_LABEL]". Right: Live pill (MANDATORY — this app is genuinely live/real-time).

- HERO / FEED STAT CARD:
  Activity + "[COMMUNITY_STAT_LABEL]". Hero "[STAT_VALUE]" text-toxic animate-pulse-glow animate-flicker text-glow.
  Pills: "[ONLINE_COUNT] ONLINE" + "[TOTAL_POSTS] TOTAL".
  SIGNAL METER (BurnMeter) at [ACTIVITY_PCT]%.

- POST/SUBMIT INPUT AREA:
  [DESCRIBE_INPUT — e.g. "multi-line textarea with character count", "voice record button", "photo upload area"]
  Character limit shown in mono: "[COUNT]/[MAX]" — turns text-danger at 90%+.
  CTA inside input area: "[POST_ACTION]" button (bg-toxic, mono uppercase).

- FEED SECTION "[FEED_LABEL] [[COUNT]]":
  (Modified GhostCard — no kill button unless it's the user's own post)
  Post format: Anonymous/username + timestamp + content + reaction count.
  1. [POST_CONTENT_1] — [TIMESTAMP_1] — [REACTION_COUNT_1] reactions
  2. [POST_CONTENT_2] — [TIMESTAMP_2] — [REACTION_COUNT_2] reactions
  3. [POST_CONTENT_3] — [TIMESTAMP_3] — [REACTION_COUNT_3] reactions
  4. [POST_CONTENT_4] — [TIMESTAMP_4] — [REACTION_COUNT_4] reactions
  5. [POST_CONTENT_5] — [TIMESTAMP_5] — [REACTION_COUNT_5] reactions
  Own posts: Skull = "[DELETE_LABEL]".

- RULES/DISCLAIMER CARD: TrendingDown + "[COMMUNITY_RULES_THEMED]". border-toxic/20 (not danger).

- Footer: "[APP_NAME] v1.[NNN] // [TAGLINE]"

THEMED COPY: "[POST_ACTION]", "[DELETE_LABEL]", "[FEED_LABEL]", "[SIGNAL_METER_NAME]".
```

### Filled example — "Whisper" (Anonymous Confessions):
```
Build "Whisper — Anonymous Confessions Feed" using the SPECTRE DESIGN DNA above.
React + Vite + Tailwind v4 + shadcn/ui. Mobile-first PWA, max-w-md.
Use Supabase for real-time feed — env var VITE_SUPABASE_URL + VITE_SUPABASE_KEY.

PAGE STRUCTURE:
- HEADER: Ghost icon chip + "Whisper" / "THE VOID LISTENS". Right: Live pill.

- HERO: Activity + "CONFESSIONS TODAY". Hero "847" text-toxic animate-pulse-glow animate-flicker text-glow. Pills: "214 ONLINE" + "12,043 TOTAL". SIGNAL METER at 84%.

- INPUT: Multi-line textarea (bg-input border-toxic/20 font-display rounded-xl p-4 placeholder:text-muted-foreground/50).
  "Your identity dies here." placeholder. Counter "0/280" mono. CTA: "RELEASE INTO THE VOID".

- FEED "THE ETHER [847]":
  1. "I still have my ex's Netflix password. I've had it for three years." — 4 min ago — 142 reactions
  2. "I told my boss I had a doctor's appointment. I was at a 2pm showing of a Marvel movie." — 11 min ago — 89 reactions
  3. "I've been faking knowing how to drive stick for 6 years." — 23 min ago — 201 reactions
  4. "I've been promoted twice at a job I found accidentally terrible for me. Too scared to leave." — 1 hr ago — 67 reactions
  5. "My dog has a better social life than me and I genuinely resent him for it." — 2 hr ago — 318 reactions
  Own posts only: Skull = "Silence".

- RULES: "Anonymous. Ephemeral. No names. No judgement. Speak and dissolve."

- Footer: "Whisper v1.011 // Speak and be forgotten"

THEMED COPY: "Release into the Void", "Silence", "The Ether", "Signal Meter".
```

---

---

## TEMPLATE 5 — WEIRD APP
> For: experimental, novelty, single-trick, party, absurdist, boundary-pushing

```
Build "[APP_NAME] — [TAGLINE]" using the SPECTRE DESIGN DNA above.
React + Vite + Tailwind v4 + shadcn/ui + lucide-react. Mobile-first PWA, max-w-md.

PAGE STRUCTURE:
- HEADER: Ghost icon chip + "[APP_NAME]" / "[ALL_CAPS_WEIRD_DESCRIPTOR]". Right: Live pill.

- HERO — THE MAIN EVENT:
  [DESCRIBE_THE_WEIRD_CENTRAL_INTERACTION IN DETAIL]
  [DESCRIBE_THE_VISUAL_STATE_BEFORE_INTERACTION]
  [DESCRIBE_THE_VISUAL_STATE_DURING_INTERACTION]
  [DESCRIBE_THE_VISUAL_STATE_AFTER_INTERACTION — with result shown in hero format]
  Hero result value: font-display text-5xl/7xl text-toxic animate-pulse-glow animate-flicker text-glow.

- CONTROLS / SETTINGS ROW:
  [DESCRIBE_ANY_OPTIONS — e.g. "sensitivity slider", "mode selector", "difficulty picker"]
  Pill toggles: [OPTION_1] | [OPTION_2] | [OPTION_3] (active = bg-toxic text-toxic-foreground).

- CTA: "[WEIRD_ACTION_LABEL]" (the main interaction trigger — make it dramatic).

- HISTORY SECTION "[PAST_EVENTS_LABEL] [[COUNT]]":
  (GhostCard pattern for past readings/results/events)
  1. [RESULT_1] — [DETAIL_1] — [TIMESTAMP_1]
  2. [RESULT_2] — [DETAIL_2] — [TIMESTAMP_2]
  3. [RESULT_3] — [DETAIL_3] — [TIMESTAMP_3]
  Skull = "[PURGE_LABEL]".

- DISCLAIMER CARD: Sparkles + "[SELF-AWARE_HUMOR_DISCLAIMER]". Keep it in on the joke.

- Footer: "[APP_NAME] v1.[NNN] // [TAGLINE]"

THEMED COPY: "[WEIRD_ACTION_LABEL]", "[PURGE_LABEL]", "[PAST_EVENTS_LABEL]".
```

### Filled example — "Geist" (Fake EMF Detector):
```
Build "Geist — Fake EMF Ghost Detector" using the SPECTRE DESIGN DNA above.
React + Vite + Tailwind v4 + shadcn/ui. Mobile-first PWA, max-w-md. Uses devicemotion + Math.random().

PAGE STRUCTURE:
- HEADER: Ghost icon chip + "Geist" / "PARANORMAL SENSOR". Right: Live pill.

- HERO — THE DETECTOR:
  Circular EMF meter (SVG): outer ring ticks like a clock face (36 segments), inner needle rotates based on random "readings" + device tilt. Needle glows text-toxic.
  Center: hero number "0.00" μT — animates up/down. animate-pulse-glow animate-flicker text-glow.
  When "spike": number jumps to 8.47+ μT, ring flashes danger, scanlines intensify.
  Pills: "AMBIENT 0.12" + "PEAK 8.47". INTERFERENCE METER (BurnMeter) at 12% normally, spikes to 89% on event.

- SENSITIVITY ROW: LOW | MEDIUM | HIGH | CHAOS (active = bg-toxic). Higher = more frequent spikes.

- CTA: "BEGIN SCAN" / "STOP SCAN" toggle.

- LOG "ANOMALIES DETECTED [03]":
  1. SPIKE — 8.47 μT — Kitchen, 10:32 PM — 3 min ago
  2. FLUCTUATION — 3.12 μT — Living Room — 18 min ago
  3. SPIKE — 11.03 μT — Hallway — 1 hr ago
  Skull = "Dismiss".

- DISCLAIMER: Sparkles + "For entertainment only. Readings are cosmically unscientific. If you see a ghost, that's on you."

- Footer: "Geist v1.007 // The readings are real (they're not)"

THEMED COPY: "Begin Scan", "Dismiss", "Anomalies Detected", "Interference Meter".
```

---

---

## QUICK REFERENCE — THEMED NOUNS BY APP TYPE

| App Type | Summon | Kill | Items | Meter |
|---|---|---|---|---|
| Habit Tracker | Summon Haunt | Break Curse | Haunts | Haunt Meter |
| Finance/Budget | Bind Debt | Collect Soul | Souls | Soul Meter |
| Food/Calories | Feed the Void | Banish | Offerings | Void Meter |
| Fitness | Conjure Set | Banish Set | Conjurations | Power Meter |
| Sleep | Log Vigil | Break Vigil | Vigils | Rest Meter |
| Mood | Condense | Disperse | Vapors | Mist Meter |
| Notes/Journal | Seal Entry | Unseal | Crypts | Depth Meter |
| Passwords | Hex a Secret | Break Hex | Hexes | Vault Meter |
| Goals | Bind Threshold | Dissolve | Thresholds | Progress Meter |
| Travel | Mark Footstep | Erase Trail | Traces | Journey Meter |
| Game/Puzzle | Cast | Unsee | Omens | Oracle Meter |
| AI Reader | Invoke | Burn Reading | Readings | Fate Meter |
| Social Feed | Release | Silence | Whispers | Signal Meter |
| Timer | Begin Crossing | Abort | Crossings | Threshold Meter |
| Reminders | Summon Wail | Banish Wail | Wails | Wail Strength |

---

*Spectre Codex v2 Prompt Templates · Dead Pixel Design*  
*Build daily. Ship nightly. Stay consistent.*
