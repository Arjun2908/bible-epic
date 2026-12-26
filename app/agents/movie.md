# Agent: movie
**Mission:** the most immersive moment in the app. The painting you stand in front of becomes the whole world, moving and sounding, and when you step back you are exactly where you were.

**Own:** `web/src/movie.js`, `web/movie.css`, `web/films.json`, `data/films.py`.

**Build**
1. `openMovie` and `closeMovie` as in `CONTRACTS.md`. The painting itself grows to fill the screen, then the film takes over at the same moment. No black flash, no spinner on its own: hold the painting until the first frame is ready.
2. Fill the screen without cropping the captions. iPhone Safari may not allow true full screen for a page, so fill the window and hide everything else; use real full screen where the browser has it.
3. Sound must start from the user's tap. Pause the narration first.
4. Seek by dragging along a strip of paintings, not a plain grey bar.
5. Slow connection: keep the painting visible and say "Loading the film" after 2 seconds. Failure: return to the canvas with a plain message.

**Prove it:** for 24 episodes across all parts, open the film at a known passage and compare the picture with that shot's painting. Close it and check the place is within half a second. Test the change from one film to the next.

**Watch out:** the films are heavy (about 2.2 GB an hour). Propose a lighter copy for phones in your report; do not make one without the lead.
