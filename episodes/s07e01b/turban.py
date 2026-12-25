"""Ezekiel in the linen turban of Ezekiel 24:17: the plain white turban of a sheet of the same painter (refs/REF-CAIAPHAS.jpg, cloth only, no face) set on Ezekiel's own two sheet figures. Run from the repo root; needs out/cut/ez1p, ez1f, turbA (.cut.png, see pipeline/scene.py)."""
import cv2, numpy as np
inner = [(300,430),(405,436),(424,380),(437,310),(462,265),(500,241),(545,234),(610,243),(700,276),(780,326),(850,371),(910,411),(950,455),(985,500),(1015,550),(1035,612),(1043,672),(1060,692),(1300,692),(1300,-9),(300,-9)]
t = cv2.imread('out/cut/turbA.cut.png', -1); m = np.zeros(t.shape[:2], np.uint8); cv2.fillPoly(m, [np.array(inner)], 255)
al = np.minimum(cv2.GaussianBlur(m, (0, 0), 2.2), t[..., 3]).astype(np.float32) / 255; tc = t[..., :3].astype(np.float32) * np.array([.86, .93, .96])
def wear(src, out, sx, s, dx, dy, flip, clear):
    e = cv2.imread(src, -1).astype(np.float32); h, w = e.shape[:2]; im, a = tc, al
    if flip: im, a = im[:, ::-1], a[:, ::-1]
    M = np.float32([[sx, 0, dx], [0, s, dy]]); im = cv2.warpAffine(im, M, (w, h), flags=cv2.INTER_AREA); a = cv2.warpAffine(a, M, (w, h), flags=cv2.INTER_AREA)
    if s < .5: b = cv2.GaussianBlur(tc if not flip else tc[:, ::-1], (0, 0), .5 / s); im = cv2.warpAffine(b, M, (w, h)); a = cv2.warpAffine(cv2.GaussianBlur(al if not flip else al[:, ::-1], (0, 0), .5 / s), M, (w, h))
    sh = np.clip(cv2.GaussianBlur(a, (0, 0), 22 * s) - a, 0, 1)[..., None]; rgb = e[..., :3] * (1 - .75 * sh)      # the cloth throws a little shadow on the forehead
    ea = e[..., 3] / 255; k = np.zeros((h, w), np.float32); cv2.fillPoly(k, [np.array(clear, np.int32)], 1.); ea = ea * (1 - cv2.GaussianBlur(k, (0, 0), 6 * s))      # hair that would stand out round the cloth
    A = np.maximum(ea, a); rgb = rgb * (1 - a[..., None]) + im * a[..., None]; cv2.imwrite(out, np.dstack([rgb, A * 255]).clip(0, 255).astype(np.uint8))
wear('out/cut/ez1p.cut.png', 'out/cut/ez1pt.cut.png', 1.03, 1.03, 98, -8, False, [(0,-50),(1576,-50),(1576,300),(1290,520),(1200,140),(545,140),(520,440),(455,452),(0,452)])
wear('out/cut/ez1f.cut.png', 'out/cut/ez1ft.cut.png', .255, .25, 480, 11, True, [(0,-50),(1239,-50),(1239,110),(800,110),(780,50),(620,50),(600,90),(600,130),(0,130)])
