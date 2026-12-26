# Review: movie-core

**Result: return, for one short round.** All four "done when" points hold and nothing blocks. But swiping down, a way out that the contract names, fails when the swipe starts on a control. Two other faults leave the film paused or playing when the user meant the opposite.

Reviewed: `b6aca74e` and `617647d2`, 26 Dec 2026. Chrome only, real films from GitHub, full data. `check_data.py`: all good. `smoke.py` (lite, four screens): all good, but it does not test movie mode.

## Done when
| Point | Result |
|---|---|
| Right second | 10 of 10 of my own passages, film compared with the painting by eye: s02e02e 150 s, s01e03b 300, s09e01d 60 (the shortest episode), s05e01f 200, s03e06d 410, bridge01 333, s08e04d 12, s10e01e 610, and from the Companion s06e04c 250 and letters02 500. Eight of them are the last episode of their film. I did not repeat the maker's 24. |
| Leaving within half a second | 10 of 10, at the same second, with the same painting. |
| One film runs into the next | s02e04f into film 6, and s10e01e into Job. The last picture holds for about 0.26 s, no black. The last film of all ends with a message and returns to the painting. |
| No Watch button where films cannot play | True when films are blocked and when the server answers 404. |

## Faults
### Should fix
1. **Swipe down does not leave when it starts on a control.** Phone, upright, 390x844: open the film, tap to show the controls, swipe down from the middle (from 195,422 or 195,335). The film stays open. The same swipes work when the controls are hidden, and other starting points work with them showing. Cause: `pointerdown` ignores everything that starts on a button.
2. **Double-clicking Watch opens a paused film.** Desktop: double-click Watch. The second click lands on the film and pauses it, so the user gets a still picture with a tag. On touch the same double tap is harmless.
3. **Paused, then Next into the next film: it plays while the app says it is paused.** Episode s02e04f at 235 s. Watch, pause, press Next painting until film 6 opens. It plays, but the button says "Play" and `hold` is true. Cause: in `go()`, the branch that uses the ready player calls `play()` without looking at the `play` variable. It needs the next film to be ready, so only in about the last 45 s of a film.

### Small
4. **The tag covers part of the Previous button on a 360 px phone.** 360x640, pause at s02e02e 150 s: they overlap by about 21 x 56 px.
5. **"Set a time" can end late in the film.** The film checks the limit only when the picture changes, so it can run into the next verse, by one picture at most (the longest in s02e02f is 7.5 s). One run ended 0.2 s late, another was still playing 2 s after its limit. The panel promises "at the end of a verse".
6. **Full screen can stay on after leaving.** `openMovie(pos.u,pos.t);closeMovie()` in one go: back at the painting, but the browser is still in full screen. Shown by script only. With Escape at 0 to 700 ms it did not happen; a slow phone might hit it.
7. **A slow line is called a failure.** At 400 kbit/s with 0.9 s delay: "Loading the film" at 2 s, then after 25 s "The film could not be played". It should say that the connection is too slow.
8. **`openMovie` returns true when films are blocked**, then opens, fails and closes again. The land will call it, so either the land asks `canWatch` first or `openMovie` refuses.
9. **The slider ignores Home and End.** Arrows work (10 s). Page Up and Page Down are not in the code either.
10. **On a phone the strip hides the second caption line and the reference** while the controls show. They come back when the controls fade.

## Is it immersive?
Yes. After the controls fade there is only the film, on black where the screen is longer than the film. No scroll bar, label or panel was left. In the recorded frames of opening and closing on an upright phone and a desktop I saw no black frame and no jump: the painting grows, and the film fades in over the same picture. On a sideways phone I checked the brightness of every frame, not each picture: no black there either. The page around the painting goes dark while it grows, which reads as intended.

**Upright phone, film lengthways: right.** At 360 px wide I estimate the captions at 19 px, easy to read once the phone is turned; an upright film would give about 11 px. The verse reference is about 8 px and hard to read. The turning movement is a strong hint, but nothing says "turn your phone", and nothing shows how to leave until the user taps. **For the lead:** consider one line, on the first visit only. It would break "nothing but the film" once, so the maker should not decide it alone.

**For the lead:** after Revelation 22 the next film is Job, without a word. The contract asks for that, but the Story deserves an ending.

## Tried, no fault
- Escape at 0, 30, 120, 400 and 700 ms; swipe during opening; a short swipe springs back.
- Dragging to both ends of the strip; tapping where hidden controls are only wakes them.
- Turning the phone during opening and during closing, and there and back quickly; resizing a window.
- An unpainted passage: no button, and `openMovie` refuses. Opening from the canvas.
- Watch during narration: narration stops, and after leaving, Play goes on from the film's second. Narration does not start by itself.
- Network lost while playing: it played on from memory for the 100 s I watched. Network lost before a jump: a message after 26 s, place kept.
- 1.5 Mbit/s: 54 s to start, then it stops and starts. The films need about 5 Mbit/s.

**Access:** focus goes to the film and returns to Watch, everything works by keyboard, all controls have names, the smallest target is 44 px. Reduced motion: no growing or turning, only the short fade.

**Code:** six openings and closings left the same count of page parts and listeners, no film address, and no extra animation loop. There are no object URLs. `still()`, `open()` and `close()` write `cam`, `focus`, `fly`, `vel`, `prev` and `stopAt`, which belong to other files and are not in the contract: a change there can break leaving the film. Read in the code, not seen: pressing Next while playing leaves the old film sounding until the new one shows a picture.

## Not tested
- Safari and any real phone: sound from the tap, full screen, the browser's own bars, the notch, true turning, orientation lock.
- Pinch to leave; a screen reader; larger system text.
- A film paused for more than an hour, when its address may expire.
- Sound by ear: I checked which players were running.
- The app's own fonts: these screens show fallback fonts.
- Opening speed: 2 to 7 s here, but the machine was heavily loaded.

Testing note: Chrome here trusts the proxy without `--ignore-certificate-errors`, so I did not use the flag.

Screens: `/tmp/review-movie`.
