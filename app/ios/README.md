# The iPhone app

The paintings, the verse and the map are the web page from `app/web`, carried inside the app. Everything that floats over them is the system's own, in Liquid Glass: the tab bar with its search button, the buttons over a painting, and the sheets. Narration on a locked phone, kept parts and the lock screen are native too. No third-party libraries. It needs **iOS 26 or later** (Liquid Glass does not exist before that) and a Mac with Xcode 26 or later to build. Older iPhones can use the website.

## Open it in Xcode
1. Install XcodeGen once: `brew install xcodegen`.
2. In this folder run `xcodegen`, then `open Emmaus.xcodeproj`. The project file is made from `project.yml` and is not in git. Run `xcodegen` again after adding a file.
3. The app reads its data from the public website (`EmmausData` in `project.yml`), so there is nothing to prepare. To carry the data inside the app instead, copy the packed data into `app/ios/data` (about 940 MB).
4. Choose an iPhone simulator and press Run.

## On your own iPhone with a free Apple ID
Apple's documentation says this is possible. Nobody has tried it with this app yet.
1. Xcode, Settings, Apple Accounts: sign in with your Apple ID.
2. In the project, under Signing & Capabilities, choose your personal team and change the bundle ID to one of your own, such as `com.yourname.emmaus`. Keep it in `project.yml` too, or `xcodegen` puts the old one back.
3. Pair the phone with the Mac. On the phone turn on Settings, Privacy & Security, Developer Mode, and let it restart.
4. Choose the phone in Xcode and press Run. If the phone refuses to open the app, allow your own Apple ID under Settings, General, VPN & Device Management (from memory, not checked).

With a free account Apple lets the app run for **7 days**; then build and install it again. The limits are 3 apps on a phone, 3 devices, and 10 app IDs a week. ([Running on a device](https://developer.apple.com/documentation/xcode/running-your-app-on-simulated-or-physical-devices), [Developer Mode](https://developer.apple.com/documentation/xcode/enabling-developer-mode-on-a-device), [memberships](https://developer.apple.com/support/compare-memberships))

Sound with the screen locked needs only a line in `Info.plist`, which is there. I found no text that says whether a free account may use it, so that is **unverified**.

## On iPhones with TestFlight
The workflow `testflight` builds the app on GitHub's free Mac and hands it to Apple; no Mac of one's own is needed. It is started by hand, from `main`. It needs an app record in App Store Connect with the bundle ID `io.github.arjun2908.bibleepic` and four repository secrets, which only Arjun enters (named at the top of `.github/workflows/testflight.yml`). Without them it builds and stops there. The build number is the number of the run.

The bundle ID is for ever once the first build is handed over. The name of the app can still change.

## How it is made
| File | What it does |
|---|---|
| `Emmaus/EmmausApp.swift` | The app, and the talk between page and phone |
| `Emmaus/Shell.swift` | The page on the whole screen, under a real tab bar controller (only there the tab bar is made of glass). A touch that meets no tab goes to the page |
| `Emmaus/Controls.swift` | The glass buttons over a painting |
| `Emmaus/PageSheet.swift` | Find, "This painting", Together, Roads and About as native sheets |
| `Emmaus/Downloads.swift` | "Keep on this phone" |
| `Emmaus/Page.swift`, `PageServer.swift` | The web view, and the page at `emmaus://app/` with byte ranges |
| `Emmaus/Packs.swift` | Reads the data in pieces, keeps every piece on the phone, fetches and removes whole parts. At most 400 MB of pieces that were only passed by |
| `Emmaus/Voice.swift`, `LockScreen.swift`, `Story.swift` | The narration while the page sleeps, its buttons on the lock screen, and what the app must know of the story for that |
| `page/native.js`, `page/native.css` | The page's end of the talk. PageServer adds them; the website does not have them |

**The page stays the one that knows.** `native.js` tells the app where each floating control is, what it is called and what it looks like; the page's own button keeps its place but is not seen. The app draws it in glass at that place, and a touch comes back as a click on the page's button. A sheet is told the same way, as a list of rows. So a new button or row in the page needs one line in `native.js`, and the website and the app cannot drift apart.

**Glass only where it belongs.** It is for what you press, not for what you look at: the verse, the ribbon, the covers, the cards and the map are painted by the page.

**Films** play in the page, as on the website. **On a locked phone** the page sleeps and its film stops; the narration goes on from the same second, moves to the next part by itself, keeps to "Stop after", and hands back when the phone is opened.

**A new edition of the data** moves every byte. When `index.json` has changed, kept pieces are thrown away and kept parts are fetched again.

## Tests
- `python3 app/ios/check/page.py STAGED` tries the page's side in Chrome.
- Every push to a branch `app/ios-...` runs `check/run.sh` on GitHub's free Mac: it builds without signing, uses the app like a hand would (`Tests/AppTests.swift`) with the public website's data, and prints what the app says. To run fewer tests, name them in `TESTS` in `.github/workflows/ios.yml`.
- **The screens of the newest run are on the branch `pictures/ios`.**
- Never use a runner whose name ends in `-large` or `-xlarge`: they cost money.

## What is not proven
**Only a real phone can show:** memory on an older phone, smoothness of the glass over a film, heat and battery, sound under the silent switch, after a phone call and with headphones, hours on a locked phone, films over a mobile network, the ticks that are felt, and installing at all.

`FEASIBILITY.md` holds what was measured before the app was built.
