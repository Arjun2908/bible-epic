#!/usr/bin/env python3
"""Carry the longer hair of one repainted key frame through a whole moving clip. Only the hair is replaced: the face, the lips, the clothes and the background stay the film's own.
  move(frames, {t: (picture of the model, (x, y, side))}, face) -> new frames      frames: BGR; t: the key frame's number; face: (x, y, height) of the face in the first key frame
How: what the model really changed in the key frame is the hair. It follows the picture's own movement (optical flow, calmed over space and time)."""
import cv2, numpy as np
bl = lambda a, s: cv2.GaussianBlur(a, (0, 0), max(float(s), .6))
def living(F, face, det):
    """the eyes, nose and mouth in every frame (5 points of the face finder `det`, calmed): they always stay the film's own, so he looks, blinks and speaks as before"""
    N = len(F); P = np.full((N, 5, 2), np.nan, np.float32); x, y, h = face[:3]; H, W = F[0].shape[:2]; r = 2.4 * h; q = min(1.0, 300 / r / 2)
    for t in range(0, N, 3):
        a, b, c, d = max(0, int(x - r)), max(0, int(y - r)), min(W, int(x + r)), min(H, int(y + r)); g = cv2.cvtColor(cv2.resize(F[t][b:d, a:c], None, fx=q, fy=q, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)
        best = [(abs(o['box'][0] + o['box'][2] / 2 - (x - a) * q) + abs(o['box'][1] + o['box'][3] / 2 - (y - b) * q), o) for o in det.detect_faces(g) if .5 < o['box'][3] / (h * q) < 1.9]
        if best and min(best, key=lambda z: z[0])[0] < 1.1 * h * q: k = min(best, key=lambda z: z[0])[1]['keypoints']; P[t] = np.array([k[n] for n in ('left_eye', 'right_eye', 'nose', 'mouth_left', 'mouth_right')], np.float32) / q + [a, b]
    ok = ~np.isnan(P[:, 0, 0])
    if ok.sum() < 3: return None
    for i in range(5):
        for j in range(2): v = np.interp(np.arange(N), np.where(ok)[0], P[ok, i, j]); P[:, i, j] = np.convolve(np.pad(v, 3, 'edge'), np.hanning(9)[1:-1] / np.hanning(9)[1:-1].sum(), 'valid')
    return P
def core(p, shape, fh):
    """round the eyes and the mouth; narrow on the side that is turned away, where the hair begins right beside the eye"""
    m = np.zeros(shape, np.uint8); q = []
    for e, o in ((p[0], -1), (p[1], 1)): w = o * min(.16 * fh, .42 * abs(e[0] - p[2][0])); q += [(e[0] + w, e[1] - .05 * fh), (e[0] + w, e[1] + .05 * fh), (e[0], e[1] - .10 * fh)]
    for e, o in ((p[3], -1), (p[4], 1)): w = o * min(.07 * fh, .3 * abs(e[0] - p[2][0])); q += [(e[0] + w, e[1]), (e[0] + w * .5, e[1] + .09 * fh), (e[0], e[1] - .08 * fh)]
    cv2.fillConvexPoly(m, cv2.convexHull(np.int32(np.round(np.array(q)))), 1); return np.clip(bl(m.astype(np.float32), .028 * fh), 0, 1)
def layer(key, pic, box, face, pts=None):
    """-> (painted picture in the key frame's own colours, mask 0-1), both as large as the region `reg`"""
    x, y, s = box; C = key[y:y + s, x:x + s].astype(np.float32); E = cv2.resize(pic, (s, s), interpolation=cv2.INTER_LANCZOS4).astype(np.float32); n = s / 768; C = C[:s, :s]
    d = bl(np.abs(E - C).mean(2), 6 * n); keep = d < np.percentile(d, 55)
    for c in range(3): a, b = np.polyfit(E[..., c][keep], C[..., c][keep], 1); E[..., c] = np.clip(E[..., c] * a + b, 0, 255)
    D = np.abs(E - C).mean(2); d = bl(D, 5 * n); v = bl(D / (C.mean(2) + 25) * 70, 5 * n); m = np.uint8((d > 14) | (v > 24)); k = lambda q: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (max(3, int(q * n)) | 1,) * 2)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, k(9)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k(25))
    fx, fy, fh = face[0] - x, face[1] - y, face[2]; yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    near = ((xx - fx) / (1.55 * fh)) ** 2 + ((yy - fy - .25 * fh) / (1.75 * fh)) ** 2 < 1; m[~near] = 0       # hair is near the head; a changed fold of cloth far away is not hair
    q, l, st, _ = cv2.connectedComponentsWithStats(m)
    if q > 1: big = st[1:, 4].max(); m = np.isin(l, [t for t in range(1, q) if st[t, 4] > .04 * big]).astype(np.uint8)
    # hair is dark: leave out cloth, hills and sky that the painter only shaded anew; but the place of the old curls belongs to it, and no holes stay inside
    LE, LC = bl(E.mean(2), 3 * n), bl(C.mean(2), 3 * n); dark = np.percentile(LC[near], 8); light = (LE > dark + 62) & (LC > dark + 62) & (((xx - fx) / (.8 * fh)) ** 2 + ((yy - fy) / (.8 * fh)) ** 2 > 1); light = cv2.morphologyEx(np.uint8(light), cv2.MORPH_OPEN, k(15)); m[light > 0] = 0
    hair = np.uint8((LE < dark + np.clip(.45 * (np.median(LC[~near]) - dark), 6, 48)) & near) if (~near).sum() > 99 else np.zeros((s, s), np.uint8); q, l = cv2.connectedComponents(np.uint8(hair | m)); ids = np.unique(l[(m > 0) & (yy < fy + .2 * fh)]); m = np.uint8(m | (hair & np.isin(l, ids[ids > 0]) & ((d > 8) | (((xx - fx) / (.8 * fh)) ** 2 + ((yy - fy + .15 * fh) / fh) ** 2 < 1)))); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k(21))
    red = bl(C[..., 2] - C[..., 1], 3 * n) > 34; red = red & (bl(E[..., 2] - E[..., 1], 3 * n) > 30) & (((xx - fx) / (.85 * fh)) ** 2 + ((yy - fy) / (.95 * fh)) ** 2 > 1); m[cv2.dilate(cv2.morphologyEx(np.uint8(red), cv2.MORPH_OPEN, k(13)), k(15)) > 0] = 0      # another person's red sleeve or hand
    c, hi = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    for i, x_ in enumerate(c):
        if hi[0][i][3] >= 0 and cv2.contourArea(x_) < .12 * fh * fh: cv2.drawContours(m, c, i, 1, -1)
    m = bl(cv2.dilate(m, k(17)).astype(np.float32), 5 * n)
    inner = np.float32((((xx - fx) / (.36 * fh)) ** 2 + ((yy - fy - .10 * fh) / (.42 * fh)) ** 2 < 1) & (d < 26)) if len(face) < 4 or not face[3] else np.zeros((s, s), np.float32)      # the living face stays; a head seen from behind has none
    m = m * (1 - (bl(inner, .05 * fh) if pts is None else core(pts - [x, y], (s, s), fh))); e = np.ones((s, s), np.float32); b = max(4, int(36 * n)); r = np.linspace(0, 1, b, dtype=np.float32); H, W = key.shape[:2]
    if y > 0: e[:b] *= r[:, None]
    if y + s < H: e[-b:] *= r[::-1, None]
    if x > 0: e[:, :b] *= r
    if x + s < W: e[:, -b:] *= r[::-1]
    # the same dark brown in every scene: as dark as his hair was before, a little lighter and warmer
    L, L0 = E.mean(2), C.mean(2); top = (((xx - fx) / (.75 * fh)) ** 2 + ((yy - fy + .45 * fh) / (.55 * fh)) ** 2 < 1) & (yy < fy - .1 * fh) if fh * 2.2 < s else np.ones((s, s), bool); old = np.percentile(L0[top], 25); hair = (m > .6) & (L < old + 75) & (L < .8 * np.median(L0) + 30)
    if hair.sum() > 200:
        g = np.clip((old * 1.25 + 9) / max(np.median(L[hair]), 1), .5, 1.05); w = np.clip((old + 95 - L) / 45, 0, 1)[..., None] * m[..., None]; E = E * (1 - w * (1 - g))
    return E, m * e
def flows(F, k, reg, face):
    """for every frame t: where each point of frame t was in the key frame k (region reg), calm in space and time"""
    x0, y0, x1, y1 = reg; q = min(1.0, 420 / (x1 - x0)); g = [cv2.cvtColor(cv2.resize(f[y0:y1, x0:x1], None, fx=q, fy=q, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for f in F]; dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setUseSpatialPropagation(True)
    fh = face[2]; fx, fy, f = (face[0] - x0) * q, (face[1] - y0) * q, fh * q; gx = bl(np.hypot(cv2.Sobel(g[k], cv2.CV_32F, 1, 0), cv2.Sobel(g[k], cv2.CV_32F, 0, 1)), 2) + .5; S = .11 * f * 2; h, w = g[0].shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); N = len(F); raw = [None] * N; par = np.zeros((N, 2, 4), np.float32); edge = gx > np.percentile(gx, 35)
    def fit(X, Y, m, was):      # the solid movement (shift, turn, size) of one part: (a, b, tx, ty), measured round the head's own middle
        i = np.flatnonzero(m & edge)
        if len(i) < 60: return was
        i = i[::max(1, len(i) // 2500)]; A, ok = cv2.estimateAffinePartial2D(np.stack([xx.ravel()[i] - fx, yy.ravel()[i] - fy], 1), np.stack([X.ravel()[i] - fx, Y.ravel()[i] - fy], 1), method=cv2.RANSAC, ransacReprojThreshold=max(1.5, .025 * f), maxIters=800)
        return was if A is None or ok.mean() < .3 or not .6 < np.hypot(A[0, 0], A[1, 0]) < 1.7 else np.array([A[0, 0], A[1, 0], A[0, 2], A[1, 2]], np.float32)
    for way in (range(k, N), range(k, -1, -1)):
        last = None; H = T = np.array([1, 0, 0, 0], np.float32)
        for t in way:
            fl = dis.calc(g[t], g[k], None if last is None else last.copy()); last = fl; X, Y = xx + fl[..., 0], yy + fl[..., 1]
            H = fit(X, Y, ((X - fx) / (.72 * f)) ** 2 + ((Y - fy + .15 * f) / (.95 * f)) ** 2 < 1, H); T = fit(X, Y, (Y > fy + f) & (Y < fy + 2.3 * f) & (np.abs(X - fx) < 1.25 * f), H if t == k else T); par[t] = H, T
            wt = np.minimum(gx, 30.0); den = bl(wt, S); raw[t] = np.stack([bl(fl[..., c] * wt, S) / den for c in (0, 1)], 2)
    ker = np.hanning(11)[1:-1].astype(np.float32); ker /= ker.sum(); n = len(ker) // 2; calm = lambda A: sum(ker[i] * np.concatenate([A[:1]] * n + [A] + [A[-1:]] * n)[i:i + N] for i in range(2 * n + 1)); par = calm(par); raw = calm(np.array(raw)); out = np.zeros_like(raw)
    for t in range(N):
        (a, b, c, d), (a2, b2, c2, d2) = par[t]; u, v = xx - fx, yy - fy; HX, HY = a * u - b * v + c, b * u + a * v + d; TX, TY = a2 * u - b2 * v + c2, b2 * u + a2 * v + d2
        s = np.clip((HY - .55 * f) / (1.1 * f), 0, 1); s = (s * s * (3 - 2 * s) * .85)[..., None]; e = np.clip((1.15 - np.sqrt((HX / (.50 * f)) ** 2 + ((HY - .08 * f) / (.66 * f)) ** 2)) / .35, 0, 1)[..., None]
        solid = np.stack([HX - u, HY - v], 2) * (1 - s) + np.stack([TX - u, TY - v], 2) * s; out[t] = solid * (1 - e) + raw[t] * e
    out[k] = 0; return out / q
def tidy(c, m, fh, cx, cy, side=0.0):
    """thin remains of the old curls just outside the new hair, against a lighter background: painted over with that background"""
    q = min(1.0, 260 / c.shape[1]); s = cv2.resize(c, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); a = cv2.resize(m, (s.shape[1], s.shape[0]), interpolation=cv2.INTER_AREA); f = fh * q; k = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (max(3, int(r * f)) | 1,) * 2)
    inn = np.uint8(a > .93); cv2.ellipse(inn, (int(cx * q), int(cy * q + .22 * f)), (int(.30 * f), int(.42 * f)), 0, 0, 360, 1, -1); cv2.ellipse(inn, (int(cx * q - 1.3 * side * f), int(cy * q + .10 * f)), (int(.40 * f), int(.46 * f)), 0, 0, 360, 1, -1); cs, _ = cv2.findContours(cv2.morphologyEx(cv2.copyMakeBorder(inn, 99, 99, 99, 99, cv2.BORDER_REPLICATE), cv2.MORPH_CLOSE, k(.55))[99:-99, 99:-99], cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(inn, cs, -1, 1, -1); ring = cv2.dilate(inn, k(.42)) - inn; far = cv2.dilate(inn, k(1.0)) - cv2.dilate(inn, k(.42)); yy = np.arange(s.shape[0])[:, None]; L = s.mean(2); up = yy < cy * q + .05 * f; sel = (far > 0) & up
    if sel.sum() < 80: return c, m
    b = np.median(L[sel]); spread = np.percentile(L[sel], 20)
    if b - spread > 34 or b < 70: return c, m      # leaves or a dark room behind him: leave it alone
    X = np.arange(s.shape[1])[None]; head = ((X - cx * q + np.clip(side, -.16, .16) * 2.0 * f) / (.95 * f)) ** 2 + ((yy - cy * q + .1 * f) / (1.05 * f)) ** 2 < 1; head = head & (s[..., 2] - s[..., 1] < 30); tint = s[..., 2] - s[..., 0]; tb = np.median(tint[sel]); black = cv2.dilate(np.uint8((L < np.clip(b / 350, .2, .4) * b) & (np.abs(tint) < 34)), k(.24)) > 0      # only right beside really black hair; leaves and hills keep their place
    old = np.uint8((ring > 0) & up & head & (L < b - 7) & black & (np.abs(tint - tb * L / b) < 24)); old = cv2.morphologyEx(old, cv2.MORPH_CLOSE, k(.06)); old = cv2.dilate(old, k(.14)) & (1 - inn)
    if old.sum() < 6: return c, m
    w = np.float32((ring > 0) & (old == 0) & (L > b - 14)) + np.float32(far > 0) * .5; sm = bl(s * w[..., None], .22 * f); wd = bl(w, .22 * f); bg = sm / np.maximum(wd, 1e-3)[..., None]; o = bl(old.astype(np.float32), .8); big = (c.shape[1], c.shape[0]); o = cv2.resize(o, big, interpolation=cv2.INTER_CUBIC)[..., None].clip(0, 1); return c * (1 - o) + cv2.resize(bg, big, interpolation=cv2.INTER_CUBIC) * o, m
def move(F, keys, face, live=None, cut=None):      # cut: with two keys, the frame where the second takes over (a quick turn of the head)
    H, W = F[0].shape[:2]; T = sorted(keys); bs = [keys[t][1] for t in T]; p = int(.12 * bs[0][2]); reg = (max(0, min(b[0] for b in bs) - p), max(0, min(b[1] for b in bs) - p), min(W, max(b[0] + b[2] for b in bs) + p), min(H, max(b[1] + b[2] for b in bs) + p)); x0, y0, x1, y1 = reg; h, w = y1 - y0, x1 - x0; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); L = []
    for t in T:
        pic, box = keys[t][:2]; E, m = layer(F[t], pic, box, keys[t][2] if len(keys[t]) > 2 else face, None if live is None else live[t]); c = F[t][y0:y1, x0:x1].astype(np.float32); M = np.zeros((h, w), np.float32); X, Y, S = box; c[Y - y0:Y - y0 + S, X - x0:X - x0 + S] = E; M[Y - y0:Y - y0 + S, X - x0:X - x0 + S] = m; L.append((c, M, flows(F, t, reg, keys[t][2] if len(keys[t]) > 2 else face), F[t][y0:y1, x0:x1].astype(np.float32)))
    out = []; yaw = None if live is None or len(T) < 2 else (live[:, 2, 0] - live[:, :2, 0].mean(1)) / face[2]
    for t, f in enumerate(F):
        o = f.copy(); c = f[y0:y1, x0:x1].astype(np.float32); num = 0; den = 0; ms = 0
        for (P, M, A, K), k in zip(L, T):
            i = T.index(k); lo = T[i - 1] if i else -1e9; hi = T[i + 1] if i + 1 < len(T) else 1e9; g = 1.0 if t == k else (max(0, 1 - (k - t) / (k - lo)) if t < k else max(0, 1 - (t - k) / (hi - k)))      # between two keys one fades into the other
            if yaw is not None: far = lambda q: ((yaw[t] - yaw[q]) / .028) ** 2 + ((t - q) / 24) ** 2; g = float(np.exp(min(map(far, T)) - far(k)))      # by how far the head is turned, not by time
            if cut is not None: g = 1 / (1 + np.exp(np.clip((t - cut) * (1 if i == 0 else -1) * 1.6, -30, 30)))
            if g <= 1e-4: continue
            fl = cv2.resize(A[t], (w, h), interpolation=cv2.INTER_LINEAR); mx, my = xx + fl[..., 0], yy + fl[..., 1]; r = lambda a: cv2.remap(a, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); m = r(M)
            num = num + r(P) * (m * g)[..., None]; den = den + m * g; ms = ms + g
        full = den
        if live is not None and ms: k_ = 1 - core(live[t] - [x0, y0], (h, w), face[2]); den = den * k_; num = num * k_[..., None]
        if ms: ex, ey = live[t][:2].mean(0) if live is not None else (face[0], face[1] - .15 * face[2]); c, _ = tidy(c, np.float32(np.clip(full / ms, 0, 1)), face[2], ex - x0, ey - y0, 0.0 if live is None else float((live[t][2, 0] - ex) / face[2]))
        m = np.clip(den / ms, 0, 1)[..., None] if ms else 0; new = num / np.maximum(den, 1e-4)[..., None] if ms else c; o[y0:y1, x0:x1] = np.clip(c * (1 - m) + new * m, 0, 255).astype(np.uint8); out.append(o)
    return out
