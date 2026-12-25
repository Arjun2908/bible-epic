# Compile phase (from 25 Dec 2026, 19:30 UTC)

The xAI credits are used up and Arjun adds no more money. **No picture and no clip is generated any more** (`generate.yml` refuses to run while the file `GENERATION_OVER` exists; never remove it, also not if xAI would accept requests again, because that could charge him). The work now is to finish the story from what exists and join it into parts people can watch.

## What we are making
- **The Story**: 37 parts of about 25-50 minutes, Genesis to Revelation in order, narrative only, one continuous film. Listed in `compile/parts.json`.
- **The Companion**: 11 parts beside it (Job, the Law, Psalms and Proverbs, the prophets, lists, the letters).
- `compile.py` joins sequence films: one title page at the start, a short fade between sequences instead of their end cards, one closing page with the accuracy notes, chapters, even loudness. `compile/done/<part>.json` holds the text for a video description with chapter times.

## How to work
1. `git pull --rebase`, `python pipeline/bsb.py build`, `python pipeline/next_task.py --claim`, then commit and push the claim at once (if the push is refused, pull and claim again). Several workers run at the same time: never touch another worker's sequence.
2. Do the task as described below. When it is finished: `python pipeline/next_task.py --done ID "one line: what was left out, shortened or borrowed"`, for a finished sequence also set `state/<id>.json` to banked, push, and claim the next one.
3. Stop when it prints NOTHING TO DO or NOTHING TO CLAIM.

## PART (compile)
`gh workflow run compile.yml --ref main -f part=<id>` (15-60 minutes). At most 8 compile runs at a time, so that films can still be rendered. While it runs, claim something else. When it is done look at `compile/done/<id>.jpg` (title, every join, closing page). `listen.yml` starts by itself afterwards; when it is done read `compile/done/<id>.listen.json`: the machine transcript against the script. Names are often misheard; that is no fault. A line that is missing, cut off or clearly different is a fault: find the cause (usually `narrate.yml` or a wrong timeline), repair that sequence, render it and compile the part again. Then `--done part-<id>`.

Flags checked on 25 Dec, 23:25 UTC: all 31 flagged lines of the 47 finished parts are misheard names or numbers written as digits, no fault. 1 Samuel 30:5 (story-17) and John 4:15 (story-27) looked cut off in the transcript; the recorded voice was measured there and speaks to the end of the line.

## SEQUENCE (finish)
Most pictures exist. Its `next_step` in `state/` says which are missing.
- Put the missing ids into `skip` in `layout.json` and cover their words with neighbouring pictures of the same moment (`again`), or borrow a picture from another sequence (`reuse`, `layreuse.sh`).
- A picture may only stand where it is TRUE: right person, right number, right place, nothing that contradicts the verse. Never show an unnamed face where the viewer will take him for a named person who looks different elsewhere. A landscape, a scroll, hands, a crowd from behind, a city, an army, a sky is the safe choice.
- A missing picture of a NAMED person (Ahab, Zedekiah, Jeremiah, Daniel ...): cut his portrait out of his committed character sheet with `python pipeline/portrait.py refs/REF-X.jpg episodes/<id>/art/A29a.jpg wide` (or `box ...`, see its head), look at it, and name it under `reuse` in `episode.json` as `{"id": "R29a", "tag": "I", "file": "episodes/<id>/art/A29a.jpg", "note": "..."}` with an id of your own that your `layout.json` places (`beat_of` or `again`). The same `file` entry takes maps and text cards drawn in code. Use a portrait where the person speaks or is spoken about, not for an action.
- Better than a bare portrait: free the person from his sheet (`pipeline/matte.mjs`, a free tool with its model inside the npm package) and set him before a finished painting of the right place (`pipeline/scene.py`; worked example `episodes/s07e02b/extras.py`: the king before his city, Daniel in the banquet hall). Files go to `episodes/<id>/made/<id>_t1.jpg`, select take 1. Look at every result.
- No picture longer than 6 seconds without a new camera move, none longer than 10.
- Missing clips are no fault: the painting with a camera move stands in.
- Delete nothing from the releases.

## SEQUENCE (shorten)
Fewer than about 60% of the pictures exist. Keep the scenes that have pictures and cut the others from the script. Keep whole connected passages, never cut inside a sentence so that its meaning changes, and keep what the story needs to be understood. Then gate, `narrate.yml` (free), layout, `assemble.yml`. State in `card_notes` which chapters are told and that the rest is left out. Daniel must keep the furnace, the writing on the wall and the lions if any honest pictures for them exist.

## SEQUENCE (new)
New files `episodes/<id>/`, made only from borrowed pictures plus maps, text cards and skies drawn in code (`pipeline/`, Pillow or numpy, the same fonts and colours as the captions). 8-12 minutes. Every word is still a verbatim BSB excerpt and passes the gate.
- `bridge01`, "The Return": from the exile to the silence before Christ. Ezra 1 and 3 (Cyrus, the foundation, weeping and joy), Esther only as one short passage on a text card (4:14), Nehemiah 1-2, 4, 6:15-16, 8 (the wall, the reading of the Law), Malachi 3:1 and 4:5-6 as the ending. It must lead into Luke 1.
- `letters01`, `letters02`, "Letters to the First Churches": whole short passages (for example Romans 5:1-11 and 8:28-39, 1 Corinthians 13 and 15, Ephesians 2:1-10, Philippians 2:1-11, 1 Thessalonians 4:13-18; Hebrews 11, James 2, 1 Peter 1, 1 John 4), over pictures from Acts of Paul writing, congregations listening, roads, ships and houses.

## FILM (render)
A banked sequence without a film: check its `next_step`, dispatch `assemble.yml` if no run is under way, look at `review/<id>/film_*.jpg`, repair, `--done film-<id>`.

## Sound
`compile/sound.json` (from `soundcheck.yml`) lists speech level and silent lines for every film. On 25 Dec three Gospel films had no sound at all because two cue times were equal; `mix.py` is fixed and now refuses a silent mix. Checking end frames is not enough: read the sound numbers too.

## Dropped
The ids under `dropped` in `compile/finish.json` have no pictures. They stay written in the repo for a later day. Do not work on them.

## Rules that still hold
Every rule in `PIPELINE.md` about accuracy, the gate, God the Father, Jesus, content and pacing. Never ask for or handle the API key.
