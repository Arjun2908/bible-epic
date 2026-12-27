'use strict';
/* ---------- the canvas as a page: each episode is a word of ten rows, each line is justified ---------- */
let WW = 1, WH = 1;
function lay(target, put) {
  let y = 0, line = [], w = 0, sect = 0; const G = .28, P = 1;
  const flush = last => { if (!line.length) return; const s = last && w < target * .8 ? 1 : target / w; let x = 0; if (put) for (const [u, g] of line) { x += g * s; u.x = x; u.y = y; u.w = u.C * AR * s; u.h = ROWS * s; x += u.w; } y += ROWS * s + G; line = []; w = 0; };
  for (const u of U) {
    if (X.parts[u.p].c !== sect) { flush(true); y += 5; sect = X.parts[u.p].c; if (put) lay.split = y; }
    const uw = u.C * AR, g = line.length ? (u.j ? G : P) : 0;
    if (line.length && w + g + uw > target * 1.0) { const over = w + g + uw - target, under = target - w; if (over < under) { line.push([u, g]); w += g + uw; flush(); continue; } flush(); line.push([u, 0]); w = uw; }
    else { line.push([u, g]); w += g + uw; }
  }
  flush(true); return y;
}
let laid = 0; const layouts = new Map(); // laid: number of the layout on the canvas now
function layout() { // each screen size and area is worked out once
  const key = W + 'x' + H + area + safe(); let L = layouts.get(key); laid++; if (L) { [WW, WH, lay.split] = L.size; U.forEach((u, i) => { [u.x, u.y, u.w, u.h] = L.at[i]; }); return; }
  const pad = view(), a = pad.h / pad.w; let lo = 30, hi = 1500;
  for (let i = 0; i < 26; i++) { const m = (lo + hi) / 2; if (lay(m) / m > a) lo = m; else hi = m; }
  WW = hi; WH = lay(hi, true); layouts.set(key, { size: [WW, WH, lay.split], at: U.map(u => [u.x, u.y, u.w, u.h]) });
}
let area = 'full', morph = null; // the canvas re-wraps itself, like text, when a panel takes part of the screen
const view = () => big ? { x: 26, y: 26, w: W - (area === 'top' ? 500 : 52), h: H - 122 } : area === 'top' ? { x: 8, y: 10, w: W - 16, h: H * .54 - 54 - safe() - 22 } : { x: 8, y: 10, w: W - 16, h: H - 10 - 62 - safe() };
function setArea(a) { if (area === a) return; area = a; const old = U.map(u => [u.x, u.y, u.w, u.h]); morph = null; layout(); wake(); if (RM || mode === 'walk') { dirty = true; return; } morph = { t0: performance.now(), a: old, b: U.map(u => [u.x, u.y, u.w, u.h]) }; stepMorph(morph.t0); }
function stepMorph(now) { if (!morph) return; const q = clamp((now - morph.t0) / 900, 0, 1); U.forEach((u, i) => { const a = morph.a[i], b = morph.b[i], e = ease(clamp(q * 1.5 - .5 * i / U.length, 0, 1)); u.x = lerp(a[0], b[0], e); u.y = lerp(a[1], b[1], e); u.w = lerp(a[2], b[2], e); u.h = lerp(a[3], b[3], e); }); if (q >= 1) { morph = null; } laid++; dirty = true; }
const settle = () => { if (morph) stepMorph(morph.t0 + 1e4); };
let safe_ = null; const safe = () => safe_ == null ? safe_ = parseFloat(getComputedStyle($('nav')).paddingBottom) || 0 : safe_; // asked in every touch, read once for each screen size
const rowStart = (u, r) => Math.floor(r * u.N / ROWS);
function rowOf(u, k) { let r = Math.floor(k * ROWS / u.N); while (r < ROWS - 1 && rowStart(u, r + 1) <= k) r++; while (r > 0 && rowStart(u, r) > k) r--; return r; }
function rect(u, k) { const r = rowOf(u, k), a = rowStart(u, r), n = rowStart(u, r + 1) - a, w = u.w / n; return { x: u.x + (k - a) * w, y: u.y + r * u.h / ROWS, w, h: u.h / ROWS, r, c: k - a, n }; }
function hit(wx, wy) { // the nearest episode, so a tap in a gap still lands
  let u = null, best = 24 / cam.z; for (const q of U) { const d = Math.hypot(Math.max(q.x - wx, 0, wx - q.x - q.w), Math.max(q.y - wy, 0, wy - q.y - q.h)); if (d < best) { best = d; u = q; if (!d) break; } } if (!u) return null;
  const r = clamp(Math.floor((wy - u.y) / u.h * ROWS), 0, ROWS - 1), a = rowStart(u, r), n = rowStart(u, r + 1) - a; return { u, k: a + clamp(Math.floor((wx - u.x) / u.w * n), 0, n - 1) };
}
const unitAt = g => { let a = 0, b = U.length - 1; while (a < b) { const m = (a + b + 1) >> 1; if (U[m].g <= g) a = m; else b = m - 1; } return U[a]; };
