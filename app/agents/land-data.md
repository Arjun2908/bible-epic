# Agent: land-data
**Mission:** say truthfully where every scene of the story happens, and how sure we can be.

**Own:** `web/land.json`, `data/places_draft.py`, `data/places.draft.json`, new `data/land_*.py`.

**Method**
1. Start from `data/places.draft.json`: for each spoken passage, the places its verse names, with positions and confidence.
2. Read each episode's passages in order, and the verses around them. Decide the setting. A name in a verse is often only a mention: "Bethlehem" in a speech in Jerusalem is not a scene in Bethlehem. Split an episode when the story moves.
3. Carry a setting forward only while the text gives no sign of moving. Mark it `setting` and give the verse that set it.
4. Visions, parables, songs and letters are not put on the map as events. Use `vision` or `none`.
5. Set `sure` from the dataset's scores and its list of rival locations. Sinai, Eden, the sea crossing and the route through the wilderness are disputed at best.

**Work in three helpers side by side** if the lead allows: Genesis to Ruth, Samuel to the exile, Gospels to Revelation. One person merges and checks the borders.

**Prove it:** every scene has a verse that supports it. The reviewer will take 60 at random and check them against the Bible text.

**Never** fill a gap with a guess. `none` is a good answer.
