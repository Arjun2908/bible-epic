# Emmaus (working name): the app prototype
The whole Bible as one zoomable painting. Page: `index.html`, `style.css`, `app.js`. No framework, no build step.

`build/` turns the finished episodes into the page's data. Order: `build1` (tile order), `build2` (words, people, descriptions, unpainted passages), `hi` (sharp paintings from the releases), `voice` (narration in short pieces), `bake` (mosaic blocks), `feat` + `scenes` (eight full-sound scenes), `b` (Old and New Testament pairs), `find` (search text), then `index` (packs and `index.json`). `srv.py` serves it locally with range requests.

`python3 index.py` packs everything (about 1.1 GB: all 30.5 hours of narration, every painting at 640x360).
`python3 index.py 0,7,15,26,30,36` packs the small edition: every painting on the canvas, narration and sharp paintings for those parts only.
Paths in the scripts point to /home/claude/app and /home/claude/bible-epic. All words come from the BSB scripts in `episodes/`.
