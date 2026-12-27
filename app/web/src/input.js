'use strict';
/* ---------- touch, mouse, keys ---------- */
const pts = new Map(); let g0 = null;
function skipIntro() { if (mode === 'intro') { if (!fly) { $('first').classList.add('go'); prev = focus; focus = null; flyTo(whole_(), 1600, () => { mode = 'canvas'; $('first').hidden = true; $('nav').hidden = false; setHome(true); }); return true; } fly && (fly.ms = Math.min(fly.ms, performance.now() - fly.t0 + 500)); return true; } return false; }
/* Fingers. pts: where each finger is. g0: what the hand is doing since the first finger came down. Whenever a finger is added or lifted, the measuring starts again from there, so the canvas never jumps. */
let tapped = null; 
function down(e) {
  if (skipIntro()) return; wake(); try { e.currentTarget.setPointerCapture(e.pointerId); } catch { } const first = !pts.size, x = e.clientX, y = e.clientY; pts.set(e.pointerId, { x, y });
  if (first) { g0 = { x, y, t: performance.now(), moved: false, caught: !!vel, d: 0, S: [[e.timeStamp, x, y]] }; if (mode !== 'walk') fly = null; vel = null; swipeEnd(); } else { g0 = fresh(); clearTimeout(down.h); if (swipe && !swipe.on) swipeBack(0); }
  if (scene) { g0.drag = drag; if (first) { clearTimeout(down.h); down.h = setTimeout(() => { if (g0 && !g0.moved) { g0.held = true; hold(true); } }, 220); } }
}
const two = () => { const [a, b] = pts.values(); return { d: Math.max(24, Math.hypot(a.x - b.x, a.y - b.y)), m: [(a.x + b.x) / 2, (a.y + b.y) / 2] }; }, fresh = () => { const q = pts.size > 1 ? two() : { d: 0 }; return { ...g0, moved: true, two: true, S: [], ...q, d0: q.d }; }; // the two fingers that came first; measuring from here
function move(e) {
  const p = pts.get(e.pointerId); if (!p || !g0) return; const ox = p.x, oy = p.y; p.x = e.clientX; p.y = e.clientY; if (!g0.moved && Math.hypot(p.x - g0.x, p.y - g0.y) > 8) { g0.moved = true; g0.side = Math.abs(p.x - g0.x) > Math.abs(p.y - g0.y); }
  if (pts.size > 1) {
    const { d, m } = two();
    if (mode === 'walk') { if (d / g0.d0 < .94 && !scene) { swipe = null; leave(); fly = null; dirty = true; } else if (scene && d / g0.d0 < .85) leaveScene(); } else if (mode === 'canvas') { if (homeOn && Math.abs(d / g0.d0 - 1) > .04) setHome(false); cam.x -= (m[0] - g0.m[0]) / cam.z; cam.y -= (m[1] - g0.m[1]) / cam.z; zoomAt(m[0], m[1], d / g0.d); }
    g0.d = d; g0.m = m; return;
  }
  if (scene) { if (g0.moved) drag = clamp(g0.drag + (p.x - g0.x) * 1.4, -W * 2, W * 2); return; } if (!g0.moved) return;
  const t = e.timeStamp, S = g0.S; S.push([t, p.x, p.y]); while (S.length > 2 && t - S[0][0] > 90) S.shift();
  if (mode === 'walk') { if (!g0.two && g0.side) swipeMove(p.x - ox); return; }
  if (mode === 'canvas') { cam.x -= (p.x - ox) / cam.z; cam.y -= (p.y - oy) / cam.z; keep(); dirty = true; wake(); }
}
function speed(g, t) { const S = g.S, a = S[0], b = S[S.length - 1]; return S.length < 2 || t - b[0] > 60 || b[0] - a[0] < 4 ? { x: 0, y: 0 } : { x: (b[1] - a[1]) / (b[0] - a[0]), y: (b[2] - a[2]) / (b[0] - a[0]) }; } // pixels in a millisecond, over the last tenth of a second
function up(e) {
  if (!pts.delete(e.pointerId) || !g0) return; wake(); clearTimeout(down.h); if (pts.size) { g0 = fresh(); return; } const g = g0, now = performance.now(), v = speed(g, e.timeStamp); g0 = null; if (holding) { hold(false); return; } const dx = e.clientX - g.x;
  if (scene) { if (!g.moved && !g.held && !again(e)) playing ? stop() : start(); return; }
  if (mode === 'walk') { if (swipe && !swipe.on) swipeDone(v.x, dx); else if (g.moved) { if (!g.two && g.side && Math.abs(dx) > 45) step(dx < 0 ? 1 : -1); } else if (!again(e) && !pos.u.blank) playing ? stop() : start(); return; }
  if (g.moved) { const s = Math.hypot(v.x, v.y), o = whole_(); if (cam.z < o.z * .98) flyTo(o, 380); else if (s > .12 && !RM) { const f = Math.min(1, 6 / s); vel = { x: v.x * f, y: v.y * f, t: now }; } return; }
  if (g.caught) return; // a touch that only stops the canvas
  const twice = again(e); if (twice && twice.r) { const z = (big ? Math.min(640, W * .5) : W * .86) / twice.r.w; tapped = null; flyTo(near(twice.r, z)); return; }
  if (homeOn) { setHome(false); }
  const h = hit(wx(e.clientX), wy(e.clientY)); if (!h) { if (sheetOn) closeSheet(); return; } let { u, k } = h;
  if (hl && !hl.off && sheetOn) { let best = null; for (const [i, L] of hl.by) for (const q of L) { const r = rect(U[i], q), d = Math.hypot(r.x + r.w / 2 - wx(e.clientX), r.y + r.h / 2 - wy(e.clientY)); if (!best || d < best[0]) best = [d, U[i], q]; } if (best && best[0] * cam.z < 40) { u = best[1]; k = best[2]; } }
  const r = rect(u, k), tw = r.w * cam.z, want = big ? 230 : W * .36; tapped = { t: now, x: e.clientX, y: e.clientY, r: null }; if (tw < want * .6) { tapped.r = r; flyTo(near(r, want / r.w)); } else enter(u, k, { keep: sheetOn === 'person' && !!hl });
}
// a second tap soon after the first, in the same place: closer to the same painting. After a tap that opened a painting it does nothing, so a quick hand does not start the voice.
function again(e) { const a = tapped; return a && performance.now() - a.t < 380 && Math.hypot(e.clientX - a.x, e.clientY - a.y) < 40 ? a : null; }
function near(r, z) { const ey = sheetOn && !big ? H * .25 : 0, ex = sheetOn && big ? 220 : 0; return { x: r.x + r.w / 2 + ex / z, y: r.y + r.h / 2 + ey / z, z }; }
function cancel(e) { if (!pts.delete(e.pointerId)) return; clearTimeout(down.h); if (holding) hold(false); if (swipe && !swipe.on) swipeBack(0); g0 = pts.size && g0 ? fresh() : null; }

/* ---------- from painting to painting: the finger takes this one away and brings the next. Let go early and it springs back ---------- */
let swipe = null; // {x: how far, a: this painting, b: the next, dir, ca, cb: the camera each hangs in, near: they are neighbours on the canvas, run: moving by itself, on: the step is made, land: the camera at the end}
function ahead(dir) { // what step(dir) will show, or null
  const u = pos.u; if (!u || !u.d || scene) return null; if (u.blank) { const k = pos.k + dir; if (k >= 0 && k < u.N) return { u, k }; const n = U[u.i + dir]; return n ? { u: n, k: dir > 0 ? 0 : n.N - 1 } : null; }
  const S = u.d.shots; let s = pos.shot; if (!S[s]) return null; const k0 = S[s][2]; do s += dir; while (S[s] && (S[s][2] === k0 || (walkWith && !walkWith.set.has(u.g + S[s][2])))); if (S[s]) return { u, k: S[s][2] };
  const n = nextUnit(u, dir); return n ? { u: n, k: walkWith ? walkWith.first(n, dir) : dir > 0 ? 0 : n.N - 1 } : null;
}
function swipeMove(dx) {
  if (RM || !focus || !pos.u || (fly && !swipe)) return; if (!swipe) { prev = null; focus.f = 1; swipe = { x: 0, a: focus, home: frameFor(focus.u, focus.k), dir: 0 }; }
  const s = swipe; if (s.on) return; s.run = null; s.x += dx; swipeSet();
}
function swipeSet() {
  const s = swipe, dir = s.x < 0 ? 1 : -1, wide_ = rect(s.a.u, s.a.k).w * s.home.z; if (dir !== s.dir && !s.on) { s.dir = dir; const n = ahead(dir); s.b = n && { ...n, f: 1, drift: 0 }; if (n && !n.u.blank) { if (n.u.d) hiOf(n.u, n.k); else data(n.u).then(() => { dirty = true; wake(); }, () => { }); }
    s.near = !!n && n.u === s.a.u && n.k === s.a.k + dir && rowOf(n.u, n.k) === rowOf(n.u, s.a.k); s.far = wide_ + (s.near ? 0 : 14); s.fb = n && frameFor(n.u, n.k); }
  const x = s.b ? s.x : s.x * .28, q = clamp(Math.abs(x) / s.far, 0, 1); s.ca = { x: s.home.x - x / s.home.z, y: s.home.y, z: s.home.z }; cam.x = s.ca.x; cam.y = s.ca.y; cam.z = s.ca.z;
  if (s.b) { s.cb = s.near ? s.ca : { x: s.fb.x - (x + s.dir * s.far) / s.fb.z, y: s.fb.y, z: s.fb.z }; s.a.f = clamp((1 - q) * 3, 0, 1); s.b.f = clamp(q * 3, 0, 1); veil = s.near ? 0 : clamp(q * 1.6, 0, 1); } dirty = true; wake();
}
const spring = (s, to, v) => { s.run = { t: performance.now(), x: s.x, to, v }; wake(); };
function swipeBack(v) { if (swipe) spring(swipe, 0, v); }
const swipeGo = v => { const s = swipe, n = ahead(s.dir); if (!n || !s.b || n.u !== s.b.u || n.k !== s.b.k) return swipeBack(v); s.on = true; s.since = performance.now(); spring(s, -s.dir * s.far, v); step(s.dir); };
function swipeDone(v, dx) { // v: pixels in a millisecond; dx: how far the finger went
  const s = swipe; if (dx * s.x < 0 && (Math.abs(dx) > 45 || v * dx > 0 && Math.abs(v) > .3)) { spring(s, Math.sign(dx) * s.far, v); s.run.then = dx < 0 ? 1 : -1; return; } // the last swipe was still on its way: finish it and go one further
  const d = -s.dir, far = (Math.abs(s.x) > s.far * .28 || s.rest && dx * d > 45) && v * d > -.15, quick = v * d > .3 && Math.abs(s.x) > 12; if (!s.b) { if (Math.abs(s.x) > 60 || quick) step(s.dir); swipeBack(v); return; } if (far || quick) swipeGo(v); else swipeBack(v);
}
function swiped(to) { // flyTo asks here: the painting that a swipe brought needs no flight
  const s = swipe; if (!s) return false; if (s.on && focus && focus.u === s.b.u && focus.k === s.b.k) { s.land = to; focus.f = 1; prev = null; return true; } swipe = null; if (s.a !== focus) s.a.f = 1; return false;
}
function swipeLand() { const s = swipe; swipe = null; if (s.land) { Object.assign(cam, s.land); focus.f = 1; } prev = null; dirty = true; }
function swipeEnd() { const s = swipe; if (!s) return; if (!s.on) s.run = null; else if (s.land) { const rest = s.x - s.run.to; swipeLand(); if (Math.abs(rest) > 1) { swipeMove(rest); if (swipe) swipe.rest = true; } } } // a new finger takes over what still moves
function stepSwipe(now) {
  const s = swipe; if (!s) return; if (mode !== 'walk' || scene) { swipe = null; return; } const r = s.run; if (!r) return;
  const t = Math.max(0, now - r.t), w = .019, A = r.x - r.to, B = r.v + w * A, x = (A + B * t) * Math.exp(-w * t); s.x = r.to + (s.on && x * r.to > 0 ? 0 : x); swipeSet(); if (r.then && s.dir === r.then) return swipeGo((B - w * (A + B * t)) * Math.exp(-w * t)); // a spring that does not swing past its end
  if (Math.abs(x) > .6 && t < 900) return; if (!s.on) { swipe = null; s.a.f = 1; cam.x = s.home.x; cam.y = s.home.y; dirty = true; } else if (s.land) swipeLand(); else if (now - s.since > 2500) { s.on = false; spring(s, 0, 0); }
}
for (const t of [cv, $('sc')]) { t.addEventListener('pointerdown', down); t.addEventListener('pointermove', move); t.addEventListener('pointerup', up); t.addEventListener('pointercancel', cancel); t.addEventListener('contextmenu', e => e.preventDefault()); }
cv.addEventListener('wheel', e => { e.preventDefault(); if (skipIntro()) return; if (mode === 'walk') { if (e.deltaY > 0) leave(); else return; } if (homeOn) setHome(false); fly = vel = null; zoomAt(e.clientX, e.clientY, Math.exp(-e.deltaY * (e.ctrlKey ? .012 : e.deltaMode ? .06 : .0022))); }, { passive: false });
addEventListener('keydown', e => { if (e.target.tagName === 'INPUT' || e.target.tagName === 'SELECT') { if (e.key === 'Escape') e.target.blur(); return; } const k = e.key; if (k === 'Escape') { if (!$('pair').hidden) $('pair').hidden = true; else if (sheetOn) closeSheet(); else if (mode === 'walk') $('bk').click(); else overview(); } else if (!$('pair').hidden) { if (k === 'ArrowRight') openPair(pairI + 1); if (k === 'ArrowLeft') openPair(pairI - 1); } else if (mode === 'walk') { if (k === 'ArrowRight') step(1); else if (k === 'ArrowLeft') step(-1); else if (k === ' ' && e.target.tagName !== 'BUTTON') { e.preventDefault(); playing ? stop() : start(); } } else if (e.target === cv || e.target === document.body) { const s = 90 / cam.z; if (k === 'ArrowRight') cam.x += s; else if (k === 'ArrowLeft') cam.x -= s; else if (k === 'ArrowUp') cam.y -= s; else if (k === 'ArrowDown') cam.y += s; else if (k === '+' || k === '=') zoomAt(W / 2, H / 2, 1.5); else if (k === '-') zoomAt(W / 2, H / 2, 1 / 1.5); else if (k === 'Enter') { const h = hit(cam.x, cam.y); if (h) enter(h.u, h.k); } else return; setHome(false); keep(); dirty = true; } });
$('bk').onclick = () => { if (scene) return leaveScene(); const b = backTo; backTo = null; leave(); glow(null); if (b) b.go(); else overview(); };
$('wp').onclick = () => step(-1); $('wn').onclick = () => step(1); $('wg').onclick = () => playing ? stop() : start(); $('wx').onclick = () => setLift(!lift); $('wc').onclick = minutes; $('sx').onclick = () => { const wide = sheetOn; closeSheet(); overview(); }; $('px').onclick = () => { $('pair').hidden = true; if (mode === 'walk') return; echoes(); }; $('pp').onclick = () => openPair(pairI - 1); $('pn').onclick = () => openPair(pairI + 1);
$('hi').onclick = scenes; $('hb').onclick = () => enter(U[0], 0, { play: true, t: 0 }); $('hc').onclick = () => { const u = U[here.i]; enter(u, here.k, { play: true, t: here.t }); };
$('nav').onclick = e => { const m = e.target.dataset.m; if (!m) return; if (mode === 'intro') skipIntro(); if (arcs && m !== 'echoes') arcs.off = true; tab(m); if (m === 'canvas') { closeSheet(); glow(null); overview(); setHome(true); homeText(); } else PANELS[m](); };
document.addEventListener('visibilitychange', () => { if (document.hidden && playing && scene) stop(); });
function homeText() { $('hs').textContent = `${num(19989)} paintings in story order, Genesis to Revelation. Pinch in anywhere, or tap.`; const u = here && U[here.i]; $('hc').hidden = !u; if (u) { $('hc').textContent = 'Go on: ' + u.title; } }
