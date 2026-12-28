'use strict';
/* The first minute. It begins inside one painting and draws back until the whole Bible hangs there as a wall of paintings; you say where to begin, and fly into it.
   After that the app explains itself on its own controls, one short line at a time, only when it is useful, and each line goes when its thing has been done. */
const Welcome = (() => {
  const box = $('welcome'), cv = $('wwall'), g = cv.getContext('2d'); let on_ = false, W = 0, H = 0, D = 1, cols = 1, cw = 1, ch = 1, ox = 0, oy = 0, sprite = null, raf = 0, cam = 0, from = 0, dim = 0, lit = 0, step = 0, flying = false, t0 = 0, hurry = false; const big = new Map();
  const CH = [['light', 'From the beginning'], ['shepherds', 'With Jesus'], ['giant', 'With a story I know'], ['whisper', 'Somewhere quiet']], scene = id => X.scenes.find(s => s.id === id), unit = id => { const s = scene(id); return s && ALL.find(u => u.p === s.p && u.j === s.j); };
  function size() { W = innerWidth; H = innerHeight; D = Math.min(2.5, devicePixelRatio || 1); cv.width = Math.round(W * D); cv.height = Math.round(H * D); const n = U.length; cols = 1; while (cols < 60 && Math.floor(n / (cols + 1)) * (W / (cols + 1)) * 136 / 60 >= H) cols++; /* as many as fit, and no empty edge */ cw = W / cols; ch = cw * 136 / 60; ox = 0; oy = Math.min(0, (H - Math.floor(n / cols) * ch) / 2); }
  const spot = i => [ox + (i % cols + .5) * cw, oy + (Math.floor(i / cols) + .5) * ch];
  function load(i) { if (big.has(i)) return big.get(i); const im = new Image(); im.decoding = 'async'; const p = new Promise(r => { im.onload = () => { im.ok = performance.now(); r(im); }; im.onerror = () => r(null); }); im.src = `art/c/${U[i].id}.webp`; p.im = im; big.set(i, p); return p; }
  // z = 0: the whole wall. z = 1: the picture `from` fills the screen
  function draw(z) {
    const S = Math.max(W / cw, H / ch), s = Math.exp(Math.log(S) * z), [fx, fy] = spot(from), k = z <= 0 ? 0 : (s - 1) / (S - 1 || 1), cx = lerp(W / 2, fx, clamp(k * S / s, 0, 1)), cy = lerp(H / 2, fy, clamp(k * S / s, 0, 1));
    g.setTransform(D, 0, 0, D, 0, 0); g.fillStyle = '#0d0a07'; g.fillRect(0, 0, W, H); const gap = Math.min(1.4, s * .5) / s;
    for (let i = 0; i < U.length; i++) { const [x, y] = spot(i), X_ = W / 2 + (x - cx) * s, Y_ = H / 2 + (y - cy) * s, w = (cw - gap) * s, h = (ch - gap) * s; if (X_ + w / 2 < 0 || X_ - w / 2 > W || Y_ + h / 2 < 0 || Y_ - h / 2 > H) continue; const b = w > 70 && big.get(i), im = b && b.im; if (sprite) { g.globalAlpha = 1; g.drawImage(sprite, (i % 37) * 60, Math.floor(i / 37) * 136, 60, 136, X_ - w / 2, Y_ - h / 2, w, h); } if (im && im.ok) { g.globalAlpha = clamp((performance.now() - im.ok) / 250, 0, 1); const r = Math.max(w / im.width, h / im.height), sw = w / r, sh = h / r; g.drawImage(im, (im.width - sw) / 2, 0, sw, sh, X_ - w / 2, Y_ - h / 2, w, h); } }
    g.globalAlpha = 1; if (lit < 1) { g.fillStyle = `rgba(8,6,4,${1 - lit})`; g.fillRect(0, 0, W, H); } if (dim) { g.fillStyle = `rgba(13,10,7,${dim})`; g.fillRect(0, 0, W, H); }
  }
  const glide = (a, b, ms, f) => new Promise(done => { const s = performance.now(); let run = 0, last = s; const go = n => { if (!on_) return; run += (n - last) * (hurry ? 5 : 1); last = n; const q = RM ? 1 : clamp(run / ms, 0, 1), e = q < .5 ? 4 * q * q * q : 1 - Math.pow(-2 * q + 2, 3) / 2; f(lerp(a, b, e), q); draw(cam); if (q < 1) raf = requestAnimationFrame(go); else done(); }; raf = requestAnimationFrame(go); });
  function face(n) { step = n; for (const p of box.querySelectorAll('.wp')) p.classList.toggle('on', +p.dataset.n === n); const h = box.querySelector(`.wp[data-n="${n}"] h1`); if (h) h.focus({ preventScroll: true }); }

  async function open(again) {
    if (on_) return; on_ = true; hurry = false; flying = false; lit = 0; dim = 0; cam = 1; box.hidden = false; box.classList.remove('out'); face(0); Home.quiet(); for (const id of ['home', 'tabs']) $(id).inert = true; tint([13, 10, 7]); size(); const n = Math.floor(U.length / cols); from = clamp(Math.floor(n * .42) * cols + Math.floor(cols / 2), 0, U.length - 1);
    const first = unit('shepherds'); if (first) { from = first.i; } choices(); const [im] = await Promise.all([Promise.race([load(from), new Promise(r => setTimeout(r, 3000))]), createImageBitmap ? fetch('art/ribbon.webp').then(r => r.blob()).then(b => createImageBitmap(b)).then(b => { sprite = b; }, () => { }) : 0]); if (!on_) return;
    for (const d of [-cols, -1, 1, cols, -cols - 1, cols + 1, -cols + 1, cols - 1]) if (U[from + d]) load(from + d);
    await glide(0, 1, 1300, q => { lit = q; }); if (!RM && !hurry) await glide(0, 1, 900, () => { }); await glide(1, 0, 4200, (z, q) => { cam = z; if (q > .72) dim = (q - .72) / .28 * .62; }); cam = 0; dim = .62; draw(0); face(1);
  }
  function choices() {
    const L = $('wch'); L.textContent = ''; for (const [id, t] of CH) { const s = scene(id), u = unit(id); if (!s || !u || u.blank) continue; const b = el('button'), i = el('i'), x = el('span'); i.style.backgroundImage = `url(art/c/${u.id}.webp)`; x.append(el('b', '', t), el('small', '', s.t)); b.append(i, x); b.onclick = () => enter(u, s.a); L.append(b); }
  }
  async function enter(u, t) { // the film starts at the tap, because a phone gives sound only then, and gets ready while we fly
    if (flying) return; flying = true; store.set('welcomed', 1); hurry = false; from = u.i; load(u.i); face(9); openMoment(u, t); await glide(0, 1, 1500, (z, q) => { cam = z; dim = .62 * (1 - clamp(q * 1.6, 0, 1)); }); shut(); Hints.start();
  }
  function shut() { if (!on_) return; on_ = false; cancelAnimationFrame(raf); for (const id of ['home', 'tabs']) $(id).inert = false; box.classList.add('out'); setTimeout(() => { if (!on_) { box.hidden = true; big.clear(); if (sprite) { sprite.close && sprite.close(); sprite = null; } } }, 520); if (!Moment.on && view === 'home') Home.show(); }
  function skip() { store.set('welcomed', 1); shut(); }
  $('wgo').onclick = () => { face(2); $('wch').scrollTop = 0; glide(.62, .8, 500, d => { dim = d; }); }; $('wskip').onclick = $('wown').onclick = () => { skip(); Hints.start(); }; cv.onclick = () => { hurry = true; };
  addEventListener('resize', () => { if (on_) { size(); draw(cam); } }); addEventListener('keydown', e => { if (on_ && e.key === 'Escape') { e.stopImmediatePropagation(); skip(); } }, true);
  return { open, skip, enter, get on() { return on_; }, get step() { return step; }, get due() { return !store.get('welcomed', 0); } };
})();

/* ---------- the short lines on the controls. Each is shown once, when it helps, and goes when its thing has been done ---------- */
const Hints = (() => {
  const seen = store.get('hints', {}), b = $('hint'), ring = $('hring'), dot = $('hdot'); let cur = null, since = performance.now(), last = 0, touring = false, opened = 0, was = false, wasView = '';
  const calm = () => !Welcome.on && $('sheet').hidden && !Echo.on && $('note').hidden, M = () => Moment.on && Moment.state;
  // id, where it is useful, how long that must be so, what it says, on what, what ends it
  const L = [
    { id: 'strip', t: 5, when: () => M() && !M().cine && M().shown, say: 'Slide the paintings to look around. The film goes on.', at: 'mrib', side: 'above', clear: true, drag: true, done: () => Moment.peeking, stay: 14 },
    { id: 'tap', t: .3, when: () => Moment.on && Moment.peeking && seen.strip, say: 'Tap one to go there.', at: 'peek', side: 'above', done: () => !Moment.peeking, stay: 9 },
    { id: 'film', t: 7, when: () => M() && !M().cine && !Moment.peeking && M().want && seen.strip, say: () => innerWidth < innerHeight ? 'Turn your phone, or tap here, for the whole film.' : 'Tap here for the whole film.', at: 'mf', side: 'below', done: () => M() && M().cine, stay: 9 },
    { id: 'close', t: 6, when: () => M() && !M().cine && !Moment.peeking && seen.film, say: 'Pull down when you want to go back. Your place is kept.', at: 'mx', side: 'below', done: () => !Moment.on, stay: 9 },
    { id: 'eye', t: 9, when: () => M() && !M().cine && !Moment.peeking && seen.close && opened > 1, say: 'The eye tells what this painting shows, and whether Scripture describes it.', at: 'mmore', side: 'above', done: () => !$('sheet').hidden, stay: 10 },
    { id: 'swipe', t: 1.2, when: () => !Moment.on && view === 'home' && opened > 0, say: 'Swipe for the next part of the story.', at: 'hbox', side: 'over', swipe: true, done: () => Home.at !== base, stay: 12 },
    { id: 'tabs', t: 2.5, when: () => !Moment.on && view === 'home' && seen.swipe && opened > 0, say: 'One story, four ways in. Try the Canvas.', at: 'tabs', side: 'above', done: () => view !== 'home', stay: 10 },
    { id: 'canvas', t: 2.2, when: () => !Moment.on && view === 'canvas' && !Canvas.state.fly, say: 'Every painting, in order. Two fingers draw back or in; a tap steps inside.', at: 'page', side: 'mid', done: () => Moment.on, stay: 8 },
    { id: 'land', t: 2, when: () => !Moment.on && view === 'land', say: 'Swipe the cards to travel from place to place.', at: 'cards', side: 'above', done: () => Moment.on, stay: 8 },
  ]; let base = 0;
  function place(h) {
    const q = $(h.at).getBoundingClientRect(), r = q.width ? q : { left: 0, width: innerWidth, top: $('hrib').getBoundingClientRect().bottom + 12, bottom: innerHeight, height: 60 }, w = b.offsetWidth, hh = b.offsetHeight, x = clamp(r.left + r.width / 2, 34, innerWidth - 34), l = clamp(x - w / 2, 14, innerWidth - w - 14); b.dataset.side = h.side; b.style.left = l + 'px'; b.style.setProperty('--tx', x - l + 'px');
    b.style.top = (h.side === 'above' ? r.top - hh - 16 : h.side === 'below' ? r.bottom + 14 : h.side === 'over' ? r.top - hh - 26 : innerHeight * .44 - hh / 2) + 'px'; const small = r.width < 200 && h.side !== 'over'; ring.hidden = !small; if (small) { ring.style.cssText = `left:${r.left - 5}px;top:${r.top - 5}px;width:${r.width + 10}px;height:${r.height + 10}px`; }
    dot.hidden = !(h.drag || h.swipe) || RM; if (!dot.hidden) dot.style.cssText = h.drag ? `left:${innerWidth * .68}px;top:${r.top + r.height / 2 - 10}px;--far:${-innerWidth * .34}px` : `left:${innerWidth * .72}px;top:${innerHeight * .34}px;--far:${-innerWidth * .44}px`;
  }
  function show(h) { cur = h; last = performance.now(); base = Home.at; b.textContent = typeof h.say === 'function' ? h.say() : h.say; b.hidden = false; $('moment').classList.toggle('hint', !!h.clear); place(h); b.classList.remove('in'); void b.offsetWidth; b.classList.add('in'); if (h.swipe && !RM) $('covers').classList.add('nudge'); }
  function hide(ok) { if (!cur) return; seen[cur.id] = 1; store.set('hints', seen); if (ok && window.ribbonTick) ribbonTick(); cur = null; last = since = performance.now(); b.hidden = ring.hidden = dot.hidden = true; $('moment').classList.remove('hint'); $('covers').classList.remove('nudge'); }
  let want = null; const blind = () => !!window.keepControls; // with a screen reader these gestures mean something else, and every control says its own name
  setInterval(() => {
    const n = performance.now(); if (Moment.on && !was) opened++; was = Moment.on; if (!UI || document.hidden || blind()) return hide();
    if (cur) { if (cur.done()) return hide(true); if (!calm() || !cur.when() || n - last > cur.stay * 1000) return hide(); return place(cur); }
    const h = calm() && L.find(h => !seen[h.id] && h.when()); if (h !== want) { want = h; since = n; } if (h && n - Math.max(since, last) > h.t * 1000) show(h);
  }, 150);
  b.onclick = () => hide(); addEventListener('resize', () => cur && place(cur));
  return { start() { since = performance.now(); }, again() { for (const k in seen) delete seen[k]; store.set('hints', seen); opened = 0; }, get now() { return cur && cur.id; }, seen, hide };
})();
