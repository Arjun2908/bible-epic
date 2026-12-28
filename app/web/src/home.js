'use strict';
/* Home: every part of the Bible is a cover that fills the screen. Swipe from one to the next, or draw a finger along the ribbon.
   When a cover has come to rest its painting begins to move: that is the film, silent, for the length of that one painting. */
const Home = (() => {
  const box = $('covers'); let i = 0, at = 0, W = 0, vel = null, open_ = false, sprite = null, alive = null, aliveT = 0, fresh = true; const kept = new Map();
  const cover = u => UI.units[u.id];
  function node(j) {
    let n = kept.get(j); if (n) return n; const u = U[j], c = cover(u); n = el('div', 'cov'); const inn = el('div', 'in'); n.append(inn); n.inn = inn; n.style.background = `rgb(${c.c.join()})`;
    if (sprite) { const q = cell(j), cv = el('canvas'); cv.width = q[3]; cv.height = q[4]; cv.getContext('2d').drawImage(q[0], q[1], q[2], q[3], q[4], 0, 0, q[3], q[4]); inn.append(cv); }
    const im = new Image(); im.alt = ''; im.decoding = 'async'; im.onload = () => im.classList.add('on'); dress(im, `art/c/${u.id}.webp`, u, c.k); inn.append(im); n.im = im; box.append(n); kept.set(j, n); return n;
  }
  function draw() {
    W = innerWidth; const a = Math.floor(at), need = new Set([a, a + 1].filter(j => j >= 0 && j < U.length && Math.abs(j - at) < 1));
    for (const j of need) { const o = j - at, n = node(j); dress(n.im, `art/c/${U[j].id}.webp`, U[j], cover(U[j]).k); n.hidden = false; n.style.zIndex = o > 0 ? 2 : 1; n.style.transform = `translate3d(${o * 100}%,0,0)`; n.inn.style.transform = `translate3d(${-o * 58}%,0,0)`; }
    for (const [j, n] of kept) if (!need.has(j)) { n.hidden = true; if (Math.abs(j - at) > 3) { n.remove(); kept.delete(j); } }
  }
  function name(anim) {
    const u = U[i], h = $('ht'), L = u.title.length, w = Math.max(...u.title.split(/\s+/).map(x => x.length)); h.textContent = u.title; h.style.fontSize = `calc(clamp(34px,min(15.6vw,8.4vh),84px)*${Math.min(1, L < 18 ? 1 : L < 27 ? .84 : L < 40 ? .7 : .6, 9.5 / w)})`; $('hr').textContent = u.ref.replace(/;.*$/, m => m.length > 24 ? ' and more' : m); tint(cover(u).c);
    const here = store.get('here', null); $('hgot').textContent = here && here.u === u.id && here.t > 5 ? 'Continue' : i === 0 ? 'Begin' : 'Start here'; Rib.draw(); $('hrib').setAttribute('aria-valuetext', `${u.title}, ${u.ref}`); $('hrib').setAttribute('aria-valuenow', i + 1);
    if (anim && !RM) { const b = $('hbox'); b.classList.remove('sw'); void b.offsetWidth; b.classList.add('sw'); }
  }
  /* ---------- a cover comes alive ---------- */
  function still_() { clearTimeout(aliveT); if (alive) { const v = alive; alive = null; v.classList.remove('on'); v.dataset.off = 1; setTimeout(() => { v.pause(); v.textContent = ''; v.load(); v.remove(); }, 500); } }
  function wake_() { still_(); if (RM || SPARE || !open_) return; aliveT = setTimeout(live, 1500); }
  async function live() {
    const j = i, u = U[j], c = cover(u); let F; try { F = await Moment.films(); } catch { return; } const s = Moment.spot.get(u.id), n = kept.get(j); if (!s || !open_ || j !== i || !n || Moment.on) return;
    const a = s[1] + c.t, z = s[1] + c.e, v = document.createElement('video'); v.muted = true; v.defaultMuted = true; v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('muted', ''); v.preload = 'auto'; v.tabIndex = -1; const q = document.createElement('source'); q.type = 'video/mp4'; q.src = filmUrl(F[s[0]]) + `#t=${a.toFixed(2)},${z.toFixed(2)}`; v.append(q); alive = v;
    const fit = () => { const h = Math.max(innerHeight, innerWidth * 9 / 16), w = h * 16 / 9, x = clamp(c.x, innerWidth / 2 / w, 1 - innerWidth / 2 / w); v.style.height = h + 'px'; v.style.width = w + 'px'; v.style.left = (innerWidth / 2 - x * w) + 'px'; }; fit(); n.inn.append(v);
    const seen = () => { if (alive !== v) return; const t = v.currentTime; if (t >= a - .3 && t < z - 1.0 && !v.seeking) v.classList.add('on'); else if (t >= z - 1.0) { v.classList.remove('on'); if (t >= z - .15 || v.ended || v.paused) { v.pause(); setTimeout(() => { if (alive === v) { v.currentTime = a; v.play().catch(() => { }); } }, 2600); return; } } }; v.ontimeupdate = seen; v.onpause = seen; v.play().catch(() => { if (alive === v) still_(); });
  }
  /* ---------- moving ---------- */
  function settle(to, v0 = 0) { to = clamp(to, 0, U.length - 1); const from = at, t0 = performance.now(), d = RM ? 1 : clamp(420 - Math.abs(v0) * 90, 240, 420); vel = {}; const me = vel; if (to !== i) { i = to; name(true); }
    const step = now => { if (vel !== me) return; const q = clamp((now - t0) / d, 0, 1); at = lerp(from, to, 1 - Math.pow(1 - q, 3)); draw(); if (q < 1) requestAnimationFrame(step); else { vel = null; for (const j of [to + 1, to - 1]) if (U[j]) node(j).hidden = true; wake_(); } }; requestAnimationFrame(step); }
  let a0 = 0; finger(box, { start: w => { vel = null; a0 = at; still_(); }, move: (dx, dy, w) => { if (w === 'x') { let p = a0 - dx / W; if (p < 0) p *= .3; if (p > U.length - 1) p = U.length - 1 + (p - U.length + 1) * .3; at = p; draw(); } }, end: (dx, dy, w, vx) => { if (w === 'x') settle(dx < -W * .3 || vx < -.35 ? Math.floor(a0 + .5) + 1 : dx > W * .3 || vx > .35 ? Math.floor(a0 + .5) - 1 : Math.floor(a0 + .5), vx); else if (w === 'y') { wake_(); if (dy < -70) begin(); } else if (!w && Math.abs(at - i) > .001) settle(i); }, tap: () => begin() });
  const cell = j => sprite ? [sprite, (j % 37) * 60, Math.floor(j / 37) * 136, 60, 136] : null;
  const Rib = ribbon($('hrib'), { n: () => U.length, at: cell, now: () => i + .5, start: () => { vel = null; still_(); $('home').classList.add('drag'); }, look: c => { if (c == null) return; const j = Math.floor(c); if (j !== i) { i = at = j; draw(); name(); } }, rest: () => { $('home').classList.remove('drag'); wake_(); return true; }, go: () => { $('home').classList.remove('drag'); wake_(); }, key: d => { i = at = clamp(i + d, 0, U.length - 1); draw(); name(); wake_(); } });
  function begin(film) { const u = U[i], h = store.get('here', null), t = h && h.u === u.id ? h.t : 0; still_(); openMoment(u, t < u.s - 4 ? t : 0, { film }); }
  $('hgo').onclick = () => begin(); $('hfilm').onclick = () => begin(true); addEventListener('resize', () => { if (U.length) { draw(); if (open_) wake_(); } });
  addEventListener('keydown', e => { if (!open_ || Moment.on || e.target.closest('input,[role=slider],#sheet')) return; if (e.key === 'ArrowRight') settle(i + 1); if (e.key === 'ArrowLeft') settle(i - 1); });
  return {
    async start() { const h = store.get('here', null); i = at = h && byId.has(h.u) ? byId.get(h.u).i : 0; draw(); name(); try { sprite = await createImageBitmap(await (await fetch('art/ribbon.webp')).blob()); Rib.draw(); } catch { } },
    show() { open_ = true; name(); Rib.draw(); wake_(); }, hide() { open_ = false; still_(); }, quiet: still_, to(u) { i = at = u.i; draw(); name(); if (open_) wake_(); }, settle, get at() { return i; }, get alive() { return alive && alive.classList.contains('on'); },
  };
})();
