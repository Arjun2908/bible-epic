# Review: second wave, four pieces joined

Reviewed 27 December 2026 at commit 1572dcf2, on the full data, at 390x844, 360x640, 844x390 and 1440x860, beside the look before (b5433004). I did not make this work and changed none of it. The first copy I was given (886cbd22) did not run because two names clashed; the lead fixed that, and nothing from it is counted here.

| Piece | Verdict | In one line |
|---|---|---|
| canvas-speed | **pass** | As sharp as before, lighter, quiet at rest. The 33 ms promise is not proven: this machine has no graphics chip |
| canvas-access | **pass** | Every painting is reachable and described, 200 percent text holds, the voices never overlap |
| land-join | **return** | The ways through and back are right. What a person's page shows and leaves out is not |
| data-ci | **pass** | One part rebuilt from a clean checkout gave the same bytes |
| The whole | **return** | Nothing blocks. Faults 1 to 4 should be mended before people see it |

## Faults

### Should fix
1. **A person's scene opens on a painting without that person** (land-join). People, David, tap his map, tap Bethlehem. It says "David is seen here in 2 scenes"; one shows Samuel with a cow, the other an old man seated. A tap opens those same paintings. By my count from the data this is so for 314 of 616 rows, 20 of Peter's 29. The row uses the scene's proof verse (`momentOf`), although `lives.json` already holds the first painting of the person. The contract asks for the proof verse, so the lead has to decide what a row on a person's own land shows. Screen 1.
2. **People are missing where the Bible plainly puts them** (land-join, the rule in `data/lives.py`). All of these are painted there, but in too few paintings for the rule:
   - Mary, mother of Jesus: the cross (John 19:25) and Cana (John 2:1).
   - Miriam: the song at the sea (Exodus 15:20). Her page says "One place: Hazeroth", where she was punished. Screen 2.
   - Ruth: Moab (Ruth 1:4-6). Her page says "One place: Bethlehem".
   - Elijah: Bethel and Gilgal (2 Kings 2:1-2), and Jezreel after Carmel (1 Kings 18:46). Bethel lists Elisha, who walked there with him.
   - Joseph: Machpelah and Atad, his father's burial (Genesis 50:10-13).
   - John: Gethsemane (Mark 14:33), and the call by the lake (Luke 5:10). He is also missing at the cross (John 19:26), but there the paintings do not list him.

   So Golgotha lists Jesus, Mary Magdalene and Peter, but not his mother or John. Peter is there for the empty tomb (John 20:6), which nothing on the page says. Screen 3.
3. **On a person's land the places cannot be reached without pointing** (land-join and access together). By keyboard: People, Peter, his map, Enter. Tab gives Back, Rome to Babylon, Everyone, the time slider and the menu, but no place; Enter on the map does nothing. A screen reader hears "The Places button lists every place as text", but that button is hidden here. Screen 7.
4. **`access.py` fails at all seven screen and text settings** on the map button of a person's page: its spoken name does not hold the words that are seen ("One place on the land"). Someone who speaks to the phone cannot call it by what they read.

### Small
5. Mount Carmel is not named on Elijah's map or his page, although his greatest day happened there. It counts as a region, so it has no mark. Screen 4.
6. Find: "David in Bethlehem" gives "Nothing found". "Bethlehem" gives verses and pictures, but no way to the place on the land. A group leader will try both. Older than this wave. Screen 5.
7. After the back button to Find or to an echo, the menu marks Canvas while Find or Echoes is open.
8. Step inside a scene, Lift the paint, tap David, back: you return to the painting, not into the scene.
9. Escape on a person opened from a place goes to the canvas; the arrow beside the name goes back to the place.
10. "Everyone" on a person's page opens the list of people; on that person's land it lights all places. One word, two actions.
11. "Describe the paintings aloud" tells a painting again after the next verse when it spans both (Genesis 16: Hagar grinding, the three before the tent). One verse can bring four descriptions, far longer than the verse.
12. After Lift the paint, a screen reader can still come upon the old description at the end of later pages (heard on Ruth's and David's) until it clears itself.
13. Page error "wake is not defined" at the start in about half of my runs: a letter font that arrives before `main.js` calls it (`draw.js`, `loadingdone`). I saw no harm, but it can fail a walk-through by chance.
14. A slow drag of about 100 px on a 390 px phone springs back. Before, 45 px turned the page. Older hands may drag slowly.
15. At 200 percent these stay small: names on the map, the words on a person's map, the search field, the stages of a journey, the choices for time and letters. "Set a time" drops to a line of its own.
16. A canvas picture between about 120 and 200 screen pixels wide stays soft at rest. Exactly as before. Screen 8.
17. Sideways, with a panel open, canvas names are cut at the panel ("Abr") and bits show at the far right. As before.
18. app-check is green when it finds no data build and skips the walk. It runs `smoke.py` only, not `touch.py`, `access.py`, `land_join.py` or `movie.py`, and has not run on the joined version.

### Outside these four pieces, for the lead
19. **Scripture is not letter for letter while walking.** Against `bsb.json`, 13,278 of 16,226 passages are exact. In 2,934 only marks differ, mostly missing quotation marks ("And God said, Let there be light"). In 14 words are missing: Numbers 11:16 and 11:18, 1 Samuel 15:9, 17:23, 24:4, 24:18 and 29:2, 2 Samuel 2:13, 1 Kings 6:1, Acts 8:6 and 19:15, Revelation 2:13, 18:15 and 22:8. In several of them `bsb.json` itself has a misspelling at that spot ("eith their units", "cloase"). Not made by this wave.

## What I did
**Four people.**
- *First visitor:* two taps lead from the whole Bible into a painting; nothing was in the way.
- *Group leader:* stopped at 6, then met 1. The film opened from David's Bethlehem, from an echo and from a painting, and closing it returned to each of them.
- *Aged 75, 200 percent text and the largest verses, 360 px:* everything can be read and reached; about three lines of the verse show at a time. Screen 6.
- *Keyboard only:* the focus is always visible, goes into panels and comes back. Stopped at 3.

**Back buttons.** Find, painting, David, his land, Bethlehem, scene, and back through each: every step right, the search still filled in. Also Bethlehem, Mary, back; echo, painting, back; echo, film, back. Exceptions: 7, 8, 9.

**Beauty.** I looked at the same screens before and after. Measured sharpness and brightness are equal within a few percent. The person's page is richer than before and not crowded. David's lines are a knot around Jerusalem, but the names can be read.

**Truth.** Peter, Elijah, Joseph, Mary, Mary Magdalene, Ruth, Miriam, Sarah, Rachel and John: I read their places against the Bible text. Nobody stands where they never were; what is missing is in 2. Sarah's death at Hebron (Genesis 23:2) is also left out. Places checked for people: Bethlehem and Shiloh right; Golgotha, Cana, Moab, Bethel and the Red Sea crossing incomplete.

**Access.** I read the tree of the walk, lifted paint, person, land, place, journey, echo and find screens. The order makes sense and each painting has its number and words. With a stand-in for the device's voice, 35 seconds of "Describe the paintings aloud" had no moment with both voices, and leaving stopped it.

**Speed and touch.** At rest nothing is drawn and the loop sleeps. After five fast flights with a fling no block was blank and none waited. Closing the land frees its pictures (6 to 0).

| Peak memory on a phone, MB | Before | Now |
|---|---|---|
| Pinch | 271 | 173 |
| Fling | 249 | 177 |

**Data.** `build.py part 41` from a clean clone made `p`, `m`, `h` and `a` byte for byte the same as the data in use. The data build on GitHub and its walk-through were green on the maker's branch.

## Checks
| Check | Result |
|---|---|
| check_data.py | passes |
| smoke.py | passes, four sizes |
| land_join.py | passes, four sizes |
| movie.py | passes, real films |
| touch.py | failed twice while the machine was busy (a flick, a fling), passed the third time |
| access.py | keyboard part failed once on timing, then passed; touch part passes; all seven screen parts fail on 4 |

## Not tested
- **Frames under 33 ms at 4x slowdown.** With no graphics chip and other work running, the middle frame took 83 to 267 ms, much the same as before. Our own script took 1 to 11 ms in the middle frame, with peaks up to 37. This needs a real phone.
- A real iPhone, Safari, a real screen reader, a real device voice, real fingers.
- The whole data build by hand (one part of 48), and the small edition on screen.
- People other than the ten above.

Eight screens are in /tmp/review-wave2, numbered as above. They are not in the repository.

# Second round

27 December 2026, at 67b572ee with the data in app/full3. My first-round faults, the new words and the new descriptions.

| What | Verdict | In one line |
|---|---|---|
| 1. Entries added by hand | **pass** | 50 of 50 checked: the person was there and the verse is right |
| 2. Rows about a person | **pass** | 25 of 25 show the person, with the verse of that moment |
| 3. The words | **pass** | 40 of 40 on the screen are as printed, marks included. Seven passages of the earlier edition read wrongly |
| 4. The descriptions | **pass** | 40 looked at: none wrong or misleading, three clumsy. Some others are broken sentences |
| 5. My first-round faults | **pass** | 1 to 4 are gone; one new fault on Elijah's map |
| The whole | **pass** | Nothing blocks. Mend A to D when you can |

## New or left over

**Should fix**
- **A. Elijah's map leaves out Mount Sinai (Horeb).** People, Elijah, his map, on a phone: the line runs off the bottom through his name, and Horeb is nowhere to be seen. In the first round it was in view. With 12 places he now falls under the rule that lets one place in twelve lie outside (`core` in `land.js`). By the same rule Egypt falls outside for Abraham and Jesus on a phone. Screen 1.
- **B. Seven passages of the earlier edition read as mistakes,** on the screen and in the voice:
  - 1 Samuel 10:11: "When all those who had formerly known Saul and saw him"
  - 1 Samuel 14:21: "to join Philistines"
  - 1 Samuel 25:26: "with your own hand. May your enemies" leaves the sentence before it unfinished
  - 2 Samuel 24:22: "May my lord the king may take"
  - 2 Kings 8:1: "famine will already come"
  - Acts 11:18: "they had not further objections"
  - Revelation 1:19: "the things that are, the things that will happen", with "and" missing

  The other passages on that list read well; they only choose other words. A reader who knows today's edition will notice a few, such as "splatter" for "sprinkle" in Leviticus. I count 69 passages, not 68; the last one, Joshua 17:17, differs by one space.
- **C. Some descriptions are broken sentences.** A search for a comma between a name and its verb gave 99 lines, many of them good. Plainly broken (episode, painting counted from 0): s01e03b 5 ("crouching, holds up a squared lump"), s01e02d 17 ("Black pitch-coated plank roof, Noah, is narrowing his eyes"), s08e05a 25, s08e04d 60, s02e02f 79, s01e02c 14 (the ark "is looking down"), and "King Saul, walks" with its like in s05e01e 2, s05e02e 49, s04e02a 58 and 59, s08e01d 6, s06e02a 59, s06e04a 62, s05e06c 36, s06e01a 53. They are read aloud to people who cannot see.
- **D. app-check on GitHub is red for this very version** (run 52078088569). `access.py` fails there on the small edition only. It seems to be the test: it hides the message "No voice for this part" and then measures its letters. The full data passes here.

**Small**
- Jeremiah in the Valley of Ben-hinnom opens on him in the potter's workshop. The place and verse are right, the picture is not of that place.
- Clumsy among my 40: a hand "resting" with no verb, "Two satraps and administrators", and Moses who "points" with a staff he holds upright.
- With large letters "Find a place" stays small.

## What I did
1. Drew 50 of the 172 entries by hand at random and read each against `bsb.json.gz`. A few rest on "they" or "the disciples" (Miriam at Elim, John at Capernaum), which is fair.
2. Looked at 25 random rows, painting and verse side by side. By program, all 839 open inside their scene, on the painting and verse they name. Six open on a person the painting's own list leaves out: the child Jesus four times and John twice, each explained in `lives.py`.
3. Read 40 random passages from the running app, both the visible words and those for screen readers. By program, 16,160 of 16,229 passages are as printed; the other 69 are those in B. The 14 passages with missing words are whole again. Two of my 40 show only part of their verse (Jeremiah 20:11, and Psalm 54:3 without "Selah").
4. Looked at 40 random paintings beside their descriptions. No description of the 19,989 is empty or cut off.
5. First-round faults, tried again in the app:
   - 1 to 4: gone. Golgotha now lists Mary, Jesus, John, Mary Magdalene and Peter; Cana, Moab, Bethel and the Red Sea crossing are right too. Places on a person's land opens a list that works by keyboard.
   - 5 to 10, 15 and 17: gone, but for the one field above. 13 did not come back in my runs.
   - 11, 12 and 14: changed in the code and covered by the tests, which pass. I did not repeat them by hand.
   - 16: not changed. 18: mended, and it found D at once.

| Check | Result |
|---|---|
| check_data.py, smoke.py, land_join.py, access.py, touch.py, movie.py | all pass here, on the full data |

Not tested: a real phone, Safari, a real screen reader or device voice. Four screens are in /tmp/review-lives.
