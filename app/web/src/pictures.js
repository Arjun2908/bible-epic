'use strict';
/* ---------- picture cache: what is on the screen first, the middle before the edge, and never more than the phone can hold ---------- */
// kinds: q small copy of a canvas block, m the block (80 pixels a painting), f pieces of the sharp sheet (320), h one painting, e an echo
const cache = new Map(), wish = new Map(); let busy = 0, seen = 0, inWork = 0, held = 0; // seen counts drawings; megabytes: inWork being unpacked now, held in memory
const PHONE = matchMedia('(pointer: coarse)').matches && Math.min(screen.width, screen.height) < 600;
const LIMIT = PHONE ? 120 : matchMedia('(pointer: coarse)').matches ? 260 : 420; // megabytes of unpacked pictures, with those in work
const FADE = 220, SIZE = { h: .93, e: 2.63 }, RANK = { h: 4e5, e: 4e5, q: 3e5, m: 3e5, f: 1e5 }, heavy = im => (im.width || 0) * (im.height || 0) * 4 / 1e6;
function used(c) { c.at = seen; c.t = performance.now(); return c; }
function ask(k, kind, load, mb, far = 0) { const w = wish.get(k); if (w) { w.at = seen; w.t = performance.now(); w.far = far; return w; } const n = { kind, load, mb, far, at: seen, t: performance.now(), on: false }; wish.set(k, n); if (!n.poke) { n.poke = 1; soon(); } return n; }
let poked = false; const soon = () => { if (poked) return; poked = true; setTimeout(() => { poked = false; feed(); }, 0); }; // for wishes made while nothing is drawn
function pic(kind, key, load, mb = SIZE[kind] || 1, far = 0) { const c = cache.get(kind + key); if (c) return used(c).im; ask(kind + key, kind, load, mb, far); return null; }
const have = k => { const c = cache.get(k); return c ? used(c) : null; }, fadeOf = c => RM ? 1 : clamp((performance.now() - c.born) / FADE, 0, 1);
function room(mb) { // may this many megabytes come in? Forget the oldest and largest that the last drawing did not use
  let sum = inWork + mb + held; if (sum <= LIMIT) return true;
  const now = performance.now(), a = [...cache].filter(([, c]) => c.at < seen && !(c.kind === 'h' && now - c.t < 3000)).sort((x, y) => (now - y[1].t) * y[1].mb - (now - x[1].t) * x[1].mb);
  for (const [k, c] of a) { if (sum <= LIMIT) break; sum -= c.mb; drop(k, c); } return sum <= LIMIT;
}
function drop(k, c) { held -= c.mb; c.im.close && c.im.close(); cache.delete(k); }
function store_(k, kind, im, r) { const old = cache.get(k); if (old) drop(k, old); held += heavy(im); cache.set(k, { im, kind, r, mb: heavy(im), at: seen, t: performance.now(), born: performance.now() }); }
const rushing = () => vel && Math.hypot(vel.x, vel.y) > 1.4; // flung past: the sharp sheets would come too late
function feed() { // one in a frame while the canvas moves, otherwise two, so that starting many never costs a frame
  for (let go = fly || vel || pts.size ? 1 : 0; busy < 6 && go < 2; go++) {
    const now = performance.now(); let bk = null, b = null, best = -1e9;
    for (const [k, w] of wish) { if (w.on) continue; if (w.at < seen - 1 && now - w.t > (w.kind === 'h' || w.keep ? 5000 : 700)) { wish.delete(k); continue; } if (w.full === seen || (w.kind === 'f' && (feed.sheet || rushing()))) continue; const s = RANK[w.kind] - w.far + (w.at >= seen - 1 ? 1e6 : 0); if (s > best) { best = s; b = w; bk = k; } }
    if (!b) return; if (!room(b.mb)) { b.full = seen; go--; continue; } // everything in memory is on the screen: this one stays soft
    const w = b, key = bk, mb = b.mb, sheet = b.kind === 'f'; w.on = true; busy++; inWork += mb; if (sheet) feed.sheet = true;
    w.load(w).then(im => { if (!sheet) store_(key, w.kind, im); wish.delete(key); }, () => { setTimeout(() => { wish.delete(key); dirty = true; wake(); }, 2500); }).finally(() => { busy--; inWork -= mb; if (sheet) feed.sheet = false; dirty = true; wake(); soon(); });
  }
}
// the opening only flies past, so it uses what is in start.webp and nothing else: the first screen stays light
const midAt = u => u.ma || (u.ma = `${X.m ? 'm' : 'p'}/${u.p}.webp`), tooMuch = (url, o) => mode === 'intro' && X.start && !inStart(url, o);
const midOf = (u, far) => !u.mid[1] || tooMuch(midAt(u), u.mid[0]) ? null : pic('m', u.i, () => bitmap(midAt(u), u.mid[0], u.mid[1]), u.C * 80 * 340 * 4 / 1e6, far);
const smallOf = (u, far) => !u.mid[1] || tooMuch(midAt(u), u.mid[0]) ? null : pic('q', u.i, async () => (await unpack(midAt(u), u.mid[0], u.mid[1], { w: u.C * 40, h: 170 }))[0], u.C * 40 * 170 * 4 / 1e6, far);
const hiOf = (u, k) => u.d && u.d.h && u.d.h[2 * k + 1] ? pic('h', u.i + '.' + k, () => bitmap(`h/${u.p}.webp`, u.d.h[2 * k], u.d.h[2 * k + 1])) : null;
const peek = k => { const c = have(k); return c && c.im; };
/* The sharp sheet of an episode is up to 7360 x 1340 pixels, 39 MB unpacked, and a phone shows a small part of it. So it is kept in pieces of about four paintings by a third of the height, with two pixels of overlap to hide the joins. */
const SW = 320, SH = 1340, TIER = 3, across = u => u.nx || (u.nx = Math.max(1, Math.round(u.C / 4)));
function cutOf(u, i) { const n = across(u), W = u.C * SW, a = i % n, b = i / n | 0, x0 = Math.max(0, Math.round(a * W / n) - 2), x1 = Math.min(W, Math.round((a + 1) * W / n) + 2), y0 = Math.max(0, Math.round(b * SH / TIER) - 2), y1 = Math.min(SH, Math.round((b + 1) * SH / TIER) + 2); return [x0, y0, x1 - x0, y1 - y0]; }
function fullOf(u, x0, y0, x1, y1, far, out) { // the pieces in memory of this part of the sheet (0 to 1), and a wish for the missing ones. True if none is missing
  const n = across(u), a0 = clamp(Math.floor(x0 * n), 0, n - 1), a1 = clamp(Math.floor(x1 * n), 0, n - 1), b0 = clamp(Math.floor(y0 * TIER), 0, TIER - 1), b1 = clamp(Math.floor(y1 * TIER), 0, TIER - 1); let miss = null;
  for (let b = b0; b <= b1; b++) for (let a = a0; a <= a1; a++) { const i = b * n + a, c = have('f' + u.i + '.' + i); if (c) out && out.push(c); else (miss = miss || []).push(i); }
  if (!miss) return true; if (far == null) return false; const url = u.fa || (u.fa = `p/${u.p}.webp`); if (!u.full[1] || tooMuch(url, u.full[0])) return false;
  const w = ask('f' + u.i, 'f', w => sheet(u, w.miss), 0, far); w.miss = miss; if (!w.on) w.mb = u.C * SW * SH * 4 / 1e6 + miss.length * SW * SH * u.C * 4 / 1e6 / n / TIER; return false;
}
async function sheet(u, L) { const cut = L.map(i => cutOf(u, i)), out = await unpack(u.fa, u.full[0], u.full[1], { cut }), W = u.C * SW; out.forEach((im, j) => { const [x, y, w, h] = cut[j]; store_('f' + u.i + '.' + L[j], 'f', im, [x / W, y / SH, (x + w) / W, (y + h) / SH]); }); }
const forget = kind => { for (const [k, c] of [...cache]) if (c.kind === kind) drop(k, c); };
const memory = () => ({ pictures: held, inWork, micro: micro ? heavy(micro) : 0, page: sheetMap ? heavy(sheetMap) : 0, screen: heavy(cv) }); // megabytes, for the tests
function data(u) { return u.dp || (u.dp = bytes(`p/${u.p}.webp`, u.dat[0], u.dat[1]).then(b => { u.d = JSON.parse(new TextDecoder().decode(b)); if (u.blank) u.d = { verses: u.d }; return u.d; }).catch(e => { u.dp = null; throw e; })); }
