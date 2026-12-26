# Review: land-map (the Land feature)

**Result: RETURN.** Three faults block. The painting itself is very good and should stay as it is.
Reviewer, 26 Dec 2026. Reviewed at 444d096c. Screens: `/tmp/review-map` (eight), Chrome with real fonts, the full data. The screens of the slider at each time, and `smoke.py`, ran on the small edition.

`check_data.py`: all good. `smoke.py`: all good at four sizes, but it never touches a place with a finger, so it cannot see fault 1.

| Done when | |
|---|---|
| Both zooms, slider and panel work at 360 px, sideways, desktop | **No**: fault 1 |
| Disputed places marked in words | Yes, on the map, in the panel and in the list |
| A plain list of places | Yes, 295 places, with search |
| Credits shown | Yes, at the foot of Places: OpenBible.info, OpenStreetMap, Natural Earth |

## Blocks

**1. One touch on a place can also press what appears under the finger.** The panel opens on `pointerup`; the browser's `click` for the same touch then lands on the new panel.
- 844x390: open Land, touch "Jerusalem" once. You are reading Joshua 10:3, with the walk playing. You never see the panel (screens 1, 2).
- I touched every name at five times of the story. Sideways: 11 of 55 touches opened a walk. 390x844: 1 of 91 (time of Jesus, "Jerusalem"). 360x640: 2 of 69 opened the panel and closed it at once, because Close was under the finger ("Jahaz", whole story; "Damascus", time of Paul).
- Seen with Chrome's touch emulation. Not tried on a real iPhone or Android phone.

**2. The app says "nobody knows where" about places that are known.** Journeys, then:
- Paul's first: "One stop has no mark on the map, because nobody knows where it was." That stop is Attalia, `sure` in land.json (screen 3).
- Second: 4 (Cilicia, Samothrace, Amphipolis, Apollonia). Third: 5 (Mitylene, Chios, Samos, Cos, Rhodes). Voyage to Rome: 3 (Salmone, Rhegium, Three Taverns).
- All 13 are `sure` or `likely`. Cause: `read()` gives a `host` only to places with scenes, so journey-only stops are dropped from `r.Q`, and `journey()` calls every dropped stop unknown. The line skips them too: Perga straight to Antioch, although Acts 14:25-26 sails from Attalia.
- The sentence is true only for Exodus (Etham, Taberah) and David (Mizpeh of Moab).

**3. Watch ignores `canWatch(u)`.** `filmOk()` only asks whether `openMovie` exists. With `canWatch = () => false` and an `openMovie` present, Bethlehem shows 13 Watch buttons. Today there is no `openMovie`, so none show; the day movie.js is merged they are dead buttons wherever films cannot play. The `films` hook is not used either, so an open panel would not update.

## Should fix

**4. The first view leaves out the places people look for.** Whole story, the Holy Land. Bethlehem, Jericho, the Sea of Galilee and Joppa are named at none of the four sizes; Nazareth only at 390 px. At 360 px Nazareth, Capernaum, Hebron and Samaria are missing too, while Jahaz, Tob and Mount Hor are named (screen 4). Rank follows the number of scenes and free room. "Rome to Babylon" does not name Babylon at 390 or 360 px.

**5. Paintings cover the land they belong to, and sit on other places.** 360 px, whole story: Caesarea's four paintings lie on Galilee and hide the lake. 390 px: Samaria's nine cover the Jordan valley. Desktop: Jerusalem's nine cover the hill country north of it. It is often unclear whose paintings they are.

**6. The place of the moment is often not named.** Of 669 episode-and-place pairs, named with the slider on that episode: 390 px 405, 360 px 356, sideways 284, desktop 402. (Some of the rest share a point with a named place.) Two bad ones:
- 360 px, "David and Goliath": neither Bethlehem nor the Valley of Elah is named; Ziklag and En-gedi are.
- 390 px, Paul, "To the Ends of the Earth": Jerusalem is hidden under Antioch's paintings and a faded "Bethlehem" stands in its place. The first journey is a small loop under the name "Antioch in Syria" (screen 6).

**7. The row's verse is often not the verse that opens.** Of 948 scenes with a place:
- 80 open more than one verse *before* the verse on the row, 50 of them more than five (or in another Gospel). Worst: Leviticus 25:1 opens at 16:1; Exodus 31:18 at 25:1 (8 minutes earlier); Luke 23:7 at Matthew 27:1; Acts 4:5 at 3:1.
- 178 open more than one verse *after* it. All are `setting` scenes, and the row says "The place is carried on from this verse."
- Genesis 35:19 opening at 35:16 is harmless. The 50 are not: a person taps one passage and hears another. Show where the scene opens, and the proof verse as the reason.

**8. The row's painting is often not the painting that opens.** In 490 of 948 scenes, and in 8 of the 12 taps I compared. The row shows the longest painting of the first 40 seconds, the walk opens at the first; the promised one comes about 15 seconds later (median).

**9. Back from a scene does not go back to the land.** Bethlehem, tap a scene, "Whole Bible": you are on the canvas. Land again keeps the time and the map position, but the panel is closed. Reading Bethlehem's 13 scenes means finding Bethlehem 13 times. Needs the lead (`#bk` is not land-map's).

**10. If land.json fails once, the Land stays empty until the page is reloaded.** Block land.json, open Land, unblock, Canvas, Land: still no places.

**11. Nothing says that it is loading.** At 90 KB/s the screen is bare dark ground for about 10 seconds with "Tap a place, or drag to move through time." (nothing to tap).

**12. Journeys are hard to follow on a phone.** The ministry of Jesus (33 stops) is one thick white knot at 360 px, with no readable direction (screen 5); on desktop it is only a little better. Lines end at stops that have neither mark nor name: Egypt, Phoenicia, Brook of Besor (360 px), and Cana when the slider is on "Authority in Galilee" (390, 360 and desktop). The stops in the list are numbered, the ones on the map are not.

**13. The burning bush is listed under "Joseph".** Mount Sinai panel, first heading; the slider says the same for Exodus 1-4. `ERAS` in draw.js starts Moses at part 7; part 6 is "Into Egypt". Not land-map's file: for the lead.

## Small
- "Not the real roads" is said only in the list of journeys, not on a single journey, nor when the slider draws a line.
- Dropping what stands in brackets misleads: Acts 23:31 shows "Aphek", the verse says Antipatris.
- Capernaum's point is 0.8 km *in* the painted lake; Paphos and Attalia about 2 km in the sea. The dot hides it until you zoom far in. The coordinates are right, the shoreline is coarse.
- Sodom, the Valley of Siddim, the Valley of Salt and Zoar stand in the water of the Dead Sea's southern half. All say "disputed", but a town drawn in water needs a word.
- "Philistia" and "Brook of Besor" can stand in the sea; the panel says that a region's name is "near the middle".
- The "Red Sea crossing" stands on dry ground: the Bitter Lakes are not painted. Lake Huleh, an old lake that was drained, is missing too.
- Blurred ground: Antioch in Syria's panel (screen 8) and full zoom, where the picture is stretched about three times.
- You can drag into empty dark (three hard pulls down at 360 px). The view button brings you back.
- After pinching out to the whole world the button still says "Rome to Babylon".
- Turn the phone with Jerusalem open: Jerusalem is now behind the panel.
- Two verses read "A and B" even when a row joins three (twice, in Jerusalem).
- "Samaria" stands faded on David's map; the city was built later (1 Kings 16:24).
- Keyboard: the focus falls to the page when a place opens; Escape on the slider leaves the Land; ten presses move one episode; places are reached only through the list.
- `land.js` has its own camera and gestures. The brief asked to reuse `camera.js` and `input.js`. It works; the lead should decide whether to accept it.

## The look
Beautiful, and of one hand with the canvas: thick strokes, warm light, sea and desert in the app's own colours. The best screens are Moses at 390 px (screen 7), the desktop view of the wide world, and the light falling on the places of a time. Names never overlapped in 68 screens I measured, and none was clipped; the smallest are 15 px. **Weakest: the ministry of Jesus on a phone, then Paul on a phone, then the first view at 360 px.** Sideways the Holy Land is small and half the screen is empty sea and desert.

## Truth on the map
I drew the places over the near picture, looked at them, and measured the distance to water. 25 checked: Capernaum (north shore of the lake), Bethsaida (north-east), Joppa, Caesarea, Tyre, Sidon, Zarephath, Ptolemais (all within 1 km of the coast), Jericho (14 km from the Dead Sea, to the north-west), En-gedi (west shore), Jerusalem, Bethlehem (just south of it), Hebron, Shechem (between Ebal and Gerizim), Samaria, Shiloh, Mount Nebo (east of the Jordan's mouth), Dan, Nazareth, Patmos, Troas, Malta, Rome, Babylon (on the Euphrates), Nineveh (on the Tigris). **25 of 25 stand where they should**, apart from Capernaum's 0.8 km.
Base map: no modern reservoir, canal or border seen; the Dead Sea is one basin. The 19 "unknown" places have no mark: `spots` skips them, and Etham's panel says so in words. Regions get a slanted name and no pin.

## Journeys
All 8 list the stops and verses of land.json in the right order (159 of 159). The exodus is marked as disputed in the list, in a box in its panel, and by a dotted line. Drawing: faults 2 and 12.

## Panels
Bethlehem 14 scenes in 13 rows, Jerusalem 132 in 105, Mount Sinai 17 in 17, Babylon 11 in 10, Capernaum 8 in 7, Antioch in Syria 6 in 5. Order, verse and count all match land.json, once neighbouring scenes are joined. The text counts rows, not scenes; fine. I tapped 12 scenes: 12 of 12 opened the right episode at the scene's exact second.

## Trying to break it
Fine: dragging and pinching at the edges, one finger lifted from a pinch, three fingers, slider thrown end to end, leaving before loading is done, land.json or the pictures missing (says so; the list works without pictures), reduced motion, Jerusalem's 105 rows, a panel open while switching to each other tab. No page error in the Land runs.
Closed: 0 draws on the land's canvas in a second, on five tabs and in a walk. Memory: the page process went from 278 to 422 MB on opening the Land, and to 446 MB after three rounds through the whole story. Growth is slow; but the six ground pictures (about 85 MB as pixels on a phone, by my sum) are kept after closing.
No name clash (`check_data.py`).

## Not tested
A real phone, Safari, a screen reader, larger system text, a real `openMovie` and the narration's sound. I did not check God the Father in the small paintings.

---

# Second round

**Result: PASS.** All three blocks are gone, nothing new blocks. Two new faults should be fixed when the file is next open.
Reviewer, 26 Dec 2026. Work reviewed: 1917fc8e, merged at 22bef42d. 360x640, 390x844, 844x390, one look on desktop; Chrome with touch emulation, the full data. `check_data.py` and `smoke.py`: all good. No page error.

## The first round's faults
| | Now |
|---|---|
| 1. One touch does two things | **Gone.** 176 touches on names, same five times of the story: no walk opened, no panel closed (sideways 45, 360 px 56, 390 px 75). |
| 2. "Nobody knows where" | **Gone.** It is said only of Etham, Taberah and Mizpeh of Moab. All 13 known stops are on the line. |
| 3. Watch and `canWatch` | **Gone.** Bethlehem and Jerusalem: a button exactly where `canWatch(u)` is true, none before it is known, and an open panel follows the change. A real film opened from Jerusalem's first row, and closing it came back to Jerusalem's panel. |
| 4. First view | Good upright: Bethlehem, Jerusalem, Nazareth, Capernaum, Jericho, the Sea of Galilee, Hebron, Samaria and Joppa are all named at 360 and 390 px. Babylon and Rome too. Sideways: new fault B. |
| 5. Paintings cover the land | Good. They hang at sea or on a short line; the lake and the Jordan stay open. |
| 6. The place of the moment | Good at the times I looked at. "David and Goliath" names Bethlehem and the Valley of Elah upright; Paul's first journey fills the screen. Not counted again over all episodes. |
| 7, 8. Row, verse, painting | **Gone.** 12 of 12 rows: verse, painting and second on the row are those that open, inside the scene. |
| 9. Way back | **Gone.** 12 of 12 came back to the same panel, scrolled to the same place. |
| 10, 11. Missing or slow | Gone. After a failed land.json the places came by themselves within 14 seconds. It says "The map is still loading." |
| 12. Journeys on a phone | Good: stages, numbers on the map, "It is not the exact road." |
| 13. Burning bush | Now under Moses. |
| Small | Better: Antipatris, turning with a panel open, the name of the view button. The six ground pictures are let go when the Land closes (0 held after 8 times). Antioch in Syria's ground is still blurred. |

## Asked for this round
- **Lists scroll with a finger:** Places, Jerusalem, the ministry of Jesus and the list of journeys, up and down, at all three sizes; no row opened by accident.
- **Stages:** Jesus 33 stops in 4 stages; Paul 15 (no stages), 22, 21 and 16 stops in 3 stages each. At all three sizes every stop is there, in order, with the place and verse of land.json. Each stage begins at the last stop of the one before, and nothing is lost. The same holds for Abraham, the exodus and David.

## New, should fix
**A. Touching a name can open another place.** Names that share a point open the main one. Time of Jesus: "Phoenicia" opens Tyre (all three sizes), "Samaria" the region opens the city. Time of David: "Ramah", Samuel's home, opens the other Ramah, which has the same short name, so nobody would notice. The right one is one touch further, under "At the same point". `tap()` should open the place whose name is shown (`p.face`).

**B. Sideways, "Rome to Babylon" does not name Rome**, and the first view does not name Capernaum or Hebron.

## New, small
- In "The road" and "The cross", Bethany, the Mount of Olives, Gethsemane and Golgotha are only numbers in front of "Jerusalem" ("19, 20, 22, 24–26 Jerusalem"). Stop 21, Bethany beyond the Jordan, has a ring but no number at 360 px and sideways.
- With "All" on a phone a few stops in crowded parts have a number but no name, or neither. The stages show them.

## Not counted
As agreed: "David and Goliath" sideways without Bethlehem, and Escape while walking. Not tested, as before: a real phone, Safari, a screen reader, larger text.
