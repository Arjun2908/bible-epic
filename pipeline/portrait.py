#!/usr/bin/env python3
"""Make film pictures out of a committed character sheet (refs/REF-X.jpg): the sheets are finished paintings, so a missing picture of a named person can be replaced by his own portrait. Generates nothing.
usage: portrait.py refs/REF-AHAB.jpg OUT.jpg wide [split]          the head-and-shoulders half with the whole head, its wall running out into shadow on both sides
       portrait.py refs/REF-AHAB.jpg OUT.jpg box X0 Y0 WIDTH       a 16:9 cut-out in fractions of the sheet, e.g. 0.0 0.0 0.44 = the standing figure from the waist up; 0.45 0.12 0.55 = the face close
`split` is the x (fraction) where the portrait half begins; without it the strongest upright edge between 0.3 and 0.6 is taken. LOOK at the result: no second figure at the edge, no cut-off head.
Then name it in episode.json under "reuse": {"id": "A29a", "tag": "I", "file": "episodes/<id>/art/A29a.jpg", "note": "portrait of Ahab from his sheet"} and lay it like any still (sh pipeline/layreuse.sh <id>)."""
import sys, os, cv2, numpy as np
im = cv2.imread(sys.argv[1]).astype(np.float32); H, W = im.shape[:2]; out, how = sys.argv[2:4]; a = [float(x) for x in sys.argv[4:]]
if how == 'box':
    x, y, w = int(a[0] * W), int(a[1] * H), int(a[2] * W); h = int(w * 9 / 16); y = max(0, min(y, H - h)); f = im[y:y + h, x:x + w]; f = cv2.resize(f, (2400, 1350), interpolation=cv2.INTER_LANCZOS4)
else:
    if a: s = int(a[0] * W)
    else: g = np.abs(np.diff(cv2.GaussianBlur(im, (0, 0), 2).mean(2)[:int(H * .5)], axis=1)); g = np.median(g, axis=0); s = int(W * .3) + int(np.argmax(g[int(W * .3):int(W * .6)]))
    p = im[:, s + 10:]; pw = p.shape[1]; f = np.zeros((H, W, 3), np.float32); x0 = (W - pw) // 2
    wall = cv2.copyMakeBorder(p, 0, 0, x0, W - pw - x0, cv2.BORDER_REPLICATE); soft = cv2.GaussianBlur(wall, (0, 0), 60)      # never mirrored: that puts a ghost head at the edge
    m = np.zeros(W, np.float32); fe = int(pw * .16); m[x0:x0 + pw] = 1; m[x0:x0 + fe] = np.linspace(0, 1, fe); m[x0 + pw - fe:x0 + pw] = np.linspace(1, 0, fe); m = (m * m * (3 - 2 * m))[None, :, None]
    f = wall * m + soft * (1 - m); d = np.abs(np.linspace(-1, 1, W)); f *= (1 - .82 * np.clip((d - .32) / .68, 0, 1) ** 1.1)[None, :, None]
    f += np.random.default_rng(1).normal(0, 2.5, f.shape[:2] + (1,)) * (1 - m); f = cv2.resize(f, (2400, 1350), interpolation=cv2.INTER_AREA)
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True); cv2.imwrite(out, np.clip(f, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 90]); print(out, os.path.getsize(out) // 1024, 'kB', '' if how == 'box' else f'split {s / W:.3f}')
