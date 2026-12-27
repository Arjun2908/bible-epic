# Emmaus: the app (working name)

The whole Bible is one painting, and you are inside it. Every agent reads this file, `CONTRACTS.md` and its own brief in `agents/` before touching anything.

## What Arjun decided
- 25 Dec 2026: **the canvas is the app.** The land is added as its own feature. Full-screen movie mode is added. Built mostly by a parallel team of agents.
- The app must not be *only* a video player, but it must have a fully immersive view of the movie.
- Every word of Scripture is the Berean Standard Bible, letter for letter. Anything imagined is marked as imagined.
- God the Father is never shown with a face. Jesus is a historically grounded first-century Galilean.
- Missing passages are shown as still being painted, with their words readable.
- **No money.** No picture, clip or voice is generated. `GENERATION_OVER` stays. The xAI key is never asked for, printed or used.

## The release we are building
| Part | What the user gets | State (27 Dec 2026) |
|---|---|---|
| Canvas | All 19,989 paintings, people, echoes, find, together | built; faster, lighter, usable without sight or touch |
| Movie mode | From any moment, the finished film fills the screen; leave and you are at the same moment | built; checked in the iPhone simulator |
| The land | The story on a painted map, and where each person's life happened | built and reviewed |
| Words | The printed Berean Standard Bible, letter for letter, on every screen | built. In 21 passages the voice and the films leave words out or say a wrong word; Arjun decided on 27 Dec 2026 to leave the films as they are |
| Voice everywhere | All 30.5 hours of narration, at one level | built; whole site under 1 GB |
| Data | Rebuilt from a clean checkout by one command, in GitHub Actions | built |
| iPhone app | Canvas, native films, lock screen, downloads | runs in the simulator; never on a real phone |
| Website | https://arjun2908.github.io/bible-epic/ | Arjun said yes on 27 Dec 2026. online; `site.yml` updates it, started by hand, and `live.yml` checks it. Not listed by search engines and not announced yet |

## Facts already checked (25 Dec 2026)
- The 48 films are 63.4 GB, 1080p, about 5 Mbit/s, with captions in the picture. Chrome plays them straight from the GitHub releases: opened in 0.7 s, jumped to 15:00 in 1.1 s. Safari plays them only through `<source type="video/mp4">`; signed addresses lapse after about an hour.
- `web/films.json` gives the exact place of all 222 episodes in the films. Film second = `at` + episode second.
- GitHub releases send no CORS header. `<video>` and `<audio>` can play them; `fetch()` cannot read them.
- GitHub Pages allows about 1 GB per site. Pictures and data are about 630 MB; the voice (440 MB) does not fit beside them.
- Places: OpenBible.info geocoding data (CC BY 4.0) matched by verse. 2,454 of 11,834 passages name a place, in 168 of 180 Story episodes. 663 places, 428 with a confidence score of 500 or more of 1000. `data/places.draft.json`.
- Map shapes: Natural Earth, public domain (github.com/nvkelso/natural-earth-vector).
- iPhone builds: GitHub's standard macOS runners are free for public repositories, at most 5 at once. Putting the app on phones needs a paid Apple developer account.
- A claude.ai artifact holds 256 MB and cannot play the films. Movie mode can only be judged on a normal web address.

## The team
| Agent | Owns | First task |
|---|---|---|
| lead | plan, contracts, merging, `index.html`, `core.js`, `main.js` | integrate |
| movie | `movie.js`, `movie.css`, `films.json` | full-screen film from any moment |
| land-data | `land.json` | where every scene happens, and how sure we are |
| land-map | `land.js`, `land.css`, `map/` | the painted map |
| data | the data build, `files.js`, `pictures.js`, `voice.js` | voice everywhere, site under 1 GB |
| canvas | all other files in `web/` | speed, touch, access for blind users |
| iphone | `ios/` | prove films and canvas run on an iPhone |
| reviewer | `reviews/`, `tests/` | checks everyone else's work |

## Order of work
1. **Side by side:** movie, land-data, land-map (starts on the draft places), data, iphone feasibility. The reviewer checks each as it lands.
2. **Then:** canvas polish, iphone app, land joined to movie and people.
3. **Then:** launch rehearsal: the full site on a private address, real phones, church-night test.
4. **Gate:** the address is public (yes on 27 Dec 2026). Telling people about it, and letting search engines list it, wait for Arjun.

`TASKS.json` is the list. It says what each task needs and when it is done.

## How an agent works
1. Work in your own git worktree on a branch `app/<task id>`. Push nothing to `main`: the lead merges.
2. Edit only files you own. Need a change elsewhere? Write it in your report; the lead does it or asks the owner.
3. Before you report: `python3 app/tests/check_data.py .` and, with a staged data folder, `python3 app/tests/smoke.py STAGED OUT`. Then **look at the screens**.
4. Report in under 200 words: what works, what you saw with your own eyes, what you could not test, what you need from others.
5. Nobody reviews their own work. The reviewer can send a task back. Two returns: the lead takes it.

## Quality bar
- A task is done when it works on a 360 px phone, a sideways phone and a desktop, with no page error.
- Say what is not known. Never invent a verse, a place, a date or a certainty.
- If something looks worse than before, stop and tell the lead. The lead tells Arjun.

## Only Arjun decides
Public launch and address; anything that costs money; the Apple account; the name; the Bible-giving rule; new GitHub releases; turning any scheduled worker back on.
