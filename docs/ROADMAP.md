# Roadmap and handoff

**This document:** where the project stands, what comes next, what waits on the owner, the known gaps, and
maintenance notes for fragile parts. Entries carry their date. **Not here:** how a feature works (SPEC; this
file names it and points there), how to edit data (`docs/DATA.md`), facts about the game
(`docs/GAME-NOTES.md`), and why one piece of code is written the way it is (a comment next to that code).
**Which document holds what:** README "Documentation".

## Current state

The published regions and the features below work and were verified by the owner in a real browser (Chrome,
DevTools mobile emulation included). The Mixed Area and City of Slaughter are still drafts (SPEC §4.1
`draft`).

**Site.** Live at <https://gnbezerra.github.io/soul-land-map/> (GitHub Pages), deployed by CI after the
checks pass (README "CI and deploy").

**Regions.** Where each region's data came from and how it was checked: `docs/DATA.md` "Region sources". The
game's counts: `docs/GAME-NOTES.md` "Exploration counts".

| Region | State |
| --- | --- |
| Nuoding City Area | published, the first region |
| Suotuo City Area | published on 2026-11-16 |
| Xing Dou Great Forest | published on 2026-11-22 |
| Tian Dou City Area | published on 2026-11-23 |
| Sunset Forest | published on 2026-11-24 |
| Mixed Area of Xing Dou Forest | draft since 2026-12-08; the High-Level Chests, its location-specific tags and height notes wait on the owner ("Waiting on the owner") |
| City of Slaughter | draft since 2026-12-19; its location-specific tags and height notes wait on the owner ("Waiting on the owner") |

**Features.**

- Data pipeline, CSV → JSON (`tools/build_data.py`), with validation and id stability checks; the game tables
  reader (`tools/game_data.py`). Both in `docs/DATA.md`.
- Interface (SPEC §7): sidebar with counters, entry and item lists, "Show only this", the exploration value
  with milestones, types hidden by default with a hint and a nudge; popups with tags, note, "Show solution",
  type-specific fields and "Copy link"; deep links; the game's sprites as markers, sized by importance; Divine
  Trial layers (SPEC §4.6); a bottom sheet and a drawer on phones.
- Progress and settings in localStorage, with backup export and import (SPEC §6).
- The published version under the sidebar's disclaimer: the day the data last changed and the commit (SPEC
  §7.1).
- "Report a problem" above the sidebar's disclaimer, a new GitHub issue filled in with the open marker and the
  version (SPEC §7.1).
- i18n: en/pt/zh UI with a language selector (SPEC §5).
- A map can open on part of its image (`view` in `data/maps.json`, SPEC §4.1): Xing Dou
  Great Forest opens on its points, in the corner not under fog.

**Tests.** The checks in README "Checks" run on the owner's machine and in CI. The browser test drives
headless Chrome with the real vendored Leaflet and covers:

- every icon on its image pixel, measured against the tiles, at two zooms;
- each other map by its link: its tiles, markers and region selector, and the view it opens on;
- every marker's popup in en and pt, the found button and Divine Trial progress;
- reloads, the storage migration and the backup import;
- popup placement on desktop, mobile and landscape, and the bottom sheet;
- a pinch through Leaflet's touch handler;
- console errors.

Not covered: real wheel and double-click zoom and the browser's native pinch, because synthetic input does not
zoom headless Chrome. Check them by hand.

## Next steps

In this order, agreed with the owner on 2026-11-15: the next region comes before rewards, because a new map
helps players more, and rewards need a lot of data collected in-game.

1. **Publish the last two regions**, the Mixed Area and City of Slaughter, once the owner's data for them is
   in ("Waiting on the owner"; `docs/DATA.md` "Adding a region", step 11). Then the marker density at full
   size, decided once for every region ("Known gaps").
2. **`links` in the popup**, needed by Suotuo's Ownerless Objects (SPEC §4.7) and other markers: the popup
   for Ownerless Objects encounter lists its three chests (found or not, with "Show on map"), and each
   chest's popup names the encounter. Needs a preview.
3. **Tags in the sidebar**, then a tag filter (e.g. only the chests that need the Grappling Hook; the tags are
   in the data already). Needs a preview.
4. **Rewards, items and loot** (SPEC §4.8): popup rewards with icons, including the Divine Trial layer
   rewards.
5. **Icon leftovers**: sharper major icons on 2x screens if the softness shows ("Known gaps").

## Waiting on the owner

| Region | What | Why |
| --- | --- | --- |
| Nuoding | which normal chests have the 2, 5 and 10 blue gem looks | the loot (`docs/GAME-NOTES.md` "Loot observed in-game") |
| Nuoding | final names of the respawned-chest entries, and a native speaker for their ZH | they are provisional |
| Mixed Area | the 3 High-Level Chests: their positions checked, and notes or howtos for their puzzles | the tables do not have the puzzles; 2 needed level 60, which the owner has passed (2026-12-19) |
| Mixed Area | the location-specific tags (`wind_chime_feather` on the chests up high, among others) and height notes | the tables do not have them |
| City of Slaughter | the location-specific tags and height notes | the tables do not have them |
| all | the `double_jump` tag on the markers that need it | the tables do not have it |
| all | a native review of the ZH UI strings | they are the site's own translations |

## Known gaps

- **Expected `build_data.py --check` warnings today:** none for Nuoding, Suotuo, Xing Dou Great Forest,
  Sunset Forest and the Mixed Area. For Tian Dou, its portal to `dragon-island`, a map not in `maps.json` (it
  never will be, SPEC §4.9). For City of Slaughter, its portals to `hell-road` and `hell-arena`, quest areas
  with no map (never in `maps.json` either, SPEC §4.9).
- **Suotuo looks crowded at the whole-map view.** Marker size follows the tile zoom (full size from
  `maxNativeZoom` up), not the game's scale. Suotuo has 1.65 image px per game unit at its native zoom against
  Nuoding's 3.57, so at full size its markers sit about 2.2 times closer together on screen. On a phone
  (Samsung A55, 2026-11-16) chests overlap in the city centre and the north-west, and one zoom step separates
  them. The owner chose to leave it until every region is in, so the marker scale is decided once for all of
  them. The way then: base the marker scale, and the zooms that frame markers, on px per game unit instead of
  the native zoom.
- **A map with no data** shows an empty sidebar and a `0/0` exploration value (a new draft map, before its
  data).
- **Switching the language reloads the page**, so the map goes back to the whole-map view (an open marker
  opens again through its deep link). The owner judged it minor (2026-11-15); keeping the view would mean
  saving and restoring it across the reload.
- **Major markers may look soft on 2x screens:** the source sprites are 43–57 px and major markers are drawn at
  38 px. The owner accepted fixing that later (sharpen or redraw larger) if it shows.
- **The book's glow is faint**, because its category color is grey.

## Maintenance notes

The fragile parts, and what was measured about them. The code next to each one has the short version.

### Tile seams

Seen on the owner's Samsung A55 (2026-11-16) and fixed in `css/style.css`: each tile is drawn 1 px larger than
the grid and blends normally, instead of with Leaflet's `mix-blend-mode: plus-lighter`.

- **Cause.** A tile edge that falls between device pixels (zooms of x.5; the A55's 2.8125 pixel ratio) is
  drawn half transparent on both tiles. plus-lighter adds it to what is behind: the previous zoom level, which
  Leaflet keeps for a while (light lines), or the map's background (dark lines).
- **Measured** in headless Chrome at pixel ratios 2, 2.8125 and 3, on both maps, at every 0.5 zoom step:
  lines 20–48 levels brighter or darker than their neighbours before the fix, none after.
- **Cost.** A tile's image stretches by 1/256: up to 1 CSS px at its far edge, 2 px at Suotuo's zoom 4.
- **Checked on the phone.** The dark lines at whole zooms seen on the phone did not reproduce in headless
  Chrome (GPU compositing differs). The owner checked the fix on the A55 (2026-11-17), at the buttons' whole
  zooms and at fractional pinch zooms: no seams left.
- The browser test's icon placement check measures the grid step, not the drawn width.

### Markers hidden during a pinch

Leaflet moves every marker on each pinch frame (the +/- buttons and the wheel animate the whole pane once),
and pinch stuttered on a mid-range phone (Samsung A55, 2026-11-15).

- **Measured** in headless Chrome with the CPU slowed 4x: a simulated pinch took ~133 ms per frame with the
  icons, ~60 ms with the old circles and 17 ms with no markers.
- On the phone, dropping the CSS filters helped a little, and hiding the markers during the pinch made it
  fully smooth, so the filters stay.
- If markers must stay visible while pinching, the way is drawing them on a canvas (a large rewrite).

### The bottom sheet

The sheet is Leaflet's popup element moved into `#map-wrap` (`js/sheet.js`).

- Leaflet keeps writing the floating position inline, hence the `!important` in `.mk-sheet`.
- Leaflet's `.leaflet-container`-scoped styles (the close button) no longer apply there, so the sheet styles
  them itself.
- It has no grabber bar on purpose: it cannot be dragged.
- If a Leaflet update breaks it, look there first. Checked by the owner on a Samsung A55 (2026-11-15):
  framing, ring, scrolling with the button in view, pillar, closing, rotation.
