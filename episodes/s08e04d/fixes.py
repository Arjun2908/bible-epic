# changes after review (executed by build_episode.py)
def P(i, prompt=None, motion=None):
    if prompt:
        s = next(s for s in stills if s['id'] == i); s['prompt'] = prompt; s['refs'] = [k for k in C if '{' + k + '}' in prompt]
    if motion: next(c for c in clips if c['from'] == i)['prompt'] = 'Animate this painting. ' + motion + T
P('A07b', "Seen from behind and a little above: a thin, bald old man in a shabby rust-red tunic lies on his belly on {MAT}, in the foreground with his back and the soles of his bare feet toward us, and stretches one arm forward toward the dark water of a stone pool in front of him. Between him and the water other people, also seen from behind, are already going down the broad stone steps into the pool. We see only backs and no face. Soft, dim, amber light. Medium wide view.",
  "The man on the mat stretches his arm forward and lets it sink to the floor. We see only backs. The people on the steps and the water are a still painting.")
P('B37b', "Seen from inside a stone house through its wide open door: outside, in warm golden daylight, a long line of people of every age, men, women, old people and children in plain wool clothes, comes up the path toward the door and toward us; we see their hopeful faces. The dark door frame stands on both sides of the picture. {NOHALO}. Wide view.",
  "The people come slowly on toward the open door and stay outside; the door frame does not move.")
P('C23b', "On a path {JESUS}, stands on the left, silent and serious. On the right {JAMES_Z}, speaks to him with a stern, impatient face, his arm stretched out behind him, pointing away to the right edge of the picture. Between them, farther back, stands {JOHN_Z}. {THREE}. {ONLYJ}. {TYREBG}. {NOHALO}. {GRAVE}. Medium view.",
  "The man in slate-blue speaks urgently and keeps his arm pointing back; the man in the cream mantle listens." + LIPS + CAPE + KEEP)
# landscapes and objects held as pictures, without a clip (budget)
clips[:] = [c for c in clips if c['from'] not in ['B35b', 'B38a', 'B62a']]
# after clip review: held as pictures (B39a the sheep walk out of the fold, B64a surf appears at their feet, C31b never came back from the video model)
clips[:] = [c for c in clips if c['from'] not in ('B39a', 'B64a', 'C31b')]
