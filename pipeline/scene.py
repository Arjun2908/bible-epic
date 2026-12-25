#!/usr/bin/env python3
"""Set a painted person from a character sheet before another finished painting (compile phase: generates nothing, costs nothing).
A film whose pictures of a named person were never made gets richer pictures this way than by the bare sheet (portrait.py): the king before his city, the old man before the lamplit wall.
  from scene import *
  First cut the sheet into its two halves (PNG) and free them: npm i @imgly/background-removal-node (the model is inside the package), node pipeline/matte.mjs a.png b.png -> a.cut.png b.cut.png
  p = cut('out/cut/neb1.cut.png')
  put(bg, p, OUT, height=1.0, x=0.7, flip=False, blur=9, dark=.6, tint=(b,g,r), light=1.0, drop=0)
      bg = a painting (path) or a colour (b,g,r); height = height of the person against the frame; x = where his middle stands; blur and dark apply to the background; crop=(x0,y0,w) takes a part of it
A portrait touches the right edge of its sheet: keep it at that edge (x=None) or, flipped, at the left edge, so that no shoulder ends in the air. LOOK at every result."""
import cv2, numpy as np, os
W, H = 2400, 1350
def cut(png):
    """a figure already freed from its sheet (PNG with alpha, made with pipeline/matte.mjs). Half-transparent patches inside robe and cap are filled; only the outer edge stays soft."""
    i = cv2.imread(png, -1); im, a = i[..., :3].astype(np.float32), i[..., 3].astype(np.float32) / 255; h, w = a.shape; s = 3; k = (cv2.resize(a, (w // s, h // s), interpolation=cv2.INTER_AREA) > .3).astype(np.uint8)
    k = cv2.copyMakeBorder(k, 20, 20, 20, 20, cv2.BORDER_REPLICATE); k = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(k); k = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(1 - k)
    for j in range(1, n):
        if st[j, 4] < 1500: k[l == j] = 1
    core = cv2.erode(k, np.ones((7, 7), np.uint8))[20:-20, 20:-20].astype(np.float32); core = cv2.GaussianBlur(cv2.resize(core, (w, h), interpolation=cv2.INTER_LINEAR), (0, 0), 4); a = np.maximum(a * cv2.resize(cv2.dilate(k, np.ones((3, 3), np.uint8))[20:-20, 20:-20].astype(np.float32), (w, h)), core)
    ys = np.where(a.max(1) > .5)[0]; xs = np.where(a.max(0) > .5)[0]; return im[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1], a[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]
def back(bg, crop=None, blur=0, dark=1.0):
    if not isinstance(bg, str): f = np.ones((H, W, 3), np.float32) * np.array(bg, np.float32)
    else:
        f = cv2.imread(bg); h, w = f.shape[:2]
        if crop: x, y, c = crop; x, y, c = int(x * w), int(y * h), int(c * w); f = f[y:y + int(c * 9 / 16), x:x + c]
        f = cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4 if f.shape[1] < W else cv2.INTER_AREA).astype(np.float32)
    if blur: f = cv2.GaussianBlur(f, (0, 0), blur)
    return f * dark
def over(f, p, height=1.0, x=None, flip=False, tint=None, light=1.0, drop=0.0, left=False, fade=0):
    im, a = p; s = height * H / im.shape[0]; im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4); a = np.clip(cv2.resize(a, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_LINEAR), 0, 1)
    if flip: im, a = im[:, ::-1], a[:, ::-1]
    h, w = a.shape; im = im * light * (np.array(tint, np.float32) if tint else 1); x0 = (0 if flip or left else W - w) if x is None else int(x * W - w / 2); y0 = int(H - h + drop * H)
    # a soft shadow round him seats him in the room; the side turned from the light gets darker
    ax, ay, bx, by = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H); full = np.zeros((H, W), np.float32); full[ay:by, ax:bx] = a[ay - y0:by - y0, ax - x0:bx - x0]
    sh = cv2.GaussianBlur(full, (0, 0), 38); f = f * (1 - .45 * sh[..., None]); lay = np.zeros((H, W, 3), np.float32); lay[ay:by, ax:bx] = im[ay - y0:by - y0, ax - x0:bx - x0]
    if fade: g = np.clip((H - np.arange(H)) / (fade * H), 0, 1)[:, None, None]; lay = lay * (.25 + .75 * g)
    return f * (1 - full[..., None]) + lay * full[..., None]
def save(f, out, vig=.45):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.hypot((xx / W - .5) * 1.25, (yy / H - .47) * 1.1); f = f * (1 - vig * np.clip((r - .3) / .5, 0, 1) ** 1.5)[..., None]
    f = f + np.random.default_rng(1).normal(0, 1.6, (H, W, 1)); os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True); cv2.imwrite(out, np.clip(f, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 91])
def close(p, z, cx=.5): im, a = p; h, w = a.shape; hh = int(h / z); return im[:hh], a[:hh]      # the upper part only: head and collar, for a close view
def put(bg, p, out, blur=9, dark=.65, crop=None, vig=.45, **k): save(over(back(bg, crop, blur, dark), p, **k), out, vig)
def run(P, out, figs='out/cut/'):
    """P = {still id: (background, crop or None, blur, dark, [(figure, zoom, options), ...])}, figures from back to front. zoom 1 = head and shoulders fill the height, 1.3 = closer. options as in over(); also
    side='L' stand him flipped at the left edge (then two people face each other), side='l' the same without the flip, whole=True a full figure with feet (zoom = his height), up=.1 lifts it, shade=True only a dark silhouette (a person without a sheet: his face is never shown)."""
    C = {}
    for i, (bg, crop, blur, dark, who) in P.items():
        f = back(bg, crop, blur, dark)
        for n, z, o in who:
            o = dict(o); C.setdefault(n, None); C[n] = C[n] or cut(f'{figs}{n}.cut.png'); side = o.pop('side', 'R'); whole = o.pop('whole', False); up = o.pop('up', .03)
            if side == 'L': o['flip'] = True
            if side == 'l': o['left'] = True
            if o.pop('shade', False): o['light'] = .075; o['tint'] = (1.1, .95, 1.0)
            f = over(f, C[n], height=z, drop=-up, **o) if whole else over(f, C[n], height=z * .96, drop=max(0, z * .96 - .96), **o)
        save(f, f'{out}{i}_t1.jpg')
