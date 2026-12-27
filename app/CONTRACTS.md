# Contracts between the files

Change this file first, then the code. Only the lead changes it.

## The page
Plain scripts in `web/src/`, loaded in the order in `web/index.html`: `core` first, `main` last. They share one scope, so a top-level name exists once in the whole app (`check_data.py` enforces it). No framework, no build step. Text goes in with `textContent`, never `innerHTML`. A list that scrolls outside the shared panels gets the class `scr`; everything else ignores the browser's own touch gestures.

**Shared state**
| Name | Meaning |
|---|---|
| `X` | `index.json`: parts, people, echoes, scenes |
| `U` | all 249 episodes in canvas order. `u.id` episode id, `u.i` index, `u.p` part, `u.g` first painting, `u.N` paintings, `u.s` seconds, `u.blank` still unpainted |
| `u.d` | after `await data(u)`: `shots [[t0,t1,painting]]`, `beats [[ref,[[text,start,end]]]]`, `tiles [[description,tag 0 text 1 inferred 2 imagined,[people]]]` |
| `mode` | `load`, `intro`, `canvas`, `walk`. Movie mode adds `movie`; the land uses `canvas` |
| `pos` | where the user is: `pos.u`, `pos.t` in episode seconds |
| `here` | the saved place |

**Functions to call**
`enter(u, k, {play, t, ref, keep, back: {label, go}})` go to a painting; `back` names where the back button leads. `start()`, `stop()`, `leave()`. `openSheet(name, title, low)`, `closeSheet()`, `toast(text)`. `glow([painting numbers])` lights paintings, `glow(null)` ends it. `overview()`, `overview2()` whole canvas, full or above a panel. `flyTo({x,y,z})`. `tileOf(number)`, `rect(u,k)`.

**Adding a panel:** `PANELS.name = function`, plus a button with `data-m="name"` in `#nav` (the lead adds it).

**Hooks:** `on(name, f)`. `ready()`; `place(u, t)` when the episode changes; `playing(bool)`; `under(S, visible)` and `over(S, visible)` draw on the canvas, where `S(x,y)` turns canvas units into screen pixels.

## Movie mode (movie.js)
- `openMovie(u, t)` and `closeMovie()`. `films.json`: `[{id, url, s, units: [[episode id, at, length]]}]`. Film second = `at + t`.
- Ways in: a **Watch** button while walking; turning a touch phone sideways while walking. Ways out: turn upright, swipe down, Escape, or the back control.
- Nothing on screen but the film. Controls appear on touch and fade after 3 seconds.
- Closing puts the user at the same moment: find the episode that holds the film second, then `enter(u, k, {t})`. Within half a second.
- The film's own captions are in the picture: draw no second text over it.
- On pause, show the picture's tag from the text, inferred or imagined.
- At the end of a film the next one starts. The Story (37 films) and the Companion (11) are two rows: the last film of each dissolves into the whole canvas.
- `canWatch(u)` says whether the film of an episode can be watched here and now. Hook `films` tells when that becomes known.
- Where films cannot play, such as in a claude.ai artifact, there is no Watch button. Never show a dead button.

## The land (land.js, land.json, map/)
`land.json`:
```
{ "source": "OpenBible.info Bible Geocoding Data, CC BY 4.0 ...",
  "places": { "a112427": {"name": "Bethlehem", "lon": 35.2076, "lat": 31.7043, "sure": "sure"} },
  "scenes": [ {"unit": "s08e01c", "t0": 0, "t1": 52.5, "place": "a112427", "why": "named", "ref": "Luke 2:4"} ] }
```
- `sure`: `sure`, `likely`, `disputed` (serious scholars disagree, such as Mount Sinai), `unknown`.
- `area: true` on a place means a region, river or sea: the point is only its middle, so draw no pin.
- `journeys` (optional): `[{id, name, sure, stops: [{place, unit, t0, ref}]}]`. Some stops have no scenes. Lines join stops in order and are not exact routes.
- `why`: `named` the text sets the scene there; `setting` carried on from an earlier verse; `vision` seen in a vision, not on the map; `none` no place is given, so `place` is null.
- `ref` is the verse that proves it. A place that is only *mentioned* is not where the scene happens.
- A row in a place's panel is one moment: the painting, the verse shown and the place where it opens all belong together. Use the moment of the proof verse `ref` when it lies inside the scene, otherwise the scene's first verse.
- Every one of the 222 painted episodes has at least one scene, even if it says `none`.
- The map uses ancient names and no modern borders. Time runs by the story's own order and eras, **not by years**, because many dates are disputed.
- A disputed place is drawn differently and says so in words.
- Tap a place: its scenes in story order, each with its painting and verse. Tap a scene: `enter()` there, or watch the film from there.
- Credits for OpenBible.info, OpenStreetMap and Natural Earth are on the land's own panel.

### Lives (lives.json)
`data/lives.py` works out from `land.json` and the paintings where each person's life happened. A place counts only when the scene is set there (`named` or `setting`), at least two paintings from the text or inferred show the person, and the verses name them. A row about a person opens on the first painting in that scene that shows them, with the verse spoken there: never on a painting without them. Hand corrections carry their reason. Run it again whenever `land.json` or the people in the paintings change.

## Packed data (data/)
`python3 app/data/build.py all` makes everything from the repository and its releases: the full edition (about 970 MB) and the small one (six parts with voice). Packs are valid WebP files with extra data after the picture, read by byte range (`files.js`).
| Folder | Holds |
|---|---|
| `p/` | per part: words, shots and descriptions, and the canvas blocks at two sizes |
| `h/` | per part: every painting at 640x360 |
| `m/` | small canvas pictures that load first |
| `a/` | per part: the voice in pieces of about a minute, `u.d.a = [[start second, offset, length, samples, encoder delay]]` |
| `s/` | the eight scenes |
| root | `index.json`, `find.json`, `micro.webp`, `faces.webp`, `echo.webp`, `start.webp` |

The whole site stays under 1,000,000,000 bytes: page, map and everything else beside the packs may use 30 MB. The voice is only reached through `speak(u,t)`, `hush()` and `clock()`.
