"""The Mac's first pictures (seed 11, until 31 Dec) carry one small white fleck, always at the same spot near the right edge. Paints it over with the nearest matching patch of the same picture."""
import io
import numpy as np
from PIL import Image, ImageFilter
X0, Y0, X1, Y1, R = 1270, 456, 1310, 526, 9
def heal(data):
    p = Image.open(io.BytesIO(data)).convert('RGB')
    if p.size != (1344, 768): return data, False
    a = np.asarray(p, float); g = a.mean(2); m = np.median(g[440:560, 1240:1344]); spot = g[466:520, 1278:1304]
    if spot.max() - m < 38 or (spot > m + 26).sum() < 8: return data, False
    H, W = Y1 - Y0, X1 - X0; ring = np.ones((H + 2 * R, W + 2 * R), bool); ring[R:-R, R:-R] = False; want = a[Y0 - R:Y1 + R, X0 - R:X1 + R]; best = None
    for dy in range(-190, 171, 10):
        for dx in range(-190, 21, 10):
            y, x = Y0 + dy, X0 + dx
            if abs(dy) < H + R and abs(dx) < W + R or y < R or y + H + R > 768 or x + W + R > 1344: continue
            c = a[y - R:y + H + R, x - R:x + W + R]; s = ((c - want)[ring] ** 2).mean() + .02 * (dx * dx + dy * dy) ** .5
            if best is None or s < best[0]: best = s, c
    c = best[1]; c = c + (want[ring].mean(0) - c[ring].mean(0)); k = np.zeros(ring.shape, np.uint8); k[R:-R, R:-R] = 255
    k = np.asarray(Image.fromarray(k).filter(ImageFilter.GaussianBlur(4)), float)[..., None] / 255; a[Y0 - R:Y1 + R, X0 - R:X1 + R] = want * (1 - k) + c * k
    o = io.BytesIO(); Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(o, 'JPEG', quality=95, subsampling=0); return o.getvalue(), True
