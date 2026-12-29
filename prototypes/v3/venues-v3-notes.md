# Venues v3: notes

`venues-v3.html` is a prototype of a venue directory on a map, in the Grain v3 system. One file, no build step, no map tiles, no keys. It follows `grain-v3-tokens.md`; where the two disagree, the tokens file wins.

## The idea

The map is a two-ink riso print of the city, the kind of fold-out you would find stapled into a zine, not a street map.

- **Ink A** prints the land as a halftone screen at 15°. Each borough gets its own dot weight (Manhattan heaviest, Staten Island lightest), so the boroughs read without any border lines.
- **Ink B** prints where the week is: a patch of dots at 75° around every room with a show, bigger for more shows. Under a patch, ink A is knocked back by half so the overprint stays clean.
- **The coast** is one thin line per ink. The ink-B plate sits a little off register, and everything on that plate (its coast line, its dots, the second dot of every venue mark) slips together.
- **Venue marks** are the issue's day mark: two overlapping dots, one per ink, in three sizes (1, 2, 3+ shows). A room with nothing this week is a small hollow ring. The selected room gets a registration crosshair.
- **Labels** are small paper strips. Rooms with shows are set in 600, quiet rooms in 400 and `--c-ink-2`.

Water is bare paper. New Jersey is not drawn.

## What moves

- **The loose plate.** Ink B drifts a couple of pixels with the pointer (desktop), with tilt (phones), with scroll speed, and on a slow breath when idle.
- **Print-in.** The first time the map comes on screen, marks stamp in one by one, busiest first, and each second dot settles into place.
- **Tonight.** The ink-B dot of any room with a show tonight (New York date, worked out on the device) breathes, and its patch on the map swells a little in time.
- **Zoom.** The halftone is pinned to the map. Each time the zoom doubles, a new dot grows in between every pair, so zooming in looks like more dots printing in rather than a picture being stretched.

Under `prefers-reduced-motion` all of this is off and the map is one still frame. The loop runs only while the map is on screen and the tab is visible: full rate while something is moving, about 12 fps for the idle breath, nothing otherwise. Pixel ratio is capped at 1.5.

## Using it

- **Phone.** In the fitted view a vertical swipe scrolls the page; a sideways drag slides the map. Pinch, double-tap or `+` zooms; once zoomed in, one finger moves the map freely and `Fit` goes back. The map is never taller than 62% of the screen, so there is always page to grab.
- **Desktop.** Drag to move. A plain wheel scrolls the page; a trackpad pinch (or ctrl/cmd + wheel) zooms. Hover a mark for its card; click to keep it open.
- **Card.** Name, neighborhood and borough, this week's shows (day and title) and a "Tickets & info" link per show. On phones it docks to the bottom of the map; from 640px it sits beside the mark.
- **List.** The same venues by borough, then neighborhood. It is in the HTML, so it works without scripts (the map is hidden then). With scripts, each name becomes a button that finds the room on the map; the map and the list highlight the same room, and `#v-{slug}` links straight to one.
- **Keys and screen readers.** The map artwork, marks and card are hidden from assistive tech and hold no tab stops; every venue and every link is reached through the list. `+`, `−` and `Fit` are real buttons. Escape clears the selection.
- **Labels** never overlap each other or a mark. When there is no room, the lower-priority label waits until you zoom in. Marks that would sit on top of each other (Smalls and the Vanguard are a block apart) are nudged apart at low zoom; the nudge fades as you zoom.

Preview switches: `?combo=N` (1–20) for an ink pair, `?theme=dark|light`, `?today=YYYY-MM-DD` to move "tonight", `?gl=0` for the Canvas 2D version, `?still=1` for no motion.

## Data

The page reads one inline object, shaped the way a weekly export could write it:

```
{
  week: {id, label, starts, ends},
  sample,                      // true shows the small "Sample" tag
  venues: [{slug, name, neighborhood, borough, lat, lng,
            shows: [{id, title, date, info_url}]}]
}
```

- `shows` is this week's shows at that room, and may be empty. `date` is `YYYY-MM-DD`.
- `borough` is one of Manhattan, Brooklyn, Queens, Bronx, Staten Island.
- The ink pair comes from `week.id`, with the issue's rule: combo = (ISO week + 8) mod 20.
- The list markup is written from the same object. A real export would write both.

**What is sample data here**

- Shows, titles, dates and links come from the week 53 export (15 shows in 11 rooms).
- **All coordinates are sample coordinates**, placed by hand from each room's street address. They are good to a block or so and are not geocoded.
- Two rooms had gaps in the export and were filled by hand: Bar LunÀtico (no neighborhood or borough; set to Bed-Stuy, Brooklyn) and Signal (neighborhood was "3", no borough; set to East Williamsburg, Brooklyn).
- Twelve more rooms with no shows this week were added so the directory reads like one: Bowery Ballroom, Mercury Lounge, Le Poisson Rouge, Nublu, Minton's Playhouse, Public Records, Roulette, Union Pool, Elsewhere, Trans-Pecos, Bronx Music Hall, Snug Harbor Music Hall.

**What a real export needs that it does not have yet:** `lat` and `lng` for every venue, a neighborhood and a borough for every venue, and the venues with no shows this week (the directory, not just the week).

The page never shows room size, cost or age limits, and the data object does not carry them.

## The map shapes

Source: **NYC Open Data, "Borough Boundaries"** (dataset `gthc-hcne`, NYC Department of City Planning), which is public domain.

It was redrawn loose for this page: narrow inlets inside a borough filled, piers and slivers shaved off, islands under about 1 km² dropped, then simplified hard. What is inlined is about 700 coast points and 760 rough borough points, in 50 m units, around 8 KB. It is a drawing of the city, not a chart of it.

## How it is drawn

- **WebGL 1**, one fullscreen triangle, no library. Land tint comes from a 1024px texture painted once from the borough shapes; show patches are computed in the shader from up to 16 venues.
- **Without WebGL** the same two screens are drawn as Canvas 2D dots, as a still that redraws only when the view changes.
- The coast is inline SVG; marks and labels are plain elements moved with transforms.
- Fonts load from Google Fonts, as in the issue. Production should self-host them.

## Departures from the tokens

- **A second breakpoint.** The map and the list sit side by side only from 56rem; the tokens allow one breakpoint (40rem). Between the two, the page is a single column with desktop type.
- **The page title** is set at `--t-display` in 600, as the guide does. 700 stays reserved for the issue number.
- **Ink behind labels.** Labels sit on paper strips over the print so that text is never set directly on ink.

## Not checked

- A real phone: touch feel, pinch, the swipe-to-scroll handoff, tilt, and WebGL speed on a device. Everything was checked in desktop Chromium with phone emulation and software WebGL.
- Safari and Firefox.
- More than 16 rooms with shows in one week (the shader takes the 16 busiest for patches; marks and the list take any number).
