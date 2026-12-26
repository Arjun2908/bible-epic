'use strict';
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
  if (dirty && !landOn) { dirty = false; draw(now); if (wish.size) feed(); } else if (wish.size && frame % 6 === 0) { feed(); }
}
setInterval(() => { if (document.hidden && mode === 'walk' && !scene && playing && pos.u && pos.u.d) follow(); }, 1000); // with the screen locked nothing is drawn, but the voice goes on to the next episode
async function boot() {
  size(); makeWeave(); const bar = $('lb'), prog = f => bar.style.width = f * 100 + '%';
  try {
    const [ix, mb] = await Promise.all([fetch('index.json').then(r => { if (!r.ok) throw 0; return r.json(); }), fetch('micro.webp').then(async r => { if (!r.ok) throw 0; const n = 441000, rd = r.body.getReader(), a = []; let g = 0; for (; ;) { const { done, value } = await rd.read(); if (done) break; a.push(value); g += value.length; prog(Math.min(1, g / n) * .8); } return createImageBitmap(new Blob(a, { type: 'image/webp' })); })]); X = ix; micro = mb;
  } catch { $('lt').textContent = 'The canvas could not be loaded. Check the connection and open this again.'; return; }
  let g = 0; X.parts.forEach((p, pi) => { p.units = p.u.map((a, j) => { const u = { i: U.length, id: a[0], p: pi, j, title: a[1], ref: a[2], N: a[3], s: a[4], blank: a[4] < 0, dat: [a[5], a[6]], mid: [a[7], a[8]], full: [a[9], a[10]], mx: a[11], my: a[12], g, C: Math.ceil(a[3] / ROWS) }; g += u.N; U.push(u); return u; }); p.first = p.units[0]; });
  X.people.forEach(p => { let s = 0; p.t = p.t.map(d => s += d); }); if (here && (!U[here.i] || here.k >= U[here.i].N)) here = null;
  layout(); Object.assign(cam, whole_()); prog(.9); homeText(); try { await Promise.race([Promise.all([data(U[0]), document.fonts.ready]), new Promise(r => setTimeout(r, 6000))]); } catch { } prog(1);
  const land = () => { mode = 'canvas'; $('first').hidden = true; $('nav').hidden = false; setHome(true); };
  if (RM || !U[0].d) { land(); } else { const sl = X.scenes[0], sa5 = sl.arts[5]; const im = await Promise.race([bitmap('s/light.webp', sa5[0], sa5[1]).catch(() => null), new Promise(r => setTimeout(r, 7000))]); mode = 'intro'; focus = { u: U[0], k: 5, f: 1, drift: 0, im }; const r = rect(U[0], 5), fh = r.w * 9 / 16, z = Math.max(W / r.w, H / fh) * 1.01; Object.assign(cam, { x: r.x + r.w / 2, y: r.y - (fh - r.h) * .22 + fh / 2, z }); if (!im) hiOf(U[0], 5); for (let i = 0; i < 6; i++) midOf(U[i]); fullOf(U[0]); feed(); dirty = true; $('first').hidden = false; setTimeout(() => { if (mode !== 'intro' || fly) return; prev = focus; focus = null; $('first').classList.add('go'); flyTo(whole_(), 6400, land); }, 3600); }
  tell('ready'); $('load').style.opacity = 0; setTimeout(() => $('load').hidden = true, 600); requestAnimationFrame(loop);
}
boot();
