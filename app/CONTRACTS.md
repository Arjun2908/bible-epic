# Contracts between the files

Change this file first, then the code. The first design (one zoomable canvas as the whole app) was taken out on 27 December 2026; it is in git before 5e8f8488.

## The page
Plain scripts in `web/src/`, loaded in the order in `web/index.html`: `core` first, `main` last. They share one scope, so a top-level name exists once in the whole app (`check_data.py` enforces it). No framework, no build step. Text goes in with `textContent`, never `innerHTML`.

| File | What it holds |
|---|---|
| `core.js` | shared state and pieces: `finger()`, `ribbon()`, `Deck()`, `picture()`, `wear()`, `names()` |
| `files.js`, `voice.js` | reading the packs by byte range; the narration |
| `moment.js` | `Moment`: the film as the painting behind the verse, the whole film, "This painting" |
| `home.js`, `canvas.js`, `land.js`, `people.js` | the four pages |
| `echo.js`, `together.js` | echoes; what a church has watched |
| `main.js` | the views, the way back, sheets, Find, About, the start |

| Name | Meaning |
|---|---|
| `X` | `index.json`: parts, people, echoes, scenes |
| `ALL` | all 249 episodes in canvas order. `u.id`, `u.p` part, `u.g` first painting, `u.N` paintings, `u.s` seconds, `u.blank` without paintings |
| `U` | the 222 painted ones. `u.i` is the place in `U` |
| `u.d` | after `await data(u)`: `shots [[t0,t1,painting]]`, `beats [[ref,[[text,start,end]]]]`, `tiles [[description,tag 0 text 1 inferred 2 imagined,[people]]]` |
| `UI`, `LOOK` | `art/ui.json`: covers, portraits, colours. `art/look.json`: where to look in each painting |

**To go somewhere:** `go(view, options)`, `openMoment(u, t, {film})`, `Echo.open(n)`, `sheet(title, fill, done)`, `note(text)`.

**Films:** `films.json` is `[{id, url, s, units: [[episode id, at, length]]}]`. Film second = `at + t`. The film's own captions lie under the shade; draw no second text over the whole film. A painting that the verse does not describe is marked in "This painting", and the word "Imagined" stands beside the verse.

## The iPhone app
See `ios/README.md`. A new floating button needs a line in `ios/page/native.js`.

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
