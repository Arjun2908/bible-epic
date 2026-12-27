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
/* ---------- unpacking: pictures are decoded beside the page, in a worker, so that no frame waits for one ---------- */
const asBlob = async (url, o, n) => new Blob([await bytes(url, o, n)], { type: 'image/webp' });
// job: nothing, or {cut: [[x, y, w, h]...]} for pieces of a big sheet, or {w, h} for a smaller copy. It gives a list of bitmaps.
async function unpackHere(b, job) {
  if (!job.cut) return [job.w ? await createImageBitmap(b, { resizeWidth: job.w, resizeHeight: job.h, resizeQuality: 'medium' }) : await createImageBitmap(b)];
  const im = await createImageBitmap(b), out = []; for (const c of job.cut) out.push(await createImageBitmap(im, c[0], c[1], c[2], c[3])); im.close(); return out;
}
let hand = null, handNo = 0; const jobs = new Map();
// The worker also fetches a picture that is asked for by its place in a pack, and keeps the last 12 MB of packed pictures, so that one that comes back is not fetched again.
function workerBody() {
  const kept = new Map(); let n = 0;
  const get = async (url, o, len) => { const k = url + o; let b = kept.get(k); if (b) { kept.delete(k); kept.set(k, b); return b; } const r = await fetch(url, { headers: { Range: `bytes=${o}-${o + len - 1}` } }); if (r.status !== 206) { r.body && r.body.cancel().catch(() => { }); throw 0; } b = new Blob([await r.arrayBuffer()], { type: 'image/webp' }); if (b.size !== len) throw 0; kept.set(k, b); n += len; for (const [q, v] of kept) { if (n < 12e6 || v === b) break; kept.delete(q); n -= v.size; } return b; };
  onmessage = async e => { const { id, b, at, job } = e.data; try { const out = await unpackHere(b || await get(...at), job); postMessage({ id, out }, out); } catch { postMessage({ id }); } };
}
function beside(what, job) {
  if (hand === null) try {
    hand = new Worker(URL.createObjectURL(new Blob([unpackHere + '\n(' + workerBody + ')()'], { type: 'text/javascript' })));
    hand.onmessage = e => { const { id, out } = e.data, j = jobs.get(id); jobs.delete(id); if (j) out ? j.ok(out) : j.no(new Error('picture')); };
    hand.onerror = () => { hand = false; for (const j of jobs.values()) j.no(new Error('worker')); jobs.clear(); };
  } catch { hand = false; }
  return hand ? new Promise((ok, no) => { jobs.set(++handNo, { ok, no }); hand.postMessage({ id: handNo, ...what, job }); }) : Promise.reject(new Error('no worker'));
}
const full_ = {}; // pack -> its full address, which a worker needs
async function unpack(url, o, n, job = {}) { // a list of bitmaps. A page that may not start a worker, or a host without byte ranges, does it here
  if (ranged && hand !== false && !inStart(url, o)) try { return await beside({ at: [full_[url] || (full_[url] = new URL(url, document.baseURI).href), o, n] }, job); } catch { }
  const b = await asBlob(url, o, n); if (hand !== false) try { return await beside({ b }, job); } catch { } return unpackHere(b, job);
}
const bitmap = async (url, o, n) => (await unpack(url, o, n))[0];
