'use strict';
const $ = id => document.getElementById(id);
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; };
const clamp = (x, a, b) => Math.max(a, Math.min(b, x)), lerp = (a, b, t) => a + (b - a) * t, ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches, AR = 320 / 134, ROWS = 10, num = n => n.toLocaleString('en-US');
const store = { get(k, d) { try { return JSON.parse(localStorage.getItem('emmaus.' + k)) ?? d; } catch { return d; } }, set(k, v) { try { localStorage.setItem('emmaus.' + k, JSON.stringify(v)); } catch { } } };
const cv = $('c'), cx = cv.getContext('2d', { alpha: false });
let W = 0, H = 0, D = 1, big = false, X, U = [], micro, dirty = true, frame = 0;

/* ---------- files: one byte range at a time, or the whole file if the host does not do ranges ---------- */
let ranged = true; const wholes = new Map();
function whole(url, res) {
  let w = wholes.get(url);
  if (w) { wholes.delete(url); wholes.set(url, w); return w; }
  w = { parts: [], n: 0, done: false, wait: [] }; wholes.set(url, w);
  while (wholes.size > 4) wholes.delete(wholes.keys().next().value);
  w.get = (o, n) => new Promise((ok, no) => { w.wait.push([o, n, ok, no]); w.check(); });
  w.check = () => { w.wait = w.wait.filter(([o, n, ok, no]) => { if (w.n >= o + n) { const out = new Uint8Array(n); let p = 0; for (const c of w.parts) { const a = Math.max(o, p), b = Math.min(o + n, p + c.length); if (b > a) out.set(c.subarray(a - p, b - p), a - o); p += c.length; if (p >= o + n) break; } ok(out.buffer); return false; } if (w.done) { no(new Error('short file')); return false; } return true; }); };
  (async () => { try { const r = res || await fetch(url), rd = r.body.getReader(); for (; ;) { const { done, value } = await rd.read(); if (done) break; w.parts.push(value); w.n += value.length; w.check(); } } catch { wholes.delete(url); } w.done = true; w.check(); })();
  return w;
}
async function bytes(url, o, n) {
  if (!ranged) return whole(url).get(o, n);
  const r = await fetch(url, { headers: { Range: `bytes=${o}-${o + n - 1}` } });
  if (r.status === 206) return r.arrayBuffer();
  if (!r.ok) throw new Error('HTTP ' + r.status);
  ranged = false; return whole(url, r).get(o, n);
}
const bitmap = async (url, o, n) => createImageBitmap(new Blob([await bytes(url, o, n)], { type: 'image/webp' }));

/* ---------- picture cache: newest wish first, forget what is no longer on screen ---------- */
const cache = new Map(), wish = new Map(); let busy = 0;
const caps = { m: 110, f: 8, h: 26, e: 24 };
function pic(kind, key, load) {
  const k = kind + key, c = cache.get(k);
  if (c) { c.at = frame; return c.im; }
  if (!wish.has(k)) wish.set(k, { kind, load, at: frame, on: false }); else wish.get(k).at = frame;
  return null;
}
function feed() {
  while (busy < 6) {
    let bk = null, b = null;
    for (const [k, w] of wish) { if (w.on) continue; if (frame - w.at > 40) { wish.delete(k); continue; } if (!b || w.at > b.at || (w.at === b.at && w.kind === 'h')) { b = w; bk = k; } }
    if (!b) return;
    b.on = true; busy++;
    b.load().then(im => { cache.set(bk, { im, at: frame, kind: b.kind, born: performance.now() }); wish.delete(bk); trim(b.kind); }, () => { setTimeout(() => wish.delete(bk), 2500); }).finally(() => { busy--; dirty = true; });
  }
}
function trim(kind) { const a = [...cache].filter(x => x[1].kind === kind); if (a.length <= caps[kind]) return; a.sort((x, y) => x[1].at - y[1].at); for (const [k, c] of a.slice(0, a.length - caps[kind])) if (frame - c.at > 2) { c.im.close && c.im.close(); cache.delete(k); } }
const midOf = u => pic('m', u.i, () => bitmap(`p/${u.p}.webp`, u.mid[0], u.mid[1]));
const fullOf = u => pic('f', u.i, () => bitmap(`p/${u.p}.webp`, u.full[0], u.full[1]));
const hiOf = (u, k) => u.d && u.d.h && u.d.h[2 * k + 1] ? pic('h', u.i + '.' + k, () => bitmap(`h/${u.p}.webp`, u.d.h[2 * k], u.d.h[2 * k + 1])) : null;
const peek = k => { const c = cache.get(k); return c && c.im; };
function data(u) { return u.dp || (u.dp = bytes(`p/${u.p}.webp`, u.dat[0], u.dat[1]).then(b => { u.d = JSON.parse(new TextDecoder().decode(b)); if (u.blank) u.d = { verses: u.d }; return u.d; }).catch(e => { u.dp = null; throw e; })); }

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
function layout() {
  const pad = view(), a = pad.h / pad.w; let lo = 30, hi = 1500;
  for (let i = 0; i < 26; i++) { const m = (lo + hi) / 2; if (lay(m) / m > a) lo = m; else hi = m; }
  WW = hi; WH = lay(hi, true);
}
let area = 'full', morph = null; // the canvas re-wraps itself, like text, when a panel takes part of the screen
const view = () => big ? { x: 26, y: 26, w: W - (area === 'top' ? 500 : 52), h: H - 122 } : area === 'top' ? { x: 8, y: 10, w: W - 16, h: H * .54 - 54 - safe() - 22 } : { x: 8, y: 10, w: W - 16, h: H - 10 - 62 - safe() };
function setArea(a) { if (area === a) return; area = a; const old = U.map(u => [u.x, u.y, u.w, u.h]); layout(); if (RM || mode === 'walk') { dirty = true; return; } morph = { t0: performance.now(), a: old, b: U.map(u => [u.x, u.y, u.w, u.h]) }; stepMorph(morph.t0); }
function stepMorph(now) { if (!morph) return; const q = clamp((now - morph.t0) / 900, 0, 1); U.forEach((u, i) => { const a = morph.a[i], b = morph.b[i], e = ease(clamp(q * 1.5 - .5 * i / U.length, 0, 1)); u.x = lerp(a[0], b[0], e); u.y = lerp(a[1], b[1], e); u.w = lerp(a[2], b[2], e); u.h = lerp(a[3], b[3], e); }); if (q >= 1) morph = null; dirty = true; }
const settle = () => { if (morph) stepMorph(morph.t0 + 1e4); };
const safe = () => parseFloat(getComputedStyle($('nav')).paddingBottom) || 0;
const rowStart = (u, r) => Math.floor(r * u.N / ROWS);
function rowOf(u, k) { let r = Math.floor(k * ROWS / u.N); while (r < ROWS - 1 && rowStart(u, r + 1) <= k) r++; while (r > 0 && rowStart(u, r) > k) r--; return r; }
function rect(u, k) { const r = rowOf(u, k), a = rowStart(u, r), n = rowStart(u, r + 1) - a, w = u.w / n; return { x: u.x + (k - a) * w, y: u.y + r * u.h / ROWS, w, h: u.h / ROWS, r, c: k - a, n }; }
function hit(wx, wy) { // the nearest episode, so a tap in a gap still lands
  let u = null, best = 24 / cam.z; for (const q of U) { const d = Math.hypot(Math.max(q.x - wx, 0, wx - q.x - q.w), Math.max(q.y - wy, 0, wy - q.y - q.h)); if (d < best) { best = d; u = q; if (!d) break; } } if (!u) return null;
  const r = clamp(Math.floor((wy - u.y) / u.h * ROWS), 0, ROWS - 1), a = rowStart(u, r), n = rowStart(u, r + 1) - a; return { u, k: a + clamp(Math.floor((wx - u.x) / u.w * n), 0, n - 1) };
}
const unitAt = g => { let a = 0, b = U.length - 1; while (a < b) { const m = (a + b + 1) >> 1; if (U[m].g <= g) a = m; else b = m - 1; } return U[a]; };

/* ---------- camera ---------- */
const cam = { x: 0, y: 0, z: 1 }; let fly = null, vel = null;
const wx = sx => (sx - W / 2) / cam.z + cam.x, wy = sy => (sy - H / 2) / cam.z + cam.y;
function whole_() { const v = view(), z = Math.min(v.w / WW, v.h / WH); return { x: WW / 2 - (v.x + v.w / 2 - W / 2) / z, y: WH / 2 - (v.y + v.h / 2 - H / 2) / z, z }; }
const minZ = () => whole_().z * .8;
function flyTo(to, ms, done) {
  vel = null; const a = { ...cam };
  if (RM || ms === 0) { Object.assign(cam, to); fly = null; dirty = true; done && done(); return; }
  // van Wijk and Nuij: the smoothest path between two zoom levels
  const w0 = W / a.z, w1 = W / to.z, dx = to.x - a.x, dy = to.y - a.y, d2 = dx * dx + dy * dy, d1 = Math.sqrt(d2), rho = 1.3, r2 = rho * rho; let S, at;
  if (d1 < 1e-6 * w0) { S = Math.abs(Math.log(w1 / w0)) / rho; const k = Math.sign(w1 - w0) || 1; at = s => ({ x: a.x, y: a.y, w: w0 * Math.exp(k * rho * s) }); }
  else { const b0 = (w1 * w1 - w0 * w0 + r2 * r2 * d2) / (2 * w0 * r2 * d1), b1 = (w1 * w1 - w0 * w0 - r2 * r2 * d2) / (2 * w1 * r2 * d1), q0 = -Math.asinh(b0), q1 = -Math.asinh(b1); S = (q1 - q0) / rho; at = s => { const c = Math.cosh(q0), u = w0 / (r2 * d1) * (c * Math.tanh(rho * s + q0) - Math.sinh(q0)); return { x: a.x + u * dx, y: a.y + u * dy, w: w0 * c / Math.cosh(rho * s + q0) }; }; }
  fly = { t0: performance.now(), ms: ms || clamp(S * 520, 420, 2600), at, S, to, done };
}
function stepCam(now) {
  if (fly) { const f = fly, t = clamp((now - f.t0) / f.ms, 0, 1); if (t >= 1) { Object.assign(cam, f.to); fly = null; f.done && f.done(); } else { const p = f.at(ease(t) * f.S); cam.x = p.x; cam.y = p.y; cam.z = W / p.w; } dirty = true; }
  else if (vel) { const dt = Math.min(40, now - vel.t); vel.t = now; cam.x -= vel.x * dt / cam.z; cam.y -= vel.y * dt / cam.z; const f = Math.pow(.9955, dt); vel.x *= f; vel.y *= f; if (Math.hypot(vel.x, vel.y) < .015) vel = null; keep(); dirty = true; }
}
function keep() { const mz = minZ(); cam.z = clamp(cam.z, mz, 420); const hx = W / 2 / cam.z, hy = H / 2 / cam.z, o = whole_(); const lim = (v, a, b, m) => a > b ? m : clamp(v, a, b); cam.x = lim(cam.x, hx * .4, WW - hx * .4, o.x); cam.y = lim(cam.y, hy * .4, WH - hy * .4, o.y); }
function zoomAt(sx, sy, f) { const ax = wx(sx), ay = wy(sy); cam.z = clamp(cam.z * f, minZ(), 420); cam.x = ax - (sx - W / 2) / cam.z; cam.y = ay - (sy - H / 2) / cam.z; keep(); dirty = true; }

/* ---------- drawing ---------- */
let hl = null, hlA = 0, dimTo = 0, arcs = null, focus = null, prev = null, weave;
const G0 = '#232c27', G2 = '#36433a', G3 = '#4b5a4f', INK = '#f1efe6';
function makeWeave() { const c = document.createElement('canvas'); c.width = c.height = 8; const g = c.getContext('2d'); g.fillStyle = '#3a473e'; g.fillRect(0, 0, 8, 8); g.fillStyle = '#435147'; g.fillRect(0, 0, 4, 4); g.fillRect(4, 4, 4, 4); g.fillStyle = '#323e36'; g.fillRect(3, 0, 1, 4); g.fillRect(7, 4, 1, 4); weave = cx.createPattern(c, 'repeat'); }
function source(u, px) { // best picture of this episode that is in memory: [image, left, top, width, height]
  if (u.blank) return null; let im;
  if (px > 200 && u.full[1] && (im = fullOf(u))) return [im, 0, 0, im.width, im.height];
  if (px > 20 && u.mid[1] && (im = midOf(u))) return [im, 0, 0, im.width, im.height];
  if ((im = peek('f' + u.i) || (px > 20 && peek('m' + u.i)))) return [im, 0, 0, im.width, im.height];
  return [micro, u.mx, u.my, u.C * 12, 50];
}
function draw(now) {
  cx.setTransform(D, 0, 0, D, 0, 0); cx.fillStyle = G0; cx.fillRect(0, 0, W, H); cx.imageSmoothingEnabled = true; cx.imageSmoothingQuality = 'medium';
  const x0 = wx(0), x1 = wx(W), y0 = wy(0), y1 = wy(H), S = (x, y) => [(x - cam.x) * cam.z + W / 2, (y - cam.y) * cam.z + H / 2], vis = [];
  for (const u of U) {
    if (u.x > x1 || u.x + u.w < x0 || u.y > y1 || u.y + u.h < y0) continue; vis.push(u);
    const [sx, sy] = S(u.x, u.y), sw = u.w * cam.z, sh = u.h * cam.z, px = sw / u.C * D, s = source(u, px); u.src = s;
    if (s) cx.drawImage(s[0], s[1], s[2], s[3], s[4], sx, sy, sw, sh); else blank(u, sx, sy, sw, sh);
  }
  const walk = mode === 'walk', a = Math.max(hl ? hlA * .84 : 0, focus ? focus.f * (big ? .66 : .6) : 0, arcs ? arcs.a * .7 : 0);
  if (a > .01) { cx.globalAlpha = a; cx.fillStyle = G0; cx.fillRect(0, 0, W, H); cx.globalAlpha = 1; }
  if (hl) { cx.globalAlpha = walk ? 1 - focus.f * .6 : 1; for (const u of vis) { const L = hl.by.get(u.i); if (!L) continue; for (const k of L) tile(u, k, S, 5); } cx.globalAlpha = 1; }
  if (arcs) drawArcs(S);
  if (!walk) labels(vis, S);
  if (here && !walk && !hl && !arcs && mode === 'canvas') { const u = U[here.i]; if (u && !u.blank) { const r = rect(u, here.k), [sx, sy] = S(r.x, r.y), w = r.w * cam.z, h = r.h * cam.z, m = Math.max(0, 9 - w) / 2; cx.lineWidth = 2; cx.strokeStyle = '#ff8d72'; cx.strokeRect(sx - m - 1, sy - m - 1, w + 2 * m + 2, h + 2 * m + 2); } }
  if (prev) lifted(prev, S, now); if (focus) lifted(focus, S, now);
}
function blank(u, sx, sy, sw, sh) {
  if (sw / u.C > 26) { cx.save(); cx.translate(sx, sy); const k = clamp(cam.z / 60, .5, 2); cx.scale(k, k); cx.fillStyle = weave; cx.fillRect(0, 0, sw / k, sh / k); cx.restore(); } else { cx.fillStyle = G2; cx.fillRect(sx, sy, sw, sh); }
  if (sh / ROWS > 5) { cx.strokeStyle = G0; cx.lineWidth = Math.min(3, sh / ROWS * .05 + .5); cx.beginPath(); for (let r = 0; r < ROWS; r++) { const y = sy + r * sh / ROWS, n = rowStart(u, r + 1) - rowStart(u, r); if (r) { cx.moveTo(sx, y); cx.lineTo(sx + sw, y); } for (let c = 1; c < n; c++) { cx.moveTo(sx + c * sw / n, y); cx.lineTo(sx + c * sw / n, y + sh / ROWS); } } cx.stroke(); }
}
function tile(u, k, S, min) {
  const r = rect(u, k), [sx, sy] = S(r.x, r.y), w = r.w * cam.z, h = r.h * cam.z; if (sx > W || sy > H || sx + w < 0 || sy + h < 0) return; const f = Math.max(1, (min || 0) / w), dx = (f - 1) * w / 2, dy = (f - 1) * h / 2;
  if (u.src) { const s = u.src, tw = s[3] / r.n, th = s[4] / ROWS; cx.drawImage(s[0], s[1] + r.c * tw, s[2] + r.r * th, tw, th, sx - dx, sy - dy, w + 2 * dx, h + 2 * dy); } else { cx.fillStyle = '#6d7f72'; cx.fillRect(sx - dx, sy - dy, w + 2 * dx, h + 2 * dy); }
}
function lifted(o, S, now) { // the painting you stand in front of opens to its full height
  if (o.f <= .001) return; const u = o.u, r = rect(u, o.k), w = r.w, full = w * 9 / 16, h = lerp(r.h, full, o.f), y = r.y - (full - r.h) * .22 * o.f, [sx, sy] = S(r.x, y), sw = w * cam.z, sh = h * cam.z, im = o.im || hiOf(u, o.k);
  cx.globalAlpha = o === prev ? Math.min(1, o.f * 1.4) : 1;
  if (im) {
    const z = 1 - (RM ? 0 : .07 * o.f * clamp(o.drift || 0, 0, 1)), iw = im.width * z, ih = iw * (sh / sw), px = (im.width - iw) * (o.k % 2 ? .75 : .25), py = (im.height * z - ih) * .22 + (im.height * (1 - z)) * .35;
    cx.imageSmoothingQuality = 'high'; cx.drawImage(im, px, clamp(py, 0, im.height - ih), iw, ih, sx, sy, sw, sh);
  } else if (u.src) { const s = u.src, tw = s[3] / r.n, th = s[4] / ROWS, [tx, ty] = S(r.x, r.y); cx.drawImage(s[0], s[1] + r.c * tw, s[2] + r.r * th, tw, th, tx, ty, sw, r.h * cam.z); }
  else blankTile(u, o.k, sx, sy, sw, sh);
  cx.globalAlpha = 1;
}
function blankTile(u, k, x, y, w, h) { cx.save(); cx.beginPath(); cx.rect(x, y, w, h); cx.clip(); cx.translate(x, y); cx.fillStyle = weave; cx.fillRect(0, 0, w, h); cx.strokeStyle = '#7f9184'; cx.lineWidth = 1.2; cx.globalAlpha = .55; let s = (u.i * 97 + k * 31) % 997; const R = () => (s = (s * 57 + 131) % 997) / 997; cx.beginPath(); for (let j = 0; j < 3; j++) { const b = h * (.42 + .16 * j); cx.moveTo(0, b + R() * h * .1); let px = 0; while (px < w) { const nx = px + w * (.12 + R() * .16); cx.quadraticCurveTo((px + nx) / 2, b - R() * h * .22, nx, b + (R() - .5) * h * .1); px = nx; } } cx.stroke(); cx.restore(); }
const ERAS = [[0, 'In the beginning'], [1, 'Abraham'], [3, 'Jacob'], [4, 'Joseph'], [6, 'Moses'], [10, 'The promised land'], [13, 'Samuel and Saul'], [15, 'David'], [20, 'Solomon'], [21, 'Elijah and Elisha'], [25, 'Exile and return'], [26, 'Jesus'], [31, 'The first church'], [35, 'Revelation'], [37, 'Job'], [38, 'The Law'], [42, 'Psalms and Proverbs'], [43, 'The prophets'], [47, 'Letters']];
function labels(vis, S) {
  const taken = [], put = (t, x, y, size, max) => { cx.font = `700 ${size}px "Alegreya Sans",sans-serif`; let w = cx.measureText(t).width; if (max && w > max) { while (t.length > 4 && cx.measureText(t + '…').width > max) t = t.slice(0, -1); t = t.trim() + '…'; w = cx.measureText(t).width; } const b = [x, y, x + w + 12, y + size + 8]; if (b[2] > W - 2) { b[0] -= b[2] - W + 4; b[2] = W - 4; } if (taken.some(q => b[0] < q[2] && b[2] > q[0] && b[1] < q[3] && b[3] > q[1])) return; taken.push(b); cx.fillStyle = 'rgba(26,33,29,.9)'; cx.fillRect(b[0], b[1], b[2] - b[0], b[3] - b[1]); cx.fillStyle = INK; cx.textBaseline = 'middle'; cx.fillText(t, b[0] + 6, b[1] + (size + 9) / 2); };
  const uh = 10 * cam.z; let al = hl || arcs ? .0 : 1; if (homeOn) al *= .0; if (al <= .02) return; cx.globalAlpha = al;
  if (uh < 74) for (const [p, t] of ERAS) { const u = X.parts[p].first, [x, y] = S(u.x, u.y); if (y > -20 && y < H) put(t, Math.max(2, x), y, uh < 30 ? 14 : 16); }
  else if (uh < 210) for (const u of vis) { if (u.j) continue; const [x, y] = S(u.x, u.y); put(X.parts[u.p].t, Math.max(2, x), y, 16); }
  else for (const u of vis) { const [x, y] = S(u.x, u.y); put(u.title + (u.blank ? ' (still to be painted)' : ''), Math.max(4, x), Math.max(y, big ? 6 : 6), 16, Math.max(150, Math.min(u.w * cam.z, W) - 24)); }
  cx.globalAlpha = 1;
}
function drawArcs(S) {
  X.echoes.forEach((e, i) => { const on = arcs.sel == null || arcs.sel === i, A = tileOf(e[1][2]), B = tileOf(e[2][2]), a = rect(A.u, A.k), b = rect(B.u, B.k), [ax, ay] = S(a.x + a.w / 2, a.y + a.h / 2), [bx, by] = S(b.x + b.w / 2, b.y + b.h / 2), t = clamp(arcs.t * 1.8 - i * .07, 0, 1); if (t <= 0) return;
    const bow = (i % 2 ? 1 : -1) * Math.min(W * .42, 60 + Math.hypot(bx - ax, by - ay) * .35), mx = (ax + bx) / 2 + bow, my = (ay + by) / 2; cx.globalAlpha = arcs.a * (on ? 1 : .22); cx.strokeStyle = INK; cx.lineWidth = on && arcs.sel != null ? 2.6 : 1.5; cx.beginPath(); cx.moveTo(ax, ay); for (let q = 1; q <= 40; q++) { const v = ease(t) * q / 40, c = 1 - v; cx.lineTo(c * c * ax + 2 * c * v * mx + v * v * bx, c * c * ay + 2 * c * v * my + v * v * by); } cx.stroke();
    if (on) { const m = arcs.sel != null ? 84 : 30, pin = (x, y, s) => { const im = pic('e', i + '.' + s, () => bitmap('echo.webp', e[s][3], e[s][4])), w = Math.max(m, a.w * cam.z), h = w * 9 / 16; x = clamp(x, w / 2 + 2, W - w / 2 - 2); y = Math.max(y, h / 2 + 2); if (im) { cx.fillStyle = G0; cx.fillRect(x - w / 2 - 1.5, y - h / 2 - 1.5, w + 3, h + 3); cx.drawImage(im, x - w / 2, y - h / 2, w, h); } }; pin(ax, ay, 1); if (t > .95) pin(bx, by, 2); } });
  cx.globalAlpha = 1;
}
const tileOf = g => { const u = unitAt(g); return { u, k: g - u.g }; };

/* ---------- glow: a set of paintings lit on a dark canvas ---------- */
function glow(list) { if (!list) { if (hl) hl.off = true; dirty = true; return; } const by = new Map(); for (const g of list) { const u = unitAt(g); let a = by.get(u.i); if (!a) by.set(u.i, a = []); a.push(g - u.g); } hl = { by, list }; dirty = true; }

/* ---------- voice: short pieces of narration joined without a gap ---------- */
let AC = null, vo = null;
const sound = new Map();
function wakeAudio() { try { if (!AC) { AC = new (window.AudioContext || window.webkitAudioContext)({ sampleRate: 24000 }); if (navigator.audioSession) navigator.audioSession.type = 'playback'; } if (AC.state !== 'running') AC.resume(); } catch { AC = null; } }
function piece(u, i) { const k = u.i + '.' + i; let p = sound.get(k); if (!p) { const c = u.d.a[i]; p = bytes(`a/${u.p}.webp`, c[1], c[2]).then(b => AC.decodeAudioData(b)); p.catch(() => sound.delete(k)); sound.set(k, p); while (sound.size > 5) sound.delete(sound.keys().next().value); } return p; }
function speak(u, t) {
  hush(); const me = vo = { u, t, wait: true, node: [] };
  if (!AC || !u.d.a || !u.d.a.length) { me.wait = false; me.silent = performance.now() - t * 1000; return; }
  (async () => {
    const A = u.d.a; let i = 0; while (i + 1 < A.length && A[i + 1][0] <= t) i++;
    let when = 0, from = t;
    for (; i < A.length; i++) {
      let b; try { b = await piece(u, i); } catch { if (vo === me) { me.wait = false; me.silent = performance.now() - from * 1000; } return; }
      if (vo !== me) return; const n = AC.createBufferSource(); n.buffer = b; n.connect(AC.destination); const at = Math.max(when, AC.currentTime + .03), off = Math.max(0, from - A[i][0]); n.start(at, off); me.node.push(n);
      (me.q = me.q || []).push([at, from]); me.wait = false; const end = i + 1 < A.length ? A[i + 1][0] : u.s; when = at + (end - from); from = end;
      if (i + 1 < A.length) piece(u, i + 1).catch(() => { }); while (vo === me && AC.currentTime < when - 12) await new Promise(r => setTimeout(r, 400)); if (vo !== me) return;
    }
  })();
}
function hush() { if (vo) { for (const n of vo.node) try { n.stop(); } catch { } vo = null; } }
function clock() { if (!vo) return pos.t; if (vo.wait) return vo.t; if (vo.silent != null) return vo.t = (performance.now() - vo.silent) / 1000; const now = AC.currentTime; let c = null; for (const q of vo.q) if (q[0] <= now) c = q; if (!c) return vo.t; let t = c[1] + now - c[0]; return vo.t = t; }

/* ---------- walking ---------- */
let mode = 'load', homeOn = false, here = store.get('here', null), playing = false, walkWith = null, stopAt = null, lift = false, scene = null;
const pos = { u: null, t: 0, shot: -1, beat: -1 };
const PLAY = 'M8 5l11 7-11 7z', PAUSE = 'M7 5h3.6v14H7zM13.4 5H17v14h-3.6z';
function frameFor(u, k) { const r = rect(u, k), aw = big ? W - 410 : W, w = big ? Math.min(aw * .8, (H - 190) * 16 / 9) : aw * .92, z = w / r.w, top = big ? (H - w * 9 / 16) / 2 : Math.max(64, Math.min(118, H * .135)) + safeTop(), fullH = r.w * 9 / 16, yTop = r.y - (fullH - r.h) * .22; return { x: r.x + r.w / 2 - (aw / 2 - W / 2) / z, y: yTop - (top - H / 2) / z, z, bottom: top + w * 9 / 16 }; }
const safeTop = () => Math.max(0, (parseFloat(getComputedStyle($('top')).paddingTop) || 6) - 6);
async function enter(u, k, opt = {}) {
  settle(); setHome(false); closeSheet(true); mode = 'walk'; document.body.classList.add('w'); if (!opt.keep) { walkWith = null; glow(null); } arcs = null; stopAt = null; setLift(false); $('wm').hidden = true; $('nav').hidden = true; $('walk').hidden = false; $('top').hidden = false; stop();
  $('wr').textContent = ''; $('wv').textContent = ''; pos.u = u; pos.shot = pos.beat = -1; show(u, k, true); say();
  try { await data(u); } catch { toast('This part could not be loaded. Check the connection and try again.'); return; }
  if (pos.u !== u || mode !== 'walk') return;
  if (opt.ref) { const q = u.d.beats && u.d.beats.find(b => b[0] === opt.ref); if (q) opt.t = q[1][0][1] + .05; }
  if (u.blank) { pos.k = k; blankText(u, k); } else { const s = opt.t != null ? u.d.shots.findIndex(q => q[1] > opt.t) : u.d.shots.findIndex(q => q[2] === k); pos.t = opt.t != null ? opt.t : (s < 0 ? 0 : u.d.shots[s][0] + .02); sync(true); }
  face(); if (opt.play) start();
}
function show(u, k, first) {
  if (focus && focus.u === u && focus.k === k) return; if (focus) { prev = focus; prev.out = true; }
  focus = { u, k, f: 0, drift: 0 }; const f = frameFor(u, k); document.documentElement.style.setProperty('--wt', Math.round(f.bottom - 26) + 'px');
  const far = Math.hypot(f.x - cam.x, f.y - cam.y) * f.z; flyTo(f, first ? 0 : clamp(far * .55, 480, 1100)); if (first && !RM) { flyTo(f); }
  if (!u.blank) { here = { i: u.i, k, t: pos.t }; store.set('here', { i: u.i, k, t: pos.t }); }
}
function say() { const u = pos.u; $('wh').textContent = u ? u.title : ''; $('bkt').textContent = scene ? 'Step out' : 'Whole Bible'; }
function start() { if (!pos.u || pos.u.blank) return; if (scene) { playScene(); return; } wakeAudio(); playing = true; speak(pos.u, pos.t); quiet(); face(); }
let hinted = -1; const quiet = () => { const u = pos.u; if (hinted !== u.p && !X.parts[u.p].v) { hinted = u.p; toast('No voice for this part in the prototype. The words move at reading pace.'); } };
function stop() { playing = false; hush(); if (scene) pauseScene(); face(); }
function face() { $('wgp').setAttribute('d', playing ? PAUSE : PLAY); $('wg').setAttribute('aria-label', playing ? 'Pause' : 'Play'); $('wv').classList.toggle('all', !playing); $('wg').hidden = !!(pos.u && pos.u.blank); $('wx').hidden = $('wc').hidden = !!(pos.u && pos.u.blank) || !!scene; if (scene) $('wx').hidden = false; }
let words = [];
const fit = n => { $('wv').style.fontSize = (n < 110 ? 31 : n < 190 ? 27 : n < 330 ? 24 : 21) + (big ? 2 : H < 700 ? -3 : W < 370 ? -2 : 0) + 'px'; };
function sync(force) {
  const d = pos.u.d, t = pos.t; let s = 0; while (s + 1 < d.shots.length && d.shots[s + 1][0] <= t) s++;
  if (s !== pos.shot || force) { pos.shot = s; const k = d.shots[s][2]; if (!scene) { show(pos.u, k); for (let j = 1; j < 4; j++) if (d.shots[s + j]) hiOf(pos.u, d.shots[s + j][2]); } if (lift) liftText(); }
  if (focus && !scene) { const q = d.shots[s]; focus.drift = (t - q[0]) / Math.max(4, q[1] - q[0]); }
  let b = 0; while (b + 1 < d.beats.length && end(d.beats[b]) + .35 < t) b++;
  if (b !== pos.beat || force) { pos.beat = b; const B = d.beats[b]; $('wr').textContent = B[0]; const v = $('wv'); v.textContent = ''; words = []; const p = el('p');
    for (const [tx, a, z] of B[1]) { const ws = tx.split(/\s+/), n = tx.length + 1; let c = 0; for (const w of ws) { const e = el('span', '', w); p.append(e, ' '); words.push([a + (z - a) * c / n, e]); c += w.length + 1; } } v.append(p); fit(p.textContent.length); v.scrollTop = 0; const sc = X.scenes.find(x => x.p === pos.u.p && x.j === pos.u.j && end(B) > x.a && B[1][0][1] < x.b); $('wi').hidden = !sc || !!scene; if (sc) { $('wi').textContent = 'Step inside this scene'; $('wi').onclick = () => enterScene(sc); } }
  let last = null; for (const [at, e] of words) { const on = at <= t + .08; if (on) last = e; if (e.on !== on) { e.on = on; e.classList.toggle('on', on); } }
  if (playing && last && last !== sync.l) { sync.l = last; const v = $('wv'), y = last.offsetTop - v.offsetTop; if (y > v.scrollTop + v.clientHeight * .55) v.scrollTo({ top: y - v.clientHeight * .3, behavior: RM ? 'auto' : 'smooth' }); }
}
const end = B => B[1][B[1].length - 1][2];
function blankText(u, k) { const V = u.d.verses, a = Math.floor(k * V.length / u.N), b = Math.max(a + 1, Math.floor((k + 1) * V.length / u.N)), r0 = V[a][0], r1 = V[b - 1][0]; $('wr').textContent = r0 + (r1 !== r0 ? '–' + (r1.split(' ').slice(0, -1).join(' ') === r0.split(' ').slice(0, -1).join(' ') && r1.split(':')[0] === r0.split(':')[0] ? r1.split(':')[1] : r1) : ''); const v = $('wv'); v.textContent = ''; v.scrollTop = 0; v.classList.add('all'); const n = el('p', 'nt', 'Still being painted. The words are already here.'); n.style.font = '500 16px var(--ui)'; fit(V.slice(a, b).reduce((s, x) => s + x[1].length, 0)); for (const [, tx] of V.slice(a, b)) { const p = el('p'); p.append(el('span', '', tx)); v.append(p); } v.append(n); $('wi').hidden = true; face(); }
const nextUnit = (u, d) => { for (let i = u.i + d; i >= 0 && i < U.length; i += d) if (!walkWith ? true : walkWith.has2(U[i])) return U[i]; return null; };
function step(dir) {
  const u = pos.u; if (!u || !u.d) return; const was = playing;
  if (u.blank) { const k = pos.k + dir; if (k >= 0 && k < u.N) { pos.k = k; show(u, k); blankText(u, k); } else { const n = U[u.i + dir]; if (n) hop(n, dir > 0 ? 0 : n.N - 1); } return; }
  const S = u.d.shots; let s = pos.shot, k = S[s][2]; do s += dir; while (S[s] && (S[s][2] === k || (walkWith && !walkWith.set.has(u.g + S[s][2]))));
  if (!S[s]) { const n = nextUnit(u, dir); if (n) hop(n, walkWith ? walkWith.first(n, dir) : dir > 0 ? 0 : n.N - 1, was); else toast(dir > 0 ? 'That is the end of the canvas.' : 'That is where it begins.'); return; }
  pos.t = S[s][0] + .02; if (scene) { if (pos.t < scene.a || pos.t > scene.b) return leaveScene(); seekScene(); } else if (was) speak(u, pos.t); sync(true);
}
async function hop(u, k, play) { const w = playing || play; hush(); pos.u = u; pos.shot = pos.beat = -1; say(); try { await data(u); } catch { stop(); return toast('This part could not be loaded.'); } if (pos.u !== u) return; if (u.blank) { playing = false; pos.k = k; show(u, k); blankText(u, k); return; } const s = u.d.shots.find(q => q[2] === k); pos.t = s ? s[0] + .02 : 0; sync(true); face(); if (w) { playing = true; speak(u, pos.t); quiet(); face(); } }
function follow() {
  const u = pos.u; pos.t = Math.min(clock(), u.s); const d = u.d;
  if (stopAt && (u.i > stopAt.i || (u.i === stopAt.i && pos.t >= stopAt.t))) { stopAt = null; stop(); toast('That is your time. Your place is kept.'); return; }
  if (walkWith) { const b = d.beats[pos.beat]; if (b && pos.t > end(b) + .2) { let i = pos.beat + 1; const has = B => d.shots.some(q => q[1] > B[1][0][1] + .3 && q[0] < end(B) - .3 && walkWith.set.has(u.g + q[2])); if (d.beats[i] && !has(d.beats[i])) { while (d.beats[i] && !has(d.beats[i])) i++; if (d.beats[i]) { pos.t = d.beats[i][1][0][1] - .15; speak(u, pos.t); } else pos.t = u.s; } } }
  if (pos.t >= u.s - .05) { let n = nextUnit(u, 1), sk = null; while (n && n.blank) { sk = n; n = U[n.i + 1]; } if (sk) toast('Passing over passages that are still being painted.'); if (n) hop(n, walkWith ? walkWith.first(n, 1) : n.d ? n.d.shots[0][2] : 0, true); else stop(); return; }
  if (u.s - pos.t < 40) { const n = U[u.i + 1]; if (n && !n.blank && !n.d) data(n).catch(() => { }); }
  sync();
}
function setLift(on) { lift = on; $('wl').hidden = !on; $('wt').hidden = on; $('wx').textContent = on ? 'Back to the words' : 'Lift the paint'; if (on) liftText(); }
const TAG = [['From the text', 'The verse itself says what you see here. Faces, clothes and light are still the painter’s.'], ['Inferred', 'The verse does not describe this picture. It is a reasoned guess from the setting.'], ['Imagined', 'This moment is dramatized. The Bible does not describe it.']];
function liftText() {
  const u = pos.u, b = $('wl'); if (!u || !u.d || u.blank) return; b.textContent = ''; const k = u.d.shots[pos.shot][2], t = u.d.tiles[k];
  b.append(el('h3', '', TAG[t[1]][0]), el('p', '', TAG[t[1]][1])); if (t[0]) b.append(el('p', 'd', t[0]));
  if (t[2].length) { const f = el('div', 'fs'); for (const i of t[2]) { const p = X.people[i], x = el('button'); if (p.faces.length) x.append(facePic(p.faces[0], 44)); x.append(p.name); x.onclick = () => person(i); f.append(x); } b.append(f); }
  const g = u.g + k; X.echoes.forEach((e, i) => { const s = e[1][2] === g ? 2 : e[2][2] === g ? 1 : 0; if (s) { const x = el('button', 'ch', `Echo in ${e[s][0]}`); x.onclick = () => { stop(); openPair(i); }; b.append(x); } }); b.scrollTop = 0;
}
const facePic = (n, s) => { const e = el('span', 'fc'); e.style.cssText = `width:${s}px;height:${s}px;background-size:${12 * s}px auto;background-position:${-(n % 12) * s}px ${-Math.floor(n / 12) * s}px`; return e; };
function minutes() { const m = $('wm'); if (!m.hidden) { m.hidden = true; return; } m.hidden = false; m.textContent = ''; for (const n of [5, 10, 20, 45]) { const b = el('button', 'ch', n + ' minutes'); b.onclick = () => budget(n, b); m.append(b); } }
async function budget(n, b) {
  let u = pos.u, left = n * 60, t = pos.t; for (const c of $('wm').querySelectorAll('.ch')) c.setAttribute('aria-pressed', c === b);
  while (u && u.s - t < left) { left -= u.s - t; let v = U[u.i + 1]; while (v && v.blank) v = U[v.i + 1]; if (!v) break; u = v; t = 0; }
  try { await data(u); } catch { return; } let B = u.d.beats[0]; for (const q of u.d.beats) if (end(q) <= t + left && end(q) > t) B = q; stopAt = { i: u.i, t: end(B) + .4 }; const o = $('wm').querySelector('p') || el('p'); o.textContent = `Ends after ${B[0]}, at the end of a verse.`; $('wm').append(o); if (!playing) start();
}
function leave() { if (scene) return leaveScene(); stop(); mode = 'canvas'; document.body.classList.remove('w'); $('walk').hidden = true; $('top').hidden = true; $('nav').hidden = false; tab('canvas'); if (focus) { prev = focus; prev.out = true; focus = null; } }

/* ---------- inside a scene ---------- */
const sv = $('sv'), sa = $('sa'), sp = $('sp'), sx = sp.getContext('2d'); sp.width = 1280; sp.height = 720; let drag = 0, holding = false, scImg = {}, scFade = null;
function enterScene(sc) {
  stop(); const u = X.parts[sc.p].units[sc.j]; closeSheet(true); setHome(false); mode = 'walk'; document.body.classList.add('w'); walkWith = null; hl = null; arcs = null; stopAt = null; $('nav').hidden = true; $('walk').hidden = false; $('top').hidden = false; $('wm').hidden = true; setLift(false);
  $('wr').textContent = ''; $('wv').textContent = ''; scene = sc; scImg = {}; drag = 0; pos.u = u; pos.t = sc.a; pos.shot = pos.beat = -1; $('sc').hidden = false; $('wi').hidden = true; sx.fillStyle = G0; sx.fillRect(0, 0, 1280, 720);
  sa.src = `s/${sc.id}.mp3`; sv.src = `s/${sc.id}.mp4`; sa.play().then(() => { playing = true; face(); }, () => { }); sv.play().catch(() => { }); playing = true; say(); face(); place();
  data(u).then(() => { if (scene === sc) { sync(true); paintScene(); } }, () => toast('This scene could not be loaded.'));
  for (const k in sc.arts) bitmap(`s/${sc.id}.webp`, sc.arts[k][0], sc.arts[k][1]).then(b => { if (scene === sc) { scImg[k] = b; if (+k === scCur()) paintScene(); } else b.close(); }, () => { });
}
const scCur = () => pos.u && pos.u.d ? pos.u.d.shots[Math.max(0, pos.shot)][2] : -1;
let scK = -1;
function paintScene() { const k = scCur(), im = scImg[k]; if (!im) return; scFade = { im, a: 0, k }; scK = k; }
function place() {
  const aw = big ? W - 410 : W, ah = big ? H : Math.round(H * .6), w = Math.max(aw, ah * 16 / 9), h = w * 9 / 16, d = pos.u && pos.u.d, a = scene.arts[scCur()] || [0, 0, .4, .6]; document.documentElement.style.setProperty('--wt', (ah - 70) + 'px');
  let q = .5; if (d) { const s = d.shots[Math.max(0, pos.shot)]; q = ease(clamp((pos.t - s[0]) / (s[1] - s[0]), 0, 1)); if (pos.shot % 2) q = 1 - q; } const lo = clamp(a[2] - .13, .12, .88), hi = clamp(a[3] + .13, .12, .88), c = RM ? (lo + hi) / 2 : lerp(lo, hi, q);
  const x = clamp(aw / 2 - c * w + drag, aw - w, 0), y = (ah - h) / 2, z = 1 + (RM ? 0 : .03 * q); for (const e of [sp, sv]) { e.style.width = w + 'px'; e.style.height = h + 'px'; e.style.transform = `translate(${x}px,${y}px) scale(${z})`; }
}
function playScene() { if (pos.t >= scene.b - .2) { pos.t = scene.a; } seekScene(); sa.play().catch(() => { }); sv.play().catch(() => { }); playing = true; face(); }
function pauseScene() { sa.pause(); sv.pause(); playing = false; $('sc').classList.remove('live'); }
function seekScene() { sa.currentTime = sv.currentTime = clamp(pos.t - scene.a, 0, scene.b - scene.a - .1); }
function tickScene() {
  if (playing) { if (sa.readyState > 1) pos.t = scene.a + sa.currentTime; const o = sv.currentTime - sa.currentTime; if (sv.readyState > 2 && Math.abs(o) > .25 && !sv.seeking) sv.currentTime = sa.currentTime; if (sa.paused === false && sv.paused) sv.play().catch(() => { }); $('sc').classList.toggle('live', sv.readyState > 2 && !sv.seeking); if (sa.ended) { pauseScene(); return leaveScene(); } }
  if (holding && !playing && pos.u.d) { const s = pos.u.d.shots[pos.shot], e = Math.min(s[1], scene.b) - scene.a - .06; if (sv.currentTime > e) sv.currentTime = Math.max(0, s[0] - scene.a) + .05; $('sc').classList.toggle('live', sv.readyState > 2); }
  if (pos.u.d) { sync(); if (scCur() !== scK) paintScene(); }
  if (scFade) { scFade.a = Math.min(1, scFade.a + .07); sx.globalAlpha = scFade.a; sx.drawImage(scFade.im, 0, 0, 1280, 720); sx.globalAlpha = 1; if (scFade.a >= 1) scFade = null; } place();
}
function hold(on) { if (!scene || playing || !pos.u.d) return; holding = on; if (on) { const s = pos.u.d.shots[pos.shot]; const at = Math.max(0, Math.max(s[0], pos.t) - scene.a); sv.currentTime = at; sv.play().catch(() => { }); } else { sv.pause(); $('sc').classList.remove('live'); } }
function leaveScene() { const u = pos.u, t = Math.min(pos.t, scene.b); pauseScene(); sa.removeAttribute('src'); sv.removeAttribute('src'); sa.load(); sv.load(); for (const k in scImg) scImg[k].close(); scImg = {}; scK = -1; scFade = null; scene = null; $('sc').hidden = true; focus = null; pos.t = t; say(); face(); if (u.d) sync(true); }

/* ---------- panels ---------- */
let sheetOn = null;
function openSheet(name, title, low) { sheetOn = name; const s = $('sheet'); s.hidden = false; s.classList.toggle('low', !!low); $('sh').textContent = title; const b = $('sb'); b.textContent = ''; b.scrollTop = 0; setHome(false); return b; }
function closeSheet(quiet) { if (!sheetOn) return; sheetOn = null; $('sheet').hidden = true; if (!quiet) { glow(null); if (arcs) arcs.off = true; mode = 'canvas'; tab('canvas'); } }
function tab(m) { for (const b of $('nav').children) b.dataset.m === m ? b.setAttribute('aria-current', 'page') : b.removeAttribute('aria-current'); }
function setHome(on) { homeOn = on; $('home').hidden = !on; $('shr').hidden = !on; dirty = true; }
function overview(ms) { setArea('full'); flyTo(whole_(), ms || 900); }
function people() { glow(null); mode = 'canvas'; const b = openSheet('people', 'Walk with someone'); b.append(el('p', '', 'Choose a person. Only the paintings they stand in will light up, and you can follow their life from the first to the last.')); const g = el('div', 'pg'); X.people.forEach((p, i) => { if (!p.t.length) return; const x = el('button'); x.append(facePic(p.faces[0], 72), p.name); x.onclick = () => person(i); g.append(x); }); b.append(g); }
function person(i) {
  if (scene) leaveScene(); if (mode === 'walk') leave(); const p = X.people[i]; tab('people'); const b = openSheet('person', p.name, true); if (p.faces.length > 1) { const s = el('div', 'st'); for (const f of p.faces) s.append(facePic(f, 84)); b.append(s); }
  const A = tileOf(p.t[0]), Z = tileOf(p.t[p.t.length - 1]); b.append(el('p', '', `In ${num(p.t.length)} paintings, from “${A.u.title}” to “${Z.u.title}”.`)); const r = el('div', 'row'), go = el('button', 'p', 'Walk with ' + p.name.split(',')[0]), all = el('button', 'q', 'Everyone');
  go.onclick = () => { const set = new Set(p.t); walkWith = { set, name: p.name, has2: u => hl && !u.blank && p.t.some(g => g >= u.g && g < u.g + u.N), first: (u, d) => { const a = p.t.filter(g => g >= u.g && g < u.g + u.N); return (d > 0 ? a[0] : a[a.length - 1]) - u.g; } }; enter(A.u, A.k, { keep: true, play: true }); }; all.onclick = people; r.append(go, all); b.append(r); glow(p.t); overview2();
}
const overview2 = () => { setArea('top'); flyTo(whole_(), 900); };
function echoes() { glow(null); mode = 'canvas'; const b = openSheet('echoes', 'Echoes', true); arcs = { a: 0, t: 0, sel: null }; b.append(el('p', '', 'Lines between the Old and New Testament. In each pair the New Testament quotes the older words, points to them, or answers them.')); const s = el('div', 'sn'); X.echoes.forEach((e, i) => { const x = el('button'), c = el('canvas'); thumb(c, i, 1); const t = el('span', 'c'); t.append(el('b', '', e[0]), el('small', '', `${e[1][0]} and ${e[2][0]}`)); x.append(c, t); x.onclick = () => openPair(i); s.append(x); }); s.addEventListener('scroll', () => { if (arcs) { const w = s.firstChild.offsetWidth + 12; arcs.sel = clamp(Math.round(s.scrollLeft / w), 0, X.echoes.length - 1); if (s.scrollLeft < 6) arcs.sel = null; dirty = true; } }, { passive: true }); b.append(s); overview2(); }
function thumb(c, i, side) { const e = X.echoes[i][side]; c.width = 1080; c.height = 608; const im = pic('e', i + '.' + side, () => bitmap('echo.webp', e[3], e[4])); if (im) c.getContext('2d').drawImage(im, 0, 0); else if (c.isConnected || !c.tried) { c.tried = 1; setTimeout(() => thumb(c, i, side), 120); } }
let pairI = 0;
function openPair(i) { pairI = (i + X.echoes.length) % X.echoes.length; const e = X.echoes[pairI]; $('pair').hidden = false; $('pt').textContent = e[0];[['pa', 1], ['pb', 2]].forEach(([id, s]) => { const b = $(id), c = el('canvas'); b.querySelector('canvas').replaceWith(c); thumb(c, pairI, s); b.querySelector('b').textContent = e[s][0]; b.querySelector('q').textContent = e[s][1]; b.onclick = () => { $('pair').hidden = true; if (scene) leaveScene(); const t = tileOf(e[s][2]); enter(t.u, t.k, { ref: e[s][0] }); }; }); if (arcs) { arcs.sel = pairI; dirty = true; } }
/* find */
let text = null, textP = null;
function loadText(on) { return textP || (textP = (async () => { const r = await fetch('find.json'); if (!r.ok) { textP = null; throw 0; } const n = 5.4e6, rd = r.body.getReader(), a = []; let g = 0; for (; ;) { const { done, value } = await rd.read(); if (done) break; a.push(value); g += value.length; on && on(Math.min(.99, g / n)); } text = JSON.parse(await new Blob(a).text()); return text; })().catch(e => { textP = null; throw e; })); }
function find() {
  glow(null); mode = 'canvas'; const b = openSheet('find', 'Find'), q = el('input'); q.id = 'q'; q.type = 'search'; q.placeholder = 'A word, a verse, or something in a picture'; q.setAttribute('aria-label', q.placeholder); q.enterKeyHint = 'search'; q.autocomplete = 'off'; const out = el('div'); b.append(q, out);
  const list = () => { $('sheet').classList.remove('low'); glow(null); out.textContent = ''; const cs = el('div', 'cs'); for (const w of ['bread', 'rain', 'lamb', 'lamp', 'mother', 'do not be afraid']) { const c = el('button', 'ch', w); c.onclick = () => { q.value = w; run(); }; cs.append(c); } out.append(cs); let sec = -1; X.parts.forEach((p, i) => { if (p.c !== sec) { sec = p.c; out.append(el('h3', '', sec ? 'The companion: law, songs, prophets and letters' : 'The story, in order')); } const x = el('button', 'li'); x.append(el('b', '', p.t), el('small', '', `${p.r} · ${dur(p.s)}${p.v && X.parts.some(q => !q.v) ? ' · narrated' : ''}`)); x.setAttribute('aria-expanded', 'false'); const inner = el('div'); inner.hidden = true; x.onclick = () => { inner.hidden = !inner.hidden; x.setAttribute('aria-expanded', !inner.hidden); if (!inner.firstChild) for (const u of p.units) { const y = el('button', 'li' + (u.blank ? ' un' : '')); y.style.paddingLeft = '18px'; y.append(el('b', '', u.title), el('small', '', u.blank ? 'Still being painted, text ready' : `${u.ref} · ${dur(u.s)}`)); y.onclick = () => enter(u, 0); inner.append(y); } }; out.append(x, inner); }); };
  let tm, tok = 0; const run = async () => { const s = q.value.trim().toLowerCase(), me = ++tok; if (s.length < 2) return list(); if (!text) { out.textContent = ''; const m = el('p', 'nt', 'Fetching every word…'), br = el('div', 'mt'), i = el('i'); br.append(i); out.append(m, br); try { await loadText(f => i.style.width = f * 100 + '%'); } catch { m.textContent = 'The text could not be loaded. Check the connection and try again.'; return; } if (me !== tok) return; }
    const esc = s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/['’]/g, "['’]").replace(/\s+/g, '\\s+'), re = new RegExp('(^|[^a-z])(' + esc + '(?:e?s)?)(?![a-z])', 'i'), g = new Set(), V = [], P = []; let ref = /\d/.test(s) || /^[a-z]+$/.test(s); for (const u of U) { const T = text[u.i]; if (!T) continue; T[0].forEach(v => { if (re.test(v[1]) || (/\d/.test(s) && v[0].toLowerCase().startsWith(s))) { g.add(u.g + v[2]); V.push([u, v]); } }); T[1].forEach((d, k) => { if (d && re.test(d)) { g.add(u.g + k); P.push([u, k, d]); } }); }
    out.textContent = ''; if (!g.size) { glow(null); out.append(el('p', 'nt', 'Nothing found. Try one plain word, such as “river”, or a place such as “Luke 15”.')); return; } $('sheet').classList.add('low'); glow([...g].sort((a, b) => a - b)); overview2(); out.append(el('p', 'nt', `${num(V.length)} ${V.length === 1 ? 'passage' : 'passages'} and ${num(P.length)} ${P.length === 1 ? 'picture' : 'pictures'}, lit on the canvas.`));
    const row = (u, k, rf, tx, serif) => { const x = el('button', 'li' + (serif ? ' sr' : '')); x.append(el('span', 'rf', rf + ' ')); const m = tx.match(re), at = m ? m.index : 0, a = at < 60 ? 0 : tx.indexOf(' ', at - 50) + 1, sn = (a ? '…' : '') + tx.slice(a, a + 170) + (tx.length > a + 170 ? '…' : ''), mm = sn.match(re); if (mm) { const p = mm.index + mm[1].length; x.append(sn.slice(0, p), el('mark', '', mm[2]), sn.slice(p + mm[2].length)); } else x.append(sn); x.onclick = () => enter(u, k, serif ? { ref: rf } : {}); return x; };
    V.slice(0, 40).forEach(([u, v]) => out.append(row(u, v[2], v[0], v[1], true))); if (P.length) { out.append(el('h3', '', 'In the pictures')); P.slice(0, 30).forEach(([u, k, d]) => out.append(row(u, k, u.title + ':', d))); } };
  q.oninput = () => { clearTimeout(tm); tm = setTimeout(run, 260); }; q.onkeydown = e => { if (e.key === 'Enter') { q.blur(); run(); } }; list(); overview();
}
const dur = s => { const m = Math.round(s / 60); return m < 60 ? `${m} min` : `${Math.floor(m / 60)} h ${m % 60 ? m % 60 + ' min' : ''}`.trim(); };
/* together */
function tilesFrom(i, mins) { const L = []; let left = mins * 60; for (const u of U.slice(i)) { if (u.blank) continue; if (left <= 0) break; const n = Math.min(u.N, Math.ceil(u.N * left / u.s)); for (let k = 0; k < n; k++) L.push(u.g + k); left -= u.s; } return L; }
function together(keepV) {
  mode = 'canvas'; const log = store.get('log', []), hrs = log.reduce((a, x) => a + x.n * x.m / 60, 0), bib = Math.min(200, Math.floor(hrs / 3)), lit = new Set(); log.forEach(x => tilesFrom(x.i, x.m).forEach(g => lit.add(g)));
  const b = openSheet('together', 'Together'); b.append(el('p', '', 'What your church watches lights up on the canvas. Hours count for everyone in the room, so twenty people for one hour is twenty hours.'));
  const g = el('div', 'big'), one = (n, t) => { const d = el('div'); d.append(el('span', 'bg', n), el('small', '', t)); g.append(d); }; one(hrs ? (hrs < 10 ? hrs.toFixed(1).replace('.0', '') : num(Math.round(hrs))) : '0', 'hours together'); one(num(bib), 'Bibles to give'); b.append(g); const m = el('div', 'mt'), i = el('i'); i.style.width = Math.min(100, hrs / 6) + '%'; m.append(i); b.append(m, el('p', '', bib >= 200 ? 'All 200 Bibles are earned.' : log.length ? `${num(Math.ceil((bib + 1) * 3 - hrs))} more ${Math.ceil((bib + 1) * 3 - hrs) === 1 ? 'hour' : 'hours'} to the next Bible. One for every 3 hours, up to 200.` : 'One Bible for every 3 hours, up to 200. Nothing is lit yet.'));
  b.append(el('h3', '', 'Add an evening')); let n = 20, mi = 60; const stp = (t, get, set, unit) => { const d = el('div', 'stp'), o = el('output', '', get() + unit), mk = (s, dl) => { const x = el('button', 'i', s); x.setAttribute('aria-label', `${t}: ${dl > 0 ? 'more' : 'fewer'}`); x.onclick = () => { set(dl); o.textContent = get() + unit; }; return x; }; d.append(el('span', '', t), mk('−', -1), o, mk('+', 1)); b.append(d); };
  stp('People in the room', () => n, d => n = clamp(n + d, 1, 400), ''); stp('Minutes watched', () => mi, d => mi = clamp(mi + d * 15, 15, 600), '');
  const last = log[log.length - 1]; let from = 0; if (last) { const L = tilesFrom(last.i, last.m); from = unitAt(L[L.length - 1]).i + 1; while (U[from] && U[from].blank) from++; if (!U[from]) from = 0; } const d = el('div', 'stp'), lb = el('span', '', 'Starting from'), s = el('select'); s.setAttribute('aria-label', 'Starting from'); s.style.cssText = 'height:46px;max-width:62%;background:var(--g2);color:var(--w);border:0;border-radius:5px;padding:0 10px;font-size:16px'; X.parts.forEach(p => p.units.forEach(u => { if (u.blank) return; if (u.j && u.i !== from) return; const o = el('option', '', u.j ? 'Where we stopped: ' + u.title : p.t); o.value = u.i; if (u.i === from) o.selected = true; s.append(o); })); d.append(lb, s); b.append(d);
  const r = el('div', 'row'), a = el('button', 'p', 'Light it up'); a.onclick = () => { log.push({ i: +s.value, n, m: mi }); store.set('log', log); together(true); $('sheet').classList.add('low'); overview2(); }; r.append(a); if (log.length) { const z = el('button', 'q', 'Undo last'); z.onclick = () => { log.pop(); store.set('log', log); together(); }; r.append(z); } b.append(r); const nt = el('p', 'nt', 'In this prototype the count stays on this phone. The rule of 3 hours is a suggestion, and easy to change.'); nt.style.marginTop = '16px'; b.append(nt); glow([...lit]); if (!keepV) overview();
}
function scenes() { overview(); const b = openSheet('scenes', 'Step inside'); b.append(el('p', '', 'Eight scenes with full sound and movement. Drag to look around. Pause, then press and hold a painting to wake it.')); const g = el('div', 'sg'); for (const sc of X.scenes) { const x = el('button'), c = el('canvas'); c.width = 480; c.height = 270; const a = Object.values(sc.arts)[Math.min(sc.id === 'light' ? 5 : sc.id === 'giant' ? 6 : 3, Object.keys(sc.arts).length - 1)]; bitmap(`s/${sc.id}.webp`, a[0], a[1]).then(im => { c.getContext('2d').drawImage(im, 0, 0, 480, 270); im.close(); }, () => { }); x.append(c, el('b', '', sc.t), el('small', '', sc.r[0])); x.onclick = () => enterScene(sc); g.append(x); } b.append(g); const nt = el('p', 'nt', 'All pictures are AI-made interpretation. Every spoken word is the Berean Standard Bible.'); nt.style.marginTop = '18px'; b.append(nt); }
let tt; function toast(t) { const o = $('toast'); o.textContent = t; o.hidden = false; $('say').textContent = t; clearTimeout(tt); tt = setTimeout(() => o.hidden = true, 3600); }

/* ---------- touch, mouse, keys ---------- */
const pts = new Map(); let g0 = null;
function skipIntro() { if (mode === 'intro') { if (!fly) { $('first').classList.add('go'); prev = focus; focus = null; flyTo(whole_(), 1600, () => { mode = 'canvas'; $('first').hidden = true; $('nav').hidden = false; setHome(true); }); return true; } fly && (fly.ms = Math.min(fly.ms, performance.now() - fly.t0 + 500)); return true; } return false; }
function down(e) { if (skipIntro()) return; e.currentTarget.setPointerCapture(e.pointerId); pts.set(e.pointerId, { x: e.clientX, y: e.clientY }); vel = null; if (mode !== 'walk') fly = null; g0 = { x: e.clientX, y: e.clientY, t: performance.now(), moved: g0 && pts.size > 1 ? true : false, lx: e.clientX, ly: e.clientY, lt: performance.now(), vx: 0, vy: 0, d: 0 }; if (scene) { g0.drag = drag; clearTimeout(down.h); down.h = setTimeout(() => { if (g0 && !g0.moved) { g0.held = true; hold(true); } }, 220); } }
function move(e) {
  const p = pts.get(e.pointerId); if (!p || !g0) return; const ox = p.x, oy = p.y; p.x = e.clientX; p.y = e.clientY; if (Math.hypot(p.x - g0.x, p.y - g0.y) > 8) g0.moved = true;
  if (pts.size === 2) { const [a, b] = [...pts.values()], d = Math.hypot(a.x - b.x, a.y - b.y), m = [(a.x + b.x) / 2, (a.y + b.y) / 2]; if (g0.d) { if (mode === 'walk') { if (d / g0.d < .985 && !scene) { leave(); fly = null; } else if (scene && d / g0.d < .9) { leaveScene(); } } else { cam.x -= (m[0] - g0.m[0]) / cam.z; cam.y -= (m[1] - g0.m[1]) / cam.z; zoomAt(m[0], m[1], d / g0.d); } } g0.d = d; g0.m = m; g0.moved = true; return; }
  if (scene) { if (g0.moved) drag = clamp(g0.drag + (p.x - g0.x) * 1.4, -W * 2, W * 2); return; }
  if (mode === 'walk') return; if (!g0.moved) return; cam.x -= (p.x - ox) / cam.z; cam.y -= (p.y - oy) / cam.z; const n = performance.now(), dt = Math.max(1, n - g0.lt); g0.vx = lerp(g0.vx, (p.x - g0.lx) / dt, .5); g0.vy = lerp(g0.vy, (p.y - g0.ly) / dt, .5); g0.lx = p.x; g0.ly = p.y; g0.lt = n; keep(); dirty = true;
}
function up(e) {
  if (!pts.delete(e.pointerId) || !g0) return; clearTimeout(down.h); if (pts.size) { g0.d = 0; g0.moved = true; return; } const g = g0; g0 = null; if (holding) { hold(false); return; } const dx = e.clientX - g.x;
  if (scene) { if (!g.moved && !g.held) playing ? stop() : start(); return; }
  if (mode === 'walk') { if (g.moved) { if (Math.abs(dx) > 45) step(dx < 0 ? 1 : -1); } else if (!pos.u.blank) playing ? stop() : start(); return; }
  if (g.moved) { if (performance.now() - g.lt < 60 && Math.hypot(g.vx, g.vy) > .1) vel = { x: g.vx, y: g.vy, t: performance.now() }; return; }
  if (homeOn) { setHome(false); }
  const h = hit(wx(e.clientX), wy(e.clientY)); if (!h) { if (sheetOn) closeSheet(); return; } let { u, k } = h;
  if (hl && !hl.off && sheetOn) { let best = null; for (const [i, L] of hl.by) for (const q of L) { const r = rect(U[i], q), d = Math.hypot(r.x + r.w / 2 - wx(e.clientX), r.y + r.h / 2 - wy(e.clientY)); if (!best || d < best[0]) best = [d, U[i], q]; } if (best && best[0] * cam.z < 40) { u = best[1]; k = best[2]; } }
  const r = rect(u, k), tw = r.w * cam.z, want = big ? 230 : W * .36; if (tw < want * .6) { const z = want / r.w; let ex = 0, ey = 0; if (sheetOn && !big) ey = H * .25; if (sheetOn && big) ex = 220; flyTo({ x: r.x + r.w / 2 + ex / z, y: r.y + r.h / 2 + ey / z, z }); } else enter(u, k, { keep: sheetOn === 'person' && !!hl });
}
for (const t of [cv, $('sc')]) { t.addEventListener('pointerdown', down); t.addEventListener('pointermove', move); t.addEventListener('pointerup', up); t.addEventListener('pointercancel', e => { pts.delete(e.pointerId); clearTimeout(down.h); if (holding) hold(false); if (!pts.size) g0 = null; }); t.addEventListener('contextmenu', e => e.preventDefault()); }
cv.addEventListener('wheel', e => { e.preventDefault(); if (skipIntro()) return; if (mode === 'walk') { if (e.deltaY > 0) leave(); else return; } if (homeOn) setHome(false); fly = vel = null; zoomAt(e.clientX, e.clientY, Math.exp(-e.deltaY * (e.ctrlKey ? .012 : e.deltaMode ? .06 : .0022))); }, { passive: false });
addEventListener('keydown', e => { if (e.target.tagName === 'INPUT' || e.target.tagName === 'SELECT') { if (e.key === 'Escape') e.target.blur(); return; } const k = e.key; if (k === 'Escape') { if (!$('pair').hidden) $('pair').hidden = true; else if (sheetOn) closeSheet(); else if (mode === 'walk') leave(); else overview(); } else if (!$('pair').hidden) { if (k === 'ArrowRight') openPair(pairI + 1); if (k === 'ArrowLeft') openPair(pairI - 1); } else if (mode === 'walk') { if (k === 'ArrowRight') step(1); else if (k === 'ArrowLeft') step(-1); else if (k === ' ' && e.target.tagName !== 'BUTTON') { e.preventDefault(); playing ? stop() : start(); } } else if (e.target === cv || e.target === document.body) { const s = 90 / cam.z; if (k === 'ArrowRight') cam.x += s; else if (k === 'ArrowLeft') cam.x -= s; else if (k === 'ArrowUp') cam.y -= s; else if (k === 'ArrowDown') cam.y += s; else if (k === '+' || k === '=') zoomAt(W / 2, H / 2, 1.5); else if (k === '-') zoomAt(W / 2, H / 2, 1 / 1.5); else if (k === 'Enter') { const h = hit(cam.x, cam.y); if (h) enter(h.u, h.k); } else return; setHome(false); keep(); dirty = true; } });
$('bk').onclick = () => { if (scene) return leaveScene(); leave(); glow(null); overview(); };
$('wp').onclick = () => step(-1); $('wn').onclick = () => step(1); $('wg').onclick = () => playing ? stop() : start(); $('wx').onclick = () => setLift(!lift); $('wc').onclick = minutes; $('sx').onclick = () => { const wide = sheetOn; closeSheet(); overview(); }; $('px').onclick = () => { $('pair').hidden = true; if (mode === 'walk') return; echoes(); }; $('pp').onclick = () => openPair(pairI - 1); $('pn').onclick = () => openPair(pairI + 1);
$('hi').onclick = scenes; $('hb').onclick = () => enter(U[0], 0, { play: true, t: 0 }); $('hc').onclick = () => { const u = U[here.i]; enter(u, here.k, { play: true, t: here.t }); };
$('nav').onclick = e => { const m = e.target.dataset.m; if (!m) return; if (mode === 'intro') skipIntro(); if (arcs && m !== 'echoes') arcs.off = true; tab(m); if (m === 'canvas') { closeSheet(); glow(null); overview(); setHome(true); homeText(); } else ({ people, echoes, find, together })[m](); };
document.addEventListener('visibilitychange', () => { if (document.hidden && playing && scene) stop(); });
function homeText() { $('hs').textContent = `${num(19989)} paintings in story order, Genesis to Revelation. Pinch in anywhere, or tap.`; const u = here && U[here.i]; $('hc').hidden = !u; if (u) { $('hc').textContent = 'Go on: ' + u.title; } }

/* ---------- running ---------- */
function size() { const w = innerWidth, h = innerHeight; if (w === W && h === H) return; const old = W && { ...cam }, c = W && hit(cam.x, cam.y); W = w; H = h; big = w >= 860 || (w > h && h <= 520); D = Math.min(devicePixelRatio || 1, big ? 2 : 3); caps.f = big ? 18 : 8; morph = null; cv.width = Math.round(W * D); cv.height = Math.round(H * D); if (!U.length) return; layout(); fly = null; if (mode === 'walk' && focus) { const f = frameFor(focus.u, focus.k); Object.assign(cam, f); document.documentElement.style.setProperty('--wt', Math.round(f.bottom - 26) + 'px'); } else Object.assign(cam, whole_()); dirty = true; }
addEventListener('resize', size);
function loop(now) {
  requestAnimationFrame(loop); frame++; stepMorph(now); stepCam(now);
  if (mode === 'walk' && scene) { tickScene(); return; }
  if (mode === 'walk' && playing && pos.u && pos.u.d) { follow(); dirty = true; }
  if (focus && focus.f < 1) { focus.f = Math.min(1, focus.f + (RM ? 1 : .045)); dirty = true; } if (prev) { prev.f -= RM ? 1 : .06; dirty = true; if (prev.f <= 0) prev = null; }
  if (hl) { const to = hl.off ? 0 : 1; if (hlA !== to) { hlA = clamp(hlA + (to ? .06 : -.09), 0, 1); dirty = true; } if (hl.off && hlA <= 0) hl = null; }
  if (arcs) { if (arcs.off) { arcs.a -= .1; if (arcs.a <= 0) arcs = null; } else { arcs.a = Math.min(1, arcs.a + .06); arcs.t = Math.min(1.4, arcs.t + (RM ? 2 : .008)); } dirty = true; }
  if (dirty) { dirty = false; draw(now); if (wish.size) feed(); } else if (wish.size && frame % 6 === 0) { feed(); }
}
async function boot() {
  size(); makeWeave(); const bar = $('lb'), prog = f => bar.style.width = f * 100 + '%';
  try {
    const [ix, mb] = await Promise.all([fetch('index.json').then(r => { if (!r.ok) throw 0; return r.json(); }), fetch('micro.webp').then(async r => { if (!r.ok) throw 0; const n = 441000, rd = r.body.getReader(), a = []; let g = 0; for (; ;) { const { done, value } = await rd.read(); if (done) break; a.push(value); g += value.length; prog(Math.min(1, g / n) * .8); } return createImageBitmap(new Blob(a, { type: 'image/webp' })); })]); X = ix; micro = mb;
  } catch { $('lt').textContent = 'The canvas could not be loaded. Check the connection and open this again.'; return; }
  let g = 0; X.parts.forEach((p, pi) => { p.units = p.u.map((a, j) => { const u = { i: U.length, p: pi, j, title: a[1], ref: a[2], N: a[3], s: a[4], blank: a[4] < 0, dat: [a[5], a[6]], mid: [a[7], a[8]], full: [a[9], a[10]], mx: a[11], my: a[12], g, C: Math.ceil(a[3] / ROWS) }; g += u.N; U.push(u); return u; }); p.first = p.units[0]; });
  X.people.forEach(p => { let s = 0; p.t = p.t.map(d => s += d); }); if (here && (!U[here.i] || here.k >= U[here.i].N)) here = null;
  layout(); Object.assign(cam, whole_()); prog(.9); homeText(); try { await Promise.race([Promise.all([data(U[0]), document.fonts.ready]), new Promise(r => setTimeout(r, 6000))]); } catch { } prog(1);
  const land = () => { mode = 'canvas'; $('first').hidden = true; $('nav').hidden = false; setHome(true); };
  if (RM || !U[0].d) { land(); } else { const sl = X.scenes[0], sa5 = sl.arts[5]; const im = await Promise.race([bitmap('s/light.webp', sa5[0], sa5[1]).catch(() => null), new Promise(r => setTimeout(r, 7000))]); mode = 'intro'; focus = { u: U[0], k: 5, f: 1, drift: 0, im }; const r = rect(U[0], 5), fh = r.w * 9 / 16, z = Math.max(W / r.w, H / fh) * 1.01; Object.assign(cam, { x: r.x + r.w / 2, y: r.y - (fh - r.h) * .22 + fh / 2, z }); if (!im) hiOf(U[0], 5); for (let i = 0; i < 6; i++) midOf(U[i]); fullOf(U[0]); feed(); dirty = true; $('first').hidden = false; setTimeout(() => { if (mode !== 'intro' || fly) return; prev = focus; focus = null; $('first').classList.add('go'); flyTo(whole_(), 6400, land); }, 3600); }
  $('load').style.opacity = 0; setTimeout(() => $('load').hidden = true, 600); requestAnimationFrame(loop);
}
boot();
