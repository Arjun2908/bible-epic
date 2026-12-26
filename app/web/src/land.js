'use strict';
/* The land: the story on a painted map. Owner: agent land-map. Contract: CONTRACTS.md, "The land". Needs land.json and map/*.webp.
   The ground is painted once in full colour (data/map.py). Here it is also turned into its own green-grey underpainting, and colour comes back only where the story is. */
let landOn = false; // main.js does not redraw the canvas below while this is true
const Land = (() => {
  /* ---------- the ground: the same frames as data/map.py. One unit is one degree of longitude ---------- */
  const merc = lat => Math.log(Math.tan(Math.PI / 4 + lat * Math.PI / 360)) * 180 / Math.PI, my = lat => -merc(lat);
  const frameOf = (a, b, c, d) => ({ x: a, y: my(d), w: b - a, h: my(c) - my(d) }), WIDE = frameOf(5, 55, 17, 50.5), MID = frameOf(29, 41.5, 27.4, 36.4), NEAR = frameOf(33.2, 37.4, 29.9, 34.1), SHEETS = [['wide', WIDE, 0, 0], ['mid', MID, 24, 46], ['near', NEAR, 58, 105]]; // each picture, its frame, and the zoom at which it takes over
 
  const HOLY = [34.25, 36.35, 30.95, 33.45], WORLD = [11.6, 45.2, 28.5, 42.5]; // what the two views show: west, east, south, north
  const WATERS = [['The Great Sea', 27.5, 34.1, 10, 60, /^Great Sea/], ['The Great Sea', 34.1, 32.35, 110, 520, /^Great Sea/], ['The Salt Sea', 35.47, 31.47, 170, 1400], ['Sea of Galilee', 35.59, 32.81, 260, 1400, /^Sea of Gal/], ['Red Sea', 37.2, 23.6, 14, 60], ['The Nile', 31.6, 26.9, 20, 90, /^Nile/], ['The Euphrates', 40.4, 34.75, 20, 90], ['The Tigris', 43.6, 35.4, 24, 90], ['The Jordan', 35.55, 32.3, 230, 1400, /^Jordan/]]; // name, where, from and to which zoom, the place it may repeat;
  const lc = { x: 30, y: my(36), z: 12 }; let trip = null, slide = null, L = null, loading = null, failed = false, need = true, raf = 0, box = null, lx = null, art = {}, spots = [], bySpot = new Map(), all = [], scenes = [], none = [], roads = [];
  let now = null, sweep = null, sel = null, road = null, roadT = 1, placed = [], track = [], bloom, mask, grain, opened = false, wideView = true, VW = 0, VH = 0, VD = 1;
  const SX = x => (x - lc.x) * lc.z + VW / 2, SY = y => (y - lc.y) * lc.z + VH / 2, eraAt = u => { let k = 0; ERAS.forEach((e, i) => { if (u.p >= e[0]) k = i; }); return k; };

  /* ---------- the page ---------- */
  function build() {
    box = el('section'); box.id = 'land'; box.hidden = true; box.setAttribute('aria-label', 'The land');
    const c = el('canvas'); c.id = 'landc'; c.tabIndex = 0; c.setAttribute('role', 'img'); c.setAttribute('aria-label', 'A painted map of the lands of the Bible. Tap a place to see everything that happened there. The Places button lists every place as text.'); lx = c.getContext('2d', { alpha: false });
    const h = el('header'); h.id = 'landh'; const b = (id, t, f) => { const x = el('button', 't', t); x.id = id; x.onclick = f; return x; };
    h.append(b('landw', 'Rome to Babylon', () => { view_(!wideView); }), el('span', 'sp'), b('landj', 'Journeys', journeys), b('landp', 'Places', list));
    const t = el('div'); t.id = 'landt'; const hd = el('div', 'lhd'), tx = el('div'), e1 = el('p'), e2 = el('p'); e1.id = 'lande'; e2.id = 'lands'; tx.append(e1, e2); const all = el('button', 't', 'Whole story'); all.id = 'landa'; all.onclick = () => setNow(null, true); hd.append(tx, all);
    const st = el('div', 'lst'), sc = el('canvas'), r = el('input'), th = el('i'); sc.id = 'landb'; r.id = 'landr'; r.type = 'range'; r.min = 0; r.step = 1; r.setAttribute('aria-label', 'Time in the story'); th.id = 'landm'; st.append(sc, r, th); t.append(hd, st);
    r.oninput = () => { setNow(+r.value / 10); }; box.append(c, h, t); document.body.insertBefore(box, $('sheet')); gestures(c);
    c.addEventListener('keydown', keys);
  }
  const dpr = () => Math.min(devicePixelRatio || 1, big ? 2 : 2.5);
  function measure() { VW = innerWidth; VH = innerHeight; VD = dpr(); const c = lx.canvas; c.width = Math.round(VW * VD); c.height = Math.round(VH * VD); mask = null; strip(); need = true; }
  const side = () => sheetOn && big ? 466 : 0, free = () => { const t = $('landt').getBoundingClientRect(), s = $('sheet'), top = $('landh').getBoundingClientRect().bottom - 4; return { x0: 6, y0: top, x1: VW - side() - 6, y1: (sheetOn && !big ? s.getBoundingClientRect().top : t.height ? t.top + 10 : $('nav').getBoundingClientRect().top) - 4 }; };

  /* ---------- data ---------- */
  async function load() {
    const im = n => fetch(`map/${n}.webp`).then(r => { if (!r.ok) throw 0; return r.blob(); }).then(b => createImageBitmap(b));
    const pics = Promise.all(SHEETS.map(([n]) => im(n).then(b => { art[n] = b; art[n + 0] = under(b); need = true; })));
    const words = fetch('land.json').then(r => { if (!r.ok) throw 0; return r.json(); }).then(read, () => { failed = true; });
    await Promise.all([pics.catch(() => toast('The painted map could not be loaded. The list of places still works.')), words]); makeGrain();
  }
  function read(j) {
    L = j; const id = new Map(U.map(u => [u.id, u]));
    for (const k in j.places) { const p = j.places[k], s = { id: k, name: p.name, short: p.name.replace(/ \(.*\)$/, ''), area: !!p.area, lon: p.lon, lat: p.lat, sure: p.sure, note: p.note, x: p.lon, y: my(p.lat), S: [], a: 0, to: 0, n: 0, seed: (k.charCodeAt(2) * 7 + k.charCodeAt(3)) % 6 }; s.off = !(p.lon > 6.5 && p.lon < 53.5 && p.lat > 18.5 && p.lat < 49.5); bySpot.set(k, s); }
    for (const q of j.scenes) { const u = id.get(q.unit); if (!u || u.blank) continue; const s = { u, t0: q.t0, t1: q.t1, at: u.i + q.t0 / u.s, why: q.why, ref: q.ref, era: eraAt(u) }, p = q.place && bySpot.get(q.place); if (p && q.why !== 'vision' && q.why !== 'none') { s.p = p; p.S.push(s); scenes.push(s); } else none.push(s); }
    const by = (a, b) => a.at - b.at; scenes.sort(by); none.sort(by); for (const p of bySpot.values()) p.S.sort(by); all = [...bySpot.values()].filter(p => p.S.length);
    // Places at the very same point share one spot: a town speaks for the region around it. A place that nobody can find gets no spot at all.
    const at = new Map(), first = p => (p.area ? 2 : 0) + (p.sure === 'disputed' ? 1 : 0); for (const p of all) { p.host = p; p.group = [p]; if (p.sure === 'unknown') continue; const k = p.lon + ' ' + p.lat; at.has(k) ? at.get(k).push(p) : at.set(k, [p]); }
    spots = []; for (const g of at.values()) { g.sort((a, b) => first(a) - first(b) || b.S.length - a.S.length); const h = g[0]; h.face = h; h.all = g.length > 1 ? g.flatMap(p => p.S).sort(by) : h.S; for (const p of g) { p.host = h; p.group = g; } spots.push(h); } spots.sort((a, b) => b.all.length - a.all.length);
    roads = (j.journeys || []).map(r => { const P = []; for (const s of r.stops || []) { const p = bySpot.get(s.place), u = id.get(s.unit); if (p && u && (!P.length || P[P.length - 1].p !== p)) P.push({ p, u, t0: s.t0, ref: s.ref, at: u.i + s.t0 / (u.s || 1) }); } return { ...r, P, Q: P.filter(q => q.p.host && q.p.sure !== 'unknown' && !q.p.off) }; }).filter(r => r.Q.length > 1);
  }
  function under(b) { // the underpainting: the same strokes, all in green-grey
    const k = big ? 1 : .8, c = document.createElement('canvas'); c.width = b.width * k; c.height = b.height * k; const g = c.getContext('2d'), f = (op, s) => { g.globalCompositeOperation = op; if (typeof s === 'string') { g.fillStyle = s; g.fillRect(0, 0, c.width, c.height); } else g.drawImage(s, 0, 0, c.width, c.height); };
    f('copy', b); f('color', '#46584c'); f('multiply', '#93a196'); g.globalAlpha = .34; f('source-over', '#2a342e'); g.globalAlpha = 1; f('destination-in', b); return c;
  }
  function makeGrain() { if (!art.near) return; const n = 384, c = document.createElement('canvas'); c.width = c.height = n * 2; const g = c.getContext('2d'); for (const [x, y] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { g.save(); g.translate(x ? 2 * n : 0, y ? 2 * n : 0); g.scale(x ? -1 : 1, y ? -1 : 1); g.drawImage(art.near, art.near.width * .66, art.near.height * .62, n, n, 0, 0, n, n); g.restore(); } g.globalCompositeOperation = 'color'; g.fillStyle = '#808080'; g.fillRect(0, 0, n * 2, n * 2); grain = lx.createPattern(c, 'repeat'); }
  function makeBloom() { // light comes back in brush strokes, not in a perfect circle
    bloom = []; let s = 7; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
    for (let v = 0; v < 6; v++) { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'), q = g.createRadialGradient(128, 128, 10, 128, 128, 104); q.addColorStop(0, 'rgba(255,255,255,1)'); q.addColorStop(.42, 'rgba(255,255,255,.86)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 256, 256); g.lineCap = 'round'; const tilt = -.5 + R(); for (let i = 0; i < 74; i++) { const a = R() * 6.283, d = 40 + R() * 62, l = 12 + R() * 26, t = tilt + (R() - .5) * .9, x = 128 + Math.cos(a) * d, y = 128 + Math.sin(a) * d; g.strokeStyle = `rgba(255,255,255,${.1 + R() * .3 * (1 - d / 130)})`; g.lineWidth = 4 + R() * 9; g.beginPath(); g.moveTo(x - Math.cos(t) * l / 2, y - Math.sin(t) * l / 2); g.lineTo(x + Math.cos(t) * l / 2, y + Math.sin(t) * l / 2); g.stroke(); } bloom.push(c); }
  }

  /* ---------- camera ---------- */
  const minZ_ = () => Math.max(VW / 49, VH * .54 / WIDE.h), MAXZ = 1500, within = (f, x, y) => x > f.x + .1 && x < f.x + f.w - .1 && y > f.y + .1 && y < f.y + f.h - .1, closest = (x, y) => within(NEAR, x, y) ? MAXZ : within(MID, x, y) ? 420 : 130, best_ = (x, y) => within(NEAR, x, y) ? 320 : within(MID, x, y) ? 140 : 56;
  function fit([a, b, c, d], cap = 900) { const f = free(), w = Math.max(60, f.x1 - f.x0 - 24), h = Math.max(60, f.y1 - f.y0 - 24), y0 = my(d), y1 = my(c), z = clamp(Math.min(w / Math.max(.01, b - a), h / Math.max(.01, y1 - y0)), minZ_(), cap); return { x: (a + b) / 2 - ((f.x0 + f.x1) / 2 - VW / 2) / z, y: (y0 + y1) / 2 - ((f.y0 + f.y1) / 2 - VH / 2) / z, z }; }
  function bound() { lc.z = clamp(lc.z, minZ_(), MAXZ); const hx = VW / 2 / lc.z, hy = VH / 2 / lc.z, m = (v, a, b, h) => 2 * h > b - a ? clamp(v, a + (b - a) * .3, b - (b - a) * .3) : clamp(v, a + h * .7, b - h * .7); lc.x = m(lc.x, WIDE.x, WIDE.x + WIDE.w, hx); lc.y = m(lc.y, WIDE.y, WIDE.y + WIDE.h, hy); need = true; }
  function go(to, ms, done) { slide = null; if (RM || ms === 0) { Object.assign(lc, to); bound(); trip = null; done && done(); return; } const a = { ...lc }, far = Math.hypot(to.x - a.x, to.y - a.y) * Math.sqrt(a.z * to.z) / VW, zr = Math.abs(Math.log(to.z / a.z)); trip = { a, to, t0: performance.now(), ms: ms || clamp(500 + 300 * zr + 260 * far, 450, 2200), dip: far > 1.4 && zr < 1 ? Math.min(1.1, Math.log(far)) : 0, done }; }
  function ride(t) { // zoom and move so that the target glides steadily into view
    const f = trip, q = clamp((t - f.t0) / f.ms, 0, 1), e = ease(q), { a, to } = f; lc.z = Math.exp(lerp(Math.log(a.z), Math.log(to.z), e) - f.dip * Math.sin(Math.PI * e)); let k = e; const r = to.z / a.z; if (Math.abs(r - 1) > .02 && !f.dip) k = (1 - Math.pow(r, -e)) / (1 - 1 / r); lc.x = lerp(a.x, to.x, k); lc.y = lerp(a.y, to.y, k); need = true; if (q >= 1) { Object.assign(lc, to); const d = f.done; trip = null; d && d(); }
  }
  function zoomBy(sx, sy, f) { const ax = (sx - VW / 2) / lc.z + lc.x, ay = (sy - VH / 2) / lc.z + lc.y; lc.z = clamp(lc.z * f, minZ_(), Math.max(f < 1 ? lc.z : 0, closest(ax, ay))); lc.x = ax - (sx - VW / 2) / lc.z; lc.y = ay - (sy - VH / 2) / lc.z; bound(); }
  function view_(wide, ms) { go(fit(wide ? WORLD : VH < 480 ? [34.3, 36.3, 31.15, 33] : HOLY), ms); mark(wide); }
  function mark(wide) { wideView = wide; $('landw').textContent = wide ? 'The Holy Land' : 'Rome to Babylon'; }
  function gestures(c) { // one finger moves, two fingers zoom, a tap picks
    const P = new Map(); let g = null; const end = e => { if (!P.delete(e.pointerId) || !g) return; if (P.size) { g.d = 0; g.moved = true; return; } const q = g; g = null; if (e.type === 'pointercancel') return; if (!q.moved) return tap(e.clientX, e.clientY); if (performance.now() - q.t < 60 && Math.hypot(q.vx, q.vy) > .1) slide = { x: q.vx, y: q.vy, t: performance.now() }; };
    c.addEventListener('pointerdown', e => { c.setPointerCapture(e.pointerId); P.set(e.pointerId, { x: e.clientX, y: e.clientY }); trip = slide = null; hurry(); const m = P.size > 1; g = { x: e.clientX, y: e.clientY, moved: m, t: performance.now(), vx: 0, vy: 0, d: 0 }; });
    c.addEventListener('pointermove', e => { const p = P.get(e.pointerId); if (!p || !g) return; const dx = e.clientX - p.x, dy = e.clientY - p.y; p.x = e.clientX; p.y = e.clientY; if (Math.hypot(p.x - g.x, p.y - g.y) > 8) g.moved = true;
      if (P.size === 2) { const [a, b] = [...P.values()], d = Math.hypot(a.x - b.x, a.y - b.y), m = [(a.x + b.x) / 2, (a.y + b.y) / 2]; if (g.d) { lc.x -= (m[0] - g.m[0]) / lc.z; lc.y -= (m[1] - g.m[1]) / lc.z; zoomBy(m[0], m[1], d / g.d); } g.d = d; g.m = m; g.moved = true; return; }
      if (!g.moved) return; lc.x -= dx / lc.z; lc.y -= dy / lc.z; const n = performance.now(), dt = Math.max(1, n - g.t); g.vx = lerp(g.vx, dx / dt, .5); g.vy = lerp(g.vy, dy / dt, .5); g.t = n; bound(); });
    c.addEventListener('pointerup', end); c.addEventListener('pointercancel', end); c.addEventListener('contextmenu', e => e.preventDefault());
    c.addEventListener('wheel', e => { e.preventDefault(); trip = slide = null; hurry(); zoomBy(e.clientX, e.clientY, Math.exp(-e.deltaY * (e.ctrlKey ? .012 : e.deltaMode ? .06 : .0022))); }, { passive: false });
  }
  function keys(e) { const s = 90 / lc.z, k = e.key; if (k === 'ArrowRight') lc.x += s; else if (k === 'ArrowLeft') lc.x -= s; else if (k === 'ArrowUp') lc.y -= s; else if (k === 'ArrowDown') lc.y += s; else if (k === '+' || k === '=') zoomBy(VW / 2, VH / 2, 1.5); else if (k === '-') zoomBy(VW / 2, VH / 2, 1 / 1.5); else return; e.preventDefault(); trip = null; bound(); }
  function tap(x, y) {
    let best = null; for (const b of placed) { const d = Math.max(Math.max(b.x - x, 0, x - b.x - b.w), Math.max(b.y - y, 0, y - b.y - b.h)); const c = d + (b.dot ? 2 : 0); if (d < 22 && (!best || c < best[0])) best = [c, b.p]; }
    if (best) place_(best[1]); else if (sheetOn) shut();
  }

  /* ---------- time ---------- */
  const heat = s => sweep != null ? (s.at <= sweep ? 1 : 0) : now == null ? 1 : Math.floor(now) === s.u.i ? 1 : s.era === eraAt(U[Math.floor(now)]) ? .75 : 0;
  function light() { for (const p of spots) { let m = 0, n = 0; p.face = p; if (road) { const q = road.Q.find(q => q.p.host === p); if (q) { m = 1; n = 3; p.face = q.p; } } else { const F = p.group.length > 1 ? new Set() : null; for (const s of p.all) { const h = heat(s); if (h) { n++; if (h > m) m = h; F && F.add(s.p); } } if (F && F.size) p.face = sel && F.has(sel) ? sel : p.group.find(q => F.has(q)); } if (sel && sel.host === p) { p.face = sel; m = 1; n = sel.S.length; } p.to = m; p.n = n; } need = true; }
  let fitT = 0;
  function setNow(v, fly) {
    hurry(); road = null; if (v == null) { now = null; } else { const u = U[Math.floor(clamp(v, 0, U.length - .01))]; now = clamp(v, 0, U.length - .01); clearTimeout(fitT); fitT = setTimeout(follow_, 280); }
    light(); caption(); strip(); if (v == null && fly) view_(false);
  }
  function follow_() { // bring the places of this time into view, but leave the map alone when they are already there
    if (!landOn || now == null || sel || road) return; const c = Math.floor(now), e = eraAt(U[c]), S = scenes.filter(s => s.era === e && !s.p.off && s.p.sure !== 'unknown'), N = S.filter(s => s.u.i === c), near = N.length ? S.filter(s => Math.abs(s.u.i - c) <= 2) : []; const T = near.length ? near : S; if (!T.length) return;
    const F = free(), P = (N.length ? N : T).map(s => s.p), inside = P.every(p => SX(p.x) > F.x0 + 14 && SX(p.x) < F.x1 - 14 && SY(p.y) > F.y0 + 30 && SY(p.y) < F.y1 - 24), xs = T.map(s => SX(s.p.x)), ys = T.map(s => SY(s.p.y)), wide = Math.max((Math.max(...xs) - Math.min(...xs)) / (F.x1 - F.x0), (Math.max(...ys) - Math.min(...ys)) / (F.y1 - F.y0)); if (inside && wide > .3) return; frameSpots(T.map(s => s.p), T.length > 12 ? .05 : 0);
  }
  function frameSpots(P, cut) { const f = (k) => { const a = P.map(p => p[k]).sort((x, y) => x - y), n = a.length; return [a[Math.floor((n - 1) * cut)], a[Math.ceil((n - 1) * (1 - cut))]]; }, [a, b] = f('lon'), [c, d] = f('lat'), m = Math.max(.35, (b - a) * .12), v = Math.max(.35, (d - c) * .14), to = fit([a - m, b + m, c - v, d + v * 1.3], best_((a + b) / 2, my((c + d) / 2))); go(to); mark(to.z < 60); }
  function caption() {
    const r = $('landr'), u = now == null ? null : U[Math.floor(now)]; $('landa').hidden = !u; $('landt').classList.toggle('on', !!u); let e, s;
    if (u) { e = ERAS[eraAt(u)][1]; const S = scenes.filter(q => q.u === u), lost = S.filter(q => q.p.sure === 'unknown'); s = u.title + (u.blank ? ': still being painted' : !L || S.length > lost.length ? '' : lost.length ? `. Nobody knows where ${lost[0].p.short} was` : none.some(q => q.u === u && q.why === 'vision') ? ', seen in a vision' : '. The text names no place'); } else if (road) { e = road.name; s = 'Drag to go back to the story.'; } else { e = 'The whole story'; s = failed ? 'The places are not here yet. Only the painted ground can be shown.' : 'Tap a place, or drag to move through time.'; }
    $('lande').textContent = e; $('lands').textContent = s; r.max = U.length * 10 - 1; if (u) r.value = Math.round(now * 10); r.setAttribute('aria-valuetext', u ? `${e}: ${u.title}` : e); $('landm').hidden = !u; if (u) $('landm').style.left = now / U.length * 100 + '%';
  }
  function strip() { // the whole canvas, squeezed into one line of colour
    const c = $('landb'), w = c.clientWidth, h = c.clientHeight; if (!w || !micro) return; const g = c.getContext('2d'), W2 = c.width = Math.round(w * VD), H2 = c.height = Math.round(h * VD), k = W2 / U.length, e = now == null ? -1 : eraAt(U[Math.floor(now)]); g.fillStyle = G2; g.fillRect(0, 0, W2, H2); g.imageSmoothingQuality = 'high';
    U.forEach((u, i) => { if (!u.blank) g.drawImage(micro, u.mx + 1, u.my + 1, u.C * 12 - 2, 48, i * k, 0, k + .5, H2); });
    ERAS.forEach(([p], i) => { const a = X.parts[p].first.i * k, z = i + 1 < ERAS.length ? X.parts[ERAS[i + 1][0]].first.i * k : W2; if (e >= 0 && e !== i) { g.fillStyle = 'rgba(26,33,29,.74)'; g.fillRect(a, 0, z - a, H2); } g.fillStyle = '#1a211d'; if (i) g.fillRect(a - VD * .75, 0, VD * 1.5, H2); });
  }

  /* ---------- small paintings ---------- */
  const thumbs = new Map(); let pulling = 0;
  const kAt = s => { if (s.k != null) return s.k; const u = s.u; if (!u.d) return clamp(Math.floor((s.t0 + s.t1) / 2 / u.s * u.N), 0, u.N - 1); let b = 0, k = 0; const m = Math.min(s.t1, s.t0 + 40); for (const q of u.d.shots) { const o = Math.min(m, q[1]) - Math.max(s.t0, q[0]); if (o > b + .5) { b = o; k = q[2]; } } return s.k = k; };
  async function artOf(s) { const u = s.u; await data(u); const k = kAt(s), h = u.d.h; if (h && h[2 * k + 1]) return bitmap(`h/${u.p}.webp`, h[2 * k], h[2 * k + 1]); throw 0; }
  function thumb_(s) { // a painting cut to the canvas's own shape, kept small
    const key = s.u.i + '.' + s.t0; let t = thumbs.get(key); if (!t) { thumbs.set(key, t = { s, at: 0, im: null, on: false }); } t.at = frame; return t;
  }
  function pull() {
    while (pulling < 4) { let b = null; for (const t of thumbs.values()) if (!t.on && frame - t.at < 20 && (!b || t.at > b.at)) b = t; if (!b) break; b.on = true; pulling++;
      artOf(b.s).then(im => { const c = document.createElement('canvas'), w = 200, h = Math.round(w / AR), ih = im.width / AR; c.width = w; c.height = h; const g = c.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(im, 0, (im.height - ih) * .3, im.width, ih, 0, 0, w, h); im.close(); b.im = c; b.f = 0; }, () => { b.miss = true; }).finally(() => { pulling--; need = true; }); }
    if (thumbs.size > 260) for (const [k, t] of thumbs) if (frame - t.at > 600 && (!t.on || t.im || t.miss)) thumbs.delete(k);
  }
  function putThumb(s, x, y, w, h, a) {
    const t = thumb_(s), u = s.u; lx.globalAlpha = a; if (!t.im || t.f < 1) { const r = rect(u, kAt(s)), q = t.miss ? source(u, 60) : [micro, u.mx, u.my, u.C * 12, 50], tw = q[3] / r.n, th = q[4] / ROWS; lx.drawImage(q[0], q[1] + r.c * tw, q[2] + r.r * th, tw, th, x, y, w, h); }
    if (t.im) { if (t.f < 1) { t.f = RM ? 1 : Math.min(1, t.f + .08); need = true; } lx.globalAlpha = a * t.f; lx.drawImage(t.im, x, y, w, h); } lx.globalAlpha = 1;
  }

  /* ---------- drawing ---------- */
  const smooth = (a, b, v) => { const t = clamp((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
  function paint_(t) {
    lx.setTransform(VD, 0, 0, VD, 0, 0); lx.globalAlpha = 1; lx.globalCompositeOperation = 'source-over'; lx.fillStyle = G0; lx.fillRect(0, 0, VW, VH); lx.imageSmoothingQuality = 'high'; const pile = (g, k) => { let first = true; for (const [n, f, a, b] of SHEETS) { const im = art[n + k], v = b ? smooth(a, b, lc.z) : 1, x = SX(f.x), y = SY(f.y); if (!im || !v || x > VW || y > VH || x + f.w * lc.z < 0 || y + f.h * lc.z < 0) continue; if (k === '' && !first) g.globalCompositeOperation = 'source-atop'; first = false; g.globalAlpha = v; g.drawImage(im, x, y, f.w * lc.z, f.h * lc.z); } g.globalAlpha = 1; };
    pile(lx, 0);
    if (!bloom) makeBloom(); const q = Math.min(VD, 1.5); if (!mask) { mask = document.createElement('canvas'); mask.width = Math.round(VW * q); mask.height = Math.round(VH * q); } const m = mask.getContext('2d'); m.setTransform(q, 0, 0, q, 0, 0); m.globalCompositeOperation = 'source-over'; m.clearRect(0, 0, VW, VH); let any = false;
    for (const p of spots) { if (p.a < .02 || p.off) continue; const x = SX(p.x), y = SY(p.y), r = (46 + 17 * Math.log2(1 + (p.n || p.was || 1)) + (p.face.area ? 34 : 0)) * clamp(Math.pow(lc.z / 40, .3), .8, 2.1) * (.75 + .25 * p.a); if (x < -r || y < -r || x > VW + r || y > VH + r) continue; m.globalAlpha = Math.min(1, p.a * 1.15); m.drawImage(bloom[p.seed], x - r * 1.25, y - r * 1.25, r * 2.5, r * 2.5); any = true; }
    if (any && art.wide) { m.globalAlpha = 1; m.globalCompositeOperation = 'source-in'; pile(m, ''); lx.drawImage(mask, 0, 0, VW, VH); }
    if (grain && lc.z * VD > 620) { lx.save(); lx.globalAlpha = .5 * smooth(620, 1500, lc.z * VD); lx.globalCompositeOperation = 'overlay'; const gx = SX(35) % 768, gy = SY(-37) % 768; lx.translate(gx, gy); lx.fillStyle = grain; lx.fillRect(-768, -768, VW + 1536, VH + 1536); lx.restore(); }
    track = []; if (!sel && sweep == null) for (const r of roads) if (road ? r === road : now != null && now >= r.P[0].u.i && now < r.P[r.P.length - 1].u.i + 1) way(r, road ? roadT : null);
    setOut();
  }
  function way(r, upto) { // a journey: one loaded brush, running dry
    const P = upto != null ? r.Q : r.Q.filter(q => q.at <= Math.floor(now) + 1).slice(-7), n = P.length; if (n < 2) return; const pt = []; let len = 0;
    for (let i = 0; i + 1 < n; i++) { const a = P[i].p, b = P[i + 1].p, dx = b.x - a.x, dy = b.y - a.y, bow = (i % 2 ? .13 : .09) * (dx < 0 ? 1 : -1), mx = (a.x + b.x) / 2 - dy * bow, my_ = (a.y + b.y) / 2 + dx * bow; for (let k = i ? 1 : 0; k <= 14; k++) { const v = k / 14, c = 1 - v; pt.push([SX(c * c * a.x + 2 * c * v * mx + v * v * b.x), SY(c * c * a.y + 2 * c * v * my_ + v * v * b.y)]); } }
    const m = upto != null ? Math.max(2, Math.ceil(pt.length * clamp(upto, 0, 1))) : pt.length, shaky = (track.push(...pt.filter((q, i) => i % 2 && i < m)), r.sure === 'disputed' || r.sure === 'unknown'); lx.lineCap = 'round'; lx.lineJoin = 'round'; const line = (o, w, s, a) => { lx.beginPath(); for (let i = 0; i < m; i++) lx.lineTo(pt[i][0] + o, pt[i][1] + o * .6); lx.lineWidth = w; lx.strokeStyle = s; lx.globalAlpha = a; lx.stroke(); };
    if (shaky) lx.setLineDash([2, 9]); line(0, shaky ? 7 : 6.5, '#1a211d', .5); line(0, shaky ? 4.2 : 3.4, INK, .95); if (!shaky) { line(1.7, 1, INK, .5); line(-1.9, .8, INK, .4); } lx.setLineDash([]); lx.globalAlpha = 1;
    for (let i = 7; i < m - 1; i += 14) { const [x, y] = pt[i], [u, v] = pt[i + 1], [x0, y0] = pt[Math.max(0, i - 7)], [x1, y1] = pt[Math.min(pt.length - 1, i + 7)]; if (Math.hypot(x1 - x0, y1 - y0) < 80) continue; const a = Math.atan2(v - y, u - x); lx.save(); lx.translate(x, y); lx.rotate(a); lx.fillStyle = INK; lx.strokeStyle = 'rgba(26,33,29,.6)'; lx.lineWidth = 2; lx.beginPath(); lx.moveTo(7, 0); lx.lineTo(-4, -4.6); lx.lineTo(-2, 0); lx.lineTo(-4, 4.6); lx.closePath(); lx.stroke(); lx.fill(); lx.restore(); }
  }
  const measureT = new Map(), wide_ = (t, f) => { const k = f + t; let w = measureT.get(k); if (w == null) { lx.font = f; if (document.fonts.status !== 'loaded') return lx.measureText(t).width; measureT.set(k, w = lx.measureText(t).width); } return w; };
  const DOUBT = { disputed: 'disputed', unknown: 'not known' };
  function setOut() { // paintings first, then names, each only where there is room
    const F = free(), took = [], hits = [], ok = (x, y, w, h, m = 3) => x >= F.x0 && y >= F.y0 && x + w <= F.x1 && y + h <= F.y1 && !took.some(b => x < b[2] + m && x + w > b[0] - m && y < b[3] + m && y + h > b[1] - m), take = (x, y, w, h) => took.push([x, y, x + w, y + h]);
    const A = [], cur = now == null ? -1 : Math.floor(now); for (const p of spots) { if (p.off) continue; const x = SX(p.x), y = SY(p.y); if (x < F.x0 - 10 || y < F.y0 - 10 || x > F.x1 + 10 || y > F.y1 + 10) continue; p.sx = x; p.sy = y; p.rank = (sel && p === sel.host ? 1e4 : 0) + (p.to >= 1 && (cur >= 0 || road) ? 500 : 0) + (p.to ? 100 : 0) - (p.face.area ? 60 : 0) + Math.min(99, p.n) + p.all.length * .01; A.push(p); } A.sort((a, b) => b.rank - a.rank);
    const small = Math.min(VW, VH) < 480, fs = small ? 15 : 16, dots = []; let tiles = big && !small ? 46 : 20;
    const names = (p, w, h) => { const x = p.sx, y = p.sy, b = p.block, C = p.face.area ? [[x - w / 2, y - h / 2], [x - w / 2, y + 2], [x - w / 2, y - h - 2]] : [[x + 9, y - h / 2], [x - w / 2, y + 7], [x - 9 - w, y - h / 2], [x - w / 2, y - 7 - h]]; if (b) { const bw = b[2] * b[4], bh = b[3] * b[5], m = b[0] + bw / 2 - w / 2; C.unshift([clamp(x - w / 2, Math.min(m, b[0]), Math.max(m, b[0] + bw - w)), p.face.area ? b[1] + bh + 1 : y + 7]); C.push([m, b[1] + bh + 2], [m, b[1] - h - 2]); } return C.find(([a, c]) => ok(a, c, w, h, p.face.area ? 11 : 3)); };
    for (const p of A) {
      p.block = p.lab = null; p.dot = false; const x = p.sx, y = p.sy, lit = p.to > 0, first = p.rank >= 100; if (!(sel && p === sel.host) && (took.some(b => x > b[0] - 5 && x < b[2] + 5 && y > b[1] - 5 && y < b[3] + 5) || dots.some(d => Math.hypot(d.sx - x, d.sy - y) < (first ? 9 : 13)))) continue; p.dot = true; dots.push(p);
      const who = p.face, major = p.all.length > 14 && lit && !who.area, f = who.area ? `italic 400 ${fs + 3}px "Gentium Book Plus",Georgia,serif` : major ? `400 ${fs + 6}px "Gentium Book Plus",Georgia,serif` : `700 ${fs}px "Alegreya Sans",sans-serif`, h = major ? fs + 9 : who.area ? fs + 7 : fs + 5, doubt = DOUBT[who.sure], f2 = `500 ${fs - 1}px "Alegreya Sans",sans-serif`, w1 = wide_(who.short, f), w = w1 + (doubt ? wide_(doubt, f2) + 6 : 0), room = () => { const c = names(p, w, h); if (c) p.lab = [c[0], c[1], w, h, f, f2, w1, doubt]; return c; };
      if (lit && sweep == null && tiles > 0 && !road && (!sel || p === sel.host)) { // scenes gather at their place as small paintings; more scenes, more of them
        const n = p.n, S = n >= 24 ? [[3, 3], [3, 2], [2, 2], [2, 1], [1, 1]] : n >= 10 ? [[3, 2], [2, 2], [2, 1], [1, 1]] : n >= 4 ? [[2, 2], [2, 1], [1, 1]] : n >= 2 ? [[2, 1], [1, 1]] : [[1, 1]], tw = (small ? 52 : 62) * (sel ? 1.2 : 1), th = tw / AR;
        search: for (const [cols, rows] of S) { if (cols * rows > tiles || VH < 480 && rows > 2 || lc.z < 40 && small && cols > 2) continue; const bw = cols * tw, bh = rows * th; for (const [bx, by] of [[x - bw / 2, y - 11 - bh], [x + 12, y - bh / 2], [x - 12 - bw, y - bh / 2], [x - bw / 2, y + 11], [x + 9, y - 9 - bh], [x - 9 - bw, y - 9 - bh]]) if (ok(bx, by, bw, bh, 5) && !track.some(q => q[0] > bx - 3 && q[0] < bx + bw + 3 && q[1] > by - 3 && q[1] < by + bh + 3)) { p.block = [bx, by, cols, rows, tw, th, pickScenes(p, cols * rows)]; take(bx, by, bw, bh); if (room()) { tiles -= cols * rows; break search; } took.pop(); p.block = null; } }
      }
      if (!p.lab && (lit || !who.area && p.all.length > 14)) room();
      if (p.lab) take(p.lab[0], p.lab[1], w, h); take(x - 5, y - 5, 10, 10);
    }
    lx.textBaseline = 'middle'; lx.lineJoin = 'round';
    for (const [t, lon, lat, a, b, same] of WATERS) { if (lc.z < a || lc.z > b || same && A.some(p => p.lab && same.test(p.face.name))) continue; const f = `italic 400 ${small ? 17 : 21}px "Gentium Book Plus",Georgia,serif`, w = wide_(t, f), x = SX(lon) - w / 2, y = SY(my(lat)) - 12; if (!ok(x, y, w, 24, 6)) continue; take(x, y, w, 24); lx.font = f; lx.fillStyle = '#cfe0d4'; lx.globalAlpha = .7; lx.fillText(t, x, y + 13); lx.globalAlpha = 1; }
    for (const p of A) { // marks
      if (!p.dot || p.face.area) continue; const x = p.sx, y = p.sy, lit = p.to > 0, r = lit ? p.lab ? 3 + Math.min(3, Math.log2(1 + p.n) * .55) : 2.2 : 1.6, unsure = DOUBT[p.face.sure]; lx.globalAlpha = lit ? p.lab ? 1 : .8 : .5; if (lit && p.lab) { lx.beginPath(); lx.arc(x, y, r + 2.4, 0, 7); lx.fillStyle = 'rgba(26,33,29,.55)'; lx.fill(); } lx.beginPath(); lx.arc(x, y, unsure ? r + .8 : r, 0, 7); if (unsure) { lx.strokeStyle = INK; lx.lineWidth = p.lab ? 1.7 : 1.2; lx.setLineDash(p.lab ? [2.6, 2.4] : []); lx.stroke(); lx.setLineDash([]); } else { lx.fillStyle = INK; lx.fill(); } if (sel && p === sel.host) { lx.beginPath(); lx.arc(x, y, r + 6, 0, 7); lx.strokeStyle = INK; lx.lineWidth = 2; lx.stroke(); } lx.globalAlpha = 1; hits.push({ p, x: x - 4, y: y - 4, w: 8, h: 8, dot: true });
    }
    for (const p of dots) { const b = p.block; if (b) { const w = b[2] * b[4], h = b[3] * b[5]; lx.fillStyle = 'rgba(26,33,29,.5)'; lx.fillRect(b[0] - 1, b[1] + 1, w + 3, h + 3); b[6].slice(0, b[2] * b[3]).forEach((s, i) => putThumb(s, b[0] + i % b[2] * b[4], b[1] + Math.floor(i / b[2]) * b[5], b[4] - .75, b[5] - .75, clamp(p.a * 3 - .6, 0, 1))); if (p.to < 1) { lx.fillStyle = 'rgba(26,33,29,.34)'; lx.fillRect(b[0], b[1], w, h); } hits.push({ p, x: b[0], y: b[1], w, h }); } }
    for (const p of dots) { const l = p.lab; if (!l) continue; const [x, y, w, h, f, f2, w1, d] = l; lx.globalAlpha = p.to > 0 ? 1 : .62; const put = (t, a, f_, s) => { lx.font = f_; lx.strokeStyle = 'rgba(22,28,24,.82)'; lx.lineWidth = 4; lx.strokeText(t, a, y + h / 2 + 1); lx.fillStyle = s; lx.fillText(t, a, y + h / 2 + 1); }; put(p.face.short, x, f, p.face.area ? '#e3ebdc' : INK); if (d) put(d, x + w1 + 6, f2, '#c9d2c3'); lx.globalAlpha = 1; hits.push({ p, x, y, w, h }); }
    placed = hits;
  }
  function pickScenes(p, n) { const e = now == null ? null : eraAt(U[Math.floor(now)]), cur = now == null ? -1 : Math.floor(now); let S = sel ? sel.S : e == null || road ? p.all : p.all.filter(s => s.era === e); if (cur >= 0 && !road) { const a = S.filter(s => s.u.i === cur); if (a.length >= n) S = a; else S = a.concat(S.filter(s => s.u.i !== cur)).slice(0, Math.max(n, a.length)); } if (S.length <= n) return S; const o = []; for (let i = 0; i < n; i++) o.push(S[Math.floor((i + .5) * S.length / n)]); return o; }

  /* ---------- running ---------- */
  function tick(t) {
    if (!landOn) return; raf = requestAnimationFrame(tick); if (dirty) { dirty = false; need = true; } if (trip) ride(t);
    else if (slide) { const dt = Math.min(40, t - slide.t); slide.t = t; lc.x -= slide.x * dt / lc.z; lc.y -= slide.y * dt / lc.z; const f = Math.pow(.9955, dt); slide.x *= f; slide.y *= f; if (Math.hypot(slide.x, slide.y) < .015) slide = null; bound(); }
    if (sweep != null) { const q = (t - sweep_.t0) / sweep_.ms; sweep = q * U.length; if (q >= 1.02) { sweep = null; box.classList.remove('sw'); caption(); } else if (q > 0) { const u = U[clamp(Math.floor(sweep), 0, U.length - 1)]; $('lande').textContent = ERAS[eraAt(u)][1]; $('landm').hidden = false; $('landm').style.left = clamp(q, 0, 1) * 100 + '%'; } light(); }
    if (road && roadT < 1) { roadT = RM ? 1 : Math.min(1, (t - road.t0) / (900 + road.Q.length * 130)); need = true; }
    for (const p of spots) if (p.a !== p.to) { if (p.n) p.was = p.n; p.a = RM || Math.abs(p.to - p.a) < .01 ? p.to : p.a + (p.to - p.a) * .13; need = true; }
    if (need) { need = false; paint_(t); } pull();
  }
  const sweep_ = { t0: 0, ms: 3600 }; function hurry() { if (sweep != null) { sweep = null; box.classList.remove('sw'); light(); caption(); } }
  function open() {
    glow(null); mode = 'canvas'; closeSheet(true); setHome(false); settle(); if (!box) build(); box.hidden = false; landOn = true; document.body.classList.add('land'); tab('land'); measure(); caption(); $('landj').hidden = !roads.length; cancelAnimationFrame(raf); raf = requestAnimationFrame(tick);
    if (!loading) { go(fit(WORLD), 0); mark(true); loading = load().then(() => { $('landj').hidden = !roads.length; caption(); need = true; if (failed) { toast('The places are not here yet. Only the painted ground can be shown.'); if (landOn) view_(false); return; } if (!opened && landOn) begin(); }); } else if (!failed) { light(); if (!opened) begin(); }
    lx.canvas.focus({ preventScroll: true });
  }
  function begin() { opened = true; light(); if (RM) { view_(false); return; } sweep = 0; sweep_.t0 = performance.now() + 250; box.classList.add('sw'); go(fit(WORLD), 0); setTimeout(() => { if (landOn && !trip && sweep != null) view_(false, 2600); }, 1500); }
  function close() { if (!landOn) return; hurry(); landOn = false; cancelAnimationFrame(raf); if (String(sheetOn).startsWith('land')) closeSheet(true); sel = null; box.hidden = true; document.body.classList.remove('land'); dirty = true; }
  function shut() { const was = sel || road; sel = null; road = null; closeSheet(true); tab('land'); light(); caption(); requestAnimationFrame(strip); need = true; if (was) lx.canvas.focus({ preventScroll: true }); }

  /* ---------- panels ---------- */
  function panel(name, title, low) { const b = openSheet('land' + name, title, low); tab('land'); requestAnimationFrame(strip); need = true; return b; }
  const NOPIN = 'Nobody knows where this was, so it has no mark on the map.';
  const SURE = { likely: 'Most likely here. The exact spot is not certain.', disputed: 'Disputed: serious scholars put this place in different spots. The map shows one of them.', unknown: NOPIN };
  const leaveTo = (s, how) => { const u = s.u, t = s.t0; close(); how(u, t); }, filmOk = () => typeof openMovie === 'function';
  const seen = typeof IntersectionObserver === 'function' ? new IntersectionObserver(E => { for (const e of E) if (e.isIntersecting) { seen.unobserve(e.target); fillPic(e.target); } }, { rootMargin: '200px' }) : null;
  function fillPic(c) { const s = c.scene; artOf(s).catch(() => null).then(im => { if (!c.isConnected) { im && im.close(); return; } c.width = 256; c.height = 144; const g = c.getContext('2d'); g.imageSmoothingQuality = 'high'; if (im) { g.drawImage(im, 0, 0, 256, 144); im.close(); } else { const u = s.u, r = rect(u, kAt(s)), q = source(u, 60), tw = q[3] / r.n, th = q[4] / ROWS; g.drawImage(q[0], q[1] + r.c * tw, q[2] + r.r * th, tw, th, 0, 0, 256, 144); } }); }
  function row(s, title, refs) {
    const d = el('div', 'ls'), b = el('button', 'lsb'), c = el('canvas'), x = el('span'); c.scene = s; seen ? seen.observe(c) : fillPic(c); x.append(el('b', '', title || s.u.title), el('small', 'rf', refs || s.ref)); if (s.why === 'setting') x.append(el('small', '', 'The place is carried on from this verse.')); b.append(c, x); b.onclick = () => leaveTo(s, (u, t) => enter(u, kAt(s), { t, play: true })); d.append(b);
    if (filmOk()) { const w = el('button', 't', 'Watch'); w.setAttribute('aria-label', `Watch the film from ${s.ref}`); w.onclick = () => leaveTo(s, (u, t) => openMovie(u, t)); d.append(w); } return d;
  }
  function place_(p, keepView) {
    hurry(); sel = p; road = null; light(); caption(); const b = panel('place', p.name, true); if (SURE[p.sure]) b.append(el('p', 'ldoubt', SURE[p.sure])); if (p.area) b.append(el('p', '', p.sure === 'unknown' ? 'A region, not a single spot.' : 'A region, not a single spot. Its name stands near the middle.')); if (p.note) b.append(el('p', '', p.note)); const R = [];
    for (const s of p.S) { const q = R[R.length - 1]; if (q && q.s.u === s.u && s.t0 - q.end < 25) { q.end = s.t1; if (!q.refs.includes(s.ref)) q.refs.push(s.ref); } else R.push({ s, end: s.t1, refs: [s.ref] }); }
    const E = new Set(R.map(r => r.s.era)); b.append(el('p', '', R.length === 1 ? 'One scene happens here.' : `${num(R.length)} scenes happen here` + (E.size > 1 ? `, in ${E.size} different times of the story.` : '.'))); const near = p.group.filter(q => q !== p); if (near.length) { const c = el('div', 'cs'); c.append(el('span', 'lat', 'At the same point:')); for (const q of near) { const x = el('button', 'ch', q.short + (q.area ? ', region' : '')); x.onclick = () => place_(q, true); c.append(x); } b.append(c); } let era = -1, to = null; const cur = now == null ? -1 : eraAt(U[Math.floor(now)]);
    for (const r of R) { if (r.s.era !== era) { era = r.s.era; const h = el('h3', '', ERAS[era][1]); b.append(h); if (era === cur) to = h; } b.append(row(r.s, null, r.refs.length > 1 ? `${r.refs[0]} and ${r.refs[r.refs.length - 1]}` : null)); }
    if (to && to.previousElementSibling.classList.contains('ls')) b.scrollTop = to.offsetTop - b.offsetTop - 8; if (p.off || p.sure === 'unknown') { need = true; return; }
    if (!keepView) requestAnimationFrame(() => { const f = free(), in_ = within(NEAR, p.x, p.y), z = clamp(lc.z, in_ ? 190 : 30, in_ ? 900 : best_(p.x, p.y)); go({ x: p.x - ((f.x0 + f.x1) / 2 - VW / 2) / z, y: p.y - ((f.y0 + f.y1) / 2 + Math.min(46, (f.y1 - f.y0) * .16) - VH / 2) / z, z }); mark(z < 60); });
  }
  function list() {
    hurry(); sel = null; road = null; light(); caption(); const b = panel('list', 'Places'); if (!L) { b.append(el('p', '', failed ? 'The places are not here yet. Close this and look around the painted ground, or go back to the canvas.' : 'The places are still loading.')); credits(b); return; }
    const q = el('input'); q.type = 'search'; q.className = 'lq'; q.placeholder = 'Find a place'; q.setAttribute('aria-label', 'Find a place'); const out = el('div'); b.append(el('p', '', `${num(all.length)} places where the story happens, from A to Z.`), q, out); const A = [...all].sort((a, c) => a.name.localeCompare(c.name));
    const fill = () => { const w = q.value.trim().toLowerCase(); out.textContent = ''; const H = A.filter(p => p.name.toLowerCase().includes(w)); for (const p of H) { const x = el('button', 'li'), f = p.S[0], l = p.S[p.S.length - 1]; x.append(el('b', '', p.name), el('small', '', `${p.S.length === 1 ? 'One scene' : num(p.S.length) + ' scenes'}, ${f.era === l.era ? ERAS[f.era][1] : `from ${ERAS[f.era][1]} to ${ERAS[l.era][1]}`}${p.area ? '. Region' : ''}${p.sure === 'disputed' ? '. Place disputed' : p.sure === 'unknown' ? '. Place not known, so not on the map' : ''}${p.off ? '. Beyond the edge of the map' : ''}`)); x.onclick = () => place_(p); out.append(x); } if (!H.length) out.append(el('p', 'nt', 'No place with that name in the story’s scenes.')); }; q.oninput = fill; fill();
    const v = none.filter(s => s.why === 'vision').length, n = none.length - v; if (n + v) b.append(el('h3', '', 'Not on the map'), el('p', 'nt', `${n ? `In ${num(n)} ${n === 1 ? 'scene' : 'scenes'} the text gives no place.` : ''}${v ? ` ${num(v)} more ${v === 1 ? 'is' : 'are'} seen in visions.` : ''} We do not guess one.`.trim())); credits(b);
  }
  function credits(b) { b.append(el('h3', '', 'About this map')); for (const t of ['The coasts, lakes and rivers are real shapes. The hills are painted from well-known ranges, not measured, and today’s reservoirs and canals are left out.', 'A dashed ring means that the place is disputed. Names in slanted letters are regions and waters. Places that nobody can find are in the list, but not on the map.', `Places: ${L ? L.source : 'OpenBible.info Bible Geocoding Data, CC BY 4.0'}. Some positions: © OpenStreetMap contributors. Shapes: Natural Earth, public domain. The paint is cut from our own AI-made paintings.`]) b.append(el('p', 'nt', t)); }
  function journeys() { hurry(); sel = null; road = null; light(); caption(); const b = panel('ways', 'Journeys', true); b.append(el('p', '', 'Each line joins only the places that the text names, in the order of the story. The real roads between them are not known.')); for (const r of roads) { const x = el('button', 'li'); x.append(el('b', '', r.name), el('small', '', `${r.P.length} stops, ${r.P[0].p.name} to ${r.P[r.P.length - 1].p.name}${DOUBT[r.sure] ? '. Route ' + DOUBT[r.sure] : r.sure === 'likely' ? '. Route likely' : ''}`)); x.onclick = () => journey(r); b.append(x); } }
  function journey(r) {
    sel = null; road = r; r.t0 = performance.now() + 500; roadT = 0; now = null; caption(); light(); const b = panel('way', r.name, true); if (DOUBT[r.sure]) b.append(el('p', 'ldoubt', r.sure === 'disputed' ? 'Disputed: scholars draw this route in different ways. The dotted line shows one of them.' : 'Nobody knows this route. The dotted line is only a suggestion.')); if (r.note) b.append(el('p', '', r.note));
    const lost = r.P.length - r.Q.length; if (lost) b.append(el('p', '', `${lost === 1 ? 'One stop has' : lost + ' stops have'} no mark on the map, because nobody knows where ${lost === 1 ? 'it was' : 'they were'}.`));
    r.P.forEach((q, i) => { const s = { u: q.u, t0: q.t0, t1: Math.min(q.u.s, q.t0 + 20), ref: q.ref, why: 'named' }; b.append(row(s, `${i + 1}. ${q.p.short}`)); }); const all = el('button', 'q', 'All journeys'); all.onclick = journeys; all.style.marginTop = '14px'; b.append(all); requestAnimationFrame(() => frameSpots(r.Q.map(q => q.p), 0));
  }

  /* ---------- the rest of the app ---------- */
  const own = () => landOn && String(sheetOn).startsWith('land');
  $('nav').addEventListener('click', e => { const m = e.target.dataset.m; if (landOn && m && m !== 'land') close(); }, true);
  document.addEventListener('click', e => { if (own() && e.target.closest('#sx')) { e.stopPropagation(); sheetOn === 'landway' ? (road = null, journeys()) : shut(); } }, true);
  addEventListener('keydown', e => { if (!landOn) return; if (e.key === 'Escape') { e.stopImmediatePropagation(); if (own()) shut(); else { close(); tab('canvas'); overview(); setHome(true); homeText(); } } }, true);
  addEventListener('resize', () => { if (landOn) requestAnimationFrame(() => { measure(); bound(); }); });
  PANELS.land = () => { if (landOn) { if (own()) shut(); return; } open(); };
  return { open, close, setNow, view: view_, list, journeys, journey: n => journey(roads.find(r => r.id === n)), place: n => place_(all.find(p => p.name === n || p.id === n)), get cam() { return lc; }, get spots() { return spots; }, get placed() { return placed; }, get still() { return sweep == null && !trip && !pulling && spots.every(p => p.a === p.to); }, get labels() { return spots.filter(p => p.lab && p.dot && placed.some(b => b.p === p && !b.dot)).map(p => [p.face.name, ...p.lab.slice(0, 4)]); } };
})();
