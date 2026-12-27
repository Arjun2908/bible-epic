'use strict';
/* The iPhone app around this page (ios/Emmaus/Page.swift). Owner: agent iphone. In a browser `iphone` is null and nothing here does anything.
   To the app: speak, hush, until, film, landed, shelf, ready. From the app: iphone.voice(), iphone.back(). */
const iphone = (() => {
  const door = window.webkit && window.webkit.messageHandlers && window.webkit.messageHandlers.emmaus; if (!door) return null;
  const send = (what, more) => door.postMessage({ do: what, ...more });

  /* ---------- narration: the app speaks, so that it goes on with the screen locked. The page shows the words and leads while it is awake ---------- */
  let v = null, turn = 0; const speak0 = speak, hush0 = hush, clock0 = clock, show0 = show; // v: { u, t, at, on }, the second t was heard at the time `at`
  const until = () => stopAt && [stopAt.i, stopAt.t];
  speak = (u, t) => { hush0(); if (!u.d.a || !u.d.a.length) { if (v) hush(); return speak0(u, t); } v = { u, t, at: 0, on: false }; send('speak', { turn: ++turn, i: u.i, t, until: until(), only: walkWith && [...walkWith.set] }); };
  hush = () => { hush0(); if (v) { v = null; send('hush', { turn: ++turn }); } };
  clock = () => !v ? clock0() : v.on ? v.t + (performance.now() - v.at) / 1000 : v.t;
  wakeAudio = () => { };
  document.addEventListener('visibilitychange', () => { if (v) { v.t = clock(); v.on = false; } if (document.hidden) send('until', { until: until() }); }); // asleep the page does not lead, and awake it waits to hear where the voice is
  /* Where the voice is. The app may have gone on alone, or somebody pressed a button on the lock screen */
  function voice(n, i, t, state, awake) {
    if (n < turn || (document.hidden && !awake) || scene) return; const u = U[i], on = state === 'on', go = state !== 'off'; if (!u || (!v && !go)) return;
    if (v && v.u === u && mode === 'walk') { Object.assign(v, { t, at: performance.now(), on }); if (go !== playing) { playing = go; pos.t = t; if (!go) v = null; face(); } else if (Math.abs(pos.t - t) > 2) pos.t = t; send('until', { until: until() }); return; }
    if (!go) return; const follow_ = () => { v = { u, t, at: performance.now(), on }; playing = true; };
    if (mode !== 'walk') { v = null; $('first').hidden = true; enter(u, 0, { t }).then(() => { if (pos.u === u) { follow_(); face(); } }); return; }
    follow_(); pos.u = u; pos.t = t; pos.shot = pos.beat = -1; say(); data(u).then(() => { if (pos.u === u && v) { sync(true); face(); } }, () => { });
  }

  /* ---------- films: the app plays them. movie.js hands one over together with its own helpers ---------- */
  let up = null;
  const seat = (m, u) => { const s = m.seat(u); return [s.x - s.w / 2, s.y - s.w * 9 / 32, s.w, s.w * 9 / 16]; };
  function film(f, s, u, m) {
    if (up) return true; const walked = mode === 'walk' && !scene && pos.u === u, end = stopAt; if (scene) leaveScene(); stop(); closeSheet(true); settle(); let stopS = null;
    if (end) { const id = U[end.i].id, g = m.films.findIndex(q => q.units.some(a => a[0] === id)); if (g >= 0) stopS = [g, m.films[g].units.find(a => a[0] === id)[1] + end.t]; }
    up = { m, end, keep: walked, back: walked ? backTo : null }; const w = innerWidth * .8;
    send('film', { film: f, s, until: stopS, seat: walked ? seat(m, u) : [(innerWidth - w) / 2, (innerHeight - w * 9 / 16) / 2, w, w * 9 / 16] }); return true;
  }
  async function back(f, s, why) { // behind the film, go to the moment where it was left
    const { m, end, keep, back } = up, { u, t } = m.locate(f, s); try { await data(u); } catch { } const k = m.picAt(u, t);
    if (why === 'finale') { up = null; pos.u = u; pos.t = t; here = { i: u.i, k, t }; store.set('here', here); focus = { u, k, f: 1, drift: 1 }; stopAt = null; m.still(); glow(null); if (arcs) arcs.off = true; leave(); overview(7000); return { at: 'the whole canvas', tall: innerHeight }; }
    await enter(u, k, { t, keep, back }); m.still(); stopAt = why === 'time' ? null : end; here = { i: u.i, k, t }; store.set('here', here); up = null;
    if (why === 'time') toast('That is your time. Your place is kept.'); if (why === 'failed') toast('The film stopped loading. Your place is kept.');
    return { seat: seat(m, u), at: `${u.id} ${t.toFixed(2)} ${$('wr').textContent}`, tall: innerHeight };
  }

  /* ---------- touches of home ---------- */
  show = (u, k, first) => { const was = focus; show0(u, k, first); if (focus !== was && !playing && !up) (function land() { if (fly) return requestAnimationFrame(land); if (mode === 'walk' && focus && focus.u === u && focus.k === k) send('landed'); })(); };
  const shelf = el('button', 'q', 'Keep on this phone'); shelf.onclick = () => send('shelf'); $('hi').after(shelf);
  on('ready', () => send('ready'));
  return { voice, film, back };
})();
const handFilm = (...a) => !!iphone && iphone.film(...a); // true: the app shows this film
