'use strict';
/* ---------- for people who do not see the canvas, do not point at it, or need large letters ----------
   The canvas is a picture, so everything on it is said here in words: announce(text), the painting you stand at (#wd),
   the painting chosen with the arrow keys, and the way the focus moves in and out of every panel. */

/* one voice at a time: nothing is announced while Scripture is being read. What was held back is said at the next pause, if it is still fresh. */
let unsaid = null;
const stir = () => { dirty = true; if (typeof wake === 'function') wake(); }; // draw again, also when the drawing sleeps
function announce(t) {
  if (playing || telling) { unsaid = [t, performance.now()]; return; }
  const o = $('say'); o.textContent = ''; clearTimeout(announce.a); clearTimeout(announce.b); unsaid = null;
  announce.a = setTimeout(() => { o.textContent = t; }, 90); announce.b = setTimeout(() => { o.textContent = ''; }, 9000 + t.length * 90); // the same words twice are said twice, and old words do not lie about for a finger to find
}
const past = () => { clearTimeout(announce.a); unsaid = null; $('say').textContent = ''; }; for (const h of ['sheet', 'pairopen', 'place', 'lift']) on(h, past); // on a new page nothing is left to find of what was said on the last one
on('playing', p => { if (!p && unsaid) { const [t, at] = unsaid; unsaid = null; if (performance.now() - at < 20000) announce(t); } });

/* ---------- a painting in words ---------- */
const GUESS = ['', 'This picture is inferred: the verse does not describe it.', 'This moment is imagined: the Bible does not describe it.'];
function inWords(u, k) {
  if (u.blank) return 'This painting is still to be painted.'; const t = u.d && u.d.tiles[k]; if (!t) return '';
  const s = t[0] || 'There is no description of this painting yet.', who = t[2].map(i => X.people[i].name.split(',')[0]).filter(n => !new RegExp('\\b' + n + '\\b').test(s)); // the description often says only "an old man": the person he stands for is known
  return [s, who.length ? `In the picture: ${who.join(', ')}.` : '', GUESS[t[1]]].filter(Boolean).join(' ');
}
const place_no = (u, k) => `Painting ${num(k + 1)} of ${num(u.N)}.`;
let lastRef = '', lastU = null, asked = -1e9; // when somebody last asked for a step, and where they stood
const stepAsked = () => { asked = performance.now(); if (pos.u) { lastU = pos.u; lastRef = pos.u.id + $('wr').textContent; } };
on('painting', (u, k) => {
  $('wd').textContent = `${place_no(u, k)} ${inWords(u, k)}`; $('wd').hidden = lift;
  const soon = performance.now() - asked < 6000; asked = -1e9; if (soon && playing) wanted = k; if (!soon) past(); if (playing || !soon) return; // only a step that somebody asked for is announced
  setTimeout(() => { if (pos.u !== u || playing) return; const r = $('wr').textContent, now = u.id + r, P = []; if (u !== lastU) P.push(u.title + '.'); P.push(place_no(u, k)); if (now !== lastRef) P.push(r + '.', $('ws').textContent); else P.push('The same verse.'); if (lift || describe || u.blank) P.push(inWords(u, k)); lastU = u; lastRef = now; announce(P.join(' ')); }, 0); // after the verse has changed as well
});
for (const b of ['wp', 'wn']) $(b).addEventListener('click', stepAsked, true);
/* words that do not fit can be scrolled with the keys */
const rolls = () => { for (const [i, n] of [['wv', 'The words'], ['wl', 'About this painting']]) { const v = $(i); if (v.scrollHeight > v.clientHeight + 4) { v.tabIndex = 0; v.setAttribute('role', 'group'); v.setAttribute('aria-label', n); } else for (const a of ['tabindex', 'role', 'aria-label']) v.removeAttribute(a); } }, rolling = new ResizeObserver(rolls); for (const i of ['wv', 'ws', 'wl']) rolling.observe($(i)); on('painting', () => { if (lift) setTimeout(rolls, 0); });
on('lift', on => { $('wd').hidden = on; if (on && pos.u && pos.u.d && !pos.u.blank) announce($('wl').querySelector('h2').textContent + '. ' + inWords(pos.u, pos.u.d.shots[Math.max(0, pos.shot)][2])); });
/* The words of a painting lie over the painting itself, unseen, so a finger that explores the screen finds them there. Every touch goes on to the canvas below. */
for (const t of ['pointerdown', 'wheel']) $('wd').addEventListener(t, e => {
  if (t === 'wheel') e.preventDefault(); const to = scene ? $('sc') : cv, i = { bubbles: false, cancelable: true }; for (const k of ['pointerId', 'pointerType', 'isPrimary', 'clientX', 'clientY', 'screenX', 'screenY', 'button', 'buttons', 'pressure', 'width', 'height', 'deltaX', 'deltaY', 'deltaMode', 'ctrlKey', 'shiftKey']) if (k in e) i[k] = e[k];
  to.dispatchEvent(new e.constructor(t, i));
}, { passive: false });
$('wd').addEventListener('contextmenu', e => e.preventDefault());

/* ---------- describing the paintings aloud: the narration waits at the end of a verse, and the device's own voice says what they show. A painting is told once, and of each verse only the most telling one. Whoever asks for the next painting hears that one ---------- */
let describe = store.get('describe', false), telling = null, toldAt = '', wanted = null; const told = new Set(); on('place', () => { told.clear(); wanted = null; toldAt = ''; });
const stems = s => new Set((s.toLowerCase().match(/[a-z]{4,}/g) || []).map(w => w.slice(0, 5)));
function mostTelling(d, b) { // of the paintings seen during verse b: a long look, what the verse itself says, people that are known, and no guesses
  const a = b ? end(d.beats[b - 1]) : 0, e = end(d.beats[b]), says = stems(d.beats[b][1].map(x => x[0]).join(' ')), score = new Map();
  for (const [t0, t1, k] of d.shots) { const T = d.tiles[k], seen = Math.min(t1, e) - Math.max(t0, a); if (seen < Math.min(1.5, (t1 - t0) * .6) || !T[0] || told.has(k)) continue; let n = 0; for (const w of stems(T[0])) if (says.has(w)) n++; score.set(k, Math.max(score.get(k) || -9, 2 * seen / Math.max(1, e - a) + .6 * Math.min(4, n) + Math.min(2, T[2].length) + [1.5, 0, .5][T[1]])); }
  let best = null; for (const [k, s] of score) if (best == null || s > score.get(best)) best = k; return best;
}
const TTS = window.speechSynthesis;
function describing() { // asked for every frame while the narration plays. True: hold everything still
  if (telling) { if (telling.u === pos.u && telling.t === pos.t) return true; quietly(); }
  const u = pos.u, d = u.d, D_ = describing; if (D_.u !== u || Math.abs(pos.t - D_.t) > 1.5) D_.from = pos.t; D_.u = u; D_.t = pos.t; // from: where this listening began. A verse that ended before it was not heard
  if (!describe || !d || !d.beats) return false; let b = pos.beat; const t = pos.t; if (b > 0 && t < end(d.beats[b])) b--; const e = b >= 0 && end(d.beats[b]); if (b < 0 || t < e || t > e + 1.4 || toldAt === u.i + '.' + b && wanted == null || e < D_.from && wanted == null) return false;
  const own = wanted, k = own ?? mostTelling(d, b); toldAt = u.i + '.' + b; if (k == null || !d.tiles[k]) return false; const T = inWords(u, k);
  hush(); const me = telling = { u, t: pos.t }, on = () => { if (telling !== me) return; clearTimeout(me.w); telling = null; told.add(k); if (wanted === own) wanted = null; if (playing && pos.u === u) speak(u, me.t); }, guess = 1500 + T.length * 72;
  if (!TTS) { telling = null; speak(u, me.t); return false; } const s = me.s = new SpeechSynthesisUtterance(T); s.lang = 'en-US'; s.rate = 1.05; s.onend = s.onerror = on; s.onstart = () => { clearTimeout(me.w); me.w = setTimeout(on, guess * 2.2); }; TTS.cancel(); TTS.speak(s); me.w = setTimeout(on, 2500); return true; // a device without a voice does not stop the story
}
function quietly() { if (!telling) return; clearTimeout(telling.w); telling = null; toldAt = ''; TTS && TTS.cancel(); }
on('playing', p => { if (!p) quietly(); else if (describe && TTS && !describing.ready) { describing.ready = true; const s = new SpeechSynthesisUtterance(' '); s.volume = 0; TTS.speak(s); } }); // a phone gives its voice only after a tap

/* ---------- the small drawer beside the words: three sizes, and the paintings in words ---------- */
let letters = clamp(store.get('letters', 0), 0, 2);
const SIZES = [['Normal', 1], ['Larger', 1.28], ['Largest', 1.6]];
function setLetters(n) { letters = n; store.set('letters', n); document.documentElement.style.setProperty('--v', SIZES[n][1]); [...$('wa').querySelectorAll('.sz button')].forEach((b, i) => b.setAttribute('aria-pressed', i === n)); }
(() => {
  const g = el('div', 'sz'); SIZES.forEach(([t], i) => { const b = el('button', 'ch', t); b.onclick = () => setLetters(i); g.append(b); }); const d = el('button', 'ch', 'Describe the paintings aloud'), p = el('p', '', 'After each verse the narration waits, and the voice of your device says what the paintings show.'); d.id = 'wdb'; p.id = 'wdp'; d.setAttribute('aria-describedby', 'wdp'); d.setAttribute('aria-pressed', describe);
  d.onclick = () => { describe = !describe; store.set('describe', describe); d.setAttribute('aria-pressed', describe); if (!describe && telling) { const { u, t } = telling; quietly(); speak(u, t); } }; $('wa').append(g, d, p); setLetters(letters);
  $('wz').onclick = () => { fold('wa'); if (!$('wa').hidden) g.children[letters].focus({ preventScroll: true }); };
})();
/* the text size set in the browser or on the phone: from a fifth larger on, the page takes the shape for large letters */
const probe = el('i'); probe.id = 'probe'; probe.setAttribute('aria-hidden', 'true'); document.body.append(probe);
let sized = 0; const shape = () => { const h = probe.offsetHeight; if (h === sized) return; const first = !sized; sized = h; document.documentElement.classList.toggle('xl', h >= 120); if (!first && U.length) { W = 0; size(); } }; shape(); new ResizeObserver(shape).observe(probe);

/* ---------- focus goes into a panel, stays there, and comes back ---------- */
let opener = null, pairFrom = null;
const shown = e => !!e && e.isConnected && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== 'hidden', focusOn = e => e.focus({ preventScroll: true });
const stops = box => [...box.querySelectorAll('button,input,select,a[href],[tabindex="0"]')].filter(e => shown(e) && !e.disabled);
const home_ = () => landOn ? $('landc') : [...$('nav').children].find(b => b.hasAttribute('aria-current') && shown(b)) || cv;
const sameButton = t => t && [...$('sb').querySelectorAll('button')].find(b => b.textContent === t); // a panel that is drawn anew: the same button as before
on('sheet', name => {
  const a = document.activeElement, inside = $('sheet').contains(a);
  if (name) { const same = inside && name === sheetOn ? a.textContent : null; if (!sheetOn) opener = a; queueMicrotask(() => { if (!sheetOn || $('sheet').contains(document.activeElement)) return; focusOn(sameButton(same) || $('sh')); }); }
  else if (inside || a === document.body) { const o = opener; opener = null; queueMicrotask(() => { const n = document.activeElement; if (!sheetOn && mode !== 'walk' && (n === document.body || !shown(n) || $('sheet').contains(n))) focusOn(shown(o) && o !== document.body ? o : home_()); }); }
});
on('pairopen', () => { pairFrom = document.activeElement; });
new MutationObserver(() => { if (!$('pair').hidden) focusOn($('pt')); else if (mode !== 'walk') focusOn(sheetOn ? shown(pairFrom) ? pairFrom : sameButton(pairFrom && pairFrom.textContent) || $('sh') : home_()); else if (shown(pairFrom)) focusOn(pairFrom); }).observe($('pair'), { attributes: true, attributeFilter: ['hidden'] });
/* while you walk, or are in the Land, the canvas is only the background: a screen reader and the Tab key pass over it */
const behind = () => { const c = document.body.classList, b = c.contains('w') || c.contains('land'); b ? cv.setAttribute('aria-hidden', 'true') : cv.removeAttribute('aria-hidden'); cv.tabIndex = b ? -1 : 0; };
new MutationObserver(behind).observe(document.body, { attributes: true, attributeFilter: ['class'] });
on('ready', () => { const w = document.querySelector('.mw'); if (w) $('wd').after(w); }); // the film button stands on the painting, so it is read after it

/* ---------- the arrow keys on the canvas: from painting to painting when you are close, from episode to episode when you see the whole ---------- */
let chosen = null, ringOn = false;
const isClose = () => chosen && rect(chosen.u, chosen.k).w * cam.z >= 30, NAME = 'Every painting of the Bible story on one canvas. ', HOW = matchMedia('(pointer:coarse)').matches ? 'Find lists every episode in words.' : 'The arrow keys move, plus and minus come closer or go back, Enter steps in. Find lists every episode in words.';
const inside_ = (x, y) => U.find(u => x >= u.x && x <= u.x + u.w && y >= u.y && y <= u.y + u.h);
function nextTo(dx, dy) {
  const { u, k } = chosen, close = isClose(), r = close ? rect(u, k) : { x: u.x, y: u.y, w: u.w, h: u.h }, mx = r.x + r.w / 2, my_ = r.y + r.h / 2;
  for (const d of [.05, .4, 1.1, 5.4]) { const x = dx ? (dx > 0 ? r.x + r.w + d : r.x - d) : mx, y = dy ? (dy > 0 ? r.y + r.h + d : r.y - d) : my_, v = inside_(x, y); if (v) { if (!close) return { u: v, k: 0 }; const h = clamp(Math.floor((y - v.y) / v.h * ROWS), 0, ROWS - 1), a = rowStart(v, h), n = rowStart(v, h + 1) - a; return { u: v, k: a + clamp(Math.floor((x - v.x) / v.w * n), 0, n - 1) }; } }
  const v = U[u.i + (dx || dy)]; return v ? { u: v, k: dx + dy > 0 ? 0 : close ? v.N - 1 : 0 } : chosen; // at the end of a line, on to the next
}
function tellAt() {
  clearTimeout(tellAt.h); const { u, k } = chosen, close = isClose(), base = close ? `${place_no(u, k)} ${u.title}.` : `${u.title}. ${u.ref ? u.ref + '. ' : ''}${num(u.N)} paintings${u.blank ? ', still to be painted' : ''}.`; cv.setAttribute('aria-label', base + ' ' + HOW);
  tellAt.h = setTimeout(async () => { let more = ''; if (close) try { await data(u); const s = !u.blank && u.d.shots.find(q => q[2] === k), b = s && u.d.beats.find(q => end(q) > s[0] + .3); more = (b ? ` ${b[0]}. ` : ' ') + inWords(u, k); } catch { } if (chosen && chosen.u === u && chosen.k === k && mode === 'canvas' && !sheetOn) { announce(base + more); if (more) cv.setAttribute('aria-label', base + more + ' ' + HOW); } }, 260);
}
function toView(z) { const r = isClose() || z ? rect(chosen.u, chosen.k) : chosen.u, x = r.x + r.w / 2, y = r.y + r.h / 2, sx = (x - cam.x) * cam.z / W, sy = (y - cam.y) * cam.z / H; if (z) flyTo({ x, y, z: clamp(z, minZ(), big ? 230 / r.w : W * .5 / r.w) }, 420); else if (Math.abs(sx) > .33 || sy < -.36 || sy > .28) { const w = whole_(); if (cam.z > w.z * 1.05) flyTo({ x, y, z: cam.z }, 320); } }
function canvasKey(e) {
  const k = e.key, dx = k === 'ArrowRight' ? 1 : k === 'ArrowLeft' ? -1 : 0, dy = k === 'ArrowDown' ? 1 : k === 'ArrowUp' ? -1 : 0, zoom = k === '+' || k === '=' ? 1.8 : k === '-' ? 1 / 1.8 : 0; if (!dx && !dy && !zoom && k !== 'Enter') return false;
  if (fly) { Object.assign(cam, fly.to); fly = null; } setHome(false);
  if (!chosen || !ringOn) { const h = hit(cam.x, cam.y); if (!chosen) chosen = here && cam.z < whole_().z * 1.1 ? { u: U[here.i], k: here.k } : h || { u: U[0], k: 0 }; else if (isClose() && h && Math.abs((rect(chosen.u, chosen.k).x - cam.x) * cam.z) > W / 2) chosen = h; ringOn = true; if (dx || dy) { toView(); tellAt(); return true; } }
  if (k === 'Enter') { const { u, k: n } = chosen; enter(u, n); } else if (zoom) { toView(cam.z * zoom); setTimeout(() => chosen && mode === 'canvas' && tellAt(), RM ? 0 : 440); } else { chosen = nextTo(dx, dy); toView(); tellAt(); }
  return true;
}
on('over', S => { if (!ringOn || !chosen || mode !== 'canvas' || document.activeElement !== cv) return; const r = isClose() ? rect(chosen.u, chosen.k) : chosen.u, [x, y] = S(r.x, r.y), w = r.w * cam.z, h = r.h * cam.z; for (const [c, l, o] of [[G0, 7, 3], [INK, 3, 3]]) { cx.strokeStyle = c; cx.lineWidth = l; cx.strokeRect(x - o, y - o, w + 2 * o, h + 2 * o); } });
cv.addEventListener('pointerdown', () => { ringOn = false; chosen = null; cv.setAttribute('aria-label', NAME + HOW); dirty = true; }); cv.addEventListener('focus', stir); cv.addEventListener('blur', stir); cv.setAttribute('aria-label', NAME + HOW);
cv.addEventListener('click', () => { if (mode === 'canvas' && !sheetOn && fly) { const h = hit(fly.to.x, fly.to.y); if (h) announce(`Closer, at ${h.u.title}. Tap once more to step in.`); } });
on('place', u => { if (u) chosen = { u, k: focus ? focus.k : 0 }; });

/* ---------- keys, before the rest of the app sees them ---------- */
const KB = document.documentElement.classList; addEventListener('pointerdown', () => KB.remove('kb'), true);
addEventListener('keydown', e => {
  if (e.ctrlKey || e.metaKey || e.altKey || e.defaultPrevented) return; if (e.key !== 'Shift') KB.add('kb'); const k = e.key, box = !$('pair').hidden ? $('pair') : sheetOn ? $('sheet') : null, mine = () => { e.preventDefault(); e.stopImmediatePropagation(); stir(); };
  if (mode === 'intro') { if (k !== 'Shift') { mine(); skipIntro(); } return; }
  if (k === 'Escape') { if (mode === 'walk' && !box && !($('wa').hidden && $('wm').hidden)) { mine(); const b = $('wa').hidden ? 'wc' : 'wz'; fold(); focusOn($(b)); } else if (box === $('sheet')) { mine(); (sheetOn && $('sb').querySelector('.pbk') || $('sx')).click(); } return; }
  if (k === 'Tab' && box) { const L = stops(box), i = L.indexOf(document.activeElement), first = !box.contains(document.activeElement) || document.activeElement.tabIndex < 0; if (!L.length) return mine(); if (first && box.contains(document.activeElement) && !e.shiftKey) return; if (first || (e.shiftKey ? i <= 0 : i === L.length - 1)) { mine(); focusOn(e.shiftKey ? L[L.length - 1] : L[0]); } return; }
  if (scene && !box && e.shiftKey && (k === 'ArrowRight' || k === 'ArrowLeft')) { mine(); drag = clamp(drag + (k === 'ArrowRight' ? -90 : 90), -W * 2, W * 2); return; } // look round without dragging
  if (mode === 'walk' && !box && (k === 'ArrowRight' || k === 'ArrowLeft')) stepAsked();
  if (mode === 'canvas' && !box && !landOn && (e.target === cv || e.target === document.body) && canvasKey(e)) mine();
}, true);
