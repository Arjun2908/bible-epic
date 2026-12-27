# Emmaus (working name)
The whole Bible as one zoomable painting. Start with `PROJECT.md`, then `CONTRACTS.md`, then your brief in `agents/`.

- `web/` the page: `index.html`, styles, one file per feature in `src/`. No framework, no build step.
- `data/` the scripts that turn finished episodes into the page's data. `pip install -r app/data/requirements.txt`, then `python3 app/data/build.py all` (its first lines explain parts, folders and options), or let the workflow `app data` do it. `compare.py` judges the result, `films.py` makes the film positions.
- `tests/` `stage.sh DATA OUT` puts page and data together, `serve.py` serves it, `smoke.py` walks through every screen, `check_data.py` checks the contracts.
