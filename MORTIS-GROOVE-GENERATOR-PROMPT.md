# MORTIS — MIDI Drum Groove Generator
## Complete One-Shot Prompt (Spectre Codex v2)

> **How to use:** Paste the full Master DNA block from `SPECTRE-DESIGN-SYSTEM.md` first, then paste everything below it. Use Lovable or Bolt for best results — this app is heavy on state management and real-time interaction.

---

## THE PROMPT (paste below the DNA block)

```
Build "Mortis — MIDI Drum Groove Generator" using the SPECTRE DESIGN DNA above.
React + Vite + Tailwind v4 + shadcn/ui + Space Grotesk + JetBrains Mono + lucide-react.
Mobile-first PWA, max-w-md. Dark mode only.

This is a MIDI drum pattern generator for extreme and heavy music genres.
It generates step-sequencer drum patterns with humanization, exports MIDI files,
and maintains a pattern library. No audio playback needed — MIDI export only.

Use the `midi-writer-js` npm package for MIDI export.
Use Zustand for state management (pattern grid, playback state, settings).

═══════════════════════════════════════════════════
PAGE STRUCTURE — TOP TO BOTTOM
═══════════════════════════════════════════════════

──────────────────────────────────────────
HEADER
──────────────────────────────────────────
- Ghost icon chip (brand) + "Mortis" (font-display font-bold tracking-tight) / "DRUM RITUAL" (font-mono text-[10px] uppercase tracking-[0.3em] text-toxic).
- Right: Live pill with Radio icon + "ARMED" text instead of "Live".

──────────────────────────────────────────
HERO TEMPO CARD
──────────────────────────────────────────
- Section label: Activity icon + "RITUAL TEMPO" font-mono uppercase tracking-[0.3em] text-toxic/80.
- Hero number: Current BPM displayed as font-display text-7xl font-bold tracking-tighter text-toxic.
  MANDATORY: animate-pulse-glow + animate-flicker + text-glow — all three.
  Suffix: font-mono text-2xl text-toxic/60 font-normal "BPM".
- Tap Tempo button: small, pill-shaped, border-toxic/30 bg-transparent text-toxic font-mono text-[10px] tracking-widest uppercase. Label "TAP". Calculates average of last 4 taps.
- BPM Slider: custom range input, track bg-surface border-toxic/20, thumb bg-toxic, glow on drag. Range: 60–320 BPM. Current value: 185.
- Pill row beneath: "[GENRE_NAME]" pill (bg-toxic/10 text-toxic) + "4/4" time sig + "16 STEPS".
- BLAST METER (BurnMeter component): represents intensity level based on BPM + genre.
  At 185 BPM, death metal = 89%. Label left: "Blast Threshold". Label right: "89%".
  At >= 75%: swap to var(--danger) fill + text-glow-danger on the percentage.

──────────────────────────────────────────
GENRE SELECTOR
──────────────────────────────────────────
- Section header: "GENRE [09]" on left, "SELECT ONE" in text-toxic on right.
- Horizontal scroll row of pill chips (no wrap — scroll-x):
  Each pill: border border-toxic/20 bg-transparent font-mono text-[10px] uppercase tracking-[0.15em] text-muted-foreground.
  Active pill: bg-toxic text-toxic-foreground border-toxic font-bold.
  
  Genres (in this order):
  1. DEATH METAL — active by default
  2. DEATHCORE
  3. BLACK METAL
  4. DOOM
  5. GRIND
  6. SLUDGE
  7. THRASH
  8. TECH DEATH
  9. METALCORE

- Each genre sets a default BPM range and default pattern when selected:
  DEATH METAL: 160–220 BPM, blast beats, driving double kick
  DEATHCORE: 140–180 BPM, breakdowns, syncopated kick
  BLACK METAL: 150–250 BPM, blast beats, tremolo-friendly
  DOOM: 40–80 BPM, sparse, crushing, half-time
  GRIND: 200–300 BPM, chaotic, fast, powerviolence patterns
  SLUDGE: 60–100 BPM, heavy groove, swung timing
  THRASH: 140–200 BPM, driving 8ths hi-hat, gallop kick
  TECH DEATH: 160–240 BPM, odd groupings, polyrhythm
  METALCORE: 120–160 BPM, breakdowns + blast mix, syncopated

──────────────────────────────────────────
TIME SIGNATURE + STEP COUNT
──────────────────────────────────────────
- Section header: "GRID CONFIGURATION" left, current config right (e.g. "4/4 · 16").
- Two pill rows:

  TIME SIGNATURE row:
  4/4 | 3/4 | 5/4 | 6/8 | 7/8 | 12/8
  (pill toggle: active = bg-toxic text-toxic-foreground)
  Default: 4/4

  STEP COUNT row:
  8 | 16 | 32
  (pill toggle: active = bg-toxic text-toxic-foreground)
  Default: 16

──────────────────────────────────────────
PATTERN GRID (the sequencer)
──────────────────────────────────────────
- Section header: "PATTERN GRID" left. Right buttons: "CLEAR" (danger color) and "RANDOMIZE" (toxic).

- The grid: 8 drum tracks × 16 steps (default).
  Each row: track label (left, fixed width) + step buttons (flex, full width).

  TRACK ROWS (top to bottom — this exact order):
  1. CRASH  — 1 column label (font-mono text-[9px] uppercase tracking-[0.15em] text-muted-foreground, left-aligned, 56px wide)
  2. RIDE   
  3. HH-O   (open hi-hat)
  4. HH-C   (closed hi-hat)
  5. TOM 1  
  6. TOM 2  
  7. SNARE  
  8. KICK   

  STEP BUTTONS:
  - Each step: small square, ~28px, rounded-sm.
  - Off state: bg-surface border border-toxic/15 (very subtle).
  - On state: bg-toxic shadow-[0_0_8px_var(--color-toxic)] border-toxic.
  - Beat 1 of each bar: slightly taller border or subtle separator line.
  - On state for KICK specifically: bg-danger shadow-[0_0_8px_var(--color-danger)] (kick is always red — it's the heaviest hit).
  - On state for SNARE: bg-toxic (standard toxic).
  - On state for CRASH: border-warning bg-warning/20 text-warning (amber — cymbal).
  - Active step during "preview" mode: pulsing bg-toxic/20 outline.

  DEFAULT LOADED PATTERN — Death Metal at 185 BPM, 4/4, 16 steps:
  (1 = on, 0 = off, positions 1-16)
  CRASH:  1 0 0 0  0 0 0 0  0 0 0 0  0 0 0 0
  RIDE:   0 0 0 0  0 0 0 0  0 0 0 0  0 0 0 0
  HH-O:   0 0 0 0  0 0 0 0  0 0 0 0  0 0 0 0
  HH-C:   1 0 1 0  1 0 1 0  1 0 1 0  1 0 1 0
  TOM 1:  0 0 0 0  0 0 0 0  0 0 0 0  0 1 0 0
  TOM 2:  0 0 0 0  0 0 0 0  0 0 0 0  0 0 0 1
  SNARE:  0 0 0 0  1 0 0 0  0 0 0 0  1 0 0 0
  KICK:   1 0 1 1  0 1 0 1  1 0 1 1  0 1 0 1

──────────────────────────────────────────
HUMANIZATION CONTROLS
──────────────────────────────────────────
- Section header: "HUMANIZATION" left. Toggle switch right (active = bg-toxic, inactive = bg-surface).
- When enabled, show 2 sliders:

  VELOCITY VARIATION: 0–100%
  - Label: "VELOCITY GHOST" font-mono text-[10px] uppercase tracking-widest text-muted-foreground.
  - Value shown right: e.g. "32%" in text-toxic.
  - Description below: "Randomizes note velocity within ± range" font-display text-xs text-muted-foreground.
  - Default: 32%.

  TIMING NUDGE: 0–100%
  - Label: "MICROTIMING DRIFT"
  - Value shown right: e.g. "14%"
  - Description: "Shifts note timing slightly ahead/behind the grid"
  - Default: 14%.

- Small warning note when both are high (>60%): Zap icon + "HIGH CHAOS MODE" in text-warning, font-mono text-[9px].

──────────────────────────────────────────
GENERATE BUTTON (the main CTA)
──────────────────────────────────────────
- h-14 w-full rounded-xl bg-toxic font-mono text-base font-bold uppercase tracking-widest text-toxic-foreground.
- Shadow: shadow-[0_0_30px_-4px_var(--color-toxic)].
- Hover: bg-toxic-glow scale-[1.02] shadow-[0_0_50px_-4px_var(--color-toxic-glow)].
- Icon: Skull (this is the "execute / commit" action — valid use of skull here).
  Skull rotates 0→90° on hover (same as Plus rotation pattern).
- Label: "SUMMON THE PATTERN"
- On click: randomize the grid pattern according to genre rules. Add a 200ms "generating" state: button shows ghost icon + "CONSECRATING..." then snaps to new pattern.

──────────────────────────────────────────
EXPORT & ACTIONS ROW
──────────────────────────────────────────
- Row of 3 secondary buttons (border-toxic/30 bg-transparent text-toxic font-mono text-[10px] uppercase tracking-[0.15em] h-10 rounded-lg):
  1. "EXPORT MIDI" — Download icon. Generates .mid file via midi-writer-js with current pattern at current BPM. Filename: "mortis-[genre]-[bpm]bpm.mid".
  2. "SAVE PATTERN" — Plus icon. Saves current pattern to the Grimoire (pattern library below).
  3. "COPY LINK" — Shares pattern state as URL params.

- Hover state for all 3: border-toxic bg-toxic/5 shadow-[var(--shadow-toxic-sm)].

──────────────────────────────────────────
PATTERN LIBRARY — "THE GRIMOIRE"
──────────────────────────────────────────
- Section header: "THE GRIMOIRE [05]" left. "SAVED PATTERNS" right in text-toxic.

- Pre-loaded with 5 patterns (use GhostCard layout):
  Each card:
  - Left chip (48×48): bg-toxic/10 ring-1 ring-toxic/30 rounded-lg. Shows genre abbreviation in font-mono text-xs font-bold text-toxic.
    Ghost icon animate-float text-glow-sm (same chip pattern as all list items).
  - Middle:
    Top: Pattern name in font-display text-base font-semibold text-foreground tracking-tight.
    Below: "[GENRE]" + "[BPM] BPM" + "[TIME_SIG]" in font-mono text-[10px] uppercase tracking-[0.1em] text-muted-foreground, inline with dots between.
  - Right: Two buttons:
    LOAD button: border-toxic/30 text-toxic text-[9px] font-mono uppercase h-8 px-3 rounded-lg. Hover: bg-toxic/10.
    SKULL button: size-9 rounded-lg border border-danger/30 bg-danger/5 text-danger. Hover: border-danger bg-danger/20 shadow-[0_0_20px_-4px_var(--color-danger)]. Triggers animate-glitch-out. Label: "Exorcise".
  - Top scanline: absolute h-px bg-gradient-to-r from-transparent via-toxic to-transparent opacity-60 (standard card treatment).

  THE 5 PRE-LOADED PATTERNS:
  1. Name: "The Tomb Opener" · Genre: DEATH METAL · 185 BPM · 4/4 · Classic blast beat, snare on 3&4, driving double kick
  2. Name: "Glacial Crush" · Genre: DOOM · 58 BPM · 4/4 · Sparse, punishing half-time, crash on 1
  3. Name: "Grindfather" · Genre: GRIND · 260 BPM · 4/4 · Chaotic blast, irregular snare placement
  4. Name: "Descending Into" · Genre: TECH DEATH · 200 BPM · 7/8 · Odd-meter polyrhythm, tom fills
  5. Name: "The Breakdown" · Genre: DEATHCORE · 145 BPM · 4/4 · Half-time feel, syncopated kick, snare on 3

──────────────────────────────────────────
LIFELEAK-STYLE STAT CARD
──────────────────────────────────────────
- bg-surface border border-danger/30 rounded-2xl p-4 position-relative overflow-hidden.
- Box shadow: shadow-[0_0_40px_-12px_var(--color-danger)].
- bg-grid overlay inside, opacity-30.
- TrendingDown + Sparkles icons.
- Label: "ESTIMATED BLAST BEATS / MINUTE" — font-mono uppercase text-[10px] tracking-[0.2em] text-danger.
- Computed value: kicks per bar × BPM ÷ 4. At 185 BPM with the default pattern (8 kicks per bar): "370 BLASTS / MIN" — font-display text-3xl font-bold text-danger text-glow-danger animate-pulse-glow.
- Subtext: "Wrists not included." font-mono text-[10px] text-muted-foreground tracking-widest uppercase.

──────────────────────────────────────────
FOOTER
──────────────────────────────────────────
Ghost SVG icon (stroke: oklch(0.88 0.28 142 / 50%)) centered.
"Mortis v1.001 // Consecrate the rhythm" — font-mono text-[10px] tracking-[0.3em] uppercase text-muted-foreground.

═══════════════════════════════════════════════════
PATTERN GENERATION LOGIC
═══════════════════════════════════════════════════

When "SUMMON THE PATTERN" is clicked, generate a new grid using these rules per genre.
Apply humanization after generation if enabled.

DEATH METAL (default, 160–220 BPM):
- Blast beat variant: Kick on every 16th note (all 16 steps) OR alternating kick/snare blast.
- Snare: steps 5 and 13 (beats 2 and 4).
- HH-C: every 8th note (steps 1,3,5,7,9,11,13,15) or every 16th.
- Random fills: 20% chance of tom hit at steps 14–16.
- Crash: always step 1.

DEATHCORE (140–180 BPM):
- Half-time feel: Snare on step 9 (beat 3 only).
- Kick: syncopated, heavy steps 1, 3, 6, 10, 13, 15.
- HH-C: every 8th.
- Breakdown fill: steps 13–16 often have kick + tom cascade.

BLACK METAL (150–250 BPM):
- Blast beat: kick every 16th, snare every 8th (blast) OR snare on 2+4.
- HH: tremolo pattern — all 16 steps at high speed.
- Very minimal crash (only step 1).
- Occasional tom: 10% chance.

DOOM (40–80 BPM):
- Sparse: Kick at step 1 and step 9 (half-time).
- Snare: step 9 only (beat 3).
- HH-C: every 4 steps (quarter notes only).
- Crash: step 1, 50% chance step 9.
- Tom: step 15 or 16 as a slow roll fill.

GRIND (200–300 BPM):
- Chaotic: randomize kick heavily (60% density).
- Snare: random placement, avoid being too "on the grid".
- HH: all 16th notes.
- Crash: 30% chance per bar.

SLUDGE (60–100 BPM):
- Groove-based: Kick steps 1, 3, 7, 10.
- Snare: steps 5, 13 but with a 25% chance of step 9 ghost note (lower velocity).
- HH-C: swung 8ths feel.
- Ride: used instead of HH for sludge feel.

THRASH (140–200 BPM):
- Driving gallop: Kick pattern "1 and 2-and" (steps 1, 3, 5, 7, 9, 11, 13, 15 — 8th note gallop).
- Snare: 5, 13 (standard 2+4).
- HH-C: all 16ths.
- Tom fill: random at step 14–15.

TECH DEATH (160–240 BPM):
- Polyrhythmic: use odd groupings within the 16 steps.
- Kick: 3-note groupings that cycle: steps 1,4,7,10,13,16 (triplet feel in 4/4).
- Snare: steps 5, 9, 14 (irregular).
- Tom 1 + Tom 2: interleaved fills every 4 bars.

METALCORE (120–160 BPM):
- Mix of blast and breakdown: first 8 steps = blast, last 8 = half-time breakdown.
- Kick: dense in first half, syncopated in second.
- Snare: 2+4 in blast section, step 9 only in breakdown.
- HH: 16ths in blast, 8ths in breakdown.

═══════════════════════════════════════════════════
MIDI EXPORT SPEC
═══════════════════════════════════════════════════

Use midi-writer-js. Map tracks to standard General MIDI drum note numbers:
- KICK:   note 36 (Bass Drum 1)
- SNARE:  note 38 (Acoustic Snare)
- HH-C:   note 42 (Closed Hi-Hat)
- HH-O:   note 46 (Open Hi-Hat)
- TOM 1:  note 48 (High Mid Tom)
- TOM 2:  note 47 (Low Mid Tom)
- RIDE:   note 51 (Ride Cymbal 1)
- CRASH:  note 49 (Crash Cymbal 1)

All notes go to MIDI channel 10 (standard percussion channel).
Step duration = 1 sixteenth note at the given BPM.
Humanization: if enabled, vary velocity ± range and nudge tick position ± range.
Default velocity: KICK=110, SNARE=100, HH-C=75, HH-O=80, TOM1=90, TOM2=85, RIDE=70, CRASH=95.
Export as single-track Type 0 MIDI file.
Filename: "mortis-[genre-lowercase]-[bpm]bpm.mid"

═══════════════════════════════════════════════════
THEMED COPY TRANSLATIONS
═══════════════════════════════════════════════════

"Generate Pattern"     → "Summon the Pattern"
"Delete Pattern"       → "Exorcise"
"Save Pattern"         → "Seal to Grimoire"
"Pattern Library"      → "The Grimoire"
"Export MIDI"          → "Export MIDI" (no translation — keep it technical, David knows what this means)
"Settings"             → "The Lair"
"Clear Grid"           → "Scour the Grid"
"Randomize"            → "Desecrate"
"Step Sequencer"       → "The Ritual Grid"
"Tempo"                → "Ritual Tempo"
"Loading / Generating" → "Consecrating..."
"Tap Tempo"            → "TAP" (short, functional)
"Add Ghost Note"       → "Haunt the Step"
"Humanize"             → "Humanization" (keep technical for musicians)
"Velocity"             → "Velocity Ghost" (subtle nod to ghost notes)
"Timing"               → "Microtiming Drift"

Footer: "Mortis v1.001 // Consecrate the rhythm"

═══════════════════════════════════════════════════
COMPONENT CHECKLIST (verify before shipping)
═══════════════════════════════════════════════════
[ ] Google Fonts loaded: Space Grotesk + JetBrains Mono
[ ] globals.css DNA block pasted, OKLCH tokens rendering
[ ] max-w-md layout wrapper applied
[ ] Header: Ghost chip + "Mortis" / "DRUM RITUAL" + "ARMED" live pill
[ ] Hero BPM card: triple-glow on BPM number (pulse + flicker + text-glow)
[ ] Tap Tempo calculating correctly
[ ] BPM slider smooth, 60–320 range
[ ] Blast Meter uses BurnMeter component, goes danger red at ≥75%
[ ] Genre pill row scrolls horizontally, active = bg-toxic
[ ] Time sig + step count toggles working
[ ] Pattern grid: 8×16, KICK is red, SNARE is toxic, CRASH is amber
[ ] Default death metal pattern loaded on first render
[ ] Summon button triggers animate-glitch-out (200ms) then pattern refresh
[ ] Humanization toggle + sliders working
[ ] Export MIDI generates valid .mid file download
[ ] Save Pattern adds to Grimoire list
[ ] Grimoire cards use GhostCard pattern with animate-float Ghost icon
[ ] Exorcise triggers animate-glitch-out, removes after 600ms
[ ] LifeLeak stat card calculates blast beats correctly in danger color
[ ] Footer: "Mortis v1.001 // Consecrate the rhythm"
[ ] PWA manifest: standalone, #020704, dark
```

---

## NOTES FOR DAVID

**Why "Mortis"?** Fits the Spectre naming convention — Latin, dark, single word, supernatural. "Mortis" as in rigor mortis. The drum machine that plays dead.

**The kick is red on purpose.** The design language gives KICK notes the `--danger` color on the grid. This is intentional — kick is the most physically intense element, the backbone of any extreme groove. It also makes the pattern visually readable at a glance in a way a uniform green grid would not be.

**MIDI export will actually work.** `midi-writer-js` is solid, well-maintained, and Lovable handles the npm install. The note numbers are correct GM standard. Drop the exported .mid directly into Reaper and it'll load with all 8 tracks already on channel 10.

**Tech Death + 7/8 warning.** The 7/8 time signature with 16 steps is a bit of a UX edge case — technically it should be 14 steps per bar in 7/8, but 16 is close enough for groove generation purposes. If you want strict 7/8 later, we can add a "steps per bar" logic pass.

**The Humanization "Velocity Ghost" label** is a double meaning — ghost notes (the quiet hits between the main ones) and the Spectre vocabulary. Good easter egg for drummers.

---

## VARIANT PROMPTS — IF THE FIRST PASS DRIFTS

If the builder loses the design or the grid goes wrong, use one of these surgical recovery prompts after the initial build:

**Grid recovery:**
```
The pattern grid has wrong styling. Fix it:
- Kick steps must be bg-danger (oklch(0.65 0.28 25)) with shadow-[0_0_8px_var(--color-danger)]
- Snare steps: bg-toxic with shadow-[0_0_8px_var(--color-toxic)]
- Crash steps: bg-warning/20 border-warning
- Off steps: bg-surface/40 border border-toxic/10
- Track labels: font-mono text-[9px] uppercase tracking-[0.15em] text-muted-foreground, 56px wide, flex-shrink-0
```

**BPM hero recovery:**
```
The BPM hero number is missing its glow. Add these three classes to the BPM number element:
animate-pulse-glow animate-flicker text-glow
It must also be: font-display text-7xl font-bold tracking-tighter text-toxic
```

**Genre pill recovery:**
```
Genre pills should be a horizontal scroll row (flex overflow-x-auto, no-wrap, gap-2, pb-2 for scrollbar hide).
Active genre: bg-toxic text-toxic-foreground border-toxic font-bold
Inactive: border border-toxic/20 bg-transparent text-muted-foreground
Font: font-mono text-[10px] uppercase tracking-[0.15em]
```

---

*Mortis · Spectre Codex v2 · Dead Pixel Design*
*"Consecrate the rhythm."*
