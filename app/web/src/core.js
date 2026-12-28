'use strict';
/* The new design: shared pieces. src/files.js reads the packs (it needs X). */
const $ = id => document.getElementById(id);
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; };
const icon = n => { const N = 'http://www.w3.org/2000/svg', s = document.createElementNS(N, 'svg'), u = document.createElementNS(N, 'use'); u.setAttribute('href', '#i-' + n); s.setAttribute('aria-hidden', 'true'); s.append(u); return s; };
const clamp = (x, a, b) => Math.max(a, Math.min(b, x)), lerp = (a, b, t) => a + (b - a) * t, smooth = t => t * t * (3 - 2 * t);
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches, SPARE = !!(navigator.connection && navigator.connection.saveData);
const store = { get(k, d) { try { return JSON.parse(localStorage.getItem('emmaus.next.' + k)) ?? d; } catch { return d; } }, set(k, v) { try { localStorage.setItem('emmaus.next.' + k, JSON.stringify(v)); } catch { } } };
let X, ALL = [], U = [], LOOK = {}, UI = null; // the index, the episodes, where to look in each painting, covers and portraits
const later = [], on = (k, f) => later.push(f), pos = { t: 0 }; // what src/voice.js asks for
const byId = new Map(), num = n => n.toLocaleString('en-US');
const filmUrl = q => (window.filmAt && filmAt(q)) || q.url; // the iPhone app may have the film on the phone
const json = async f => { const r = await fetch(f); if (!r.ok) throw new Error(f + ' ' + r.status); return r.json(); };
// three descriptions came out of the data with a word in the wrong place
const REPAIR = [['s01e01a', 57, 'An empty sunlit clearing in a garden of fruit trees and flowers, a single great shaft of golden-white light falling from above onto the grass at its centre.'], ['s01e01b', 23, 'Saplings push up through dark garden soil and rise into young trees, their leaves unfurling, golden light from above.'], ['s08e07c', 8, 'Simon Peter by dim moonlight, half awake, his eyes heavy, struggling to stay awake.']];
const data = u => u.dp || (u.dp = bytes(`p/${u.p}.webp`, u.dat[0], u.dat[1]).then(b => { const d = JSON.parse(new TextDecoder().decode(b)); for (const [id, k, s] of REPAIR) if (id === u.id) d.tiles[k][0] = s; return u.d = d; }).catch(e => { u.dp = null; throw e; }));
const look = (u, k) => { const a = LOOK[u.id]; if (!a) return [.5, -1]; const x = a[2 * k], y = a[2 * k + 1]; return [x === 255 || x == null ? .5 : x / 250, y === 255 || y == null ? -1 : y / 250]; };
// the painting itself, 640 pixels wide; the last 40 are kept
const pics = new Map();
function picture(u, k) { const key = u.id + '.' + k; let p = pics.get(key); if (p) { pics.delete(key); pics.set(key, p); return p; } p = data(u).then(d => { const h = d.h; if (!h || !h[2 * k + 1]) throw 0; return bitmap(`h/${u.p}.webp`, h[2 * k], h[2 * k + 1]); }).then(im => p.im = im); p.catch(() => pics.delete(key)); pics.set(key, p); for (const [q, v] of pics) { if (pics.size <= 40) break; pics.delete(q); if (v.im) setTimeout(() => v.im.close && v.im.close(), 2000); } return p; }
const urls = new Map(); // the same as an address, for a card
function address(u, k) { const key = u.id + '.' + k; if (!urls.has(key)) urls.set(key, data(u).then(d => asBlob(`h/${u.p}.webp`, d.h[2 * k], d.h[2 * k + 1])).then(b => `url(${URL.createObjectURL(b)})`)); return urls.get(key); }
const broad = () => innerWidth / innerHeight > .72; // a wide window takes the whole painting, not the tall cover
const dress = (im, src, u, k) => { const w = broad(); if (im.dataset.for === src + w) return; im.dataset.for = src + w; if (w) address(u, k).then(a => { if (im.dataset.for === src + w) im.src = a.slice(4, -1).replace(/"/g, ''); }, () => { im.src = src; }); else im.src = src; };
const wear = (e, u, k) => { e.dataset.pic = u.id + '.' + k; address(u, k).then(a => { e.style.backgroundImage = a; const [x] = look(u, k); e.style.backgroundPosition = `${clamp((x - .5) * 2.2 + .5, 0, 1) * 100}% 30%`; }, () => { }); };
// the holy names are written in gold, as in the purple Gospel books of the sixth century
const NAME = /^[“”‘’"'(\[]*(God|GOD|LORD|Lord|Jesus|Christ)(’s)?[.,;:!?“”‘’"')\]—]*$/, names = (n, t) => { for (const w of t.split(/\s+/)) n.append(NAME.test(w) ? el('span', 'g', w) : w, ' '); };
const tint = c => { const s = `rgb(${c.join()})`; document.documentElement.style.setProperty('--t', s); document.querySelector('meta[name=theme-color]').content = s; };
let noteT = 0; function note(t) { $('note').textContent = t; $('note').hidden = false; clearTimeout(noteT); noteT = setTimeout(() => $('note').hidden = true, 3600); }
/* one finger, followed until it is clear which way it goes: f.start(), f.move(dx, dy, speed), f.end(dx, dy, vx, vy), f.tap(x, y) */
// after a tap the browser sends a click of its own: it must not land on the page the tap has just opened
function swallow() { const no = e => { if (e.isTrusted) { e.stopPropagation(); e.preventDefault(); off(); } }, off = () => { removeEventListener('click', no, true); clearTimeout(w); }, w = setTimeout(off, 400); addEventListener('click', no, true); }
function finger(n, f) {
  let p = null; const V = () => { const a = p.h[0], b = p.h[p.h.length - 1], t = Math.max(16, b[2] - a[2]); return [(b[0] - a[0]) / t, (b[1] - a[1]) / t]; };
  n.addEventListener('pointerdown', e => { if (p || e.button > 0) return; p = { id: e.pointerId, x: e.clientX, y: e.clientY, way: null, h: [[e.clientX, e.clientY, e.timeStamp]], t: e.timeStamp }; f.down && f.down(e); });
  n.addEventListener('pointermove', e => { if (!p || e.pointerId !== p.id) return; const dx = e.clientX - p.x, dy = e.clientY - p.y; p.h.push([e.clientX, e.clientY, e.timeStamp]); while (p.h.length > 2 && e.timeStamp - p.h[0][2] > 90) p.h.shift(); if (!p.way) { if (Math.hypot(dx, dy) < 8) return; p.way = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y'; try { n.setPointerCapture(p.id); } catch { } f.start && f.start(p.way); } f.move && f.move(dx, dy, p.way, e); });
  const up = e => { if (!p || e.pointerId !== p.id) return; const q = p, dx = e.clientX - q.x, dy = e.clientY - q.y, v = V(); p = null; if (!q.way) { if (e.type === 'pointerup' && f.tap && e.timeStamp - q.t < 500) { f.tap(e.clientX, e.clientY, e); if (!e.target.closest('button,input,a')) swallow(); } f.end && f.end(0, 0, null, 0, 0); } else f.end && f.end(dx, dy, q.way, ...(e.type === 'pointerup' ? v : [0, 0])); };
  n.addEventListener('pointerup', up); n.addEventListener('pointercancel', up);
}
/* a row of cards at the foot of a map: one is there, a swipe brings the next. o.n(), o.make(i) gives a card, o.pick(i) */
function Deck(box, o) {
  const made = new Map(); let n = 0, drag = 0; const D = { start(i) { for (const c of made.values()) c.remove(); made.clear(); n = i; drag = 0; deal(); }, to, get at() { return n; } };
  function deal() { for (const [i, c] of made) if (Math.abs(i - n) > 2) { c.remove(); made.delete(i); } for (let i = Math.max(0, n - 1); i <= Math.min(o.n() - 1, n + 1); i++) { let c = made.get(i); if (!c) { c = o.make(i); box.append(c); made.set(i, c); } const d = i - n; c.style.transform = `translate3d(calc(${d * 100}% + ${d * 10}px + ${drag}px),0,0)`; c.toggleAttribute('inert', d !== 0); } }
  const soft = s => { for (const c of made.values()) c.style.transition = s; };
  function to(i) { i = clamp(i, 0, o.n() - 1); if (Math.abs(i - n) > 1) { for (const c of made.values()) c.remove(); made.clear(); } n = i; drag = 0; soft('transform .42s cubic-bezier(.2,.8,.2,1)'); deal(); setTimeout(soft, 440, ''); o.pick(n); }
  finger(box, { start: () => soft(''), move: (dx, dy, w) => { if (w === 'x') { drag = (n === 0 && dx > 0) || (n === o.n() - 1 && dx < 0) ? dx * .3 : dx; deal(); } }, end: (dx, dy, w, vx) => { if (w === 'x') to(n + (dx < -70 || vx < -.4 ? 1 : dx > 70 || vx > .4 ? -1 : 0)); }, tap: (x, y, e) => { if (!e.target.closest('button')) made.get(n).querySelector('button').click(); } }); return D;
}
/* a filmstrip: what is on now stands under the mark in the middle. A drag or a flick scrolls it and takes nobody anywhere; a tap on a picture goes there.
   o: n(), at(i) gives a picture, now() the place in pictures; look(c) while it is scrolled; go(i) after a tap; rest(c) when a scroll has come to rest, and then the strip
   stays (true) or waits a little and glides back to now; key(d); turned() when the page lies on its side */
function ribbon(cv, o) {
  const g = cv.getContext('2d'), THIN = 24; let W = 0, H = 0, w8 = 0, c = null, down = null, vel = 0, raf = 0, idle = 0; const R = { draw, hold: () => !!down, get away() { return c != null; }, home() { clearTimeout(idle); cancelAnimationFrame(raf); c = null; vel = 0; draw(); } };
  const big = () => Math.min(W * .19, 78), width = d => THIN + (big() - THIN) * Math.pow(Math.max(0, 1 - Math.abs(d) / 2.4), 1.4), place = () => clamp(c == null ? o.now() : c, 0, o.n() - .001);
  function lay(f) { // calls f(i, left, right) for every picture that can be seen
    const n = o.n(), p = place(), i0 = Math.floor(p), w = q => width(q + .5 - p); let l = W / 2 - w(i0) * (p - i0), r = l + w(i0); f(i0, l, r); for (let q = i0 + 1; q < n && r < W; q++) { const z = r + w(q); f(q, r, z); r = z; } for (let q = i0 - 1; q >= 0 && l > 0; q--) { const z = l - w(q); f(q, z, l); l = z; }
  }
  function draw() {
    const D = Math.min(3, devicePixelRatio || 1), w = cv.clientWidth, h = cv.clientHeight; if (!w) return; if (w !== W || h !== H || cv.width !== Math.round(w * D)) { W = w; H = h; cv.width = Math.round(w * D); cv.height = Math.round(h * D); } g.setTransform(D, 0, 0, D, 0, 0); g.clearRect(0, 0, W, H); const n = o.n(); if (!n) return;
    const top = 5, hh = H - 18; lay((i, a, b) => { const im = o.at(i), sw = b - a - 1.5; if (!im) { g.fillStyle = '#ffffff1f'; g.fillRect(a, top, sw, hh); return; } const cw = Math.min(im[3], im[4] * sw / hh); g.drawImage(im[0], im[1] + clamp((im[5] == null ? .5 : im[5]) * im[3] - cw / 2, 0, im[3] - cw), im[2], Math.max(1, cw), im[4], a, top, sw, hh); });
    const bar = (x, y, w_, h_, r, s) => { g.fillStyle = s; g.beginPath(); g.roundRect ? g.roundRect(x, y, w_, h_, r) : g.rect(x, y, w_, h_); g.fill(); }; bar(W / 2 - 3.5, 0, 7, H - 8, 4, '#0007'); bar(W / 2 - 1.5, 1, 3, H - 10, 2, '#fff');
    const m = Math.max(16, W * .04), L = W - 2 * m, k = Math.max(14, L * Math.min(1, W / THIN / n)), p = place() / n; bar(m, H - 4, L, 3, 2, '#ffffff33'); bar(m + (L - k) * p, H - 4, k, 3, 2, '#ffffffd9'); // where this is in the whole
  }
  const x_ = e => { const r = cv.getBoundingClientRect(); return o.turned && o.turned() ? e.clientY - r.top : e.clientX - r.left; };
  function to(x, mine) { const was = Math.floor(place()); c = clamp(x, 0, o.n() - .001); if (Math.floor(c) !== was && mine) window.ribbonTick && window.ribbonTick(); o.look && o.look(c); draw(); }
  function roll(goal, end) { // glides to a place, or runs out by itself
    cancelAnimationFrame(raf); let last = performance.now(); const s0 = place(), t0 = last; const step = t => { const dt = Math.min(40, t - last); last = t; if (goal != null) { const q = RM ? 1 : clamp((t - t0) / 380, 0, 1), e = 1 - Math.pow(1 - q, 3); to(s0 + (goal - s0) * e, false); if (q < 1) raf = requestAnimationFrame(step); else end(); return; } vel *= Math.pow(.9972, dt); const p = place(); to(p + vel * dt, true); if (Math.abs(vel) > .0012 && place() !== p) raf = requestAnimationFrame(step); else { vel = 0; end(); } }; raf = requestAnimationFrame(step);
  }
  function settled() { if (o.rest(place())) { roll(o.now(), () => { c = null; draw(); }); return; } clearTimeout(idle); idle = setTimeout(() => roll(o.now(), () => { c = null; o.look && o.look(null); draw(); }), 5000); }
  cv.addEventListener('pointerdown', e => { if (e.button > 0) return; e.stopPropagation(); clearTimeout(idle); cancelAnimationFrame(raf); const x = x_(e); down = { x, last: x, at: performance.now(), from: place(), moving: false, was: Math.abs(vel) > .004 }; vel = 0; try { cv.setPointerCapture(e.pointerId); } catch { } });
  cv.addEventListener('pointermove', e => { if (!down) return; const x = x_(e), n = performance.now(); if (!down.moving && Math.abs(x - down.x) > 7) { down.moving = true; down.x = x; o.start && o.start(); } if (!down.moving) return; const dt = Math.max(1, n - down.at), v = -(x - down.last) / THIN / dt; vel = vel * .55 + v * .45; down.last = x; down.at = n; to(down.from - (x - down.x) / THIN, true); });
  const up = e => { if (!down) return; const d = down; down = null; if (d.moving) { if (performance.now() - d.at > 90) vel = 0; roll(null, settled); return; } if (e.type !== 'pointerup' || d.was) { if (c != null) settled(); return; } const x = x_(e); let hit = -1; lay((i, a, b) => { if (x >= a && x < b) hit = i; }); if (hit < 0) return; o.start && o.start(); roll(hit + .5, () => { c = null; o.go(hit); draw(); }); }; cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
  cv.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1, PageUp: 10, PageDown: -10 }[e.key]; if (d) { e.preventDefault(); R.home(); o.key(d); draw(); } });
  addEventListener('resize', draw); return R;
}
