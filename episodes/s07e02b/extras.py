"""Pictures of the compile phase, made from existing paintings only (nothing is generated): portraits cut from the character sheets (pipeline/portrait.py), second takes, one crop, two borrowed landscapes.
Run from the repo root with the media of s07e02b in out/s07e02b/stills, the sheets' takes and the two pictures of s06e03e in the folders given: extras.py S07E02C_STILLS S06E05B_STILLS S06E03E_STILLS"""
import sys, shutil; sys.path.insert(0, 'pipeline'); import portrait
from PIL import Image
S = 'out/s07e02b/stills/'; D, N, I = [a.rstrip('/') + '/' for a in sys.argv[1:4]]
bel1, bel2, que1, que2 = (S + 'REF-BELSHAZZAR_t1.jpg', .46), (S + 'REF-BELSHAZZAR_t2.jpg', .445), (S + 'REF-QUEEN-BABYLON_t1.jpg', .46), (S + 'REF-QUEEN-BABYLON_t2.jpg', .44)
dan1, dan2, dar, neb1, neb2 = (D + 'REF-DANIEL-OLD_t1.jpg', .40), (D + 'REF-DANIEL-OLD_t2.jpg', .41), (D + 'REF-DARIUS-MEDE_t1.jpg', .45), (N + 'REF-NEBUCHADNEZZAR_t1.jpg', .47), (N + 'REF-NEBUCHADNEZZAR_t2.jpg', .46)
P = {'A04b': (neb1, 1, .6), 'A05a': (neb2, 1, .5, 1), 'A16b': (neb1, 1.25, .35), 'B19b': (neb2, 1.1, .6), 'B25a': (neb1, 1.35, .55), 'B27a': (neb2, 1, .4), 'C30a': (neb2, 1.3, .55), 'C31b': (neb1, 1.3, .5, 1), 'C37a': (neb1, 1, .5),
     'D01b': (bel1, 1, .62), 'D06a': (bel2, 1.3, .5), 'D07a': (bel1, 1.15, .4), 'E10a': (que2, 1, .35), 'E11a': (que1, 1.1, .6), 'E13a': (dan1, 1, .6), 'E16b': (bel2, 1, .45), 'F17a': (dan2, 1.2, .5), 'F18a': (neb2, 1.05, .5), 'F22a': (bel1, 1.3, .55), 'F23b': (dan1, 1.2, .45), 'G31a': (dar, 1, .6)}
T = {'B19a': ('A10a', 1), 'B22a': ('A11a', 1), 'B25b': ('A15a', 2), 'C29a': ('A04a', 1), 'C30b': ('G31b', 2), 'D03b': ('D01a', 2), 'D07c': ('E16a', 2), 'E10b': ('F25a', 1), 'F20b': ('C33a', 2), 'F23c': ('D03a', 2), 'F23d': ('D04a', 2), 'F24a': ('D05a', 1)}
B = {'C34a': 'E01b_t2', 'C37b': 'F03b_t1'}
if __name__ == '__main__':
    for i, v in P.items(): portrait.make(v[0][0], S + i + '_t1.jpg', v[0][1], v[1], v[2], len(v) > 3)
    for i, (s, k) in T.items(): shutil.copy(f'{S}{s}_t{k}.jpg', f'{S}{i}_t1.jpg')
    for i, s in B.items(): shutil.copy(I + s + '.jpg', f'{S}{i}_t1.jpg')
    im = Image.open(S + 'D05b_t1.jpg'); w, h = im.size; im.crop((int(.30 * w), int(.16 * h), int(.95 * w), int(.81 * h))).resize((w, h), Image.LANCZOS).save(S + 'D05c_t1.jpg', quality=93)
    portrait.up('s07e02b', [*P, *T, *B, 'D05c'])
