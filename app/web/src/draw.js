'use strict';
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
  const walk = mode === 'walk' || mode === 'movie', a = Math.max(hl ? hlA * .84 : 0, focus ? focus.f * (big ? .66 : .6) : 0, arcs ? arcs.a * .7 : 0);
  if (a > .01) { cx.globalAlpha = a; cx.fillStyle = G0; cx.fillRect(0, 0, W, H); cx.globalAlpha = 1; }
  tell('under', S, vis);
  if (hl) { cx.globalAlpha = walk ? 1 - focus.f * .6 : 1; for (const u of vis) { const L = hl.by.get(u.i); if (!L) continue; for (const k of L) tile(u, k, S, 5); } cx.globalAlpha = 1; }
  if (arcs) drawArcs(S);
  if (!walk) labels(vis, S);
  if (here && !walk && !hl && !arcs && mode === 'canvas') { const u = U[here.i]; if (u && !u.blank) { const r = rect(u, here.k), [sx, sy] = S(r.x, r.y), w = r.w * cam.z, h = r.h * cam.z, m = Math.max(0, 9 - w) / 2; cx.lineWidth = 2; cx.strokeStyle = '#ff8d72'; cx.strokeRect(sx - m - 1, sy - m - 1, w + 2 * m + 2, h + 2 * m + 2); } }
  if (prev) lifted(prev, S, now); if (focus) lifted(focus, S, now);
  tell('over', S, vis);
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
const ERAS = [[0, 'In the beginning'], [1, 'Abraham'], [3, 'Jacob'], [4, 'Joseph'], [5, 'Moses', 3], [10, 'The promised land'], [13, 'Samuel and Saul'], [15, 'David'], [20, 'Solomon'], [21, 'Elijah and Elisha'], [25, 'Exile and return'], [26, 'Jesus'], [31, 'The first church'], [35, 'Revelation'], [37, 'Job'], [38, 'The Law'], [42, 'Psalms and Proverbs'], [43, 'The prophets'], [47, 'Letters']];
function labels(vis, S) {
  const taken = [], put = (t, x, y, size, max) => { cx.font = `700 ${size}px "Alegreya Sans",sans-serif`; let w = cx.measureText(t).width; if (max && w > max) { while (t.length > 4 && cx.measureText(t + '…').width > max) t = t.slice(0, -1); t = t.trim() + '…'; w = cx.measureText(t).width; } const b = [x, y, x + w + 12, y + size + 8]; if (b[2] > W - 2) { b[0] -= b[2] - W + 4; b[2] = W - 4; } if (taken.some(q => b[0] < q[2] && b[2] > q[0] && b[1] < q[3] && b[3] > q[1])) return; taken.push(b); cx.fillStyle = 'rgba(26,33,29,.9)'; cx.fillRect(b[0], b[1], b[2] - b[0], b[3] - b[1]); cx.fillStyle = INK; cx.textBaseline = 'middle'; cx.fillText(t, b[0] + 6, b[1] + (size + 9) / 2); };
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
