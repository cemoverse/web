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
| `--c-surface` | `#E2E5E7` | `#19191B` | Today cell, records-to-rooms box, canvas and album-art placeholder. |
| `--c-ink` | `#141517` | `#ECEDEE` | Body text, rules, buttons, focus ring. |
| `--c-ink-2` | `#4A4E53` | `#A6A9AD` | Secondary text: support acts, notes after the first sentence, series lines, album "via" lines, hints. |
| `--c-rule` | `#BAC0C5` | `#2E2F32` | 1px row dividers. Never used for text. |
| `--c-scrim` | `rgba(20,21,23,.5)` | `rgba(0,0,0,.6)` | Backdrop behind the credits sheet. Flat, no blur. |
| `--c-blend` | `multiply` | `screen` | How ink marks overprint each other. |

### Riso inks and the weekly rotation

20 two-ink combos rotate one per week: combo = (ISO week + 8) mod 20, so 2026-w52 is combo 1. `?combo=N` previews combo N on the current issue. The page sets `--c-ink-a`, `--c-ink-b`, `--c-ink-a-text` and `--c-ink-b-text` at runtime. Hex values and type tints live in the page's `INKS` table.

**The combo rule:** ink A is the dark ink, at least 3:1 on light paper. Ink B is at least 1.5:1 against ink A. No ink appears in more than two combos.

**Keyline:** when ink B is under 1.8:1 on the current paper, ink-B marks (`.ib`) get a 1px `--c-ink-a` keyline, and today's underline in the day jump switches to ink A. This only happens on light paper (combos 3, 4, 6, 9, 13, 14, 15 and 17).

Contrast ratios (WCAG relative luminance). Light paper is `#EEF0F1`, dark paper `#0D0D0E`.

| # | Ink A | Ink B | A / light | B / light | A / B | A / dark | B / dark | Keyline |
|---|---|---|---|---|---|---|---|---|
| 1 | Blue | Fluorescent Pink | 4.14 | 2.70 | 1.53 | 4.11 | 6.30 |  |
| 2 | Teal | Orange | 3.98 | 2.47 | 1.61 | 4.27 | 6.88 |  |
| 3 | Federal Blue | Sunflower | 6.44 | 1.55 | 4.16 | 2.64 | 10.98 | yes |
| 4 | Burgundy | Mint | 5.19 | 1.44 | 3.60 | 3.27 | 11.78 | yes |
| 5 | Hunter Green | Bright Red | 4.96 | 3.03 | 1.63 | 3.43 | 5.60 |  |
| 6 | Purple | Yellow | 4.80 | 1.09 | 4.39 | 3.54 | 15.54 | yes |
| 7 | Medium Blue | Fluorescent Orange | 6.18 | 2.29 | 2.70 | 2.75 | 7.42 |  |
| 8 | Lake | Bubble Gum | 5.86 | 2.00 | 2.93 | 2.90 | 8.49 |  |
| 9 | Burgundy | Aqua | 5.19 | 1.69 | 3.07 | 3.27 | 10.05 | yes |
| 10 | Plum | Kelly Green | 4.81 | 2.26 | 2.12 | 3.53 | 7.51 |  |
| 11 | Marine Red | Cornflower | 3.62 | 2.23 | 1.62 | 4.70 | 7.63 |  |
| 12 | Moss | Fluorescent Pink | 4.48 | 2.70 | 1.66 | 3.80 | 6.30 |  |
| 13 | Brown | Aqua | 4.61 | 1.69 | 2.73 | 3.68 | 10.05 | yes |
| 14 | Grape | Melon | 5.23 | 1.62 | 3.23 | 3.25 | 10.52 | yes |
| 15 | Blue | Sunflower | 4.14 | 1.55 | 2.67 | 4.11 | 10.98 | yes |
| 16 | Purple | Green | 4.80 | 2.69 | 1.79 | 3.54 | 6.32 |  |
| 17 | Crimson | Mint | 3.07 | 1.44 | 2.13 | 5.53 | 11.78 | yes |
| 18 | Brown | Cornflower | 4.61 | 2.23 | 2.07 | 3.68 | 7.63 |  |
| 19 | Federal Blue | Kelly Green | 6.44 | 2.26 | 2.84 | 2.64 | 7.51 |  |
| 20 | Indigo | Turquoise | 7.02 | 2.56 | 2.74 | 2.42 | 6.63 |  |

**Changes on 2026-12-25:**
- Combo 5 was Green + Bright Red (1.13:1 apart). It is now Hunter Green + Bright Red.
- Combo 8 was Hunter Green + Scarlet, a near-copy of the old combo 5. It is now Lake + Bubble Gum.
- Combo 10 was Violet + Kelly Green (no ink at 3:1; 1.32:1 apart). It is now Plum + Kelly Green.
- Combo 14 was Federal Blue + Orange. It is now Grape + Melon.
- Combo 17 was Burgundy + Sunflower. It is now Crimson + Mint.
- Combo 20 was Orange + Violet (1.21:1 apart). It is now Indigo + Turquoise.
- Combos 9, 16, 18 and 19 were reordered so the dark ink is ink A.
- Scarlet and Violet left the table. Lake, Bubble Gum, Plum, Grape, Melon, Crimson, Indigo and Turquoise joined it.

### Where ink may go

**Full ink goes on marks only:**
- the cover shader;
- the ★ stamp;
- day marks (two overlapping dots);
- section marks (two overlapping squares);
- registration marks;
- halftone breaks;
- the records-to-rooms arrow;
- the album-art duotone.

**Type tints** (`--c-ink-a-text`, `--c-ink-b-text`) go on:
- the issue number;
- "★ Cem's pick";
- link, Listen and breadcrumb underlines, with ink B's tint on hover.

**Body text** is always `--c-ink` or `--c-ink-2`. Text is never set in ink on ink.

### Contrast (WCAG 2.2 AA), checked for every text pair

| Text pair | Light | Dark |
|---|---|---|
| Ink on paper / surface | 15.98 / 14.44 | 16.57 / 14.98 |
| Ink 2 on paper / surface | 7.33 / 6.62 | 8.23 / 7.44 |
| Weakest type tint on paper / surface | Purple, 5.09 / 4.60 | Teal, 5.10 / 4.61 |
| Paper on ink ("today" tag) | 15.98 | 16.57 |

Each type tint is at least 4.6:1 on paper and on surface in its theme. On light paper the full inks run from 1.09:1 (Yellow) to 7.02:1 (Indigo), which is why they never carry text.

## Type

**Families:**
- **Bricolage Grotesque** at 400 and 600, optical size 12 to 96. 700 is reserved for the issue number. It sets everything you read.
- **DM Mono** at 400. It sets times, dates, counts and small labels.
- Both load from Google Fonts. Production should self-host them.

**Rules:**
- Weights are 400 and 600 only. The single exception is `.issue` at 700.
- No uppercase labels and no positive tracking. The only tracking is −0.01em to −0.02em on headings.

**Base size `--b`:** 15px under 640px, 16px from 640px. The scale ratio is 1.2.

| Token | Phone | ≥640px | Use |
|---|---|---|---|
| `--t--1` | 12.5px | 13.3px | Mono labels, captions, colophon, Listen, + Calendar |
| `--t-0` | 15px | 16px | Body, notes, venue line |
| `--t-1` | 18px | 19.2px | Artist names, lede, brand |
| `--t-2` | 21.6px | 23px | Section headings, day headings, issue dates, album titles |
| `--t-3` | 25.9px | 27.6px | Artist name in the credits sheet |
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

**Fixed sizes:**

| Token | Size | Use |
|---|---|---|
| `--tap` | 2.75rem (44px) | Minimum hit area for every control |
| `--mk-s` | .75rem | Small marks: theme box, registration mark, arrow height |
| `--mk-m` | 1.25rem | Medium marks: ★ stamp, section mark, day mark, arrow width |
| `--rule-heavy` | 3px | Phone sheet top border, today's underline |
| `--focus-w` / `--focus-o` | 3px / 2px | Focus outline and offset |

**Page:** `--page` is 70rem. `--gutter` is 16px on phones and 40px from 640px.

**Breakpoint:** 640px (40rem). There is only one.

**Phones (under 640px):**
- **Cover:** the print crops to 2:1 (4:3 from 640px up).
- **Issue order:** cover print, then the week number, dates and count, then the tonight line and day jump, then the lede, then the meetup note, then everything else.
- **Show row:** a time column (3.75rem) next to the artist and venue. The why and the actions sit beneath, in the second column.
- **Credits sheet:** a bottom sheet, up to 90dvh tall, with a second Close button at the bottom.

**640px and up:**
- **Cover:** a 7:5 grid, image then text.
- **Show row:** three columns.
  - time, 5.5rem;
  - artist and venue;
  - the pick label and the why, as prose.
- **Albums:** an 11rem side column for the cover, label and year.
- **Previous transmissions:** 4 columns.
- **Credits sheet:** a right-hand panel, min(34rem, 100vw) wide.

**Order inside a show row** is fixed: time, series line, artist, venue · neighborhood, pick label, why, then the actions (+ Calendar, Listen, Tickets & info). There is no price line.
- The series line is mono `--t--1` in `--c-ink-2`, above the artist. It shows only for named nights (Disco Tehran, a Composers' Showcase, the Solstice), from the event's `series` field, which repeats words already in the event title.
- The row's note is the event's `note` field. The cover count reads "10 shows · 5 nights" and adds "· N ★ picks" only when there are picks.
- In Cem's picks, the copied row has no ids. Its day and date link to the show's row in the week.
- The pick label shows only for owner picks: the ★ stamp plus "Cem's pick".
- The why is the note's first sentence in ink. The rest follows in ink 2.

**Supporting artists** are each their own link: inline-block, with vertical padding and matching negative margins so the hit area reaches 44px while the line still reads as text. The "+N more" summary uses the same trick.

**The week:**
- "Today" is the reader's date in America/New_York, computed on the device.
- During the issue's week, past nights fold into a closed `<details>` labelled "Earlier this week".
- A fresh visit with no hash scrolls to tonight, or to the next night with shows. The scroll is smooth unless motion is reduced.
- `scroll-padding-top` is the measured height of the sticky day jump (`--jump-h`, about 90px) plus 8px.

**Section order:** cover, meetup note, day jump, Cem's picks, This week, Albums of the week, Guides, Previous transmissions, Colophon.

**Hidden until built:** the ★-picks calendar subscription shows only with at least one pick and `D.published` true. Previous transmissions show only weeks that are live (tiles render when `D.published` is true); with none, the section and its break stay hidden. "If you like" cards stay hidden until `D.show_related`.

**Colophon:** the About line ("Cemoverse is Cem's weekly short list of NYC shows."), this week's inks, the album artwork credit and the Instagram link.

**Credits sheet:** the appearances list is headed "On Cemoverse once" or "On Cemoverse N times". The week line under the section heading reads "Tap an artist for their history here."

**Radius:** `--r` is 0 everywhere. Round shapes exist only as SVG dots.

**Borders:**
- 2px ink for structure: the masthead, the day jump's bottom edge, section tops, the theme and Close buttons, and canvases.
- 1px ink on top of each group of rows (`.rows`, the album list, sheet subheads).
- 1px rule between rows.
- `--rule-heavy` ink on top of the phone sheet.

**Text buttons:**
- **Listen** has no box. It has a 2px underline in `--c-ink-a-text` and a min-height of `--tap`.
- **+ Calendar** is quieter: `--c-ink-2` with no underline until hover or focus.

**Never used:** shadows, glows, blur or CSS gradients.

**Focus:** a 3px outline in `--c-ink` with a 2px offset.

## Album art

- **Duotone:** an inline SVG filter. `feColorMatrix` saturate 0, then an `feComponentTransfer` table.
  - Light paper: darker ink → lighter ink → paper.
  - Dark paper: paper → darker ink → lighter ink. Highlights stay bright on black stock.
- **Rebuilt** whenever the theme or the combo changes. Filter ids are versioned so browsers repaint.
- **Ink-B pass:** a second, ink-B-only gradient map of the same cover sits on top at 30% opacity, blended with `--c-blend`.
- **Full color:** tapping a cover drops both filters (`aria-pressed`). The first cover carries a small "Tap a cover for color" hint in `--c-ink-2`.
- **Via:** when an album has a `via` field, a mono `--t--1` "via {source}" line sits under its blurb.

## Motion

| Token | Value | Use |
|---|---|---|
| `--m-fast` | 120ms | Hover and press color swaps |
| `--m-sheet` | 240ms, ease-out | Credits sheet entrance: 1.5rem rise on phones, 1.5rem slide-in on desktop |
| `--m-breath` | 10s, ease-in-out, alternating | Album duotone breath |
| Shader breath | `0.035 × sin(t × 0.5 + …)` | Dot size slowly breathes on the cover and the sheet header |

With `prefers-reduced-motion`, all transitions and animations are off, every shader shows one deterministic still frame (t = 40 + seed × 100), and tilt is ignored.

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
| `uPtr` | Pointer position and strength |
| `uScr` | Scroll drift and scroll speed |
| `uTilt` | Smoothed device tilt, −1 to 1 per axis (phones only) |

`hourNorm` maps 12:00 to 0 and 04:00 the next day to 1. The slot weights are standout 1, strong 0.82, closer 0.72, alternate 0.6.

**The image:**
- **Halftone cell:** `max(5px, min(w, h) / 34)`.
- **Screen A:** 15° (0.2618 rad), offset by `(0.22, −0.13) × cell × (0.5 + seed) × uMis`.
- **Screen B:** 75° (1.309 rad), with the cell scaled by 1.06.
- **Dot size:** radius `sqrt(min(density, 0.72)) × 0.66` of the cell, with a 1.2px antialias. The 0.72 clamp keeps dense areas from closing up into solid ink.
- **Base density:** fbm, 4 octaves.
  - ink A: `fbm(p × 2.2) × 0.55 − 0.12`;
  - ink B: `fbm(p × 1.7) × 0.5 − 0.15`.
- **Each show** adds a Gaussian at x = 0.1 + 0.8 × night and y = 0.15 + 0.7 × (1 − hour).
  - **Radius:** `0.10 + 0.12 × slot + 0.06 × pick`.
  - **Contribution:** `b × 0.8` to its own ink plus `b × 0.04` to both.
  - **Early vs late:** early sets go to ink A and late sets to ink B, crossing over through `smoothstep(0.35, 0.65, hour)`.
- **Grain:** ±0.03 hash noise.
- **Overprint:**
  - Light paper multiplies, with dots at 0.92 opacity.
  - Black stock uses a screen blend: `bg + (1 − bg) × (1 − (1 − A·a·0.85) × (1 − B·b·0.85))`.
  - The Canvas 2D fallback mirrors the clamp, the contributions and the 0.85 dark opacity.

Checked with the CPU port, 2026-12-25:
- Light combos 2, 5, 8, 14, 16 and 19 have no pixels under 0.12 luminance (minimum 0.16).
- Dark combos 4, 9, 11, 13 and 18 have no pixels over 0.85 luminance (maximum 0.82).

**`uMis` by viewport:**

| Viewport | `uMis` |
|---|---|
| Under 640px | 1.0 |
| 640px and up | 0.45 |

**Runtime and fallbacks:**
- **Pixel ratio:** capped at 1.5.
- **Frame rate:**
  - The loop runs only while the canvas is visible and the tab is shown, and never when motion is reduced.
  - When idle, the cover keeps a slow breath rendered at about 12fps.
  - Pointer, scroll or tilt activity switches to the full frame rate. The loop eases back to 12fps 1.5s after the last activity, once the pointer, scroll and tilt effects have settled.
- **Without WebGL:** the same two screens are drawn as Canvas 2D arcs, as a still.
- **Back-issue covers:** painted once by an offscreen renderer.
- **Text:** the shader never sits behind text. The canvases are `aria-hidden` and carry no caption.

**Albums carry no category tags** (owner, 2026-12-25): no new/old/classic labels.

### Interaction

**Pointer or finger on the cover:** within ~0.14 of the cursor, both screens' dots swell (ink A +0.42, ink B +0.28) and push outward. The two screens separate a little more, like ink squeezed under a roller. The effect eases in and out at 8% per frame.

**Scroll:** ink A drifts down and ink B up (parallax: 5 and 3 cells per 0.0018·scrollY). Misregistration widens with scroll speed and settles back when you stop.

**Tilt (phones only):**
- Input is `deviceorientation` (gamma for x, beta for y), relative to the first reading, so any resting angle reads as neutral.
- ±20° gives full travel. The two screens move ±1.5 cells in opposite directions, and misregistration shifts by 0.3 cell. Each renderer low-pass filters the tilt at 0.1 per frame, clamped to ±1.
- Android and other browsers attach without a prompt. On iOS, `DeviceOrientationEvent.requestPermission()` is called only on the first tap on the cover itself. A denial is silent.
- Tilt is off on desktop (640px and up), under reduced motion, and whenever the cover is off-screen or the tab is hidden (the loop is paused then).
- The album covers' ink-B pass gets a shared ±0.5px nudge from the same tilt, eased by a 0.4s transition.

**Album duotone breath:**
- The ink-B pass drifts under 1px of misregistration on a 10s ease-in-out loop that alternates direction.
- Each cover's phase is offset, so they never pulse in sync.
- A cover animates only while it is in view (IntersectionObserver).
- The breath is off under reduced motion and when the cover is tapped to full color.
- It is meant to be felt, not seen, and matches the cover's idle breath.

**Off** under `prefers-reduced-motion`, and in still frames (archive covers, no-WebGL fallback).

## Modules

Modules are optional parts of the system. Each issue switches them on through its data. **When a module's data is absent, it renders nothing: no heading, no empty state, no placeholder.** Modules use only the tokens above: no new fonts, colors, radii or shadows.

### Find me at this show

One show a month where Cem meets readers before the set.

**Data:** `issue.meetup`. All fields are strings.

| Field | Required | Meaning |
|---|---|---|
| `event_id` | yes | Id of a show in this issue's `events`. If the id does not match a show, nothing renders. |
| `meet_time` | no | `HH:MM`, 24-hour, New York time. |
| `meet_spot` | no | Where to look, e.g. "the Atrium bar". Defaults to the venue name. |
| `note` | no | The note, in Cem's own words. If it is missing, the page writes "Come say hi. I'll be at {meet_spot} from {meet_time}, before {headliner}." |
| `rsvp_url` | no | An external link (the site is static). Without it there is no RSVP link. |

**When it renders:**
- **Note block:** after the cover and before the day jump (on phones, after the lede). It comes down once the show's night has passed in New York.
- **Row marker:** on that show's row, under the venue line: two small ink dots and "Find me here from {time}". It stays all week.
- `?meetup=0` previews the issue without the module.

**Look:**
- The block is a `--c-surface` box with a 1px `--c-ink` top rule, capped at `--measure`. It carries the two-dot day mark, which takes the phone ink-B offset.
- Inside, in order:
  - a mono `--t--1` label, "Find me at this show", in `--c-ink-2`;
  - the show (day, date and venue) at `--t-1` 600, linking to its row;
  - the note at `--t-0`;
  - "DM me on Instagram" (the `.out` link style, to `rsvp_url`), then "Cem" in mono `--c-ink-2`.
- The row marker is mono `--t--1` in `--c-ink-2`, with `--mk-s` dots.

**Copy rules:**
- Warm and low-key, like a note on a record-shop counter. Use first person. Keep it to one or two short sentences.
- Say where and when, then stop. Don't use exclamation marks, hype or "don't miss".
- The note is signed "Cem". Everything else on the page keeps the "Cemoverse" voice.

### Moved up

A one-line remark when an act Cemoverse covered in a small room now plays a bigger one.

**Data:** `artist.moved_up = {venue, year}`. `venue` is the earlier room, as a display name. `year` is a number.

**When it renders:**
- The export writes `moved_up` only when the current venue's size tier is above the earlier venue's. The page never works out tiers itself: if the field is present, the line shows.
- **On a show row:** one line under the venue, for the first flagged artist on the bill.
  - For a headliner, it reads "Last on Cemoverse at {venue}, {year}."
  - For a support act, it reads "{Name}: last on Cemoverse at {venue}, {year}."
- **In the credits sheet:** the same sentence sits under the artist's name.

**Look:** mono `--t--1` in `--c-ink-2`. It gets no ink, no stamp, no arrow and no badge.

**Copy rules:**
- It is a fact, not a boast. Don't add "first", "we called it", "rising" or anything similar.
- The sentence is fixed. Only the venue and the year change.

### Guides

A page type for a short set of shows around a moment, e.g. "January: the showcase rush". It is a sibling of the issue: `guide-v3.html`.

**Data:**

```
guide = {
  id, title, dek, dates: {start, end}, intro,
  sections: [{title, note, event_ids | events[]}],
  inks?,          // ["Ink A", "Ink B"], one of the 20 combos
  issue_href?,    // back link; defaults to the current issue
  pool?,          // events that sections reference by event_ids
  sample?         // true only for illustrative data
}
```

- Events use the issue's event shape: `id`, `date`, `time`, `doors`, `time_tbd`, `venue: {name, neighborhood}`, `artists: [{name, role}]`, `ticket_url` and `info_url`.
  - `why` is the one- or two-sentence reason.
  - `weight` is optional (`standout`, `strong`, `closer` or `alternate`) and only shapes the cover.
  - `owner_pick` adds "★ Cem's pick".
- **Inks:** if `guide.inks` is missing, the guide uses the combo of the ISO week of `dates.start`. `?combo=N` previews a combo.
- **The issue lists guides in `issue.guides = [{id, title, dates, href}]`.** It shows a "Guides" section between Albums of the week and Previous transmissions only when that array has entries.

**When it renders:**
- **Cover:** the issue's riso shader, seeded from `hash(guide.id)`. Each pick places a dot cluster: x is its date across the guide's range, y its hour, as in the issue.
  - The kicker reads "This week's issue / Guide" and links back to the issue.
  - Then come the title (`--t-display` at 600; 700 stays reserved for the issue number), the date range at `--t-2`, a mono count ("6 picks in 3 sections"), the dek and the "Cemoverse" byline.
- **Intro:** prose, capped at `--measure`.
- **Sections:** the issue's section heading (two-square mark), the note as `.sec-sub`, then rows. Picks inside a section sort by date, then time. A section with no resolvable picks is dropped.
- **Row:** the issue's row component.
  - The time column stacks day, date and time.
  - Then come the artists, venue · neighborhood and the why (first sentence in ink, the rest in ink 2).
  - The actions are "+ Calendar" and "Tickets & info". There is no Listen button and no price line.
- **Colophon:** the About line, the inks ("Printed in two riso inks: X and Y."), "Back to this week's issue", and the Instagram link. The masthead carries Instagram and the theme toggle, as in the issue.
- Phone looseness, halftone breaks, reduced motion, no-WebGL fallback and tilt all behave as in the issue.

**Sample data:** `sample: true` shows one small "Sample" tag in the kicker. No other caveat appears on the page.

**Copy rules:**
- A short list, not a directory: six to twelve picks, each with a reason.
- Name the moment in the title. Section titles are short and plain ("The marathon nights", "Off the festival", "Late").
- No prices, no age limits, and no "best of" or ranking language.
- The public voice is "Cemoverse". Owner picks are "★ Cem's pick".
