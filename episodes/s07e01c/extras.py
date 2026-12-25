"""Pictures that were never generated, composed from Ezekiel's sheet and finished paintings of this unit (pipeline/scene.py, matte.mjs). Run from the repo root with out/media/{s07e01a,s07e01c}/stills and out/cut."""
import sys; sys.path.insert(0, 'pipeline')
S = 'out/media/s07e01c/stills/'; O = 'episodes/s07e01c/made/'
CANAL = (S + 'C21a_t1.jpg', (.33, .06, .67)); EV = (S + 'F27a_t1.jpg', None); WALL = (S + 'F11a_t1.jpg', (.0, .0, .55)); PEOPLE = (S + 'F11a_t2.jpg', None); BONES = (S + 'F05a_t2.jpg', None); ROWS = (S + 'F07b_t1.jpg', None); WIND = (S + 'F09b_t2.jpg', None); HILLS = (S + 'D31a_t1.jpg', None)
P = {'A01a': ('ezk1', CANAL, 1, dict(blur=5, dark=.85)), 'B01a': ('ezk2', WALL, 1, dict(dark=.55, flip=True)), 'C01a': ('ezk1', EV, 1.35, dict(dark=.8, light=1.05)), 'C07a': ('ezk1f', CANAL, 1.75, dict(x=.24, blur=3, dark=.8, light=.92)), 'C07b': ('ezk2', HILLS, 1, dict(blur=6, dark=.75)),
 'C11c': ('ezk2', (S + 'C11a_t1.jpg', None), 1.35, dict(dark=.75)), 'C21b': ('ezk1', (S + 'C21a_t1.jpg', None), .95, dict(blur=2.5, dark=.85)), 'C22a': ('ezk2', WALL, 1.2, dict(dark=.35, tint=(.85, .72, .66))), 'C22b': ('ezk1', CANAL, 1, dict(flip=True, blur=6, dark=1.0)), 'C31a': ('ezk1', PEOPLE, .95, dict(flip=True, blur=4, dark=.8)), 'C32b': ('ezk2', WALL, 1, dict(dark=.6)), 'C33a': ('ezk2f', EV, .62, dict(whole=True, x=.72, blur=1.5, dark=.9, light=.7)),
 'D01a': ('ezk1', (S + 'D06a_t1.jpg', None), 1, dict(blur=5, dark=.8, flip=True)), 'F01a': ('ezk2', WIND, 1, dict(blur=4)), 'F01b': ('ezk1f', ROWS, .42, dict(whole=True, x=.5, blur=0, dark=.95, light=.75, up=.12)), 'F02a': ('ezk2f', BONES, .8, dict(whole=True, x=.44, blur=1.2, dark=.95, light=.9)), 'F03a': ('ezk2', WIND, 1.35, dict(blur=8, dark=.85, flip=True)), 'F04a': ('ezk1', BONES, 1, dict(blur=3, dark=.85)),
 'F07a': ('ezk1', ROWS, 1.1, dict(blur=2, dark=.7, flip=True)), 'F09a': ('ezk1', (S + 'F08a_t2.jpg', None), 1, dict(blur=2, dark=.85)), 'F10c': ('ezk1', ('out/media/s05e03c/stills/C01a_t1.jpg', (.47, .30, .53)), .95, dict(flip=True, blur=1.5, dark=.95)), 'F15a': ('ezk1', CANAL, 1.2, dict(blur=7, dark=.7)), 'F16b': ('ezk2', WALL, 1.1, dict(dark=.6, light=.95)), 'F21a': ('ezk2', PEOPLE, 1, dict(blur=4, dark=.75))}
if __name__ == '__main__':
    from scene import *
    F = {}
    for i, (f, (bg, crop), z, o) in P.items():
        F.setdefault(f, None); F[f] = F[f] or cut(f'out/cut/{f}.cut.png'); o = dict(o); o.setdefault('crop', crop); w = o.pop('whole', False); up = o.pop('up', .03)
        put(bg, F[f], f'{O}{i}_t1.jpg', height=z, drop=-up, **o) if w else put(bg, F[f], f'{O}{i}_t1.jpg', height=z * .96, drop=max(0, z * .96 - .96), **o)
    save(back(S + 'C02a_t1.jpg', (0, .08, .72)), O + 'C02c_t1.jpg', 0)      # without the arch at the right edge
    save(back(S + 'E25b_t1.jpg', (.08, .38, .56)), O + 'E25c_t1.jpg', 0)      # the water alone, without the statues
    save(back(S + 'F06b_t2.jpg', (0, .34, .64)), O + 'F06c_t1.jpg', 0)
    save(back('out/media/s05e03c/stills/C01a_t1.jpg', (.47, .28, .53)), O + 'F10d_t1.jpg', 0)      # a vast army of Israel, without David
