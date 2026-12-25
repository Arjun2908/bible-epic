"""Four pictures that were never generated, composed from the character sheets and finished paintings of this unit (pipeline/scene.py, matte.mjs). Run from the repo root with out/media/s06e02h/stills and out/cut."""
import sys; sys.path.insert(0, 'pipeline'); from scene import *
S = 'out/media/s06e02h/stills/'; O = 'episodes/s06e02h/made/'; C = {n: cut(f'out/cut/{n}.cut.png') for n in ('amz1', 'amz2', 'amos1', 'gom2')}
put(S + 'E21a_t1.jpg', C['amz1'], O + 'G10a_t1.jpg', height=.97, blur=6, dark=.75)
f = back(S + 'E23a_t1.jpg', (.0, .0, .62), 9, .6); f = over(f, C['amos1'], height=.88, flip=True, light=.95); save(over(f, C['amz1'], height=.95), O + 'G12a_t1.jpg')
put(S + 'E21a_t1.jpg', C['amz2'], O + 'G13a_t1.jpg', height=1.2, drop=.24, blur=8, dark=.6, crop=(.3, .0, .6))
put(S + 'K20a_t1.jpg', C['gom2'], O + 'K08a_t1.jpg', height=.97, blur=4, dark=.8)
