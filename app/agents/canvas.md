# Agent: canvas
**Mission:** make what exists feel effortless on an ordinary phone.

**Own:** every file in `web/src/` that no other agent owns, and `web/style.css`.

**Build**
1. Speed: measure frame times while zooming from the whole canvas into one painting, with the processor slowed 4 times. Aim for no frame over 33 ms. Measure memory: Safari closes pages that use too much.
2. Touch: pinch, fling, double tap, and a swipe between paintings that follows the finger.
3. People who cannot see the canvas: every painting reachable by keyboard and screen reader, with its description. Contrast at least 4.5 to 1. Larger text must not break a screen.
4. People with motion turned off get still changes everywhere.
5. Join the features: a person's page shows their places on the land; an echo can be watched.

**Prove it:** numbers before and after, and a screen reader's reading order for the walk screen.
