'use strict';
/* ---------- drawing ---------- */
let hl = null, hlA = 0, dimTo = 0, arcs = null, focus = null, prev = null, weave;
const G0 = '#232c27', G2 = '#36433a', G3 = '#4b5a4f', INK = '#f1efe6';
function makeWeave() { const c = document.createElement('canvas'); c.width = c.height = 8; const g = c.getContext('2d'); g.fillStyle = '#3a473e'; g.fillRect(0, 0, 8, 8); g.fillStyle = '#435147'; g.fillRect(0, 0, 4, 4); g.fillRect(4, 4, 4, 4); g.fillStyle = '#323e36'; g.fillRect(3, 0, 1, 4); g.fillRect(7, 4, 1, 4); weave = cx.createPattern(c, 'repeat'); }
function source(u, px) { // best picture of this episode that is in memory: [image, left, top, width, height]
  if (u.blank) return null; const im = px > 44 ? peek('m' + u.i) || peek('q' + u.i) : px > 20 && (peek('q' + u.i) || peek('m' + u.i)); return im ? [im, 0, 0, im.width, im.height] : [micro, u.mx, u.my, u.C * 12, 50];
}
/* An episode is drawn from up to four layers, each sharper than the last: the micro picture that is always there, the small or whole canvas block, and the pieces of the sharp sheet. A layer that arrives fades in over the one below, and the first change also follows the zoom, so nothing pops. */
const NEAR = 20, MID = 44, SOFT = 120, SHARP = 200; // device pixels a painting is wide
function layers(u, px, far, x0, y0, x1, y1) { // x0 to y1: the part of the episode that is on the screen, 0 to 1
  u.l0 = true; u.l1 = u.l2 = null; u.a1 = u.a2 = 0; u.F.length = 0; u.whole = false; if (px <= NEAR) return;
  const A = px > MID, w = A ? (midOf(u, far), 'm') : (cache.has('m' + u.i) && !cache.has('q' + u.i) ? 0 : smallOf(u, far), 'q'), top = have(w + u.i) || have((A ? 'q' : 'm') + u.i), low = top && fadeOf(top) < 1 ? have((A ? 'q' : 'm') + u.i) : null, near = clamp((px - NEAR) / 4, 0, 1);
  if (top) { u.l2 = top.im; u.a2 = near * fadeOf(top); if (fadeOf(top) < 1) dirty = true; if (low && low !== top) { u.l1 = low.im; u.a1 = near; } } if (u.a2 >= 1 || u.a1 >= 1) u.l0 = false; if (u.a2 >= 1) u.l1 = null;
  if (px > SOFT) { const m = px > 320 ? .2 : 0, ew = (x1 - x0) * m, eh = (y1 - y0) * m, all = fullOf(u, x0 - ew, y0 - eh, x1 + ew, y1 + eh, fly || px <= SHARP ? null : far, u.F); let f = 1; for (const c of u.F) f = Math.min(f, fadeOf(c)); u.a3 = clamp((px - SOFT) / 60, 0, 1); if (f < 1) dirty = true; else if (all && u.a3 >= 1) u.whole = true; }
}
function paint(u, a0, b0, a1, b1, x, y, w, h, al, page) { // a part of an episode, 0 to 1, into a place on the screen
  const da = a1 - a0, db = b1 - b0; if (!u.whole) {
    if (u.l0 && !page) { cx.globalAlpha = al; cx.drawImage(micro, u.mx + a0 * u.C * 12, u.my + b0 * 50, da * u.C * 12, db * 50, x, y, w, h); }
    if (u.l1) { cx.globalAlpha = al * u.a1; cx.drawImage(u.l1, a0 * u.l1.width, b0 * u.l1.height, da * u.l1.width, db * u.l1.height, x, y, w, h); }
    if (u.l2) { cx.globalAlpha = al * u.a2; cx.drawImage(u.l2, a0 * u.l2.width, b0 * u.l2.height, da * u.l2.width, db * u.l2.height, x, y, w, h); }
  }
  for (const c of u.F) { const r = c.r, p0 = Math.max(a0, r[0]), p1 = Math.min(a1, r[2]), q0 = Math.max(b0, r[1]), q1 = Math.min(b1, r[3]); if (p1 <= p0 || q1 <= q0) continue; const iw = c.im.width / (r[2] - r[0]), ih = c.im.height / (r[3] - r[1]); cx.globalAlpha = al * u.a3 * fadeOf(c); cx.drawImage(c.im, (p0 - r[0]) * iw, (q0 - r[1]) * ih, (p1 - p0) * iw, (q1 - q0) * ih, x + (p0 - a0) / da * w, y + (q0 - b0) / db * h, (p1 - p0) / da * w, (q1 - q0) / db * h); }
  cx.globalAlpha = 1;
}
/* The whole canvas from far away is one ready picture, so a frame draws one image and not 249. Its pixels are the screen's pixels when the whole Bible is in sight. It is made while the hand rests, never in a flight. */
let sheetMap = null, sheetKey = '', sheetAt = null;
function pageMap(make) {
  const key = area + D + ',' + W + 'x' + H; if (key === sheetKey) return sheetMap; if (!make) return null; const o = whole_(), s = o.z * D, fx = (W / 2 - o.x * o.z) * D, fy = (H / 2 - o.y * o.z) * D, x = fx - Math.floor(fx) + 1, y = fy - Math.floor(fy) + 1, w = Math.ceil(WW * s) + 3, h = Math.ceil(WH * s) + 3; if (w * h > 9e6) return null;
  const c = sheetMap || (sheetMap = document.createElement('canvas')); c.width = w; c.height = h; const g = c.getContext('2d', { alpha: false }); g.fillStyle = G0; g.fillRect(0, 0, w, h); g.setTransform(s, 0, 0, s, x, y); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'low'; g.fillStyle = G2;
  for (const u of U) if (u.blank) g.fillRect(u.x, u.y, u.w, u.h); else g.drawImage(micro, u.mx, u.my, u.C * 12, 50, u.x, u.y, u.w, u.h); sheetKey = key; sheetAt = { s, x, y }; return c;
}
function dropPage() { if (sheetMap) { sheetMap.width = sheetMap.height = 0; sheetMap = null; sheetKey = ''; } }
function want(c) { // ask now for what the end of a flight will show
  const hw = W / 2 / c.z, hh = H / 2 / c.z; for (const u of U) { if (u.blank || u.x > c.x + hw || u.x + u.w < c.x - hw || u.y > c.y + hh || u.y + u.h < c.y - hh) continue; const px = u.w * c.z / u.C * D; if (px <= NEAR) continue;
    const far = Math.hypot(u.x + u.w / 2 - c.x, u.y + u.h / 2 - c.y) * c.z * .1; if (px > MID) midOf(u, far); else smallOf(u, far); if (px > SHARP) fullOf(u, (c.x - hw - u.x) / u.w, (c.y - hh - u.y) / u.h, (c.x + hw - u.x) / u.w, (c.y + hh - u.y) / u.h, far); }
}
let roundFor = -1;
function around() { // standing before a painting, fetch the blocks round about, so that stepping back does not start in a blur
  if (!focus || fly || focus.f < 1 || roundFor === focus.u.i || landOn) return; roundFor = focus.u.i; const hw = W * 2.5 / cam.z, hh = H * 2.5 / cam.z; for (const u of U) if (!u.blank && u.x < cam.x + hw && u.x + u.w > cam.x - hw && u.y < cam.y + hh && u.y + u.h > cam.y - hh && !midOf(u, 5e4)) { const w = wish.get('m' + u.i); if (w) w.keep = true; }
}
let veil = 0, drawn = 0, drawnDrift = 0; // veil: how far the canvas behind a swipe is dark
function draw(now) {
  seen++; drawn++; cx.setTransform(D, 0, 0, D, 0, 0); cx.globalAlpha = 1; cx.fillStyle = G0; cx.fillRect(0, 0, W, H); cx.imageSmoothingEnabled = true; cx.imageSmoothingQuality = 'low';
  const z = cam.z, S = (x, y) => [(x - cam.x) * z + W / 2, (y - cam.y) * z + H / 2], vis = [], ox = W / 2 - cam.x * z, oy = H / 2 - cam.y * z, tw = AR * z * D, far = whole_().z, page = !morph && tw < 32 && (z < far * 1.15 || AR * far * D >= 12) ? pageMap() : null; // on a screen with few pixels the ready picture is coarser than the micro pictures, so it serves only from afar
  if (page) { const k = z * D / sheetAt.s, one = Math.abs(k - 1) < 1e-6, X = ox * D - sheetAt.x * k, Y = oy * D - sheetAt.y * k; cx.setTransform(1, 0, 0, 1, 0, 0); cx.drawImage(page, one ? Math.round(X) : X, one ? Math.round(Y) : Y, page.width * k, page.height * k); cx.setTransform(D, 0, 0, D, 0, 0); }
  for (const u of U) {
    const sx = u.x * z + ox, sy = u.y * z + oy, sw = u.w * z, sh = u.h * z; if (sx > W || sx + sw < 0 || sy > H || sy + sh < 0) continue; vis.push(u);
    if (u.blank) { if (!page || sw / u.C > 26) blank(u, sx, sy, sw, sh); continue; }
    const px = sw / u.C * D; if (px <= NEAR && page) { u.l0 = true; u.l1 = u.l2 = null; u.F.length = 0; u.whole = false; continue; }
    layers(u, px, Math.hypot(sx + sw / 2 - W / 2, sy + sh / 2 - H / 2), -sx / sw, -sy / sh, (W - sx) / sw, (H - sy) / sh); paint(u, 0, 0, 1, 1, sx, sy, sw, sh, 1, page);
  }
  if (fly) want(fly.to);
  const walk = mode === 'walk' || mode === 'movie', f = swipe ? 1 : focus ? focus.f : 0, base = big ? .66 : .6, a = Math.max(hl ? hlA * .84 : 0, f * (base + (1 - base) * veil), arcs ? arcs.a * .7 : 0);
  const al = !hl ? 0 : walk ? (1 - f * .6) * (1 - veil * f) : 1, cut = hl && AR * z > 5.2, a2 = cut ? a * (1 - al) : a; // the glow: far away the lit paintings are drawn again over the dark, nearer the dark leaves them out
  if (a2 > .01) { cx.globalAlpha = a2; cx.fillStyle = G0; cx.fillRect(0, 0, W, H); cx.globalAlpha = 1; } if (cut && a > .01) { cx.fillStyle = G0; cx.globalAlpha = 1 - (1 - a) / (1 - a2); for (const u of vis) unlit(u, ox, oy, z); cx.globalAlpha = 1; }
  tell('under', S, vis);
  if (hl) for (const u of vis) if (!cut || u.blank) lit(u, ox, oy, z, al);
  if (arcs) drawArcs(S);
  if (!walk) labels(vis, S);
  if (here && !walk && !hl && !arcs && mode === 'canvas') { const u = U[here.i]; if (u && !u.blank) { const r = rect(u, here.k), [sx, sy] = S(r.x, r.y), w = r.w * cam.z, h = r.h * cam.z, m = Math.max(0, 9 - w) / 2; cx.lineWidth = 2; cx.strokeStyle = '#ff8d72'; cx.strokeRect(sx - m - 1, sy - m - 1, w + 2 * m + 2, h + 2 * m + 2); } }
  if (swipe) { lifted(swipe.a, swipe.ca); if (swipe.b) lifted(swipe.b, swipe.cb); } else { if (prev) lifted(prev, cam); if (focus) lifted(focus, cam); }
  if (focus) drawnDrift = focus.drift; tell('over', S, vis);
}
function blank(u, sx, sy, sw, sh) {
  if (sw / u.C > 26) { cx.save(); cx.translate(sx, sy); const k = clamp(cam.z / 60, .5, 2); cx.scale(k, k); cx.fillStyle = weave; cx.fillRect(0, 0, sw / k, sh / k); cx.restore(); } else { cx.fillStyle = G2; cx.fillRect(sx, sy, sw, sh); }
  if (sh / ROWS > 5) { cx.strokeStyle = G0; cx.lineWidth = Math.min(3, sh / ROWS * .05 + .5); cx.beginPath(); for (let r = 0; r < ROWS; r++) { const y = sy + r * sh / ROWS, n = rowStart(u, r + 1) - rowStart(u, r); if (r) { cx.moveTo(sx, y); cx.lineTo(sx + sw, y); } for (let c = 1; c < n; c++) { cx.moveTo(sx + c * sw / n, y); cx.lineTo(sx + c * sw / n, y + sh / ROWS); } } cx.stroke(); }
}
function unlit(u, ox, oy, z) { // darken an episode but for its glowing paintings, edge to edge on whole pixels
  const R = u.blank ? null : hl.runs.get(u.i), X = v => Math.round((u.x + u.w * v) * z * D + ox * D) / D, Y = r => Math.round((u.y + u.h * r / ROWS) * z * D + oy * D) / D, x0 = Math.max(X(0), -2), x1 = Math.min(X(1), W + 2), box = (a, b, c, d) => { if (c > a && d > b && b < H && d > 0) cx.fillRect(a, b, c - a, d - b); };
  let row = 0; if (R) for (let j = 0; j < R.length;) { const r = R[j], y = Y(r), y2 = Y(r + 1); if (r > row) box(x0, Y(row), x1, y); let x = x0; for (; j < R.length && R[j] === r; j += 4) { box(x, y, Math.min(x1, X(R[j + 1] / R[j + 3])), y2); x = Math.max(x0, X(R[j + 2] / R[j + 3])); } box(x, y, x1, y2); row = r + 1; } if (row < ROWS) box(x0, Y(row), x1, Y(ROWS));
}
function lit(u, ox, oy, z, al) { // the glowing paintings of one episode, at least 5 pixels wide
  const R = hl.runs.get(u.i); if (!R) return; const h = u.h * z / ROWS;
  for (let j = 0; j < R.length; j += 4) {
    const n = R[j + 3], w = u.w * z / n, x = u.x * z + ox + R[j + 1] * w, y = u.y * z + oy + R[j] * h, ww = (R[j + 2] - R[j + 1]) * w; if (x > W || y > H || x + ww < 0 || y + h < 0) continue; const f = Math.max(1, 5 / w) - 1, dx = f * w / 2, dy = f * h / 2;
    if (u.blank) { cx.globalAlpha = al; cx.fillStyle = '#6d7f72'; cx.fillRect(x - dx, y - dy, ww + 2 * dx, h + 2 * dy); } else paint(u, R[j + 1] / n, R[j] / ROWS, R[j + 2] / n, (R[j] + 1) / ROWS, x - dx, y - dy, ww + 2 * dx, h + 2 * dy, al);
  }
  cx.globalAlpha = 1;
}
function lifted(o, c) { // the painting you stand in front of opens to its full height; c is the camera it hangs in
  if (o.f <= .001) return; const u = o.u, r = rect(u, o.k), full = r.w * 9 / 16, h = lerp(r.h, full, o.f), y = r.y - (full - r.h) * .22 * o.f, sx = (r.x - c.x) * c.z + W / 2, sy = (y - c.y) * c.z + H / 2, sw = r.w * c.z, sh = h * c.z, im = o.im || hiOf(u, o.k);
  if (sx > W || sx + sw < 0) return; const al = o === prev ? Math.min(1, o.f * 1.4) : 1, e = im && !o.im ? cache.get('h' + u.i + '.' + o.k) : null, inn = e ? fadeOf(e) : im ? 1 : 0; if (inn < 1) { if (im) dirty = true;
    if (u.blank) { cx.globalAlpha = al; blankTile(u, o.k, sx, sy, sw, sh); }
    else { if (!u.l0 && !u.l2 && !u.F.length || c !== cam) layers(u, sw * D, 0, r.c / r.n, r.r / ROWS, (r.c + 1) / r.n, (r.r + 1) / ROWS); paint(u, r.c / r.n, r.r / ROWS, (r.c + 1) / r.n, (r.r + 1) / ROWS, sx, (r.y - c.y) * c.z + H / 2, sw, r.h * c.z, al); } }
  if (im) {
    const z = 1 - (RM ? 0 : .07 * o.f * clamp(o.drift || 0, 0, 1)), iw = im.width * z, ih = iw * (sh / sw), px = (im.width - iw) * (o.k % 2 ? .75 : .25), py = (im.height * z - ih) * .22 + (im.height * (1 - z)) * .35;
    cx.globalAlpha = al * inn; cx.imageSmoothingQuality = 'high'; cx.drawImage(im, px, clamp(py, 0, im.height - ih), iw, ih, sx, sy, sw, sh); cx.imageSmoothingQuality = 'low';
  }
  cx.globalAlpha = 1;
}
function blankTile(u, k, x, y, w, h) { cx.save(); cx.beginPath(); cx.rect(x, y, w, h); cx.clip(); cx.translate(x, y); cx.fillStyle = weave; cx.fillRect(0, 0, w, h); cx.strokeStyle = '#7f9184'; cx.lineWidth = 1.2; cx.globalAlpha = .55; let s = (u.i * 97 + k * 31) % 997; const R = () => (s = (s * 57 + 131) % 997) / 997; cx.beginPath(); for (let j = 0; j < 3; j++) { const b = h * (.42 + .16 * j); cx.moveTo(0, b + R() * h * .1); let px = 0; while (px < w) { const nx = px + w * (.12 + R() * .16); cx.quadraticCurveTo((px + nx) / 2, b - R() * h * .22, nx, b + (R() - .5) * h * .1); px = nx; } } cx.stroke(); cx.restore(); }
const ERAS = [[0, 'In the beginning'], [1, 'Abraham'], [3, 'Jacob'], [4, 'Joseph'], [5, 'Moses', 3], [10, 'The promised land'], [13, 'Samuel and Saul'], [15, 'David'], [20, 'Solomon'], [21, 'Elijah and Elisha'], [25, 'Exile and return'], [26, 'Jesus'], [31, 'The first church'], [35, 'Revelation'], [37, 'Job'], [38, 'The Law'], [42, 'Psalms and Proverbs'], [43, 'The prophets'], [47, 'Letters']];
const wide = new Map(); let fontNow = ''; const font = size => { const f = `700 ${size}px "Alegreya Sans",sans-serif`; if (f !== fontNow) cx.font = fontNow = f; }, widthOf = (t, size) => { const k = size + t; let w = wide.get(k); if (w == null) { font(size); if (wide.size > 3000) wide.clear(); wide.set(k, w = cx.measureText(t).width); } return w; };
document.fonts.addEventListener && document.fonts.addEventListener('loadingdone', () => { wide.clear(); fontNow = ''; dirty = true; if (X) wake(); }); // a font may arrive before main.js, which wakes the drawing
function labels(vis, S) {
  const R = big && sheetOn ? $('sheet').offsetLeft - 4 : W; fontNow = ''; // names stay beside an open panel, not under it
  const taken = [], put = (t, x, y, size, max) => { let w = widthOf(t, size); if (max && w > max) { while (t.length > 4 && widthOf(t + '…', size) > max) t = t.slice(0, -1); t = t.trim() + '…'; w = widthOf(t, size); } if (x > R - 30) return; const b = [x, y, x + w + 12, y + size + 8]; if (b[2] > R - 2) { b[0] -= b[2] - R + 4; b[2] = R - 4; } if (taken.some(q => b[0] < q[2] && b[2] > q[0] && b[1] < q[3] && b[3] > q[1])) return; taken.push(b); cx.fillStyle = 'rgba(26,33,29,.9)'; cx.fillRect(b[0], b[1], b[2] - b[0], b[3] - b[1]); cx.fillStyle = INK; font(size); cx.textBaseline = 'middle'; cx.fillText(t, b[0] + 6, b[1] + (size + 9) / 2); };
  const uh = 10 * cam.z; let al = hl || arcs ? .0 : 1; if (homeOn) al *= .0; if (al <= .02) return; cx.globalAlpha = al;
  if (uh < 74) for (const [p, t, j] of ERAS) { const u = X.parts[p].units[j || 0], [x, y] = S(u.x, u.y); if (y > -20 && y < H) put(t, Math.max(2, x), y, uh < 30 ? 14 : 16); }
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
