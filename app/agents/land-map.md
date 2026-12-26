# Agent: land-map
**Mission:** a map that feels painted by the same hand as the canvas. Tap Bethlehem and see Ruth, David and Jesus in the same place, far apart in time.

**Own:** `web/src/land.js`, `web/land.css`, `web/map/`, `data/map.py`.

**Build**
1. The land as a painting: sea, hills, rivers and the Dead Sea from Natural Earth shapes, drawn with paint texture in the app's own colours (greens and earth, `--r` red only for verse numbers). No generated pictures: draw it with code, or cut texture from our own paintings.
2. Two frames: the Holy Land, close, and the wider world from Rome to Babylon. Zoom moves between them.
3. Scenes gather at their places as small paintings. More scenes, more light.
4. A slider that runs through the story in order, with the canvas's era names. Moving it lights the places of that time and dims the rest.
5. Journeys: Abraham, the exodus (marked as disputed), David's flight, Jesus's ministry, Paul's voyages. Draw a line only between places the scenes name, in story order.
6. Tap a place: panel with its scenes. Tap a scene: walk there, or watch the film from there.
7. A plain list of places for anyone who cannot use the map.

Start with `data/places.draft.json` while `land.json` is being made, then switch. Reuse the camera and gestures in `camera.js` and `input.js`: do not write a second set.

**Prove it:** screens at three sizes, at both zooms, with the slider at the start, David, Jesus and Paul. Names never overlap.
