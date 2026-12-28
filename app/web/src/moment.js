'use strict';
/* A moment: the finished film, cut to the shape of the screen, is the painting behind the verse. Its own captions lie under the shade.
   Until the film is there, and wherever it cannot play, the painting itself stands in its place and the narration speaks. */
const Moment = (() => {
  const v = $('film'), box = $('moment'), stage = $('stage'), sg = $('still').getContext('2d'); let FILMS = null; const spot = new Map();
  let stood = -1, moved = 0, halts = 0, echoAt = -1, letters = store.get('letters', 0), describe = store.get('describe', false), telling = null, toldAt = '', stopAt = null, listened = 0; const told = new Set(), SIZES = [1, 1.2, 1.45];
  let u = null, t = 0, shot = -1, beat = -1, want = false, how = null, f = -1, W = 0, H = 0, SW = 0, SH = 0, words = [], cine = false, camera = .5, pull = 0, pullAt = 0, gone = true, raf = 0, block = null, seek = null, tries = 0, born = 0, saved = 0, still = '';
  const films = () => FILMS ? Promise.resolve(FILMS) : json('films.json').then(F => { F.forEach((q, i) => q.units.forEach(a => spot.set(a[0], [i, a[1], a[2]]))); return FILMS = F; });
  const at = () => spot.get(u.id)[1];
  function measure() { W = innerWidth; H = innerHeight; SH = Math.max(H, W * 9 / 16); SW = SH * 16 / 9; stage.style.width = SW + 'px'; stage.style.height = SH + 'px'; stage.style.margin = `${-SH / 2}px 0 0 ${-SW / 2}px`; }
  const shotAt = x => { const S = u.d.shots; let s = 0; while (s + 1 < S.length && S[s + 1][0] <= x) s++; return s; };

  /* ---------- the camera: it looks where the painting looks, and glides from one face to the other ---------- */
  function aim() {
    if (!u || !u.d || shot < 0) return; const q = u.d.shots[shot], [a, b] = look(u, q[2]), n = Math.max(.5, q[1] - q[0]); let x = a;
    if (b >= 0 && !RM && n > 2.4) { const far = clamp(b - a, -.11 * n, .11 * n); x = a + far * (1 - smooth(clamp((t - q[0] - .5) / (n - 1.1), 0, 1))); }
    if (pull && !held && performance.now() - pullAt > 1800) { pull *= .94; if (Math.abs(pull) < .002) pull = 0; } camera = clamp(x + pull, W / 2 / SW, 1 - W / 2 / SW); if (SW <= W) camera = .5;
  }
  let held = false;
  function put() {
    if (cine) { const rot = H > W, w = rot ? H : W, h = rot ? W : H, k = Math.min(w, h * 16 / 9) / SW; stage.style.transform = `translate(0,0) rotate(${rot ? 90 : 0}deg) scale(${k})`; return; }
    stage.style.transform = `translate(${((.5 - camera) * SW).toFixed(2)}px,${((SH - H) / 2).toFixed(1)}px)`;
  }
  async function paint(k) { const me = u.id + '.' + k; if (still === me) return; still = me; const w = u; rough(k); try { const im = await picture(w, k); if (still === me) sg.drawImage(im, 0, 0, 640, 360); } catch { } }
  function rough(k) { const c = cell(k); if (c) sg.drawImage(c[0], c[1], c[2], c[3], c[4], 0, 25, 640, 268); }

  /* ---------- the verse ---------- */
  function say(force) {
    const B = u.d.beats, e = q => q[1][q[1].length - 1][2]; let b = 0; while (b + 1 < B.length && e(B[b]) + .35 < t) b++;
    if (b !== beat || force) {
      beat = b; const q = B[b], w = $('vw'), all = q[1].map(x => x[0]).join(' '); w.textContent = ''; words = []; $('vs').textContent = all; $('vrt').textContent = q[0]; echoAt = Echo.of(q[0]); $('mecho').hidden = echoAt < 0;
      for (const [tx, a, z] of q[1]) { const n = tx.length + 1; let c = 0; for (const x of tx.split(/\s+/)) { const s = el('span', NAME.test(x) ? 'g' : '', x); w.append(s, ' '); words.push([a + (z - a) * c / n, s, false]); c += x.length + 1; } }
      const n = all.length; w.style.setProperty('--f', ((n < 75 ? 36 : n < 130 ? 31 : n < 210 ? 27 : n < 320 ? 23.5 : 21) - (H < 700 ? 4 : 0)) * SIZES[letters]); slide(null);
    }
    let last = null; for (const q of words) { const o = q[0] <= t + .08; if (o) last = q[1]; if (o !== q[2]) { q[2] = o; q[1].classList.toggle('on', o); } } slide(last);
  }
  function slide(e) { const b = $('verse'), w = $('vw'), h = w.offsetHeight, r = b.clientHeight - 34, over = Math.max(0, h - r), y = e ? e.offsetTop - w.offsetTop : 0; w.style.transform = over ? `translateY(${over - clamp(y - r * .45, 0, over)}px)` : ''; }

  /* ---------- sound and film ---------- */
  function source(i, s) { v.classList.remove('on'); f = i; born = performance.now(); v.textContent = ''; v.removeAttribute('src'); const q = document.createElement('source'); q.type = 'video/mp4'; q.src = FILMS[i].url + '#t=' + s.toFixed(2); q.onerror = lost; v.append(q); v.load(); seek = s; }
  function lost() { if (gone || how !== 'film') return; if (tries++ < 2 && navigator.onLine !== false) { source(spot.get(u.id)[0], at() + t); if (want) v.play().catch(() => { }); } else voice(); }
  function voice() { how = 'voice'; v.classList.remove('on'); v.textContent = ''; v.load(); f = -1; note('The film can’t be reached right now. Here are the painting and the voice.'); if (want) { wakeAudio(); speak(u, t); } }
  function run() { // called by a tap: an iPhone gives sound only then
    want = true; wakeAudio(); if (!u) return; if (how === 'voice') { if (u.d) speak(u, t); return face(); }
    if (!FILMS || !spot.has(u.id)) { films().then(() => { if (!spot.has(u.id)) { how = 'voice'; run(); } else go(); }, () => { how = 'voice'; run(); }); return face(); } go();
  }
  function go() { how = 'film'; const [i, a] = spot.get(u.id); if (f !== i || v.error) source(i, a + t); else if (Math.abs(v.currentTime - a - t) > .4) { seek = a + t; v.currentTime = seek; } const p = v.play(); if (p) p.catch(e => { if (e.name === 'NotAllowedError') { want = false; face(); } }); face(); }
  function rest() { quietly(); want = false; v.pause(); hush(); face(); }
  /* ---------- describing the paintings aloud: at the end of a verse the film waits, and the voice of the device says what was seen ---------- */
  const TTS = window.speechSynthesis, last_ = b => b[1][b[1].length - 1][2], stems = s => new Set((s.toLowerCase().match(/[a-z]{4,}/g) || []).map(w => w.slice(0, 5)));
  const GUESS = ['', ' This picture is inferred: the verse does not describe it.', ' This moment is imagined: the Bible does not describe it.'], inWords = k => { const T = u.d.tiles[k]; return T[0] + GUESS[T[1]]; };
  function telling_(b) { const d = u.d, a = b ? last_(d.beats[b - 1]) : 0, e = last_(d.beats[b]), says = stems(d.beats[b][1].map(x => x[0]).join(' ')); let best = null, top = -9; for (const [t0, t1, k] of d.shots) { const T = d.tiles[k], seen = Math.min(t1, e) - Math.max(t0, a); if (seen < Math.min(1.5, (t1 - t0) * .6) || !T[0] || told.has(u.id + k)) continue; let n = 0; for (const w of stems(T[0])) if (says.has(w)) n++; const s = 2 * seen / Math.max(1, e - a) + .6 * Math.min(4, n) + Math.min(2, T[2].length) + [1.5, 0, .5][T[1]]; if (s > top) { top = s; best = k; } } return best; }
  function describing() {
    if (Math.abs(t - listened) > 1.5) toldAt = ''; const began = toldAt === '' ? t : -1; listened = t; if (began >= 0) { toldAt = u.id + '.' + (beat - (t < last_(u.d.beats[beat]) ? 1 : 0)); return false; }
    let b = beat; if (b > 0 && t < last_(u.d.beats[b])) b--; const e = last_(u.d.beats[b]); if (t < e || t > e + 1.4 || toldAt === u.id + '.' + b) return false; toldAt = u.id + '.' + b; const k = telling_(b); if (k == null || !TTS) return false;
    const T = inWords(k), me = telling = {}, on = () => { if (telling !== me) return; clearTimeout(me.w); telling = null; told.add(u.id + k); if (want) { if (how === 'voice') speak(u, t); else v.play().catch(() => { }); } }; if (how === 'voice') hush(); else v.pause(); const s = me.s = new SpeechSynthesisUtterance(T); s.lang = 'en-US'; s.rate = 1.05; s.onend = s.onerror = on; s.onstart = () => { clearTimeout(me.w); me.w = setTimeout(on, (1500 + T.length * 72) * 2.2); }; TTS.cancel(); TTS.speak(s); me.w = setTimeout(on, 2500); return true;
  }
  function quietly() { if (!telling) return; clearTimeout(telling.w); telling = null; TTS && TTS.cancel(); }
  /* ---------- one tap away: what the painting shows, who is in it, where it is, and how to listen ---------- */
  function more() {
    if (!u || !u.d) return; const was = want, k = u.d.shots[Math.max(0, shot)][2], T = u.d.tiles[k]; rest();
    sheet('This painting', c => {
      c.append(el('p', 'big', T[0])); if (T[1]) c.append(el('p', 'flag', T[1] === 2 ? 'Imagined. The Bible does not describe this moment.' : 'Inferred. The verse itself does not describe this picture.')); else c.append(el('p', 'soft', 'Painted from what the verse says.'));
      const who = (T[2] || []).filter(i => UI.people[X.people[i].id]); if (who.length) { const r = el('div', 'faces'); for (const i of who) { const p = X.people[i], b = el('button'), im = new Image(); im.src = `art/p/${p.id}.webp`; im.alt = ''; b.append(im, el('span', '', p.name.replace(/, .*$/, ''))); b.onclick = () => { keep_ = false; shutSheet(); leaveTo(() => go('person', { p: p.id })); }; r.append(b); } c.append(r); }
      c.append(el('h3', '', 'Letters')); const z = el('div', 'seg'); ['Usual', 'Large', 'Largest'].forEach((n, i) => { const b = el('button', '', n); b.setAttribute('aria-pressed', letters === i); b.onclick = () => { letters = i; store.set('letters', i); for (const q of z.children) q.setAttribute('aria-pressed', q === b); say(true); }; z.append(b); }); c.append(z);
      c.append(el('h3', '', 'Stop after')); const m = el('div', 'seg'), o = el('p', 'soft', stopAt ? stopAt.say : 'It ends at the end of a verse, and keeps your place.'); for (const n of [5, 10, 20, 45]) { const b = el('button', '', `${n} min`); b.setAttribute('aria-pressed', !!stopAt && stopAt.n === n); b.onclick = async () => { if (stopAt && stopAt.n === n) stopAt = null; else await budget(n); for (const q of m.children) q.setAttribute('aria-pressed', !!stopAt && q === b); o.textContent = stopAt ? stopAt.say : 'It ends at the end of a verse, and keeps your place.'; }; m.append(b); } c.append(m, o);
      const d = el('button', 'sw'); d.setAttribute('role', 'switch'); d.setAttribute('aria-checked', describe); const x = el('span'); x.append(el('b', '', 'Describe the paintings aloud'), el('small', '', 'After each verse the film waits, and your phone’s own voice says what was seen.')); d.append(x, el('i')); d.onclick = () => { describe = !describe; store.set('describe', describe); toldAt = ''; d.setAttribute('aria-checked', describe); if (describe && TTS) { const s = new SpeechSynthesisUtterance(' '); s.volume = 0; TTS.speak(s); } }; c.append(d);
    }, () => { if (was && keep_ && !gone) run(); keep_ = true; });
  }
  let keep_ = true; const leaveTo = f => { after = f; shut(); }; let after = null;
  async function budget(n) { let w = u, left = n * 60, x = t; while (w && w.s - x < left && U[w.i + 1]) { left -= w.s - x; w = U[w.i + 1]; x = 0; } try { await data(w); } catch { return; } let B = w.d.beats[0]; for (const q of w.d.beats) if (last_(q) <= x + left && last_(q) > x) B = q; stopAt = { i: w.i, t: last_(B) + .4, n, say: `Ends after ${B[0]}.` }; }
  let hushed = false; const hush_ = on => { if (on) { hushed = want; rest(); } else if (hushed) { hushed = false; run(); } };
  function travel(w, x) { change(w, x).then(() => { }); run(); title(); }
  const sleep = sure => { if (sure && AC) { AC.close().catch(() => { }); AC = null; } // an open sound engine counts as a player too
    if (gone || !(want || sure) || how !== 'film') return; f = -1; v.classList.remove('on'); v.textContent = ''; v.load(); if (navigator.mediaSession) try { navigator.mediaSession.metadata = null; navigator.mediaSession.playbackState = 'none'; } catch { } }; // the iPhone app speaks by itself then, and the lock screen is for its voice
  const stay = (w, x) => { rest(); if (w === u) jump(x); else change(w, x); };
  v.addEventListener('loadedmetadata', () => { if (seek != null && Math.abs(v.currentTime - seek) > .6) v.currentTime = seek; });
  v.addEventListener('pause', () => { if (!gone && want && !telling && how === 'film' && !v.seeking && !document.hidden && v.readyState > 2 && !v.ended) { want = false; face(); } });
  v.addEventListener('playing', () => { tries = 0; }); setInterval(() => { if (!gone && want && performance.now() - born > 60000) halts = 0; }, 30000);
  function face() { for (const i of ['mpu', 'cpu']) $(i).setAttribute('href', want ? '#i-pause' : '#i-play'); for (const i of ['mp', 'cp']) $(i).setAttribute('aria-label', want ? 'Pause' : 'Play'); }

  /* ---------- every frame ---------- */
  function tick() {
    if (gone) return; raf = requestAnimationFrame(tick); if (!u || !u.d) return; if (telling) return; if (want && t > 0) { if (stopAt && (u.i > stopAt.i || (u.i === stopAt.i && t >= stopAt.t))) { stopAt = null; rest(); note('That is your time. Your place is kept.'); return; } if (describe && describing()) return; }
    if (how === 'film' && f >= 0 && !Rib.hold()) {
      const ready = v.readyState >= 2 && !v.seeking && (seek == null || Math.abs(v.currentTime - seek) < 1.2); if (ready) { seek = null; const s = v.currentTime, L = FILMS[f].units; let j = 0; while (j + 1 < L.length && L[j + 1][1] <= s) j++; if (L[j][0] !== u.id && s > L[j][1]) { change(byId.get(L[j][0]), Math.max(0, s - L[j][1])); return; } t = clamp(s - at(), 0, u.s); if (!v.classList.contains('on')) v.classList.add('on'); if (v.ended || (s > L[L.length - 1][1] + L[L.length - 1][2] + .5 && L[j][0] === u.id)) return next(); }
      box.classList.toggle('wait', want && !ready && performance.now() - born > 500);
      // now and then a film stands still and says nothing, or its address has lapsed after an hour: then it is opened again at the same second
      const n = performance.now(); if (!want || v.currentTime !== stood) { stood = v.currentTime; moved = n; } else if (n - moved > 12000 && n - born > 12000) { moved = n; if (halts++ < 4) { source(f, stood || at() + t); v.play().catch(() => { }); } else voice(); }
      if (want && !ready && performance.now() - born > 25000 && v.readyState < 1) { born = performance.now(); lost(); }
    } else if (how === 'voice' && want) { pos.t = t; t = Math.min(clock(), u.s); box.classList.toggle('wait', !!(vo && vo.wait)); if (t >= u.s - .05) return next(); }
    draw();
  }
  function draw(force) {
    const s = shotAt(t); if (s !== shot || force) { shot = s; const S = u.d.shots; paint(S[s][2]); $('vim').hidden = u.d.tiles[S[s][2]][1] !== 2; for (let i = 1; i < 3; i++) if (S[s + i]) picture(u, S[s + i][2]).catch(() => { }); }
    aim(); put(); say(force); const n = performance.now(); if (n - saved > 400) { saved = n; Rib.draw(); store.set('here', { u: u.id, t: Math.round(t * 10) / 10 }); $('mrib').setAttribute('aria-valuetext', $('vrt').textContent); }
  }
  function next() { const n = U[u.i + 1]; if (!n) { rest(); return note('That is the end of the story.'); } const go_ = want; change(n, 0); if (go_) run(); }
  async function change(w, x) { u = w; t = x; shot = beat = -1; still = ''; block = null; pull = 0; title(); try { await data(w); } catch { note('This part could not be loaded. Check the connection.'); return; } if (u === w && !gone) { draw(true); strip(); } }
  function title() { $('mt').textContent = u.title; const c = UI.units[u.id]; if (c) tint(c.c); if (navigator.mediaSession) { try { navigator.mediaSession.metadata = new MediaMetadata({ title: u.title, artist: u.ref, album: 'Emmaus', artwork: [{ src: new URL(`art/c/${u.id}.webp`, document.baseURI).href }] }); } catch { } } }

  /* ---------- the ribbon of this part ---------- */
  function cell(k) { if (!block) return null; let r = Math.floor(k * 10 / u.N); const a = q => Math.floor(q * u.N / 10); while (r < 9 && a(r + 1) <= k) r++; while (r > 0 && a(r) > k) r--; const n = a(r + 1) - a(r), w = block.width / n, h = block.height / 10; return [block, (k - a(r)) * w, r * h, w, h, look(u, k)[0]]; }
  async function strip() { const w = u; try { const im = await bitmap(`${X.m ? 'm' : 'p'}/${w.p}.webp`, w.mid[0], w.mid[1]); if (u === w) { block = im; Rib.draw(); } } catch { } }
  const Rib = ribbon($('mrib'), {
    n: () => u && u.d ? u.d.shots.length : 0, at: i => cell(u.d.shots[i][2]), now: () => { const S = u.d.shots, s = Math.max(0, shotAt(t)); return (s + clamp((t - S[s][0]) / Math.max(.1, S[s][1] - S[s][0]), 0, .999)) / S.length; },
    down: () => { v.classList.remove('on'); if (how === 'voice') hush(); else v.pause(); },
    set: (p, done) => { const S = u.d.shots, x = p * S.length, s = Math.min(S.length - 1, Math.floor(x)); t = S[s][0] + (x - s) * (S[s][1] - S[s][0]) * .98 + .02; draw(); if (done) jump(t); }, key: d => { const s = clamp(shotAt(t) + d, 0, u.d.shots.length - 1); jump(u.d.shots[s][0] + .02); },
  });
  function jump(x) { t = x; pull = 0; if (want) run(); else if (how === 'film' && f >= 0) { v.classList.remove('on'); seek = at() + t; v.currentTime = seek; } draw(true); }
  function verse(d) { const B = u.d.beats; let b = beat + d; if (d < 0 && t > B[beat][1][0][1] + 2.5) b = beat; if (b < 0) { const n = U[u.i - 1]; if (n) { const w = want; change(n, 0); if (w) run(); } return; } if (!B[b]) return next(); jump(Math.max(0, B[b][1][0][1] - .15)); }

  /* ---------- the whole film: the painting turns and opens to its full width ---------- */
  let hide = 0; function show() { box.classList.add('ctl'); clearTimeout(hide); hide = setTimeout(() => box.classList.remove('ctl'), 2600); }
  function whole(y) { if (cine === y) return; cine = y; stage.style.transition = RM ? '' : 'transform .75s cubic-bezier(.5,0,.15,1)'; box.classList.toggle('cine', y); put(); setTimeout(() => stage.style.transition = '', 800); if (y) show(); }
  const lying = matchMedia('(orientation:landscape) and (max-height:520px)'); let wasLying = lying.matches; lying.addEventListener('change', () => { if (gone) return; if (lying.matches && !wasLying) { measure(); whole(true); } else if (!lying.matches && cine) { measure(); whole(false); } wasLying = lying.matches; });
  addEventListener('resize', () => { if (!gone) { measure(); if (u && u.d) draw(true); Rib.draw(); } });

  finger(box, {
    down: e => { }, start: w => { held = w === 'x' && !cine; if (held) pull0 = pull; box.style.transition = ''; },
    move: (dx, dy, w) => { if (cine) return; if (w === 'x') { pull = clamp(pull0 - dx / SW, -1, 1); pullAt = performance.now(); const x0 = camera; if (!want) { aim(); put(); } } else if (dy > 0) { const q = Math.min(1, dy / H); box.style.transform = `translateY(${dy * .62}px) scale(${1 - q * .16})`; box.style.borderRadius = Math.min(46, dy * .4) + 'px'; box.style.opacity = 1 - q * .3; } },
    end: (dx, dy, w, vx, vy) => { held = false; pullAt = performance.now(); if (w !== 'y' || cine) return; if (dy > H * .2 || vy > .7) shut(); else { box.style.transition = 'transform .35s cubic-bezier(.2,.8,.2,1),border-radius .35s,opacity .3s'; box.style.transform = box.style.borderRadius = box.style.opacity = ''; } },
    tap: (x, y, e) => { if (cine && !e.target.closest('button')) { if (box.classList.contains('ctl')) box.classList.remove('ctl'); else show(); } },
  }); let pull0 = 0;
  const shut = () => { if (history.state && history.state.m) history.back(); else close(); };
  $('mx').onclick = shut; $('mp').onclick = $('cp').onclick = () => { want ? rest() : run(); if (cine) show(); }; $('mb').onclick = () => verse(-1); $('mn').onclick = () => verse(1); $('mf').onclick = () => whole(true); $('cx').onclick = () => whole(false); $('mmore').onclick = $('vim').onclick = more; $('mecho').onclick = () => Echo.open(echoAt);
  addEventListener('keydown', e => { if (gone || Echo.on || !$('sheet').hidden || e.target.closest('input,[role=slider]')) return; if (e.key === 'Escape') cine ? whole(false) : shut(); else if (e.key === ' ' && !e.target.closest('button')) { e.preventDefault(); want ? rest() : run(); } else if (e.key === 'ArrowRight') verse(1); else if (e.key === 'ArrowLeft') verse(-1); });

  function open(w, x, o = {}) {
    gone = false; box.hidden = false; box.style.transform = box.style.borderRadius = box.style.opacity = box.style.transition = ''; box.classList.add('out'); void box.offsetWidth; box.classList.remove('out'); cine = false; box.classList.remove('cine', 'ctl'); measure(); tries = 0; how = null; sg.clearRect(0, 0, 640, 360);
    const same = u === w && Math.abs(t - x) < 1; change(w, x); if (o.play !== false) run(); if (o.film || lying.matches) setTimeout(() => whole(true), 350); cancelAnimationFrame(raf); raf = requestAnimationFrame(tick); $('mt').focus({ preventScroll: true });
  }
  function close() { if (gone) return; rest(); stopAt = null; gone = true; cancelAnimationFrame(raf); if (u) store.set('here', { u: u.id, t: Math.round(t * 10) / 10 }); box.classList.add('out'); setTimeout(() => { if (gone) { box.hidden = true; box.classList.remove('out'); box.style.transform = ''; v.classList.remove('on'); } }, 380); closed && closed(u); const f = after; after = null; if (f) setTimeout(f, 0); }
  let closed = null;
  return { open, close, travel, stay, sleep, hush: hush_, films, spot, get on() { return !gone; }, get state() { return { u: u && u.id, t, shot, beat, how, want, ready: v.readyState, film: v.currentTime, shown: v.classList.contains('on'), camera, cine, telling: !!telling, stopAt, size: [v.videoWidth, v.videoHeight] }; }, set closed(fn) { closed = fn; } };
})();
