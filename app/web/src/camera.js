'use strict';
/* ---------- camera ---------- */
const cam = { x: 0, y: 0, z: 1 }; let fly = null, vel = null;
const wx = sx => (sx - W / 2) / cam.z + cam.x, wy = sy => (sy - H / 2) / cam.z + cam.y;
function whole_() { const v = view(), z = Math.min(v.w / WW, v.h / WH); return { x: WW / 2 - (v.x + v.w / 2 - W / 2) / z, y: WH / 2 - (v.y + v.h / 2 - H / 2) / z, z }; }
const minZ = () => whole_().z * .8;
function flyTo(to, ms, done) {
  vel = null; dirty = true; wake(); if (swiped(to)) return; const a = { ...cam };
  if (RM || ms === 0) { Object.assign(cam, to); fly = null; done && done(); return; }
  // van Wijk and Nuij: the smoothest path between two zoom levels
  const w0 = W / a.z, w1 = W / to.z, dx = to.x - a.x, dy = to.y - a.y, d2 = dx * dx + dy * dy, d1 = Math.sqrt(d2), rho = 1.3, r2 = rho * rho; let S, at;
  if (d1 < 1e-6 * w0) { S = Math.abs(Math.log(w1 / w0)) / rho; const k = Math.sign(w1 - w0) || 1; at = s => ({ x: a.x, y: a.y, w: w0 * Math.exp(k * rho * s) }); }
  else { const b0 = (w1 * w1 - w0 * w0 + r2 * r2 * d2) / (2 * w0 * r2 * d1), b1 = (w1 * w1 - w0 * w0 - r2 * r2 * d2) / (2 * w1 * r2 * d1), q0 = -Math.asinh(b0), q1 = -Math.asinh(b1); S = (q1 - q0) / rho; at = s => { const c = Math.cosh(q0), u = w0 / (r2 * d1) * (c * Math.tanh(rho * s + q0) - Math.sinh(q0)); return { x: a.x + u * dx, y: a.y + u * dy, w: w0 * c / Math.cosh(rho * s + q0) }; }; }
  fly = { t0: performance.now(), ms: ms || clamp(S * 520, 420, 2600), at, S, to: { x: to.x, y: to.y, z: to.z }, done };
}
const SLOWING = .998; // of the speed is left after each millisecond, as in a phone's own lists
function stepCam(now) {
  if (fly) { const f = fly, t = clamp((now - f.t0) / f.ms, 0, 1); if (t >= 1) { Object.assign(cam, f.to); fly = null; f.done && f.done(); } else { const p = f.at(ease(t) * f.S); cam.x = p.x; cam.y = p.y; cam.z = W / p.w; } dirty = true; }
  else if (vel) {
    const dt = clamp(now - vel.t, 0, 200), f = Math.pow(SLOWING, dt), go = (1 - f) / -Math.log(SLOWING); vel.t = Math.max(now, vel.t); const x = cam.x - vel.x * go / cam.z, y = cam.y - vel.y * go / cam.z; cam.x = x; cam.y = y; vel.x *= f; vel.y *= f; keep();
    if (Math.abs(cam.x - x) * cam.z > .5) vel.x = 0; if (Math.abs(cam.y - y) * cam.z > .5) vel.y = 0; if (Math.hypot(vel.x, vel.y) < .02) vel = null; dirty = true;
  }
}
function keep() { const o = whole_(); cam.z = clamp(cam.z, o.z * .8, 420); const hx = W / 2 / cam.z, hy = H / 2 / cam.z; const lim = (v, a, b, m) => a > b ? m : clamp(v, a, b); cam.x = lim(cam.x, hx * .4, WW - hx * .4, o.x); cam.y = lim(cam.y, hy * .4, WH - hy * .4, o.y); }
function zoomAt(sx, sy, f) { const ax = wx(sx), ay = wy(sy); cam.z = clamp(cam.z * f, minZ(), 420); cam.x = ax - (sx - W / 2) / cam.z; cam.y = ay - (sy - H / 2) / cam.z; keep(); dirty = true; wake(); }
