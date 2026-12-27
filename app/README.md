# Emmaus (working name)
The whole Bible, painted: the finished film fills the screen and is the painting behind the verse. Start with `PROJECT.md`, then `CONTRACTS.md`, then your brief in `agents/`.

- `web/` the page: `index.html`, styles, one file per feature in `src/`. No framework, no build step.
- `data/` the scripts that turn finished episodes into the page's data. `pip install -r app/data/requirements.txt`, then `python3 app/data/build.py all` (its first lines explain parts, folders and options), or let the workflow `app data` do it. `compare.py` judges the result, `films.py` makes the film positions.
- `tests/` `stage.sh DATA OUT` puts page and data together, `serve.py` serves it, `access.py` goes through every screen on five sizes, `touch.py` uses it with a finger, `live.py` opens the public website, `check_data.py` checks the contracts.
