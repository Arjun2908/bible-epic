'use strict';
/* ---------- voice: short pieces of narration joined without a gap ---------- */
let AC = null, vo = null;
const RATE = 24000, LEAD = 1105; // an mp3 starts with this many samples of silence, which some browsers remove and some do not
const sound = new Map();
let LOUD = {}; on('ready', () => fetch('loudness.json').then(r => r.ok ? r.json() : {}).then(j => { LOUD = j; }, () => { })); // decibels to add per episode, so none is louder than the next
function wakeAudio() { try { if (!AC) { AC = new (window.AudioContext || window.webkitAudioContext)({ sampleRate: 24000 }); if (navigator.audioSession) navigator.audioSession.type = 'playback'; } if (AC.state !== 'running') AC.resume(); } catch { AC = null; } }
let lim = null; const limiter = c => { const q = c.createDynamicsCompressor(); q.threshold.value = -6; q.knee.value = 3; q.ratio.value = 20; q.attack.value = .002; q.release.value = .12; q.connect(c.destination); return q; }, OUT = () => lim && lim.context === AC ? lim : lim = limiter(AC); // holds the few loud peaks
function piece(u, i) { const k = u.i + '.' + i; let p = sound.get(k); if (!p) { const c = u.d.a[i]; p = bytes(`a/${u.p}.webp`, c[1], c[2]).then(b => AC.decodeAudioData(b)); p.catch(() => sound.delete(k)); sound.set(k, p); while (sound.size > 5) sound.delete(sound.keys().next().value); } return p; }
// a piece is [start in the episode, offset, bytes, true samples, samples too many if nothing is removed]: the decoded length tells what this browser did
function lead(b, c) { if (!c[3]) return 0; const over = b.duration * RATE - c[3]; return over < 850 ? 0 : (over < c[4] + 288 ? LEAD : LEAD + 576) / RATE; }
function speak(u, t) {
  hush(); const me = vo = { u, t, wait: true, node: [] };
  if (!AC || !u.d.a || !u.d.a.length) { me.wait = false; me.silent = performance.now() - t * 1000; return; }
  (async () => {
    const A = u.d.a; let i = 0; while (i + 1 < A.length && A[i + 1][0] <= t) i++;
    let when = 0, from = t;
    for (; i < A.length; i++) {
      let b; try { b = await piece(u, i); } catch { if (vo === me) { me.wait = false; me.silent = performance.now() - from * 1000; } return; }
      if (vo !== me) return; const n = AC.createBufferSource(); n.buffer = b; const g = AC.createGain(); g.gain.value = Math.pow(10, (LOUD[u.id] || 0) / 20); n.connect(g); g.connect(OUT()); const at = Math.max(when, AC.currentTime + .03), end = i + 1 < A.length ? A[i + 1][0] : u.s, off = Math.max(0, from - A[i][0]) + lead(b, A[i]); if (A[i][3]) n.start(at, off, Math.max(0, end - from)); else n.start(at, off); me.node.push(n);
      (me.q = me.q || []).push([at, from]); me.wait = false; when = at + (end - from); from = end;
      if (i + 1 < A.length) piece(u, i + 1).catch(() => { }); while (vo === me && AC.currentTime < when - 12) await new Promise(r => setTimeout(r, 400)); if (vo !== me) return;
    }
  })();
}
function hush() { if (vo) { for (const n of vo.node) try { n.stop(); } catch { } vo = null; } }
function clock() { if (!vo) return pos.t; if (vo.wait) return vo.t; if (vo.silent != null) return vo.t = (performance.now() - vo.silent) / 1000; const now = AC.currentTime; let c = null; for (const q of vo.q) if (q[0] <= now) c = q; if (!c) return vo.t; let t = c[1] + now - c[0]; return vo.t = t; }
