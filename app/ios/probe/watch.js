/* Runs before the app in the feasibility test: reports errors, turns of the phone, sound and frames to the test server. */
{
  const tell_ = (ev, more, path = '/log') => fetch(path, { method: 'POST', body: JSON.stringify({ ev, ...more }), keepalive: true }).then(r => r.text()).catch(() => '');
  const who = /Safari\//.test(navigator.userAgent) ? 'safari' : 'app', get = f => { try { return f(); } catch { return null; } };
  addEventListener('error', e => tell_('js-error', { who, text: e.message || 'could not load ' + (e.target.src || e.target.href), where: `${e.filename || ''}:${e.lineno || ''}` }), true);
  addEventListener('unhandledrejection', e => tell_('js-error', { who, text: 'unhandled: ' + e.reason }));
  for (const k of ['error', 'warn']) { const f = console[k]; console[k] = (...a) => { tell_('console', { who, text: a.join(' ') }); f.apply(console, a); }; }
  // hear what goes to the speaker
  let ear = null; const join = AudioNode.prototype.connect;
  AudioNode.prototype.connect = function (to, ...a) { if (to instanceof AudioDestinationNode && this !== ear) { if (!ear || ear.context !== to.context) { ear = to.context.createAnalyser(); join.call(ear, to); } join.call(this, ear); return to; } return join.call(this, to, ...a); };
  const loud = () => { if (!ear) return 0; const b = new Float32Array(ear.fftSize); ear.getFloatTimeDomainData(b); return +Math.sqrt(b.reduce((s, x) => s + x * x, 0) / b.length).toFixed(4); };
  // ?bless is a cure to try: load() inside an ordinary tap, so that Safari later lets a turn of the phone start the film with sound
  if (location.search === '?bless') { const bless = () => { const V = document.querySelectorAll('.mv-f video'); if (!V.length || get(() => movieState())) return; removeEventListener('pointerup', bless, true); V.forEach(v => v.load()); tell_('blessed', { who, players: V.length }); }; addEventListener('pointerup', bless, true); }
  let frames = 0; const count = () => { frames++; requestAnimationFrame(count); }; count();
  const shape = () => ({ w: innerWidth, h: innerHeight, full: !!document.fullscreenElement, fullable: !!document.fullscreenEnabled, turn: screen.orientation && screen.orientation.type, angle: window.orientation });
  addEventListener('orientationchange', () => tell_('turned', { who, by: 'orientationchange', ...shape() })); addEventListener('resize', () => tell_('turned', { who, by: 'resize', ...shape() }));
  if (screen.orientation) screen.orientation.addEventListener('change', () => tell_('turned', { who, by: 'screen.orientation', ...shape() }));
  document.addEventListener('visibilitychange', () => tell_('visible', { who, visible: document.visibilityState }));
  // movie mode: every change, at the frame in which it happens
  let was = null, t0 = 0; const now2 = () => Math.round(performance.now() - t0), here_ = () => ({ unit: get(() => pos.u.id), pos: get(() => +pos.t.toFixed(2)), mode: get(() => mode) });
  const movie = () => { const m = get(() => movieState()); if (!m) return null; const v = m.v, tip = document.querySelector('.mv-q'); return { shown: m.shown, closing: m.closing, hold: m.hold, quiet: !!m.quiet, muted: v.muted, tip: tip && !tip.hidden ? tip.textContent : '', loading: !document.querySelector('.mv-l').hidden, second: +m.second.toFixed(2), want: +m.want.toFixed(2), frame: +(m.frame || 0).toFixed(2), clock: +v.currentTime.toFixed(2), paused: v.paused, ready: v.readyState, stalls: m.stalls, tracks: v.audioTracks ? v.audioTracks.length : null, heard: v.webkitAudioDecodedByteCount ?? null, box: get(() => { const r = document.querySelector('.mv-f').getBoundingClientRect(); return [r.left, r.top, r.width, r.height].map(Math.round); }) }; };
  const tell2 = m => m ? ['shown', 'closing', 'hold', 'quiet', 'muted', 'tip', 'loading', 'paused', 'stalls'].map(k => m[k]).join() : ''; let left = null;
  const follow2 = () => { requestAnimationFrame(follow2); const m = movie(); if (tell2(m) === tell2(was)) return; if (m && !was) { t0 = performance.now(); left = null; } if (m && m.closing && left == null) left = { second: m.second, ...here_() }; tell_('movie', { who, ms: now2(), ...(m || { gone: true, left }), ...here_() }); was = m; }; follow2();
  setInterval(async () => {
    const c = await tell_('beat', { who, clock: Date.now() / 1000, frames, mode: get(() => mode), playing: get(() => playing), pos: get(() => pos.t), sound: get(() => AC && { state: AC.state, t: AC.currentTime, rate: AC.sampleRate }), loud: get(loud), canvas: get(() => cv.width + 'x' + cv.height), kept: get(() => cache.size), movie: movie() || undefined, watch: get(() => { const b = document.querySelector('.mw'); if (b.hidden) return false; const r = b.getBoundingClientRect(); return [r.left, r.top, r.width, r.height].map(Math.round); }), visible: document.visibilityState, ...shape() }, '/beat'); frames = 0;
    if (c) try { tell_('did', { who, code: c.slice(0, 80), gave: await (0, eval)(c) }); } catch (e) { tell_('js-error', { who, text: 'command: ' + e }); }
  }, 1000);
  /* Fill the app's picture cache to its own limits, with the largest pictures the fixture has. */
  window.probeFill = async f => {
    const P = X.parts[36].units, got = {}; let px = 0, n = 0; await Promise.all(P.map(data));
    const put = async (kind, count, load) => { got[kind] = 0; for (let i = 0; i < count; i++) { const im = await load(P[i % P.length], i); cx.drawImage(im, 0, 0, 40, 20); cache.set(kind + 'probe' + i, { im, at: Infinity, kind, born: 0 }); got[kind] += im.width * im.height * 4 / 1e6; n++; } };
    for (const k of ['m', 'f', 'h']) for (const [q, c] of cache) if (c.kind === k) { c.im.close(); cache.delete(q); }
    await put('m', caps.m, u => bitmap('p/36.webp', ...u.mid)); await put('f', f, u => bitmap('p/36.webp', ...u.full)); await put('h', caps.h, (u, i) => bitmap('h/36.webp', u.d.h[2 * i], u.d.h[2 * i + 1])); dirty = true;
    return { pictures: n, raw_mb: Math.round(got.m + got.f + got.h), m: Math.round(got.m), f: Math.round(got.f), h: Math.round(got.h) };
  };
}
