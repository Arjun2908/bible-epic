"""Pictures of the compile phase, made from finished paintings only (nothing is generated): persons of the character sheets set before other paintings (pipeline/scene.py), second takes, borrowed pictures.
Run from the repo root: python episodes/s07e02b/extras.py. Needs out/media/<unit>/stills (media.zip of s07e02a, s07e02b, s07e02c, s06e05b, s06e03e) and the freed figures in out/cut (matte.mjs). Result: episodes/s07e02b/made/<id>_t1.jpg"""
import sys, shutil, os; sys.path.insert(0, 'pipeline')
M = 'out/media/'; S = M + 's07e02b/stills/'; Y = M + 's07e02a/stills/'; O = 'episodes/s07e02b/made/'
ROOM = (Y + 'B10a_t1.jpg', (.62, .05, .38)); LAMP = (S + 'D05a_t1.jpg', (0, 0, .46)); HALL = (S + 'D01a_t1.jpg', None); HALL2 = (S + 'D01a_t2.jpg', (.35, .1, .62)); NIGHT = (Y + 'B11a_t1.jpg', None); GOLD = (S + 'A04a_t1.jpg', None); SUN = (S + 'G31b_t2.jpg', None); STORM = (S + 'C31a_t1.jpg', None); WISE = (S + 'D08a_t2.jpg', None)
# id: (figure, background, zoom of the figure, options)
P = {'A04b': ('neb1', GOLD, 1, dict(dark=.8, blur=5)), 'A05a': ('neb2', NIGHT, 1, dict(tint=(.8, .66, .6), dark=.75)), 'A10b': ('neb1', ROOM, 1.3, dict(dark=.9, light=.85)),
 'B19b': ('neb2', ROOM, 1, dict(dark=1.0, flip=True)), 'B25a': ('neb1', ROOM, 1.45, dict(dark=.8, light=.9)), 'B27a': ('neb2', GOLD, 1.15, dict(dark=.5, light=.9)),
 'C29b': ('neb1f', SUN, 1.9, dict(x=.3, dark=.85, blur=3, light=.92)), 'C30a': ('neb2', SUN, 1, dict(dark=.9, blur=4)), 'C31b': ('neb1', STORM, 1.2, dict(tint=(1, .88, .8), dark=.8, blur=5)), 'C34b': ('neb1', (M + 's06e03e/stills/E01b_t2.jpg', None), 1, dict(dark=.9, blur=4)), 'C37a': ('neb2f', (S + 'G31b_t1.jpg', None), 1.9, dict(x=.68, dark=.9, blur=4)),
 'D01b': ('bel1', HALL, 1, dict(dark=.85)), 'D03b': ('bel2f', HALL2, 1.8, dict(x=.62, dark=.85)), 'D06a': ('bel2', LAMP, 1.4, dict(tint=(1.02, .95, .86), dark=.8)), 'D07a': ('bel1', WISE, 1, dict(dark=.75, blur=5, crop=(.0, .1, .85))), 'D07b': ('bel2', LAMP, 1.15, dict(dark=.7)),
 'E10a': ('que2f', HALL, .9, dict(x=.3, dark=.9, blur=6, whole=True)), 'E11a': ('que1', HALL2, 1.05, dict(dark=.8)), 'E12a': ('que2', HALL2, 1.0, dict(dark=.7, x=.36)), 'E13a': ('dan1f', HALL, .86, dict(x=.5, dark=.9, blur=5, whole=True)), 'E16b': ('bel2', HALL, 1, dict(dark=.75)), 'E16c': ('dan1', LAMP, 1.15, dict(dark=.75, flip=True)),
 'F17a': ('dan1', HALL, 1, dict(dark=.75, flip=True)), 'F17b': ('bel1', HALL2, 1.3, dict(dark=.7)), 'F18a': ('neb2', (Y + 'B38a_t1.jpg', None), 1, dict(dark=.85, blur=4)), 'F22a': ('bel1', LAMP, 1.35, dict(dark=.75, tint=(.98, .92, .86))), 'F22b': ('dan2', LAMP, 1.3, dict(dark=.8)), 'F23b': ('dan2', LAMP, 1, dict(dark=.75)), 'F23f': ('dan1f', LAMP, 1.9, dict(x=.62, dark=.8)), 'F27b': ('bel2', LAMP, 1.5, dict(dark=.6, light=.85)),
 'G29a': ('dan2', HALL, 1.1, dict(dark=.75, purple=True)), 'G31a': ('dar1', SUN, 1, dict(dark=.85, blur=5))}
TXT = {'neb': 'Nebuchadnezzar', 'bel': 'Belshazzar', 'que': 'the queen', 'dan': 'Daniel in his old age', 'dar': 'Darius the Mede'}
# second takes of this unit and borrowed pictures: id: (file, what it shows)
T = {'A12c': (S + 'A12a_t1.jpg', 'the beasts under the tree, other take'), 'A14b': (S + 'A14a_t1.jpg', 'the tree falls, other take'), 'A15b': (S + 'A15a_t2.jpg', 'the bound stump, other take'),
 'B19a': (S + 'A10a_t1.jpg', 'the tree of the dream, other take'), 'B19c': (S + 'A13a_t2.jpg', 'the watcher over the tree, other take'), 'B22a': (S + 'A11a_t1.jpg', 'the tree from its foot, other take'), 'B22c': (Y + 'B38a_t1.jpg', 'Babylon and its river, from s07e02a'), 'B25c': (S + 'A16a_t1.jpg', 'an ox in the tall grass, other take'), 'B25d': (S + 'C31a_t1.jpg', 'light from heaven over the city, other take'), 'B26b': (S + 'B26a_t2.jpg', 'the green shoot, other take'), 'B27c': (S + 'B27b_t1.jpg', 'the poor family, other take'),
 'C29a': (S + 'A04a_t1.jpg', 'Babylon at evening, other take'), 'C33b': (S + 'A16a_t1.jpg', 'an ox in the tall grass'), 'C33d': (S + 'C33c_t2.jpg', 'the claw-like nails, other take'), 'C34a': (M + 's06e03e/stills/E01b_t2.jpg', 'first light over the land, from s06e03e'), 'C34c': (Y + 'B44a_t1.jpg', 'a green mountain over the whole land, from s07e02a (Daniel 2:44)'), 'C37b': (M + 's06e03e/stills/F03b_t1.jpg', 'a still lake at morning, from s06e03e'),
 'D03c': (S + 'F23a_t2.jpg', 'gold and silver vessels, other take'), 'D07c': (S + 'E16a_t2.jpg', 'purple and the golden chain, other take'), 'D08b': (S + 'D08a_t2.jpg', 'the wise men, other take'), 'E10b': (S + 'F25a_t1.jpg', 'the silent nobles, other take'), 'F23c': (S + 'D03a_t2.jpg', 'the vessels carried in, other take'), 'F23d': (S + 'D04a_t2.jpg', 'the idols, other take'), 'F24a': (S + 'D05a_t1.jpg', 'the hand, other take'), 'F28b': (S + 'F28a_t1.jpg', 'the army at the river, other take'), 'G29b': (S + 'E16a_t2.jpg', 'purple and the golden chain, other take')}
REUSE = [{'id': i, 'tag': 'I', 'unit': f.split('/')[2], 'still': f.split('/')[-1].split('_t')[0], 'take': int(f[-5]), 'clip': None, 'shows': d} for i, (f, d) in T.items()]
# C33a: his hair and beard are darkened to match his sheet
NEW = {'F20b': 'The king driven out, closer cut of C33a (extras.py)', **{i: f"{TXT[v[0][:3]]}, from the character sheet, set before another painting (extras.py)" for i, v in P.items()}, 'D05c': 'The hand at the wall, cut from D05b (extras.py)', 'C33a': 'He was driven away from mankind: the king leaves the gate (hair darkened to match his sheet, extras.py)'}
if __name__ == '__main__':
    from scene import *
    os.makedirs(O, exist_ok=True); fig = {}
    for i, (f, (bg, crop), z, o) in P.items():
        if f not in fig: fig[f] = cut(f'out/cut/{f}.cut.png')
        o = dict(o); p = fig[f]; whole = o.pop('whole', False); pur = o.pop('purple', False); o.setdefault('crop', crop)
        if pur:      # Daniel clothed in purple (5:29): only the blue of his robe is turned to purple
            h = cv2.cvtColor(p[0].astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32); b = np.clip((h[..., 1] - 45) / 40, 0, 1) * ((h[..., 0] > 88) & (h[..., 0] < 135)); b = cv2.GaussianBlur(b.astype(np.float32), (0, 0), 2); b[:int(b.shape[0] * .55)] = 0
            q = h.copy(); q[..., 0] = 142; q[..., 2] = np.clip(q[..., 2] * 1.1, 0, 255); q = cv2.cvtColor(q.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32); p = (p[0] * (1 - b[..., None]) + q * b[..., None], p[1])
        if whole: put(bg, p, f'{O}{i}_t1.jpg', height=z, drop=-.03, **o)
        else: put(bg, p, f'{O}{i}_t1.jpg', height=z * .96, drop=z * .96 - .96, **o)
    f = back(S + 'D05b_t1.jpg', (.30, .16, .65)); save(f, O + 'D05c_t1.jpg', 0)
    def darken(src, out, poly):
        f = back(src); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array(poly, np.int32)], 255); m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 4)[..., None]; g = f.mean(2, keepdims=True); f = f * (1 - m) + ((g / 255) ** 1.9 * 150 * np.array([.8, .9, 1.0])) * m; save(f, O + out + '_t1.jpg', 0)
    sx, sy = W / 2 / 900, H * .75 / 675; darken(S + 'C33a_t1.jpg', 'C33a', [(W / 2 + x * sx, H * .25 + y * sy) for x, y in [(303, 192), (300, 180), (318, 162), (340, 142), (372, 136), (396, 143), (404, 154), (392, 158), (384, 172), (388, 184), (397, 186), (402, 196), (401, 218), (396, 236), (388, 226), (380, 206), (372, 196), (350, 196), (330, 202)]])
    f = back(O + 'C33a_t1.jpg', (.46, .22, .54)); save(f, O + 'F20b_t1.jpg', 0)
