'use strict';
/* ---------- running ---------- */
const PIXELS = 4.2e6; // a phone's canvas stays under this many pixels: every iPhone keeps its full sharpness, and larger screens lose a little
function size() {
  const w = innerWidth, h = innerHeight; if (w === W && h === H) return; W = w; H = h; big = w >= 860 || (w > h && h <= 520); D = Math.min(devicePixelRatio || 1, big ? 2 : 3); if (!big || PHONE) D = Math.min(D, Math.sqrt(PIXELS / (w * h))); safe_ = null; morph = swipe = null; veil = 0; cv.width = Math.round(W * D); cv.height = Math.round(H * D); if (!U.length) return; layout(); fly = vel = null;
  if (mode === 'walk' && focus) { const f = frameFor(focus.u, focus.k); Object.assign(cam, f); document.documentElement.style.setProperty('--wt', Math.round(f.bottom - 26) + 'px'); } else Object.assign(cam, whole_()); dirty = true; wake();
}
addEventListener('resize', size);
/* The loop runs only while something moves. Half a second after the last change it sleeps, and a touch, a key, a flight, a picture that arrives or the voice wakes it. */
let awake = false, calm = 0, then = 0;
function wake() { calm = 0; if (!awake && U.length) { awake = true; then = performance.now(); requestAnimationFrame(loop); } }
for (const n of ['pointerdown', 'pointerup', 'click', 'keydown', 'wheel', 'scroll', 'input', 'focusin', 'visibilitychange', 'pageshow']) addEventListener(n, wake, { capture: true, passive: true });
on('place', wake); on('playing', wake);
const toward = (v, to, by) => v < to ? Math.min(to, v + by) : Math.max(to, v - by);
function loop(now) {
  frame++; const n = clamp((now - then) / 16.7, 0, 4); then = now; stepMorph(now); stepCam(now); stepSwipe(now); let busy_ = !!(fly || vel || morph || swipe && swipe.run); // n: how many sixtieths of a second have passed
  if (mode === 'walk' && scene) { tickScene(); requestAnimationFrame(loop); return; }
  if (mode === 'walk' && playing && pos.u && pos.u.d) { follow(); busy_ = true; if (focus && Math.abs((focus.drift || 0) - drawnDrift) * .06 * W * D > .2) dirty = true; } // the painting drifts slowly: draw when it has moved a fifth of a pixel
  if (focus && focus.f < 1 && !swipe) { focus.f = Math.min(1, focus.f + (RM ? 1 : .045 * n)); dirty = busy_ = true; } if (prev) { prev.f -= RM ? 1 : .06 * n; dirty = busy_ = true; if (prev.f <= 0) { prev.im && prev.im.close(); prev = null; } }
  if (veil && !swipe) { veil = Math.max(0, veil - .05 * n); dirty = busy_ = true; }
  if (hl) { const to = hl.off ? 0 : 1; if (hlA !== to) { hlA = RM ? to : toward(hlA, to, (to ? .06 : .09) * n); dirty = busy_ = true; } if (hl.off && hlA <= 0) hl = null; }
  if (arcs) { const a = arcs.a, t = arcs.t; if (arcs.off) { arcs.a -= RM ? 1 : .1 * n; if (arcs.a <= 0) arcs = null; } else { arcs.a = RM ? 1 : Math.min(1, a + .06 * n); arcs.t = Math.min(1.4, t + (RM ? 2 : .008 * n)); } if (!arcs || arcs.a !== a || arcs.t !== t) dirty = busy_ = true; }
  if (landOn && !loop.land) { forget('f'); dropPage(); } loop.land = landOn; // the land needs the memory more
  if (dirty && !landOn) { dirty = false; draw(now); } if (mode === 'walk') around(); else roundFor = -1; if (wish.size) feed();
  if (busy_ || dirty || playing || pts.size || landOn || mode === 'movie' || mode === 'intro') calm = 0; if (++calm === 12 && mode === 'canvas') pageMap(true); if (calm < 30) requestAnimationFrame(loop); else awake = false;
}
setInterval(() => { if (document.hidden && mode === 'walk' && !scene && playing && pos.u && pos.u.d) follow(); else if (dirty && !document.hidden) wake(); }, 1000); // with the screen locked nothing is drawn, but the voice goes on to the next episode
async function boot() {
  size(); makeWeave(); const bar = $('lb'), prog = f => bar.style.width = f * 100 + '%';
  try {
    const [ix, mb] = await Promise.all([fetch('index.json').then(r => { if (!r.ok) throw 0; return r.json(); }), fetch('micro.webp').then(async r => { if (!r.ok) throw 0; const n = 441000, rd = r.body.getReader(), a = []; let g = 0; for (; ;) { const { done, value } = await rd.read(); if (done) break; a.push(value); g += value.length; prog(Math.min(1, g / n) * .8); } return createImageBitmap(new Blob(a, { type: 'image/webp' })); })]); X = ix; micro = mb;
  } catch { $('lt').textContent = 'The canvas could not be loaded. Check the connection and open this again.'; return; }
  let g = 0; X.parts.forEach((p, pi) => { p.units = p.u.map((a, j) => { const u = { i: U.length, id: a[0], p: pi, j, title: a[1], ref: a[2], N: a[3], s: a[4], blank: a[4] < 0, dat: [a[5], a[6]], mid: [a[7], a[8]], full: [a[9], a[10]], mx: a[11], my: a[12], F: [], l0: true, g, C: Math.ceil(a[3] / ROWS) }; g += u.N; U.push(u); return u; }); p.first = p.units[0]; });
  X.people.forEach(p => { let s = 0; p.t = p.t.map(d => s += d); }); if (here && (!U[here.i] || here.k >= U[here.i].N)) here = null;
  layout(); Object.assign(cam, whole_()); prog(.9); homeText(); try { await Promise.race([Promise.all([data(U[0]), document.fonts.ready]), new Promise(r => setTimeout(r, 6000))]); } catch { } prog(1);
  const land = () => { mode = 'canvas'; $('first').hidden = true; $('nav').hidden = false; setHome(true); };
  if (RM || !U[0].d) { land(); } else { const sl = X.scenes[0], sa5 = sl.arts[5]; const im = await Promise.race([bitmap('s/light.webp', sa5[0], sa5[1]).catch(() => null), new Promise(r => setTimeout(r, 7000))]); mode = 'intro'; focus = { u: U[0], k: 5, f: 1, drift: 0, im }; const r = rect(U[0], 5), fh = r.w * 9 / 16, z = Math.max(W / r.w, H / fh) * 1.01; Object.assign(cam, { x: r.x + r.w / 2, y: r.y - (fh - r.h) * .22 + fh / 2, z }); if (!im) hiOf(U[0], 5); for (let i = 0; i < 6; i++) midOf(U[i]); fullOf(U[0], 0, 0, 1, 1, 0); feed(); dirty = true; $('first').hidden = false; setTimeout(() => { if (mode !== 'intro' || fly) return; prev = focus; focus = null; $('first').classList.add('go'); flyTo(whole_(), 6400, land); }, 3600); }
  tell('ready'); $('load').style.opacity = 0; $('load').style.pointerEvents = 'none'; setTimeout(() => $('load').hidden = true, 600); wake();
}
boot();
