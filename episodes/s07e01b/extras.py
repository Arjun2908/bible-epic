"""Pictures of Ezekiel and his wife that were never generated, composed from their character sheets and finished paintings (pipeline/scene.py, matte.mjs; turban.py first). Run from the repo root; needs out/media/<unit>/stills and out/cut."""
import sys; sys.path.insert(0, 'pipeline'); from scene import *
M = lambda u, s: f'out/media/{u}/stills/{s}.jpg'; O = 'episodes/s07e01b/made/'; o = lambda n: O + n + '_t1.jpg'
C = {n: cut(f'out/cut/{n}.cut.png') for n in ('ez1p', 'ez2p', 'ez1f', 'ez2f', 'ez1pt', 'ez1ft', 'wifep', 'wifef')}
RIVER, RIVER2, ROOM, NIGHT = M('s03e03c', 'A31b_t2'), M('s05e03d', 'B03b_t2'), M('s06e02b', 'B10b_t1'), M('s03e02a', 'L28b_t3')
put(RIVER, C['ez1f'], o('A01a'), height=1.5, drop=.55, x=.3, blur=3, dark=.85, light=.95)
put(RIVER2, C['ez2p'], o('A02a'), height=.95, blur=6, dark=.8)
put(NIGHT, C['ez2p'], o('B01a'), height=.95, flip=True, blur=4, dark=.8, light=.72, tint=(1.12, 1, .88))
put(M('s06e05c', 'A21b_t2'), C['ez1f'], o('B03a'), height=1.55, drop=.6, x=.76, flip=True, blur=4, dark=.8)
put(M('s07e01b', 'B04b_t1'), C['ez2p'], o('B23a'), height=1.25, drop=.25, blur=9, dark=.8, crop=(0, 0, .45))
put(M('s05e04c', 'B23c_t2'), C['ez2p'], o('E01a'), height=.97, blur=8, dark=.32, light=.66, tint=(1.12, 1, .88), crop=(.35, .1, .55))
put(ROOM, C['ez1p'], o('E15a'), height=.95, blur=7, dark=.7)
f = back(ROOM, None, 4, .85); f = over(f, C['wifef'], height=1.42, drop=.5, x=.72, flip=True); save(over(f, C['ez1f'], height=1.55, drop=.57, x=.3), o('E16a'))
put(ROOM, C['wifep'], o('E16b'), height=.95, blur=8, dark=.8, crop=(.0, .0, .6))
put(M('s05e04c', 'B23c_t2'), C['ez1pt'], o('E17b'), height=1.0, blur=9, dark=.5, light=.9, crop=(.35, .1, .55))
put(M('s06e05c', 'A21b_t2'), C['ez2f'], o('E18a'), height=1.5, drop=.55, x=.28, blur=3, dark=.9)
save(back(M('s02e02e', 'B2_t1'), (.37, .37, .62), 0, .85), o('E18b'))
put(RIVER2, C['ez1ft'], o('E18c'), height=1.5, drop=.55, x=.36, blur=4, dark=.9)
put(M('s07e01a', 'B06a_t1'), C['ez1pt'], o('E19a'), height=1.0, blur=7, dark=.6)
put(M('s06e04a', 'A02a_t1'), C['ez1ft'], o('E24a'), height=1.5, drop=.55, x=.5, blur=3, dark=.75)
put(M('s07e01c', 'C21a_t1'), C['ez1pt'], o('E27a'), height=.92, blur=1.5, dark=.85)
put(M('s07e01b', 'E26a_t1'), C['ez1pt'], o('E27b'), height=1.2, drop=.2, flip=True, blur=9, dark=.85, crop=(.45, 0, .55))
put(M('s07e01b', 'F04b_t1'), C['ez2p'], o('F01a'), height=.95, blur=4, dark=.8)
