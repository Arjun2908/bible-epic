'use strict';
/* ---------- picture cache: newest wish first, forget what is no longer on screen ---------- */
const cache = new Map(), wish = new Map(); let busy = 0;
const caps = { m: 110, f: 8, h: 26, e: 24 };
function pic(kind, key, load) {
  const k = kind + key, c = cache.get(k);
  if (c) { c.at = frame; return c.im; }
  if (!wish.has(k)) wish.set(k, { kind, load, at: frame, on: false }); else wish.get(k).at = frame;
  return null;
}
function feed() {
  while (busy < 6) {
    let bk = null, b = null;
    for (const [k, w] of wish) { if (w.on) continue; if (frame - w.at > 40) { wish.delete(k); continue; } if (!b || w.at > b.at || (w.at === b.at && w.kind === 'h')) { b = w; bk = k; } }
    if (!b) return;
    b.on = true; busy++;
    b.load().then(im => { cache.set(bk, { im, at: frame, kind: b.kind, born: performance.now() }); wish.delete(bk); trim(b.kind); }, () => { setTimeout(() => wish.delete(bk), 2500); }).finally(() => { busy--; dirty = true; });
  }
}
const heavy = im => (im.width || 0) * (im.height || 0) * 4 / 1e6; // megabytes a picture takes once unpacked
function lighten() { // phones end a page that uses too much memory: keep the unpacked pictures under a limit, oldest and largest first
  const max = matchMedia('(pointer: coarse)').matches && Math.min(screen.width, screen.height) < 600 ? 200 : 700; let sum = 0; for (const [, c] of cache) sum += heavy(c.im); if (sum <= max) return;
  const a = [...cache].filter(x => frame - x[1].at > 2).sort((x, y) => (frame - y[1].at) * heavy(y[1].im) - (frame - x[1].at) * heavy(x[1].im)); for (const [k, c] of a) { if (sum <= max) break; sum -= heavy(c.im); c.im.close && c.im.close(); cache.delete(k); }
}
function trim(kind) { lighten(); const a = [...cache].filter(x => x[1].kind === kind); if (a.length <= caps[kind]) return; a.sort((x, y) => x[1].at - y[1].at); for (const [k, c] of a.slice(0, a.length - caps[kind])) if (frame - c.at > 2) { c.im.close && c.im.close(); cache.delete(k); } }
// the opening only flies past, so it uses what is in start.webp and nothing else: the first screen stays light
const midAt = u => `${X.m ? 'm' : 'p'}/${u.p}.webp`, tooMuch = (url, o) => mode === 'intro' && X.start && !inStart(url, o);
const midOf = u => tooMuch(midAt(u), u.mid[0]) ? null : pic('m', u.i, () => bitmap(midAt(u), u.mid[0], u.mid[1]));
const fullOf = u => tooMuch(`p/${u.p}.webp`, u.full[0]) ? null : pic('f', u.i, () => bitmap(`p/${u.p}.webp`, u.full[0], u.full[1]));
const hiOf = (u, k) => u.d && u.d.h && u.d.h[2 * k + 1] ? pic('h', u.i + '.' + k, () => bitmap(`h/${u.p}.webp`, u.d.h[2 * k], u.d.h[2 * k + 1])) : null;
const peek = k => { const c = cache.get(k); return c && c.im; };
function data(u) { return u.dp || (u.dp = bytes(`p/${u.p}.webp`, u.dat[0], u.dat[1]).then(b => { u.d = JSON.parse(new TextDecoder().decode(b)); if (u.blank) u.d = { verses: u.d }; return u.d; }).catch(e => { u.dp = null; throw e; })); }
