'use strict';
/* ---------- walking ---------- */
let mode = 'load', homeOn = false, here = store.get('here', null), playing = false, walkWith = null, stopAt = null, lift = false, scene = null;
const pos = { u: null, t: 0, shot: -1, beat: -1 };
const PLAY = 'M8 5l11 7-11 7z', PAUSE = 'M7 5h3.6v14H7zM13.4 5H17v14h-3.6z';
function frameFor(u, k) { const r = rect(u, k), aw = big ? W - 410 : W, w = big ? Math.min(aw * .8, (H - 190) * 16 / 9) : aw * .92, z = w / r.w, top = big ? (H - w * 9 / 16) / 2 : Math.max(64, Math.min(118, H * .135), $('top').offsetHeight - 14 - safeTop()) + safeTop(), fullH = r.w * 9 / 16, yTop = r.y - (fullH - r.h) * .22; return { x: r.x + r.w / 2 - (aw / 2 - W / 2) / z, y: yTop - (top - H / 2) / z, z, bottom: top + w * 9 / 16 }; }
const safeTop = () => Math.max(0, (parseFloat(getComputedStyle($('top')).paddingTop) || 6) - 6);
let backTo = null; // {label, go}: where the back button leads when a walk was opened from another feature
async function enter(u, k, opt = {}) {
  backTo = opt.back || null;
  settle(); setHome(false); closeSheet(true); mode = 'walk'; document.body.classList.add('w'); if (!opt.keep) { walkWith = null; glow(null); } arcs = null; stopAt = null; setLift(false); fold(); $('nav').hidden = true; $('walk').hidden = false; $('top').hidden = false; stop();
  $('wr').textContent = ''; words_(''); pos.u = u; pos.shot = pos.beat = -1; $('wh').textContent = u.title; show(u, k, true); say(); $('wh').focus({ preventScroll: true });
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
function say() { tell('place', pos.u, pos.t); const u = pos.u; $('wh').textContent = u ? u.title : ''; $('bkt').textContent = scene ? 'Step out' : backTo ? backTo.label : 'Whole Bible'; }
function start() { if (!pos.u || pos.u.blank) return; if (scene) { playScene(); return; } wakeAudio(); playing = true; speak(pos.u, pos.t); quiet(); face(); }
let hinted = -1; const quiet = () => { const u = pos.u; if (hinted !== u.p && !X.parts[u.p].v) { hinted = u.p; toast('No voice for this part in the prototype. The words move at reading pace.'); } };
function stop() { playing = false; hush(); if (scene) pauseScene(); face(); }
function face() { $('wgp').setAttribute('d', playing ? PAUSE : PLAY); $('wg').setAttribute('aria-label', playing ? 'Pause' : 'Play'); $('ww').classList.toggle('all', !playing); tell('playing', playing); $('wg').hidden = !!(pos.u && pos.u.blank); $('wx').hidden = $('wc').hidden = !!(pos.u && pos.u.blank) || !!scene; if (scene) $('wx').hidden = false; }
let words = [];
const fit = n => $('wv').style.setProperty('--f', (n < 110 ? 31 : n < 190 ? 27 : n < 330 ? 24 : 21) + (big ? 2 : H < 700 ? -3 : W < 370 ? -2 : 0));
function words_(...P) { const s = $('ws'); s.textContent = ''; for (const x of P) s.append(el('p', '', x)); $('ww').textContent = ''; $('wv').scrollTop = 0; } // the plain words lie, unseen, over the ones that light up: a screen reader hears whole sentences and not one word at a time
function sync(force) {
  const d = pos.u.d, t = pos.t; let s = 0; while (s + 1 < d.shots.length && d.shots[s + 1][0] <= t) s++;
  if (s !== pos.shot || force) { pos.shot = s; const k = d.shots[s][2]; if (!scene) { show(pos.u, k); for (let j = 1; j < 4; j++) if (d.shots[s + j]) hiOf(pos.u, d.shots[s + j][2]); } if (lift) liftText(); tell('painting', pos.u, k); }
  if (focus && !scene) { const q = d.shots[s]; focus.drift = (t - q[0]) / Math.max(4, q[1] - q[0]); }
  let b = 0; while (b + 1 < d.beats.length && end(d.beats[b]) + .35 < t) b++;
  if (b !== pos.beat || force) { pos.beat = b; const B = d.beats[b]; $('wr').textContent = B[0]; words_(B[1].map(x => x[0]).join(' ')); words = []; const v = $('ww'), p = el('p');
    for (const [tx, a, z] of B[1]) { const ws = tx.split(/\s+/), n = tx.length + 1; let c = 0; for (const w of ws) { const e = el('span', '', w); p.append(e, ' '); words.push([a + (z - a) * c / n, e]); c += w.length + 1; } } v.append(p); fit(p.textContent.length); const sc = X.scenes.find(x => x.p === pos.u.p && x.j === pos.u.j && end(B) > x.a && B[1][0][1] < x.b); $('wi').hidden = !sc || !!scene; if (sc) { $('wi').textContent = 'Step inside this scene'; $('wi').onclick = () => enterScene(sc); } }
  let last = null; for (const [at, e] of words) { const on = at <= t + .08; if (on) last = e; if (e.on !== on) { e.on = on; e.classList.toggle('on', on); } }
  if (playing && last && last !== sync.l) { sync.l = last; const v = $('wv'), y = last.offsetTop; if (y > v.scrollTop + v.clientHeight * .55) v.scrollTo({ top: y - v.clientHeight * .3, behavior: RM ? 'auto' : 'smooth' }); }
}
const end = B => B[1][B[1].length - 1][2];
function blankText(u, k) { const V = u.d.verses, a = Math.floor(k * V.length / u.N), b = Math.max(a + 1, Math.floor((k + 1) * V.length / u.N)), r0 = V[a][0], r1 = V[b - 1][0]; $('wr').textContent = r0 + (r1 !== r0 ? '–' + (r1.split(' ').slice(0, -1).join(' ') === r0.split(' ').slice(0, -1).join(' ') && r1.split(':')[0] === r0.split(':')[0] ? r1.split(':')[1] : r1) : ''); const v = $('ww'), NT = 'Still being painted. The words are already here.', n = el('p', 'nt', NT); words_(...V.slice(a, b).map(x => x[1]), NT); $('ws').lastChild.className = 'nt'; v.classList.add('all'); fit(V.slice(a, b).reduce((s, x) => s + x[1].length, 0)); for (const [, tx] of V.slice(a, b)) { const p = el('p'); p.append(el('span', '', tx)); v.append(p); } v.append(n); $('wi').hidden = true; face(); tell('painting', u, k); }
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
  const u = pos.u; pos.t = Math.min(clock(), u.s); const d = u.d; if (describing()) return;
  if (stopAt && (u.i > stopAt.i || (u.i === stopAt.i && pos.t >= stopAt.t))) { stopAt = null; stop(); toast('That is your time. Your place is kept.'); return; }
  if (walkWith) { const b = d.beats[pos.beat]; if (b && pos.t > end(b) + .2) { let i = pos.beat + 1; const has = B => d.shots.some(q => q[1] > B[1][0][1] + .3 && q[0] < end(B) - .3 && walkWith.set.has(u.g + q[2])); if (d.beats[i] && !has(d.beats[i])) { while (d.beats[i] && !has(d.beats[i])) i++; if (d.beats[i]) { pos.t = d.beats[i][1][0][1] - .15; speak(u, pos.t); } else pos.t = u.s; } } }
  if (pos.t >= u.s - .05) { let n = nextUnit(u, 1), sk = null; while (n && n.blank) { sk = n; n = U[n.i + 1]; } if (sk) toast('Passing over passages that are still being painted.'); if (n) hop(n, walkWith ? walkWith.first(n, 1) : n.d ? n.d.shots[0][2] : 0, true); else stop(); return; }
  if (u.s - pos.t < 40) { const n = U[u.i + 1]; if (n && !n.blank && !n.d) data(n).catch(() => { }); }
  sync();
}
function setLift(on) { lift = on; $('wl').hidden = !on; $('wt').hidden = on; const x = $('wx'); x.textContent = on ? 'The words' : 'Lift the paint'; on ? x.removeAttribute('aria-label') : x.setAttribute('aria-label', 'Lift the paint: what this painting shows'); if (on) liftText(); tell('lift', on); }
const TAG = [['From the text', 'The verse itself says what you see here. Faces, clothes and light are still the painter’s.'], ['Inferred', 'The verse does not describe this picture. It is a reasoned guess from the setting.'], ['Imagined', 'This moment is dramatized. The Bible does not describe it.']];
function liftText() {
  const u = pos.u, b = $('wl'); if (!u || !u.d || u.blank) return; b.textContent = ''; const k = u.d.shots[pos.shot][2], t = u.d.tiles[k];
  b.append(el('h2', '', TAG[t[1]][0]), el('p', '', TAG[t[1]][1])); b.append(el('p', 'd', t[0] || 'There is no description of this painting yet.'));
  if (t[2].length) { const f = el('div', 'fs'); for (const i of t[2]) { const p = X.people[i], x = el('button'); if (p.faces.length) x.append(facePic(p.faces[0], 44)); x.append(p.name); x.onclick = () => { const sc = scene, at = pos.t; person(i, sc ? { label: sc.t, go: () => enterScene(sc, at) } : undefined); }; f.append(x); } b.append(f); }
  const g = u.g + k; X.echoes.forEach((e, i) => { const s = e[1][2] === g ? 2 : e[2][2] === g ? 1 : 0; if (s) { const x = el('button', 'ch', `Echo in ${e[s][0]}`); x.onclick = () => { stop(); openPair(i); }; b.append(x); } }); b.scrollTop = 0;
}
const facePic = (n, s) => { const e = el('span', 'fc'); e.style.cssText = `width:${s}px;height:${s}px;background-size:${12 * s}px auto;background-position:${-(n % 12) * s}px ${-Math.floor(n / 12) * s}px`; return e; };
function fold(but) { for (const [b, m] of [['wc', 'wm'], ['wz', 'wa']]) { const open = m === but && $(m).hidden; $(m).hidden = !open; $(b).setAttribute('aria-expanded', open); } } // one small drawer at a time above the controls
function minutes() { const m = $('wm'); fold('wm'); if (m.hidden) return; m.textContent = ''; for (const n of [5, 10, 20, 45]) { const b = el('button', 'ch', n + ' minutes'); b.setAttribute('aria-pressed', 'false'); b.onclick = () => budget(n, b); m.append(b); } m.firstChild.focus({ preventScroll: true }); }
async function budget(n, b) {
  let u = pos.u, left = n * 60, t = pos.t; for (const c of $('wm').querySelectorAll('.ch')) c.setAttribute('aria-pressed', c === b);
  while (u && u.s - t < left) { left -= u.s - t; let v = U[u.i + 1]; while (v && v.blank) v = U[v.i + 1]; if (!v) break; u = v; t = 0; }
  try { await data(u); } catch { return; } let B = u.d.beats[0]; for (const q of u.d.beats) if (end(q) <= t + left && end(q) > t) B = q; stopAt = { i: u.i, t: end(B) + .4 }; const o = $('wm').querySelector('p') || el('p'); o.textContent = `Ends after ${B[0]}, at the end of a verse.`; $('wm').append(o); if (!playing) start();
}
function leave() { if (scene) return leaveScene(); stop(); mode = 'canvas'; document.body.classList.remove('w'); $('walk').hidden = true; $('top').hidden = true; $('nav').hidden = false; tab('canvas'); cv.focus({ preventScroll: true }); if (focus) { prev = focus; prev.out = true; focus = null; } }
