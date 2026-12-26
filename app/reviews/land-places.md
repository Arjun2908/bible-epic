# Review: land-places (`web/land.json`)

**Result: PASS, with 6 clear faults to correct before the map shows them.**
Reviewer, 26 Dec 2026. Commit reviewed: b9bcc90d.

| Check | Looked at | Clear faults | Judgement |
|---|---|---|---|
| 1. Random scenes | 60 (47 with a place, 13 without) | **1** (the bar allows 2) | 2 |
| 2. Speeches, laws, poetry, prophecy | 25 (14 with a place, 11 without) | 0 | 0 |
| 3. Named decisions | 9 | 1 (Gaza) | 3 |
| 4. Journeys | 8 journeys, 134 stops | 1 (Paul 2 and 3) | 4 |
| 5. Places | 40 random, then all 291 by script | 0 in the 40; 2 found among the others | 2 |
| Extra: every scene line read once against its passage list | 1,182 | 1 more (Samaria) | - |

One sampled scene (s02e03b, Beersheba) is in the right place but carries a "sure" that the dataset does not support (fault 4). Counted as a second fault, the sample is still inside the bar.

How it was done: my own sampler, seeds 7741926 (the 60), 90210 (the 25), 4242 (the 40 places). For the 60 and the 25 I read the supporting verse and the scene's passages with 5 verses either side; in the longest scenes (Job, Leviticus, Deuteronomy, Revelation, Psalms, Proverbs and a few more) I read both ends and not every verse in the middle. All 1,362 spoken passages in those 85 scenes match the BSB letter for letter, ignoring punctuation. The last line of the table is a reading of references from knowledge of the text, not a verse-by-verse check: it can miss faults.

Also right: 222 of 222 episodes present; no gap or overlap in time; `check_data.py` passes; `land_build.py` rebuilds the same file; every proof verse exists; every place called "sure" has a score of 775 or more in the record it uses.

## Clear faults

**1. s09e04d, 167.01-237.03 (Acts 27:18-26), "none".** The next verse gives the place: Acts 27:27, "On the fourteenth night we were *still* being driven across the Adriatic Sea." These are the days it speaks of. Right: Adriatic Sea, `setting`, Acts 27:27. (In the sample.)

**2. s09e02a, 200.15-315.64 (Acts 8:26-39), Philip and the Ethiopian at Gaza, `named`, place "sure".** Gaza is only where the road leads: "the desert road that goes down from Jerusalem to Gaza" (8:26). They meet "on his way" (8:27), "traveled along the road" (8:36), and Philip is next at Azotus (8:40). Nobody is said to reach Gaza. The file gives other scenes on a road "none" (Matthew 20:17, Ruth 1:7, Exodus 4:20). Right: "none", Acts 8:26; or, if the map learns to say "on the road to Gaza", those words and not "sure".

**3. s08e05f, 96.64-155.89 (Luke 17:11-19), the ten lepers at Samaria, "sure".** The verse says "between Samaria and Galilee": the border of two regions. The pin is `Samaria 1`, the *city* (dataset type: settlement), well south of any such border, with no `area` mark. Same cause, less harm: s08e05b 170.48-197.04 (Luke 9:52, "a village of the Samaritans") and s09e02a 35.3-188.04 (Acts 8:5, "a city in Samaria"). The dataset keeps the region apart as `Samaria 2` (type: region). Right: a second place, the region, marked `area`, for these three; for Luke 17:11 that or "none".

**4. Beersheba in Genesis is "sure"; the dataset is not.** It keeps the patriarchs' Beersheba as its own record, `Beersheba 2`: Tel Beer Sheva 334, Bir es Seba 286 (5 km apart). The scenes use `Beersheba 1` (823), the later town, so the build's rule "sure needs 500" was never applied. Scenes: s02e02c 101.22 and 178.01; s02e02d 0 and 189.13; s02e03a 489.56; s02e03b 0; s02e05a 0 (Genesis 21:14, 21:31, 21:33, 22:19, 26:23, 46:1); also two stops of Abraham's journey. Right: `Beersheba 2`, "disputed" (or "likely" with the reason written down).

**5. s04e02a, 18.56-43.79 (Judges 1:4-6), Bezek "likely".** Same slip: the dataset has `Bezek 1` for Judges 1 (Khirbet Ibziq 399, Tell Bezqa 237, about 68 km apart). The scene uses `Bezek 2`, Saul's Bezek of 1 Samuel 11:8 (753). Right: `Bezek 1`, "disputed".

**6. Paul's second journey ends, and his third begins, in the wrong place (s09e03d 186.44 and 195.49).** Paul 2 stops at Caesarea; the same verse goes on: "he went up and greeted the church at Jerusalem. Then he went down to Antioch" (Acts 18:22). Paul 3 starts at Galatia; the verse starts "After Paul had spent some time in Antioch" (18:23). Right: Antioch in Syria as last stop of Paul 2 (Acts 18:22) and first of Paul 3 (Acts 18:23). The file format takes only stops where a scene has that place, so the lead may need to allow a stop without one.

## Named decisions
| Decision | Finding |
|---|---|
| Red Sea crossing at the Bitter Lakes, "disputed" | **Good.** The dataset puts Gulf of Suez first (369) and Bitter Lakes second (304), but its Suez point is 187 km south, far from Pi-hahiroth (Exodus 14:2, 14:9). `area` and "disputed" are right. |
| Perath (Jeremiah 13) at Parah, "disputed" | **Judgement; acceptable.** BSB says "Perath". The dataset reads Jeremiah 13:4 as the Euphrates and lists Parah only for Joshua 18:23. Two trips (13:5, 13:7) make Parah reasonable. The map should say in words that the other reading is the Euphrates. |
| Philip and the Ethiopian at Gaza | **Fault 2.** |
| The Gerasenes at Kursi, "disputed", `area` | **Good.** The dataset ties Mark 5:1 to Jerash, over 50 km from the lake; the herd runs into the lake (5:13), so Kursi fits. |
| Aijalon, 1 Samuel 14:31-46 | **Judgement; acceptable.** 14:31 ends the pursuit there; 14:36 "Let us go down after the Philistines" fits. `named` is strong: the verse gives the reach of the fighting, not the camp. |
| Eglon's palace at Jericho | **Judgement; acceptable.** 3:13 "City of Palms" (Jericho in Deuteronomy 34:3); 3:19 idols near Gilgal; 3:28 the fords *leading to* Moab, so the palace is west of the river. The text never says so outright, and `setting` is honest. |
| Horeb and Sinai as one | **Good.** Exodus 3:1 and 24:13-16 both have "the mountain of God". |
| Mamre for Genesis 15-17, `setting` | **Good.** He "went to live" there (13:18), lives there in 14:13 and still in 18:1. |
| Disputed or unknown marks | **Good.** Sinai, Eden, Ararat, Emmaus, Succoth, Pi-hahiroth, the crossing, Shur, Marah, Elim, Sin, Rephidim, Kibroth-hattaavah, Hazeroth, Mount Hor: disputed. Etham, Taberah: unknown. Kadesh-barnea, the Wilderness of Paran and the Plains of Moab are "likely"; the brief says "disputed at best" for the wilderness route. Kadesh (864) can stand. The lead should decide. |

## Journeys
Every one of the 134 stops points to a real scene with the same place, and every proof verse names or fits the place. Each is in the order of the text and of the films, but for the first stop of Exodus (below).
- Paul 2 and 3: fault 6.
- Judgement: **Paul 1** jumps from Derbe to Pisidian Antioch; Acts 14:21 returns by Lystra and Iconium, and 14:25-26 sails from Attalia. **Paul 3** goes from Greece straight to Troas; 20:3 and 20:6 go back through Macedonia and sail from Philippi. A line drawn between stops, marked "sure", would show the wrong road. Add the stops or do not call the line a route.
- Judgement: **Exodus** begins with s03e05g (Numbers 33:3), a later look back; a tap there leaves the story. Exodus 12:37 (s03e02a) also names Rameses.
- Judgement: **David**, stops 1 and 3 (Gibeah): 1 Samuel 15:34 is about Saul's home, not David. 1 Samuel 18:2 adds that Saul kept David with him.
- Judgement: **Jesus**, "Jordan River" for John 10:40: "the place where John had first been baptizing" is Bethany beyond the Jordan (John 1:28), already in the file (disputed). Better there; same for the scene s08e06a 23.62-111.2.

## Places
40 random places: 40 of 40 stand exactly on a dataset position, and 40 of 40 "sure" values fit the scores. By script, all 291 stand on a dataset position. None called "sure" has a best score under 500 in the record it uses; faults 4 and 5 are the wrong record.
Checked: Babylon (Babel) (sure); Oaks of Mamre (likely); Valley of Siddim (disputed); Ashteroth-karnaim (likely); Rehoboth (likely); Taberah (unknown); Kibroth-hattaavah (disputed); Valley of Eshcol (likely); Jahaz (disputed); Peor (unknown); Mount Ebal (sure); Gibeon (sure); Waters of Merom (unknown); Shiloh (sure); Geliloth (disputed); Seirah (disputed); Kedesh (disputed); Timnah (sure); Rock of Etam (disputed); Jabesh-gilead (likely); Ziklag (disputed); Bahurim (disputed); Well of Sirah (likely); Helam (disputed); Kidron Valley (sure); Zela (disputed); Zarephath (sure); Ramoth-gilead (likely); Valley of Beracah (unknown); Megiddo (sure); Riblah (sure); Sea of Galilee (sure); Emmaus (disputed); Lydda (sure); Paphos (sure); Lystra (sure); Mysia (sure); Berea (sure); Athens (sure); Puteoli (sure).
Names: all are the BSB's words or plain descriptions ("Mizpah in Gilead", "Red Sea crossing").
- Judgement: s09e02a 315.64 shows "Ashdod" where Acts 8:40 has "Azotus". "Ashdod (Azotus)" would match the page, as "Aphek (Antipatris)" does.
- Judgement: "likely" is too careful for En-gedi and the Valley of Rephaim (score 1000, no rival).

## Other matters of judgement in the sample
- s06e05d 0-19.46 (Jeremiah 1:1): Anathoth is where Jeremiah's family of priests lived, not a scene there.
- s09e03d 186.44-195.49 (Acts 18:22): one passage covers Caesarea, Jerusalem and Antioch; one pin cannot.

## The 60 scenes
| Episode | Seconds | Place | Why | Proof | Verdict |
|---|---|---|---|---|---|
| s05e04b | 578.36-643.21 | Kidron Valley | named | 2 Samuel 15:23 | right |
| s06e01a | 190.61-209.74 | Shechem | setting | 1 Kings 12:25 | right |
| s06e02a | 171.21-188.19 | Jericho | setting | 2 Kings 2:4 | right |
| s02e03e | 211.84-294.45 | Penuel | named | Genesis 32:30 | right |
| s03e01b | 259.46-279.96 | Mount Sinai (Horeb) | setting | Exodus 3:1 | right; 4:27 itself says "the mountain of God", a nearer proof than 3:1 |
| s05e06d | 442.8-542.88 | Jerusalem | named | 1 Kings 11:29 | right |
| s09e04d | 499.7-509.83 | Puteoli | named | Acts 28:13 | right |
| s09e04c | 266.59-778.16 | Caesarea | named | Acts 25:6 | right |
| s03e05e | 400.39-478.98 | Bamoth-baal | named | Numbers 22:41 | right |
| s04e02a | 43.79-60.57 | Jerusalem | named | Judges 1:7 | right for his death; he speaks before he is brought there |
| s04e01b | 669.98-677.13 | Gilgal | named | Joshua 10:43 | right |
| s06e02d | 245.54-264.12 | Megiddo | named | 2 Kings 9:27 | right |
| s04e02d | 221.14-252.05 | Ophrah | named | Judges 8:27 | right |
| s05e04a | 1009.95-1025.24 | Geshur | named | 2 Samuel 13:37 | right |
| s02e06d | 0-555.2 | Uz | setting | Job 1:1 | right |
| s06e05b | 175.46-244.31 | Jerusalem | named | 2 Kings 23:23 | right |
| s04e04a | 0-14.2 | Bethlehem | named | Ruth 1:1 | right |
| s06e05e | 97.68-177.87 | Jerusalem | named | Jeremiah 28:1 | right |
| s02e03e | 294.45-448.24 | Penuel | setting | Genesis 32:31 | right |
| s04e01d | 166.12-217.86 | Canaan | setting | Joshua 14:1 | right |
| s04e03b | 588.64-681.51 | Hill country of Ephraim | named | Judges 18:13 | right |
| s03e05f | 0-416.17 | Plains of Moab (Shittim) | setting | Numbers 26:63 | right |
| s06e03a | 158.65-179.38 | Samaria | named | 2 Kings 15:13 | right |
| s02e01c | 0-181.39 | Oaks of Mamre | setting | Genesis 13:18 | right |
| s06e01e | 221.73-350.61 | Aphek in Aram | named | 1 Kings 20:26 | right |
| s04e03d | 107.16-120.35 | Shiloh | named | Judges 21:12 | right |
| s05e04c | 622.41-747.23 | Forest of Ephraim | named | 2 Samuel 18:6 | right |
| s02e01b | 105.19-120.9 | Sodom | named | Genesis 14:11 | right |
| s02e04a | 443.27-551.6 | Enaim | named | Genesis 38:14 | right |
| s08e03a | 130.05-222.02 | Capernaum | named | Mark 2:1 | right |
| s05e02g | 128.99-213.98 | Ziklag | named | 1 Samuel 30:1 | right |
| bridge01 | 183.47-204.84 | Susa | setting | Esther 4:8 | right |
| s05e01d | 0-108.53 | Land of Zuph | setting | 1 Samuel 9:5 | right |
| s08e02d | 196.68-291.6 | Sea of Galilee | named | Luke 5:1 | right |
| s05e03c | 327.47-348.43 | Valley of Rephaim | named | 2 Samuel 5:18 | right |
| s08e03d | 71-130.88 | Nain | named | Luke 7:11 | right |
| s02e03a | 58.56-76.78 | Cave of Machpelah | named | Genesis 25:9 | right |
| s01e03a | 71.57-83.89 | Nineveh | named | Genesis 10:11 | right |
| s04e03c | 424.12-436.68 | Bethel | named | Judges 20:18 | right |
| s03e05c | 0-54.78 | Mount Sinai (Horeb) | named | Numbers 10:12 | right; 10:12 already moves off to Paran |
| s06e05d | 0-19.46 | Anathoth | named | Jeremiah 1:1 | judgement: his home town, not a scene |
| s09e04d | 237.03-333.43 | Adriatic Sea | named | Acts 27:27 | right |
| s05e01d | 415.14-455.61 | Jabesh-gilead | setting | 1 Samuel 11:1 | right |
| s02e03b | 0-497.51 | Beersheba | setting | Genesis 26:23 | place right; its "sure" is not (fault 4) |
| s09e03d | 186.44-195.49 | Caesarea | named | Acts 18:22 | right for the landing; the same verse goes on to Jerusalem and Antioch (see journeys) |
| s02e02f | 557.49-606.84 | Negev | named | Genesis 24:62 | right |
| s06e03a | 403.99-419.41 | Damascus | named | 2 Kings 16:10 | right |
| s06e02i | 0-463.78 | - | none | Hosea 3:1 | right |
| s08e01b | 190.81-269.32 | - | none | Matthew 1:18 | right |
| s08e01b | 181.14-190.81 | - | none | Luke 1:80 | right |
| s02e02f | 0-78.93 | - | none | Genesis 24:1 | right by the text; "none" is careful |
| s09e04d | 167.01-237.03 | - | none | Acts 27:18 | **FAULT 1** |
| s06e01b | 343.48-367.12 | - | none | 2 Chronicles 15:1 | right |
| s05e02f | 281.94-319.64 | - | none | Psalm 63:1 | right: a song; its title names the Wilderness of Judah |
| s08e04a | 0-87.52 | - | none | Matthew 12:22 | right; Mark 3:20 says only "home" |
| s08e01a | 27.75-56.96 | - | none | Luke 1:5 | right |
| s06e01b | 473.59-541.01 | - | none | 2 Chronicles 16:7 | right |
| s06e01e | 477.91-552.61 | - | none | 1 Kings 21:4 | right: the palace is not said to be in Jezreel or Samaria |
| s01e02a | 146.11-251.51 | - | none | Genesis 4:16 | right: Nod is named, but nobody can place it |
| s05e04d | 87.32-107.12 | - | none | 2 Samuel 19:9 | right |

## The 25 speeches, laws, poetry and prophecy
| Episode | Seconds | Place | Why | Proof | Verdict |
|---|---|---|---|---|---|
| s03e06a | 0-531.43 | Plains of Moab (Shittim) | named | Deuteronomy 1:5 | right |
| s06e05e | 25.66-44.43 | Jerusalem | named | Jeremiah 20:2 | right |
| s06e05e | 177.87-195.4 | Jerusalem | named | Jeremiah 29:1 | right |
| s03e03c | 0-477.13 | Mount Sinai (Horeb) | named | Exodus 24:16 | right |
| s06e05f | 414.75-439.91 | Ramah | setting | Jeremiah 40:1 | right |
| s03e04d | 0-678.4 | Mount Sinai (Horeb) | named | Leviticus 25:1 | right |
| s07e02a | 0-10.91 | Jerusalem | named | Daniel 1:1 | right |
| s02e06b | 0-583.66 | Uz | setting | Job 1:1 | right |
| s06e03d | 280.22-373.71 | Jerusalem | named | Isaiah 7:1 | right; 7:3 is the nearer proof |
| s07e02b | 87.71-195.42 | Babylon (Babel) | named | Daniel 4:29 | right |
| s06e02g | 14.18-30.93 | Joppa | named | Jonah 1:3 | right |
| s03e03a | 0-784.6 | Mount Sinai (Horeb) | named | Exodus 19:2 | right |
| s03e06d | 464.02-474.1 | Peor | named | Deuteronomy 34:6 | right; the verse says Beth-peor, the label Peor |
| s08e07b | 0-353.54 | Jerusalem | setting | John 12:12 | right; John 12:12 is a distant proof, Luke 22:10 is nearer |
| s05e02d | 446.7-455.71 | - | none | Psalm 63:1 | right: a song |
| s05e06e | 0-423.53 | - | none | Proverbs 1:1 | right |
| s06e02g | 236.91-254.13 | - | none | Jonah 2:10 | right |
| s10e01c | 0-893.41 | - | vision | Revelation 10:1 | right |
| s05e05a | 0-525.6 | - | none | Psalm 1:1 | right |
| s05e02d | 537.38-557.22 | - | none | Psalm 54:1 | right: a song |
| s07e02b | 195.42-246.77 | - | none | Daniel 4:33 | right |
| s08e06d | 188.8-255.71 | - | none | Matthew 25:1 | right |
| s06e03d | 211.48-280.22 | - | vision | Isaiah 6:1 | right: a vision, though in the temple |
| s06e05e | 195.4-349.69 | - | none | Jeremiah 29:4 | right |
| s06e03d | 373.71-517.3 | - | none | Isaiah 9:1 | right |
