# The iPhone app

The canvas is the web page from `app/web`, carried inside the app. Films, narration, kept parts and the lock screen are native Swift. No third-party libraries. It needs iOS 17 or later and a Mac with Xcode to build.

## Open it in Xcode
1. Install XcodeGen once: `brew install xcodegen`.
2. In this folder run `xcodegen`, then `open Emmaus.xcodeproj`. The project file is made from `project.yml` and is not in git. Run `xcodegen` again after adding a file.
3. Give the app its data, in one of two ways:
   - **From your Mac:** `python3 app/tests/serve.py PACKED_DATA 8805` from the repository, where `PACKED_DATA` is the folder that `app/data/index.py` makes. The app looks at `http://localhost:8805`. This works for the simulator only.
   - **Inside the app:** copy the packed data into `app/ios/data`. The app then needs no address, and grows by the size of the data (the small edition is 250 MB, the full one 940 MB).
4. Choose an iPhone simulator and press Run.

**When the website is public:** change `EmmausData` in `project.yml` to its address. That is the only place.

## On your own iPhone with a free Apple ID
Apple's documentation says this is possible. Nobody has tried it with this app yet.
1. Xcode, Settings, Apple Accounts: sign in with your Apple ID.
2. In the project, under Signing & Capabilities, choose your personal team and change the bundle ID to one of your own, such as `com.yourname.emmaus`. Keep it in `project.yml` too, or `xcodegen` puts the old one back.
3. Put the data inside the app (above), because `localhost` on a phone is the phone.
4. Pair the phone with the Mac. On the phone turn on Settings, Privacy & Security, Developer Mode, and let it restart.
5. Choose the phone in Xcode and press Run. If the phone refuses to open the app, allow your own Apple ID under Settings, General, VPN & Device Management (from memory, not checked).

With a free account Apple lets the app run for **7 days**; then build and install it again. The limits are 3 apps on a phone, 3 devices, and 10 app IDs a week. ([Running on a device](https://developer.apple.com/documentation/xcode/running-your-app-on-simulated-or-physical-devices), [Developer Mode](https://developer.apple.com/documentation/xcode/enabling-developer-mode-on-a-device), [memberships](https://developer.apple.com/support/compare-memberships))

Sound with the screen locked needs only a line in `Info.plist`, which is there. I found no text that says whether a free account may use it, so that is **unverified**.

## What a paid account adds
It costs [99 US dollars a year](https://developer.apple.com/support/enrollment/). It brings TestFlight (others can try the app) and the App Store. Apps also stop expiring after a week (from memory, not checked).

**The verse on the Home Screen is left out.** A widget is a second small program and can only learn the current verse through an app group, which [has to be registered with an Apple developer team](https://developer.apple.com/documentation/xcode/configuring-app-groups).

## How it is made
| File | What it does |
|---|---|
| `Emmaus/Place.swift` | The one place for addresses |
| `Emmaus/Packs.swift` | Reads the data in pieces, keeps every piece on the phone, fetches and removes whole parts. At most 400 MB of pieces that were only passed by |
| `Emmaus/PageServer.swift` | Answers the page at `emmaus://app/`, with byte ranges, and gives it its letters without Google |
| `Emmaus/Page.swift` | The web view and the talk with `web/src/native.js` |
| `Emmaus/Cinema.swift`, `FilmScreen.swift` | The film: players, watchdog, and what is on the screen |
| `Emmaus/Voice.swift` | The narration, which finds its own way while the phone is locked |
| `Emmaus/LockScreen.swift` | Title, verse, painting and buttons on the lock screen |
| `Emmaus/Story.swift` | What the app must know of the story while the page sleeps |
| `Emmaus/Downloads.swift` | "Keep on this phone" |

**Films.** The page hands over the film, the second and the place of the painting. The app shows the painting, lets it grow to the whole screen, and lays the film under it; the painting goes only when the film shows its picture. The same happens at a jump, at the next film, and when the watchdog opens a film again: it does so when the film has stood still for 8 seconds and no data comes in, up to four times in a row.

**Narration.** While the page is awake it leads and the voice follows. On a locked phone the page sleeps; the voice then goes on to the next episode by itself, keeps to "Set a time" and to the chosen person, and tells the page where it is when the phone is opened.

**A new edition of the data** moves every byte. When `index.json` has changed, kept pieces are thrown away and kept parts are fetched again.

## Tests
- `python3 app/ios/check/bridge.py STAGED` tries the page's side in Chrome.
- Every push to a branch `app/ios-...` runs `check/run.sh` on GitHub's free Mac: it builds without signing, uses the app like a hand would (`Tests/AppTests.swift`) and prints what the app says, the text and brightness of every screen, and the brightness of recordings. To run fewer tests, name them in `TESTS` in `.github/workflows/ios.yml`. Test data is on the branch `app/ios-fixture`.
- Never use a runner whose name ends in `-large` or `-xlarge`: they cost money.

## What is not proven
- **The buttons on the lock screen are proven** in the simulator (run 52072123453, second attempt, 27 Dec 2026): next, pause and play reached the app for narration, pause and play for a film. In that run `testFilm` failed only because the test touched the canvas after the opening had ended; it passed with the same app code in run 52069177449, and the touch is corrected.
- **The look.** Nobody has seen the app. The tests read the text and brightness of the screens; the pictures are in the artifact `iphone` of each run.
- **Only a real phone can show:** memory on an older phone, smoothness, heat and battery, sound under the silent switch, after a phone call and with headphones, hours on a locked phone, films over a mobile network, the tap that is felt, and installing at all.
- **Not tried in the simulator:** walking with one person or "Set a time" on a locked phone, the end of a row of films, a part that is stopped half way, a new edition of the data with kept parts, the full data set.

`FEASIBILITY.md` holds what was measured before the app was built.
