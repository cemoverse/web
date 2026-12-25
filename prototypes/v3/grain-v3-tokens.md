# Grain v3 tokens

This is the source of truth for the Cemoverse design system. `grain-v3.html` mirrors these values in its `:root` block and its shader script. If the two ever disagree, this file wins.

The system rests on three ideas:
- **Two riso inks per issue.** The inks are the identity. They are used for marks only, never for body text.
- **One display moment per page:** the issue cover. Everything else is quiet.
- **Phones get a little riso looseness; desktop stays calm.**

## Color

### Paper and ink, per theme

| Token | Light | Dark | Use |
|---|---|---|---|
| `--c-bg` (paper) | `#EEF0F1` | `#0D0D0E` | Page. Cool grey, never cream; dark is the same inks on black stock. |
| `--c-surface` | `#E2E5E7` | `#19191B` | Today cell, records-to-rooms box, "If you like" cards, canvas placeholder. |
| `--c-ink` | `#141517` | `#ECEDEE` | Body text, rules, buttons, focus ring. |
| `--c-ink-2` | `#4A4E53` | `#A6A9AD` | Secondary text: support acts, prices, notes after the first sentence, captions. |
| `--c-rule` | `#BAC0C5` | `#2E2F32` | 1px row dividers. Never used for text. |
| `--c-scrim` | `rgba(20,21,23,.5)` | `rgba(0,0,0,.6)` | Backdrop behind the credits sheet. Flat, no blur. |
| `--c-blend` | `multiply` | `screen` | How ink marks overprint each other. |

### Riso inks and the weekly rotation

20 two-ink combos rotate one per week: combo = (ISO week + 8) mod 20, so 2026-w52 is combo 1. The page sets `--c-ink-a`, `--c-ink-b`, `--c-ink-a-text` and `--c-ink-b-text` at runtime. Type tints are computed so each ink's text version passes 4.6:1 on paper and surface in both themes; hex values live in the page's `INKS` table.

| # | Ink A | Ink B |
|---|---|---|
| 1 | Blue | Fluorescent Pink |
| 2 | Teal | Orange |
| 3 | Federal Blue | Sunflower |
| 4 | Burgundy | Mint |
| 5 | Green | Bright Red |
| 6 | Purple | Yellow |
| 7 | Medium Blue | Fluorescent Orange |
| 8 | Hunter Green | Scarlet |
| 9 | Aqua | Burgundy |
| 10 | Violet | Kelly Green |
| 11 | Marine Red | Cornflower |
| 12 | Moss | Fluorescent Pink |
| 13 | Brown | Aqua |
| 14 | Federal Blue | Orange |
| 15 | Blue | Sunflower |
| 16 | Green | Purple |
| 17 | Burgundy | Sunflower |
| 18 | Cornflower | Brown |
| 19 | Kelly Green | Federal Blue |
| 20 | Orange | Violet |

### Where ink may go

**Full ink goes on marks only:**
- the cover shader;
- the ★ stamp;
- day marks (two overlapping dots);
- section marks (two overlapping squares);
- registration marks;
- halftone breaks;
- the records-to-rooms arrow;
- link underlines and the current archive cover's border.

**Type tints go on small type only:**
- the issue number;
- "Cem's pick";
- "Shared thread" lines.

**Body text** is always `--c-ink` or `--c-ink-2`. Text is never set in ink on ink.

### Contrast (WCAG 2.2 AA), checked for every text pair

| Text pair | Light | Dark |
|---|---|---|
| Ink on paper / surface | 15.98 / 14.44 | 16.57 / 14.98 |
| Ink 2 on paper / surface | 7.33 / 6.62 | 8.23 / 7.44 |
| Weakest type tint on paper / surface | Green, 5.43 / 4.90 | Pink, 8.26 / 7.47 |
| Paper on ink (button, "today" tag) | 15.98 | 16.57 |

Full inks on light paper measure 2.5 to 4.1:1. That is why they are decorative only and always sit beside text that carries the meaning.

## Type

**Families:**
- **Bricolage Grotesque**, weights 400 to 700, optical size 12 to 96. It sets everything you read.
- **DM Mono** 400/500. It sets times, prices, dates and labels.
- Both load from Google Fonts. Production should self-host them.

**Rules:**
- No weights under 400.
- No uppercase labels and no positive tracking. The only tracking is −0.01em to −0.02em on headings.

**Base size `--b`:** 15px under 640px, 16px from 640px. The scale ratio is 1.2.

| Token | Phone | ≥640px | Use |
|---|---|---|---|
| `--t--1` | 12.5px | 13.3px | Mono labels, prices, captions, colophon |
| `--t-0` | 15px | 16px | Body, notes, venue line |
| `--t-1` | 18px | 19.2px | Artist names, lede, brand |
| `--t-2` | 21.6px | 23px | Day headings, issue dates, album titles |
| `--t-3` | 25.9px | 27.6px | Section headings, artist name in the credits sheet |
| `--t-display` | 37.3px | 38.4px (min of `--b`×2.488 and 2.4rem) | The issue number, once per page |

**Line heights:** tight 1.15, text 1.5, prose 1.55.

**Measure:** prose is capped at 68ch.

## Space, layout, radius

**Spacing** follows a 4px grid:

| Token | Size |
|---|---|
| `--s-1` | 4px |
| `--s-2` | 8px |
| `--s-3` | 12px |
| `--s-4` | 16px |
| `--s-5` | 20px |
| `--s-6` | 24px |
| `--s-7` | 32px |
| `--s-8` | 48px |
| `--s-9` | 64px |

**Page:** `--page` is 70rem. `--gutter` is 16px on phones and 40px from 640px.

**Breakpoint:** 640px (40rem). There is only one.

**Phones (under 640px):**
- **Board row:** a time column (3.75rem) next to the artist, venue and price. The why and the actions sit beneath, in the second column.
- **Credits sheet:** a bottom sheet, up to 90dvh tall.

**640px and up:**
- **Cover:** a 7:5 grid, image then text.
- **Board row:** three columns.
  - time, 5.5rem;
  - artist, venue and price;
  - the picker and the why, as prose.
- **Albums:** an 11rem side column for the tag, label and year.
- **Archive:** 4 columns.
- **Colophon:** 2 columns.
- **Credits sheet:** a right-hand panel, min(34rem, 100vw) wide.

**Order inside a board row** is fixed: day, time, artist, venue · neighborhood, price, picker, one-line why.
- The picker shows only for owner picks: the ★ stamp plus "Cem's pick". Everything else is simply Cemoverse's selection and carries no label.
- The why is the note's first sentence in ink. The rest follows in ink 2.

**Radius:** `--r` is 0 everywhere. Round shapes exist only as SVG dots.

**Borders:**
- 2px ink for structure: the masthead, section tops, row-group tops, buttons and canvases.
- 1px rule between rows.
- 3px ink on top of the phone sheet.

**Never used:** shadows, glows, blur or CSS gradients.

**Focus:** a 3px outline in `--c-ink` with a 2px offset. Touch targets are at least 44px tall.

## Motion

| Token | Value | Use |
|---|---|---|
| `--m-fast` | 120ms | Hover and press colour swaps on buttons and cards |
| `--m-sheet` | 240ms, ease-out | Credits sheet entrance: 1.5rem rise on phones, 1.5rem slide-in on desktop |
| Shader breath | `0.07 × sin(t × 0.5 + …)` | Dot size slowly breathes on the cover and the sheet header |

With `prefers-reduced-motion`, all transitions and animations are off and every shader shows one deterministic still frame (t = 40 + seed × 100).

## Phone looseness (under 640px only)

| Element | Treatment |
|---|---|
| Cover number | Ink B copy offset by (0.05em, 0.03em), overprinted with `--c-blend` |
| Cover print | Rotated −0.6° (grows 1.4px per side, inside the 16px gutter) |
| Registration marks | Ink B mark offset by (2px, −1.5px) |
| ★ stamp | Rotated −9° |
| Day mark | Ink B dot offset by (2px, 1px) |
| Halftone breaks | 24px bands between sections, one row of dots per ink, shrinking left to right, seeded by the issue |

From 640px up, all of these are aligned or hidden, and shader misregistration drops to 0.45×.

## Shader parameters (Grain)

**Rendering:** raw WebGL 1 on a fullscreen triangle, with one program for the cover, the credits-sheet header and the back-issue covers.

**Inputs:**

| Uniform | Meaning |
|---|---|
| `uShows[16]` | One vec4 per show: `(night/6, hourNorm, slotWeight, isOwnerPick)` |
| `uSeed` | A hash of `weekId:events:nights:stars:mix%` |
| `uA`, `uB` | Ink A and ink B |
| `uBg` | Paper |
| `uDark` | 0 on light paper, 1 on black stock |
| `uMis` | Misregistration amplitude |

`hourNorm` maps 12:00 to 0 and 04:00 the next day to 1. The slot weights are standout 1, strong 0.82, closer 0.72, alternate 0.6.

**The image:**
- **Halftone cell:** `max(5px, min(w, h) / 34)`.
- **Screen A:** 15° (0.2618 rad), offset by `(0.22, −0.13) × cell × (0.5 + seed) × uMis`.
- **Screen B:** 75° (1.309 rad), with the cell scaled by 1.06.
- **Dot size:** radius `sqrt(density) × 0.66` of the cell, with a 1.2px antialias.
- **Base density:** fbm, 4 octaves.
  - ink A: `fbm(p × 2.2) × 0.55 − 0.12`;
  - ink B: `fbm(p × 1.7) × 0.5 − 0.15`.
- **Each show** adds a Gaussian at x = 0.1 + 0.8 × night and y = 0.15 + 0.7 × (1 − hour).
  - **Radius:** `0.10 + 0.12 × slot + 0.06 × pick`.
  - **Early vs late:** early sets go to ink A and late sets to ink B, crossing over through `smoothstep(0.35, 0.65, hour)`.
- **Grain:** ±0.03 hash noise.
- **Overprint:** dots are drawn at 0.92 opacity. Light paper uses multiply. Black stock uses additive mixing, minus 0.6 × A × B overlap.

**`uMis` by viewport:**

| Viewport | `uMis` |
|---|---|
| Under 640px | 1.0 |
| 640px and up | 0.45 |

**Runtime and fallbacks:**
- **Pixel ratio:** capped at 2.
- **When the loop runs:** only while the canvas is visible and the tab is shown, and never when motion is reduced.
- **Without WebGL:** the same two screens are drawn as Canvas 2D arcs, as a still.
- **Back-issue covers:** painted once by an offscreen renderer.
- **Text:** the shader never sits behind text. The canvases are `aria-hidden`, and the figure caption describes the cover.

**Albums carry no category tags** (owner, 2026-12-25): no new/old/classic labels.

### Interaction (cover shader)
- **Pointer / finger:** within ~0.14 of the cursor, both screens' dots swell (ink A +0.42, ink B +0.28) and push outward, and the two screens separate a little more, like ink squeezed under a roller. Eases in and out at 8% per frame.
- **Scroll:** ink A drifts down and ink B up (parallax, 5 and 3 cells per 0.0018·scrollY), and misregistration widens with scroll speed, settling back when you stop.
- Off under `prefers-reduced-motion` and in still frames (archive covers, no-WebGL fallback).
