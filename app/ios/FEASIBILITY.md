# What an iPhone allows

Task `ios-feasibility`, 26 December 2026. Tested on free GitHub Macs with the iPhone simulator: iPhone 16 with iOS 18.6 and iPhone 17 with iOS 26.2. No real phone was used.

**Short answer: yes.** The films play in Safari and in a native player, the canvas runs, and narration goes on while the screen is locked. The real movie mode and the Land work in the simulator too (next section). Whether a real phone has enough memory is still open.

Each answer is marked **measured** (a run shows it), **inferred** (follows from the code or the numbers, not run), or **phone** (only a real phone can show it).

Runs: [A, iOS 18.6](https://github.com/Arjun2908/bible-epic/actions/runs/51881775408), [B, iOS 26.2](https://github.com/Arjun2908/bible-epic/actions/runs/51885770648), [C, iOS 18.6](https://github.com/Arjun2908/bible-epic/actions/runs/51891603525), [D, iOS 26.2](https://github.com/Arjun2908/bible-epic/actions/runs/51895794705) (its iOS 26 half was used), [E, iOS 26.2](https://github.com/Arjun2908/bible-epic/actions/runs/51916148031), [F, iOS 26.2](https://github.com/Arjun2908/bible-epic/actions/runs/51918112641).
The numbers are in the job log of each run (lines starting `LOG`, `MEM` and `SCREEN`). The screenshots are in the run's artifact.

## The real movie mode and the Land
Run on the page as merged at ba257c76, on iOS 26.2 with real touches. Runs E and F, the only two attempts. **Measured**, unless marked.

| Step | In the app (E) | In Safari (E and F) |
|---|---|---|
| Watch button while walking | There, and can be touched | The same |
| Tap Watch | Opens at the right second (284.47 = 278.97 in the episode + 5.5) and is not muted. Picture after 3.3 s | Right second, not muted. Picture after 1.5 and 3.1 s |
| Black gap | None: the middle of the recorded screen never fell below 37 of 255 | None: never below 30 |
| Leave by swiping down | Same moment (film 298.75, episode 293.25) | Same moment |
| Turn sideways while walking | Starts with sound after 2.6 s | Starts **silent, with "Tap for sound"** (E); one tap brought the sound |
| Turn back | Closes 0.1 s from the last film second | Closes 0.7 s from it in E, on a machine drawing 2 frames a second; 0.0 in F |
| Touch Bethlehem in the Land | Its panel opens (14 scenes) and scrolls | The same |

"With sound" means the player was playing, not muted, and had its sound track. A simulator run cannot hear it.

**Two things to do**
1. **Sound on a turn in Safari.** Call `load()` on both empty players in the first ordinary tap. In F the test page did this from outside, and the turn then started the film unmuted, without "Tap for sound". One run only. This corrects my earlier advice: building the players on `ready` is not enough.
2. **The page came back 96 points too short in the app** (778 instead of 874) after Watch and leaving. Those 96 points are the space for the clock and the home bar. The likely cause is the page's own full-screen call, which my shell allowed; it did not happen after a turn, where that call is refused. The shell now forbids it, since the page fills the screen anyway. **Not confirmed:** in F the app opened slowly, the test's first tap came too early, and it never reached an episode. That is a fault of the test, not of the app.

## Answers
| Question | Answer | Evidence | What it means |
|---|---|---|---|
| 1. Do the films play in Safari? | **Not with a plain `video.src`. Yes when the page says what the file is:** `<source src="..." type="video/mp4">`. **Measured** on both systems. | Plain `src`: `MediaError 4`, no message; all 48 films failed in run A. With the type: 48 of 48 open, jump to 900 s and advance (B, C, D). Shorter films were tested one minute before their end. Typical time to open 0.3 to 0.4 s (slowest 5.0), to jump 0.5 to 0.7 s (slowest 2.5). | Movie mode must use `<source type>`. No new hosting is needed. |
| Why does a plain `src` fail? | An address ending in `.mp4` that redirects to one without an ending, sent as `application/octet-stream`. **Measured** with a copy of a film on a local server. | The same file sent as `video/mp4` plays. Sent with GitHub's headers but no redirect, it plays. After the redirect it fails, and the type cures it (B, C, D). | The "attachment" header does no harm. |
| 2. Do they play in a native player? | **Yes, with `AVURLAssetOverrideMIMETypeKey: "video/mp4"`, but in one run 3 of 51 stuck.** Without the key, no. **Measured.** | Without: `AVFoundationErrorDomain -11828 Cannot Open`, underlying `NSOSStatusErrorDomain -12847`. With: all 51 plays in each of A, B and C, but 48 of 51 in D: 201 of 204 together. The three opened, showed the picture at 900 s, and then stood still for 30 s with no error. Typical open 0.6 to 0.8 s, jump 0.6 to 0.8 s. In C and D the picture itself was read back from every film and none was black. | `FilmPlayer.swift` sets the key already; it needs iOS 17. The app also needs a watchdog that jumps again or reopens a film that stands still. I do not know the cause (see below), and that cure is not tested. |
| What if a film's link lapses? | GitHub's signed link works for about an hour. The native player fetches a new one by itself. **Safari stalls for good, with no error.** Opening the film again cures it. **Measured** with a local link that lapses after 20 s. | A real link still worked after 47 minutes and was refused (HTTP 618) after 65. Safari sent over 1,600 refused requests, stayed at 900 s for 25 s and reported nothing that names the cause (B, C, D). Opened again, it was playing past 904 s within 5.5 s (C, D). | Matters after a long pause. The longest film is 49 minutes, so playing straight through is safe (**inferred**). |
| 3. Does the canvas run in the app? | **Yes.** It opens, zooms with two fingers, enters a painting and plays narration after a tap. No JavaScript error. Missing parts did not break it. **Measured.** | A, B. The sound sent to the speaker was measured and was not silent. | A web view is a sound base for the app. |
| And in Safari? | Yes, **but two fingers can zoom the whole page instead of the canvas.** The view shrank from 393 to 79 points wide and the buttons left the screen. **Measured.** | A, B. With `touch-action: none` on everything, and `pan-y` on the two scrolling texts, the page stayed at 402 points (B). It did not happen in the app. | Canvas agent: a fix is needed in `style.css`. Likely cause: a finger that lands on a button, which has `touch-action: manipulation` (**inferred**). |
| How much memory? | With the picture caches full, the Mac used **439 MB** more upright and **680 MB** more with the sideways limits. **Measured.** | B. The pictures alone are 345 and 559 MB. The page's own process never passed 160 MB, because a simulator keeps pictures in another process, so that number says little. | With the full data the worst case is about 375 MB upright and 610 MB sideways (**inferred** from `index.json`). A phone held sideways gets the desktop limit of 18 large sheets. Whether iOS ends the page: **phone**. |
| Canvas limits? | One canvas may hold 8192 x 8192 = 67.1 million pixels; 8193 x 8192 fails. 100 canvases with 1,678 MB together met no limit. **Measured.** | A, B. | Our canvas is 3.2 million pixels and the widest sheet 9.9 million. The total on a phone may be lower: **phone**. |
| 4. Does narration go on with the screen locked? | **Yes in a native app with the audio background mode. The page's narration went on too, in the app and in Safari.** **Measured** for one minute each. | The control app, with no sound, was put to sleep and said nothing for over a minute. With narration it reported every second and the sound had moved on by the full time (B, C, D). Canvas narration: C and D. | While locked, the page draws nothing, and the step to the next episode hangs on drawing. So narration will stop at the end of the episode (**inferred** from `main.js` and `walk.js`). |
| 5. Does a turn reach the page? | **Yes.** `orientationchange`, `resize`, `screen.orientation` and `matchMedia` all fire. At `orientationchange` the page still has its old size; `resize` comes about 0.1 to 0.3 s later. **Measured.** | A, B, C, D. | Read the size at `resize`, as movie mode does. With the phone's rotation lock on, no event is expected: **phone**. |
| May the film start with sound on a turn? | In Safari, **only in a video element that was loaded during an earlier tap.** Being on the page is not enough. **Measured.** In the app, yes. | B, C, D: a video made after the turn is refused (`NotAllowedError`); one given its film during an earlier tap plays. E: the players of movie mode were on the page but empty, and were refused. F: after `load()` on them in an earlier tap, they played with sound. | Call `load()` on both empty players in the first tap. The app's web view has the limit switched off in `CanvasScreen.swift`. |
| Can the page fill the screen? | **Not in Safari.** `requestFullscreen` does not exist on iPhone. Sideways, the page gets 852 x 343 of 393 points at best, and 874 x 296 of 402 on iOS 26 with several tabs open. A tapped video can fill the screen with Apple's own controls. **In the app, the page gets the whole screen.** **Measured.** | A, B, C, D. | True full-screen movie mode with our own controls needs the app. Opening the site from a Home Screen icon may also do it: not tested. |

## The three native films that stood still
All in run D: `companion-11` (it played later in the same run), `story-06` and `story-10`. The jump to 900 s was reported done after 36 to 84 ms, where it normally takes 160 to 1,500 ms, and then time did not move. The same films played in A, B and C, and in Safari in D. It could be the simulator, the busy machine, or a real race between jumping and playing. The probe passes even when a film fails, so read the log and not only the green tick.

## What `movie.js` needed for iPhone
Built and merged: a typed `<source>`, errors read from it, the players made on `ready`, and a film that stands still is opened again. Still open: `load()` in the first tap, above. Opening again after a stall was not run in the simulator with the real page.

## Does narration join without a gap in WebKit?
**Not tested.** These runs show that pieces follow each other and that sound goes on across a join. They do not show whether `decodeAudioData` removes the encoder's silence, and they used the older `voice.js`. To settle it, compare the decoded length of a piece with its true sample count, which the new `voice.js` already works out in `lead()`.

## What only a real phone can show
- Whether iOS ends the page for using too much memory, above all on older phones and sideways.
- Smoothness, heat and battery. The simulator uses the Mac's processor.
- Locked-screen sound over hours, after a phone call, with headphones, and under the silent switch. The simulator did not silence the sound category that a phone must silence, so it does not follow all of Apple's sound rules.
- The controls on the lock screen. The canvas showed up there under the name "localhost". The native test did not show its title, and I do not know why.
- Films over a mobile network or in Low Power Mode, and the phone's rotation lock.
- Installing at all: this needs the paid Apple account.

## Not done
- **I did not see the screenshots.** This workspace is not allowed to reach the server that holds GitHub's artifacts. Instead the Mac read the text and brightness of each one, and that is in the logs. Someone should open one artifact and look.
- The newest system, on `macos-26`, was never tested: GitHub had no free machine both times. iOS 26.2 ran on `macos-15`.
- Downloads for offline use, and the canvas served from inside the app.

## Recommended
1. Movie: `load()` on both players in the first tap.
2. Canvas: the `touch-action` fix if it is not in yet, and a cache limit counted in megabytes for phones. A start would be 200 MB, to be settled on a real phone.
3. iPhone app: first check that the page keeps its height after leaving a film. Then SwiftUI around the canvas, with the native film player (and its watchdog) and native narration, which also moves on at the end of an episode.

## Running it again
Push a change in `app/ios/` to a branch named `app/ios-...`. `.github/workflows/ios.yml` runs `probe/run.sh`, which builds the app (`project.yml`, no signing), starts a simulator and runs `Probes/Probes.swift`. Test data comes from the branch `app/ios-fixture`, which is never merged and can be deleted when no more runs are needed.
