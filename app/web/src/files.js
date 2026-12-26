'use strict';
/* ---------- files: one byte range at a time, or the whole file if the host does not do ranges ---------- */
let ranged = true; const wholes = new Map();
function whole(url, res) {
  let w = wholes.get(url);
  if (w) { if (res) res.body.cancel().catch(() => { }); wholes.delete(url); wholes.set(url, w); return w; }
  w = { parts: [], n: 0, done: false, wait: [] }; wholes.set(url, w);
  for (const [k, q] of wholes) { let n = 0; for (const v of wholes.values()) n += v.n; if (wholes.size <= 4 || n < 48e6) break; if (q !== w) wholes.delete(k); }
  w.get = (o, n) => new Promise((ok, no) => { w.wait.push([o, n, ok, no]); w.check(); });
  w.check = () => { w.wait = w.wait.filter(([o, n, ok, no]) => { if (w.n >= o + n) { const out = new Uint8Array(n); let p = 0; for (const c of w.parts) { const a = Math.max(o, p), b = Math.min(o + n, p + c.length); if (b > a) out.set(c.subarray(a - p, b - p), a - o); p += c.length; if (p >= o + n) break; } ok(out.buffer); return false; } if (w.done) { no(new Error('short file')); return false; } return true; }); };
  (async () => { try { const r = res || await fetch(url), rd = r.body.getReader(); for (; ;) { const { done, value } = await rd.read(); if (done) break; w.parts.push(value); w.n += value.length; w.check(); } } catch { wholes.delete(url); } w.done = true; w.check(); })();
  return w;
}
// start.webp holds, in the order they are needed, the pieces of the big packs that the opening shows. X.start = { 'pack:offset': [offset, bytes] }
const inStart = (url, o) => X && X.start && X.start[url + ':' + o];
async function bytes(url, o, n) {
  const s = inStart(url, o); if (s) try { return await whole('start.webp').get(s[0], s[1]); } catch { }
  if (!ranged) return whole(url).get(o, n);
  const r = await fetch(url, { headers: { Range: `bytes=${o}-${o + n - 1}` } });
  if (r.status === 206) return r.arrayBuffer();
  if (!r.ok) throw new Error('HTTP ' + r.status);
  ranged = false; return whole(url, r).get(o, n);
}
const bitmap = async (url, o, n) => createImageBitmap(new Blob([await bytes(url, o, n)], { type: 'image/webp' }));
