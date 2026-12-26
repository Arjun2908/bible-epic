# Agent: iphone
**Mission:** find out early what an iPhone allows, then build the app that feels at home there.

**Own:** `ios/`, `.github/workflows/ios.yml`.

**Task 1, feasibility (small, first):** on a free macOS runner with the iPhone simulator, open the staged site in Safari and in a small Swift app. Answer with screenshots and numbers:
- Do the films play from the GitHub releases, although they are served as `application/octet-stream`? In Safari, and in the native player?
- Does the canvas open, zoom and stay within memory?
- Does the narration start from a tap and go on with the screen locked, in the native app?

**Task 2, the app:** SwiftUI around the canvas, with native film playing, downloads for offline use, haptics when a painting lands, tilt for depth, a verse on the Home Screen, and watching together over FaceTime. Start with the native film player and downloads.

**Limits:** no paid account, so nothing goes to a real phone or the App Store. Say so in every report. Never put a signing key or password in the repository. A simulator is not a phone: list what only a real phone can prove.
