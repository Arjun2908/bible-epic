# The pictures of the new design

Made once, on 27 December 2026; the results are in `app/web/next/`. The paths in these scripts are those of the machine that ran them.

1. `focus.py`: where a tall screen should look in each of the 19,989 paintings (faces first, then what stands out). Uses u2netp (Apache 2.0) and the BlazeFace full-range model (Apache 2.0). Result: `look.json`, two bytes a painting: the place to look, and a second one to glide from.
2. `pick.py`: proposes covers for the 222 parts and portraits for the 47 people.
3. `choose.json`, `faces.json`: what was chosen from them by eye.
4. `covers.py`: cuts them from the full paintings in the releases (from the film where a painting is not there), and writes `c/`, `p/`, `ui.json`, `ribbon.webp`.

The 27 parts of 31 December 2026 were added with `newdata.py`, `picknew.py` and `covnew.py`; `choosenew.json` holds the covers chosen by eye. Four people are new: Ezra, Esther, Mordecai and Nehemiah.
