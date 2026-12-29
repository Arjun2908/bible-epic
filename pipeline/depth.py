#!/usr/bin/env python3
"""Give a painting real depth: near people move more than the wall behind them, as if the camera were in the room. Free, on any machine (Depth Anything V2 small, Apache 2.0).
  d = Depth(model).of(im)              nearness 0-1 for every point (1 = nearest)
  view = View(im, d); view.frame(a, b, k)   a, b = (cx, cy, zoom) as in assemble.move_for, k = 0-1 through the shot
The people keep their shape: only the difference between near and far is moved, at most about 2 % of the width."""
import cv2, numpy as np, math
W, H = 1920, 1080
class Depth:
    def __init__(self, model):
        import onnxruntime as o; self.s = o.InferenceSession(model, providers=['CPUExecutionProvider']); self.i = self.s.get_inputs()[0].name
    def of(self, im):
        x = cv2.cvtColor(cv2.resize(im, (518, 518), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
        x = ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype(np.float32); d = np.squeeze(self.s.run(None, {self.i: x})[0]).astype(np.float32)
        a, b = np.percentile(d, 1), np.percentile(d, 99); return np.clip((d - a) / max(b - a, 1e-6), 0, 1)
class View:
    def __init__(self, im, d, amount=1.0):
        s = max(1920 / im.shape[1], 1); self.im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_LANCZOS4) if s > 1 else im
        if s > 1: self.im = cv2.addWeighted(self.im, 1.35, cv2.GaussianBlur(self.im, (0, 0), 1.4), -.35, 0)
        h, w = self.im.shape[:2]; self.w, self.h = w, h; q = (960, int(round(960 * h / w))); d = cv2.resize(d, q, interpolation=cv2.INTER_CUBIC)
        d = cv2.dilate(d, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))       # the edge of a person moves with the person, the stretch falls on the wall
        self.d = cv2.GaussianBlur(d, (0, 0), 5); self.amount = amount; self.mid = float(np.median(self.d)); hh = np.arange(H, dtype=np.float32); ww = np.arange(W, dtype=np.float32); self.X, self.Y = np.meshgrid(ww, hh)
    def frame(self, a, b, k, sway=0.0):
        e = k * k * (3 - 2 * k) * .35 + k * .65; cx, cy, z = (a[i] + (b[i] - a[i]) * e for i in range(3)); w, h = self.w, self.h; vw = w / z; vh = vw * H / W
        if vh > h: vh = h; vw = h * W / H
        x0 = float(np.clip(cx * w - vw / 2, 0, w - vw)); y0 = float(np.clip(cy * h - vh / 2, 0, h - vh)); X = x0 + self.X * vw / W; Y = y0 + self.Y * vh / H
        # the camera's own way through the room: sideways with the pan, and always a little sideways and forward
        way = (b[0] - a[0]) * 1.0; side = (way if abs(way) > .02 else .11 * (1 if b[2] >= a[2] else -1) + sway) * (e - .5) * .17 * w * self.amount; fwd = (.035 if b[2] >= a[2] else -.035) * (e - .5) * self.amount
        gx, gy = X, Y; q = 960 / w; mx, my = x0 + vw * .5, y0 + vh * .55
        for _ in range(3):
            n = cv2.remap(self.d, (gx * q).astype(np.float32), (gy * q).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) - self.mid
            gx = X + side * n - (X - mx) * fwd * n * 1.6; gy = Y - (Y - my) * fwd * n * 1.6
        return cv2.remap(self.im, gx.astype(np.float32), gy.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
class Dust:
    """Slow specks of dust in the light: hardly seen, but the air is no longer still."""
    def __init__(self, seed, n=46):
        r = np.random.default_rng(seed); self.p = r.uniform(0, 1, (n, 2)); self.v = np.stack([r.uniform(.004, .014, n), r.uniform(-.010, .003, n)], 1); self.r = r.uniform(1.0, 3.4, n); self.f = r.uniform(0, 6.28, n); self.a = r.uniform(.10, .34, n)
    def on(self, f, t):
        lay = np.zeros((H // 2, W // 2), np.float32)
        for p, v, r, ph, a in zip(self.p, self.v, self.r, self.f, self.a):
            x = (p[0] + v[0] * t + .006 * math.sin(t * .7 + ph)) % 1; y = (p[1] + v[1] * t) % 1; cv2.circle(lay, (int(x * W * 8), int(y * H * 8)), int(r * 8), a * (.6 + .4 * math.sin(t * 1.1 + ph)), -1, cv2.LINE_AA, 4)
        lay = cv2.resize(cv2.GaussianBlur(lay, (0, 0), 1.3), (W, H))[..., None]; lum = .35 + .65 * f.mean(2, keepdims=True) / 255; return f + (np.array([190, 225, 250], np.float32) - f) * lay * lum * .8
