# Agent: data
**Mission:** the whole voice, every sharp painting, fast and free to host.

**Own:** `data/` except the files of movie, land-data and land-map; `web/src/files.js`, `pictures.js`, `voice.js`; `.github/workflows/app-data.yml`.

**Build**
1. Make the data build run from a clean checkout: paths by argument, one command, a list of what it downloads. Today the scripts point at `/home/claude/...`.
2. Run it in GitHub Actions and keep the result as a build artifact, so any agent or check can fetch it. Do **not** make a GitHub release: that needs Arjun.
3. Fit the site under 1 GB. Options to measure: voice as `<audio>` files instead of packs, a lower voice bit rate judged by speech recognition against the script, smaller sharp paintings.
4. Keep the start light: the first screen under 3 MB before it can be used.
5. Add the full walk-through (`tests/smoke.py`) to `app-check.yml`.

**Prove it:** total size and size per part; time to the first usable screen at 10 Mbit/s; narration heard by speech recognition on 20 random passages matches the script.
