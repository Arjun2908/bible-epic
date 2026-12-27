'use strict';
/* ---------- inside a scene ---------- */
const sv = $('sv'), sa = $('sa'), sp = $('sp'), sx = sp.getContext('2d'); sp.width = 1280; sp.height = 720; let drag = 0, holding = false, scImg = {}, scFade = null;
function enterScene(sc, back) { // back: the second in the episode at which somebody comes back into the scene. Then it stands still, as it was left
  stop(); const u = X.parts[sc.p].units[sc.j]; closeSheet(true); setHome(false); mode = 'walk'; document.body.classList.add('w'); walkWith = null; hl = null; arcs = null; stopAt = null; $('nav').hidden = true; $('walk').hidden = false; $('top').hidden = false; fold(); setLift(false);
  $('wr').textContent = ''; words_(''); scene = sc; scImg = {}; drag = 0; pos.u = u; pos.t = back ?? sc.a; pos.shot = pos.beat = -1; $('sc').hidden = false; $('wi').hidden = true; sx.fillStyle = G0; sx.fillRect(0, 0, 1280, 720);
  sa.src = `s/${sc.id}.mp3`; sv.src = `s/${sc.id}.mp4`; if (back != null) seekScene(); else { sa.play().then(() => { playing = true; face(); }, () => { }); sv.play().catch(() => { }); playing = true; } say(); face(); place(); $('wh').focus({ preventScroll: true });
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
