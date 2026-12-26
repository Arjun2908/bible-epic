'use strict';
/* ---------- voice: short pieces of narration joined without a gap ---------- */
let AC = null, vo = null;
const sound = new Map();
function wakeAudio() { try { if (!AC) { AC = new (window.AudioContext || window.webkitAudioContext)({ sampleRate: 24000 }); if (navigator.audioSession) navigator.audioSession.type = 'playback'; } if (AC.state !== 'running') AC.resume(); } catch { AC = null; } }
function piece(u, i) { const k = u.i + '.' + i; let p = sound.get(k); if (!p) { const c = u.d.a[i]; p = bytes(`a/${u.p}.webp`, c[1], c[2]).then(b => AC.decodeAudioData(b)); p.catch(() => sound.delete(k)); sound.set(k, p); while (sound.size > 5) sound.delete(sound.keys().next().value); } return p; }
function speak(u, t) {
  hush(); const me = vo = { u, t, wait: true, node: [] };
  if (!AC || !u.d.a || !u.d.a.length) { me.wait = false; me.silent = performance.now() - t * 1000; return; }
  (async () => {
    const A = u.d.a; let i = 0; while (i + 1 < A.length && A[i + 1][0] <= t) i++;
    let when = 0, from = t;
    for (; i < A.length; i++) {
      let b; try { b = await piece(u, i); } catch { if (vo === me) { me.wait = false; me.silent = performance.now() - from * 1000; } return; }
      if (vo !== me) return; const n = AC.createBufferSource(); n.buffer = b; n.connect(AC.destination); const at = Math.max(when, AC.currentTime + .03), off = Math.max(0, from - A[i][0]); n.start(at, off); me.node.push(n);
      (me.q = me.q || []).push([at, from]); me.wait = false; const end = i + 1 < A.length ? A[i + 1][0] : u.s; when = at + (end - from); from = end;
      if (i + 1 < A.length) piece(u, i + 1).catch(() => { }); while (vo === me && AC.currentTime < when - 12) await new Promise(r => setTimeout(r, 400)); if (vo !== me) return;
    }
  })();
}
function hush() { if (vo) { for (const n of vo.node) try { n.stop(); } catch { } vo = null; } }
function clock() { if (!vo) return pos.t; if (vo.wait) return vo.t; if (vo.silent != null) return vo.t = (performance.now() - vo.silent) / 1000; const now = AC.currentTime; let c = null; for (const q of vo.q) if (q[0] <= now) c = q; if (!c) return vo.t; let t = c[1] + now - c[0]; return vo.t = t; }
