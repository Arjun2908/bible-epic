'use strict';
/* Movie mode: the finished film, full screen, from any moment. Owner: agent movie. Contract: CONTRACTS.md, "Movie mode".
   openMovie(u, t), closeMovie(). canWatch(u) says whether to offer the film; the hook 'films' tells when that changes. */
const [openMovie, closeMovie, canWatch, movieState] = (() => {
  const URL_ = 'films.json', FADE = 3000, SLOW = 2000, DEAD = 25000, STALL = 8000, LAPSE = 50 * 60000;
  let films = null, spot = new Map(), ok = false, busyProbe = false, again = 0, tries = 0, M = null, R = null, side = innerWidth > innerHeight;
  const phone = () => matchMedia('(pointer:coarse)').matches && Math.min(innerWidth, innerHeight) <= 520;

  /* An iPhone opens a film only when the page says what it is, so every film goes in as a typed <source>. Then a film that cannot be
     opened gives its error on the <source>, not on the video, and the video has no src of its own. Never set video.src. */
  const clear = v => { for (const q of [...v.children]) { q.onerror = null; q.remove(); } v.removeAttribute('src'); };
  const put = (v, url, bad) => { clear(v); const q = document.createElement('source'); q.type = 'video/mp4'; q.src = url; q.onerror = bad; v.append(q); v.load(); };

  /* ---------- can films play here? A small, silent question: the head of the shortest film, never more ---------- */
  async function list() { if (films) return films; const r = await fetch(URL_); if (!r.ok) throw new Error('HTTP ' + r.status); const F = await r.json(); F.forEach((f, i) => f.units.forEach((a, j) => spot.set(a[0], [i, j]))); return films = F; }
  async function probe() {
    if (ok || busyProbe || performance.now() < again) return; busyProbe = true; again = performance.now() + 20000; const v = document.createElement('video');
    try {
      if (!v.canPlayType('video/mp4; codecs="avc1.640028, mp4a.40.2"')) { again = Infinity; return; }
      const f = (await list()).reduce((a, b) => b.s < a.s ? b : a);
      ok = await new Promise(done => {
        const no = () => done(false); v.onloadedmetadata = () => done(v.videoWidth > 0); v.onerror = no; setTimeout(done, 45000, false);
        v.onsuspend = () => setTimeout(() => { if (!v.readyState && v.networkState === 1) done(true); }, 3000); // the browser saves data and waits for a tap; a blocked film gives an error instead
        v.muted = true; v.preload = 'metadata'; put(v, f.url, no);
      });
    } catch { } finally { v.onerror = v.onsuspend = null; clear(v); v.load(); busyProbe = false; if (ok) tries = 0; else if (again < Infinity && tries < 4) { clearTimeout(probe.t); probe.t = setTimeout(() => { again = 0; offer(); }, 8000 * 3 ** tries++); } offer(); tell('films', ok); } // ask again after 8, 24, 72 and 216 seconds, then only when the network returns
  }
  const can = u => { if (!ok) probe(); return ok && !!u && spot.has(u.id); };

  /* ---------- the Watch button, on the corner of the painting ---------- */
  const icon = (d, box = 24) => { const N = 'http://www.w3.org/2000/svg', s = document.createElementNS(N, 'svg'), p = document.createElementNS(N, 'path'); s.setAttribute('viewBox', `0 0 ${box} ${box}`); s.setAttribute('aria-hidden', 'true'); p.setAttribute('d', d); s.append(p); return s; };
  const btn = el('button', 'mw'); btn.hidden = true; btn.append(icon('M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5'), 'Watch'); btn.setAttribute('aria-label', 'Watch the film from here'); btn.onclick = () => open(pos.u, pos.t); $('walk').before(btn);
  const seat = u => { const f = frameFor(u, 0), w = rect(u, 0).w * f.z, a = big ? W - 410 : W; return { x: a / 2, y: f.bottom - w * 9 / 32, w, b: f.bottom }; }; // where the painting hangs while walking, in screen pixels
  function offer() { const u = pos.u, y = mode === 'walk' && !scene && u && !u.blank && can(u); btn.hidden = !y; if (y) { const s = seat(u); btn.style.left = s.x + s.w / 2 + 'px'; btn.style.top = s.b + 'px'; } }

  /* ---------- the room: built once, when the app is ready. An iPhone gives a film its sound without a tap, as when the phone is turned,
     only if the player was on the page at an earlier tap ---------- */
  function room() {
    if (R) return R; const e = (t, c, p, x) => { const n = el(t, c, x); if (p) p.append(n); return n; }; const o = { on: false };
    o.root = e('section'); o.root.id = 'mv'; o.root.hidden = true; o.root.tabIndex = -1; o.root.setAttribute('role', 'dialog'); o.root.setAttribute('aria-modal', 'true'); o.root.setAttribute('aria-label', 'The film');
    o.bg = e('div', 'mv-bg', o.root); o.f = e('div', 'mv-f', o.root); o.vids = [0, 1].map(() => { const v = e('video', '', o.f); v.playsInline = true; v.setAttribute('playsinline', ''); v.preload = 'auto'; v.tabIndex = -1; listen(v); return v; });
    o.pic = e('canvas', '', o.f); o.pic.width = 1280; o.pic.height = 720; o.px = o.pic.getContext('2d');
    o.o = e('div', 'mv-o', o.root); const top = e('div', 'mv-t mv-c', o.o); o.back = e('button', 't', top); o.back.append(icon('M12.5 4 6.5 10l6 6', 20), 'Leave the film'); o.title = e('p', '', top);
    o.tag = e('div', 'mv-g', o.o); o.tag.setAttribute('role', 'status'); o.load = e('p', 'mv-l', o.o, 'Loading the film'); o.load.setAttribute('role', 'status'); o.load.hidden = true;
    o.turn = e('p', 'mv-l mv-n', o.o, 'Turn your phone'); o.turn.hidden = true; o.turn.setAttribute('aria-hidden', 'true'); o.tip = e('p', 'mv-l mv-q', o.o); o.tip.setAttribute('role', 'status'); o.tip.hidden = true;
    const mid = e('div', 'mv-m mv-c', o.o), b = (d, t) => { const x = e('button', 'i', mid); x.append(icon(d)); x.setAttribute('aria-label', t); return x; }; o.prev = b('M15 5l-7 7 7 7', 'Previous painting'); o.go = b(PAUSE, 'Pause'); o.go.className = 'go'; o.next = b('M9 5l7 7-7 7', 'Next painting');
    o.bar = e('div', 'mv-s mv-c', o.o); o.bar.tabIndex = 0; o.bar.setAttribute('role', 'slider'); o.bar.setAttribute('aria-label', 'Place in the film'); o.strip = e('canvas', '', o.bar); o.sx = o.strip.getContext('2d'); o.mark = e('i', '', o.bar); o.ref = e('p', '', o.bar);
    o.back.onclick = close; o.go.onclick = () => { toggle(); wake(); }; o.prev.onclick = () => { step_(-1); wake(); }; o.next.onclick = () => { step_(1); wake(); };
    hand(o); document.body.append(o.root); return R = o;
  }
  function fitRoom() { // on an upright phone the film lies along the phone, so it fills the screen; the bars are at its short ends
    const rot = phone() && innerHeight > innerWidth, w = rot ? innerHeight : innerWidth, h = rot ? innerWidth : innerHeight, fw = Math.min(w, h * 16 / 9); M.g = { rot, w, h, fw, base: `translate(-50%,-50%) rotate(${rot ? 90 : 0}deg)` };
    R.f.style.width = fw + 'px'; R.f.style.height = fw * 9 / 16 + 'px'; R.f.style.transform = R.o.style.transform = M.g.base; R.o.style.width = w + 'px'; R.o.style.height = h + 'px'; R.root.classList.toggle('rot', rot); R.root.classList.toggle('short', h <= 520 && fw * 9 / 16 > h - 60); if (!rot) R.turn.hidden = true; M.strip = 0; layStrip();
  }
  const hung = () => { const s = M.seat && M.u ? seat(M.u) : { x: innerWidth / 2, y: innerHeight / 2, w: innerWidth * .8 }; return `translate(calc(-50% + ${s.x - innerWidth / 2}px),calc(-50% + ${s.y - innerHeight / 2}px)) rotate(0deg) scale(${s.w / M.g.fw})`; };
  const glide = (n, a, ms) => n.animate(a, { duration: RM ? 1 : ms, easing: 'cubic-bezier(.45,0,.15,1)', fill: 'forwards' });
  const settled = p => Promise.race([Promise.resolve(p).catch(() => { }), new Promise(r => setTimeout(r, 350))]);

  /* ---------- where a film second is in the story, and back ---------- */
  function locate(f, s) { const L = films[f].units; let j = 0; while (j + 1 < L.length && L[j + 1][1] <= s) j++; const [id, at, n] = L[j]; return { u: unit(id), t: clamp(s - at, 0, n - .05), in: s >= at && s <= at + n }; }
  const byId = new Map(), unit = id => { if (!byId.size) for (const u of U) byId.set(u.id, u); return byId.get(id); };
  const shotAt = (u, t) => { const S = u.d.shots; let s = 0; while (s + 1 < S.length && S[s + 1][0] <= t) s++; return s; };
  const picAt = (u, t) => u.d ? u.d.shots[shotAt(u, t)][2] : clamp(Math.floor(t / u.s * u.N), 0, u.N - 1);
  const after = (f, d) => { const n = films[f + d]; return n && n.id.split('-')[0] === films[f].id.split('-')[0] ? f + d : -1; }; // the Story and the Companion are two rows; neither runs into the other
  const begin = f => films[f].units[0][1] + 1.5; // past the slow fade from the title
  const now_ = () => M.shown ? M.v.currentTime : M.want;

  /* ---------- the painting that covers every wait ---------- */
  function cover(s, soft) { M.cov = { s, done: false }; M.soft = !!soft; R.pic.classList.remove('off'); drawCover(); }
  function drawCover() {
    const c = M.cov; if (!c || c.done) return; const { u, t } = locate(M.f, c.s), k = picAt(u, t), g = R.px; let im = u.d && hiOf(u, k); c.done = !!im;
    if (im) { const q = u.d.shots[shotAt(u, t)], z = 1 - (RM || !M.first ? 0 : .07 * clamp((t - q[0]) / Math.max(4, q[1] - q[0]), 0, 1)), iw = im.width * z, ih = iw * 9 / 16; g.drawImage(im, (im.width - iw) * (k % 2 ? .75 : .25), clamp((im.height * z - ih) * .22 + im.height * (1 - z) * .35, 0, im.height - ih), iw, ih, 0, 0, 1280, 720); return; }
    const s = source(u, 400), r = rect(u, k); if (s && c.src !== s[0]) { c.src = s[0]; const tw = s[3] / r.n, th = s[4] / ROWS, w = th * 16 / 9; g.drawImage(s[0], s[1] + r.c * tw + (tw - w) / 2, s[2] + r.r * th, w, th, 0, 0, 1280, 720); } if (u.d && u.d.h && !u.d.h[2 * k + 1] && u.full[1] && s && s[3] > 700) c.done = true;
  }
  function reveal() { if (M.shown) return; M.shown = true; M.tries = 0; M.first = false; M.cov = null; M.since = 0; R.pic.classList.add('off'); for (const v of R.vids) v.classList.toggle('cur', v === M.v); const old = R.vids.find(v => v !== M.v); if (old.film >= 0 && old !== M.nextV) empty(old); }

  /* ---------- the two video players: one plays, the other gets the next film ready ---------- */
  const empty = v => { v.film = -1; v.pause(); clear(v); v.load(); }, stale = v => Date.now() - v.got > LAPSE; // a film's address works for about an hour
  const fill = (v, f) => { v.film = f; v.shownAt = -9; v.got = Date.now(); put(v, films[f].url, () => v.broke()); };
  function listen(v) {
    v.film = -1; const mine = () => M && M.v === v && !M.closing;
    const seen = t => { if (mine() && !M.shown && !v.seeking && M.drag == null && Math.abs(t - M.want) < 1.5) reveal(); };
    if (v.requestVideoFrameCallback) { const f = (n, m) => { v.shownAt = m.mediaTime; seen(m.mediaTime); v.requestVideoFrameCallback(f); }; v.requestVideoFrameCallback(f); }
    v.addEventListener('timeupdate', () => { if (v.readyState > 2 && (!v.requestVideoFrameCallback || v.currentTime > M?.want + .4)) seen(v.currentTime); }); v.addEventListener('seeked', () => { const at = M && M.want, f = v.film; if (!v.requestVideoFrameCallback) { requestAnimationFrame(() => { if (v.readyState > 1) seen(v.currentTime); }); return; } seen(v.shownAt); setTimeout(() => { if (v.paused && M && M.want === at && v.film === f && v.readyState > 1) seen(v.currentTime); }, 1200); }); // 'seeked' alone does not mean that a picture is on the screen: in WebKit it was still black. A paused film shows its one new frame before it says that it has arrived
    v.addEventListener('loadedmetadata', () => { if (mine() && Math.abs(v.currentTime - M.want) > .5) v.currentTime = M.want; });
    v.addEventListener('progress', () => { if (mine()) M.heard = performance.now(); });
    v.addEventListener('waiting', () => { if (mine() && !M.since) M.since = M.heard = performance.now(); }); v.addEventListener('playing', () => { if (mine() && M.shown) M.since = 0; });
    for (const n of ['play', 'pause']) v.addEventListener(n, () => { if (!mine()) return; if (M.shown && M.drag == null && !v.ended) M.hold = v.paused; look(); }); // a phone call or the keys on a headset pause a film too
    v.addEventListener('ended', () => { if (!mine()) return; const n = after(M.f, 1); n < 0 ? finale() : go(n, 0); });
    v.broke = () => { if (v === M?.nextV) { M.nextV = null; empty(v); return; } if (!mine() || v.film < 0) return; if (M.tries++ < 1) again_(); else fail(); }; // ask once more before giving up: the address may only have lapsed
    v.addEventListener('error', () => v.broke());
  }
  function load(v, f, s) { M.want = s; M.since = M.heard = M.moved = performance.now(); fill(v, f); v.currentTime = s; }
  function again_() { const s = now_(); M.shown = false; load(M.v, M.f, s); cover(s); if (!M.hold) run(); } // the same film from its lasting address, at the same second
  function run() { // with sound if the browser lets us; if not, moving and silent, and the first tap brings the sound
    const v = M.v, m = M, mine = () => m === M && v === m.v && !m.closing, no = e => mine() && e.name === 'NotAllowedError'; M.hold = false; if (M.quiet) v.muted = true;
    v.play().then(() => { if (mine()) M.tap = false; }, e => { if (!no(e)) return; v.muted = true; M.quiet = true; v.play().then(() => { if (mine()) M.tap = false; }, e => { if (!no(e)) return; M.quiet = false; v.muted = false; M.tap = M.hold = true; look(); wake(); }); });
  }
  function loud() { const v = M.v, m = M; M.quiet = false; v.muted = false; v.play().catch(e => { if (m === M && v === m.v && e.name === 'NotAllowedError') { v.muted = M.quiet = true; v.play().catch(() => { }); } }); }
  function go(f, s) { // to any second of any film, playing on if it was playing
    const play = !M.hold; if (f === M.f && M.v.film === f && !stale(M.v)) { s = clamp(s, 0, films[f].s - .5); M.want = s; M.shown = false; M.since = M.heard = M.moved = performance.now(); M.v.currentTime = s; if (play) run(); return; }
    const n = M.nextV, old = M.v, cut = s > 0 || !play; M.f = f; M.shown = false; M.first = false; M.nextV = null; strip0(); fetchData(); if (cut) cover(s);
    if (n && n.film === f && !stale(n)) { M.v = n; n.muted = !!M.quiet; old.pause(); M.want = s; M.since = M.heard = M.moved = performance.now(); if (cut) n.currentTime = M.want = Math.max(s, .05); if (play) n.play().catch(() => { if (!M || M.v !== n || M.closing) return; M.v = old; load(old, f, s); run(); }); return; } // a phone may refuse sound from a player that was never tapped: then use the one that was
    if (n) empty(n); load(old, f, s); if (play) run();
  }
  function fail() { const never = !M.ever; ok = false; again = 0; close(); toast(never ? 'The film could not be played. You are back at the same painting.' : 'The film stopped loading. Your place is kept.'); probe(); }
  async function alive() { // a player says nothing while the head of a film trickles in, so ask the server itself: if it answers, the line is slow, not broken
    if (M.asking) return; const m = M, c = new AbortController(), t = setTimeout(() => c.abort(), 20000); m.asking = true; let yes = false;
    try { await fetch(films[m.f].url, { method: 'HEAD', mode: 'no-cors', cache: 'no-store', signal: c.signal }); yes = true; } catch { } clearTimeout(t); m.asking = false; if (M !== m || m.closing || !m.since || m.hold) return; if (yes) m.heard = performance.now(); else fail();
  }
  function watch(now, v) { // an iPhone does not say that an address has lapsed, the film just stands still. So watch its clock
    const t = v.currentTime, B = v.buffered; let b = 0; for (let i = 0; i < B.length; i++) if (B.start(i) <= t + .5 && B.end(i) > b) b = B.end(i);
    if (M.hold || M.drag != null || document.hidden) M.moved = now; if (t !== M.ct) { M.ct = t; M.moved = now; if (M.stalls && M.shown && now - M.fresh > 20000) M.stalls = 0; } if (b !== M.bf) { M.bf = b; M.heard = now; }
    if (M.shown && now - M.moved > 1500 && !M.since) M.since = M.moved; if (M.since && M.shown && now - M.moved < 400 && v.readyState > 2 && !v.seeking) M.since = 0;
    if (v.readyState < 1 || now - (b - t > 5 ? M.moved : Math.max(M.moved, M.heard)) < STALL * 2 ** M.stalls) return false; // data still comes in: a slow line, let it be
    if (M.stalls++ > 3) fail(); else { M.fresh = now; again_(); } return true;
  }
  async function fetchData() { const f = M.f; for (const [id] of films[f].units) { if (!M || M.f !== f) return; try { await data(unit(id)); } catch { } } if (M && M.f === f) M.strip = 0; }

  /* ---------- in and out ---------- */
  const theme = document.querySelector('meta[name=theme-color]'), own = theme && theme.content, bars = c => { if (theme) theme.content = c || own; }; // an iPhone page cannot hide the browser's bars, so they turn black with the film
  function open(u = pos.u, t = pos.t) {
    if (M || !can(u)) return false; const [f, j] = spot.get(u.id), a = films[f].units[j], s = a[1] + clamp(t || 0, 0, a[2] - .05); if (handFilm(f, s, u, { films, locate, picAt, seat, still })) return true; const o = room();
    const walked = mode === 'walk' && !scene && pos.u === u; if (scene) leaveScene(); stop(); closeSheet(true); settle();
    M = { f, u, v: o.vids[0], want: s, shown: false, first: true, tries: 0, seat: walked, keep: walked, stop: stopAt, turned: innerWidth > innerHeight, k: -1, stalls: 0, fresh: 0, quiet: false, back: walked ? backTo : null, born: performance.now(), heard: performance.now() }; mode = 'movie'; side = M.turned;
    btn.hidden = true; pos.u = u; pos.t = t; for (const v of o.vids) v.muted = false; load(M.v, f, s); run(); // inside the tap, so the sound is allowed
    o.vids.forEach(v => v.classList.toggle('cur', v === M.v)); o.root.classList.remove('on', 'out'); o.root.hidden = false; o.f.getAnimations().concat(o.bg.getAnimations(), o.root.getAnimations()).forEach(x => x.cancel()); fitRoom(); cover(s); o.f.style.transform = hung(); o.bg.style.opacity = 0; strip0(); look(); bars('#000'); const m = M;
    data(u).catch(() => { }); let fs; if (document.fullscreenEnabled && !document.fullscreenElement) fs = document.documentElement.requestFullscreen({ navigationUI: 'hide' }).then(() => { m.fs = true; if (M !== m || m.closing) document.exitFullscreen().catch(() => { }); }); else m.fs = !!document.fullscreenElement;
    settled(fs).then(() => { if (M !== m || m.closing) return; fitRoom(); const from = hung(); o.bg.style.opacity = 1; glide(o.f, { transform: [from, M.g.base] }, 720).finished.then(x => { x.cancel(); if (M === m && !m.closing) { document.body.classList.add('mv'); o.root.focus({ preventScroll: true }); fetchData(); hint(); } }, () => { }); glide(o.bg, { opacity: [0, 1] }, 460).finished.then(x => x.cancel(), () => { }); });
    requestAnimationFrame(tick); return true;
  }
  function close() {
    if (!M || M.closing) return; const m = M, s = now_(), { u, t } = locate(M.f, s), k = picAt(u, t), o = R; m.closing = true; m.u = u; m.seat = true; m.left = s; m.v.pause(); if (m.nextV) empty(m.nextV);
    document.body.classList.remove('mv'); o.root.classList.remove('on'); o.root.classList.add('out'); o.load.hidden = true; pos.u = u; pos.t = t; if (!focus || focus.u !== u || focus.k !== k) focus = null; bars(); enter(u, k, { t, keep: m.keep, back: m.back }); stopAt = m.stop || null; still(); here = { i: u.i, k, t }; store.set('here', here);
    const fs = m.fs && document.fullscreenElement ? document.exitFullscreen() : null;
    settled(fs).then(() => { still(); const now = getComputedStyle(o.f).transform, b = getComputedStyle(o.bg).opacity; fitRoom(); const to = hung(); glide(o.bg, { opacity: [b, 0] }, 420); return glide(o.f, { transform: [now === 'none' ? m.g.base : now, to] }, 460).finished; }).then(() => glide(o.root, { opacity: [1, 0] }, 180).finished).catch(() => { }).then(() => { o.root.hidden = true; for (const n of [o.root, o.bg, o.f]) n.getAnimations().forEach(x => x.cancel()); o.vids.forEach(empty); M = null; side = innerWidth > innerHeight; offer(); if (!btn.hidden) btn.focus({ preventScroll: true }); });
  }
  function still() { const f = pos.u && focus && frameFor(focus.u, focus.k); if (!f) return; fly = vel = null; Object.assign(cam, f); focus.f = 1; prev = null; document.documentElement.style.setProperty('--wt', Math.round(f.bottom - 26) + 'px'); dirty = true; } // the canvas waits behind the film with the painting already in its place

  function hint() { if (!M.g.rot || store.get('turned', 0)) return; store.set('turned', 1); R.turn.hidden = false; setTimeout(() => R.turn.hidden = true, 3200); } // once on this device, along the film, so that it reads after the turn
  function finale() { // the end of a row: the film dissolves and the camera draws back until the whole Bible is in sight
    bars(); const m = M, o = R, { u, t } = locate(M.f, now_()), k = picAt(u, t); m.closing = true; m.v.pause(); if (m.nextV) empty(m.nextV); document.body.classList.remove('mv'); o.root.classList.remove('on'); o.root.classList.add('out'); o.load.hidden = true;
    pos.u = u; pos.t = t; here = { i: u.i, k, t }; store.set('here', here); focus = { u, k, f: 1, drift: 1 }; stopAt = null; still();
    settled(m.fs && document.fullscreenElement ? document.exitFullscreen() : null).then(() => { still(); glow(null); if (arcs) arcs.off = true; leave(); overview(7000); return glide(o.root, { opacity: [1, 0] }, 2400).finished; }).catch(() => { }).then(() => { o.root.hidden = true; for (const n of [o.root, o.bg, o.f]) n.getAnimations().forEach(x => x.cancel()); o.vids.forEach(empty); M = null; side = innerWidth > innerHeight; offer(); document.activeElement && document.activeElement.blur(); });
  }

  /* ---------- while it plays ---------- */
  function tick(now) {
    if (!M || M.closing) return; requestAnimationFrame(tick); const v = M.v, s = M.drag ?? now_(), { u, t, in: inside } = locate(M.f, s); if (watch(now, v)) return; drawCover();
    if (M.shown) M.ever = true; else if (M.soft && M.cov == null) cover(M.want);
    if (u !== M.u || !M.titled) { M.u = u; M.titled = true; R.title.textContent = u.title; } pos.u = u; pos.t = t;
    const k = u.d ? picAt(u, t) : -1; if (k >= 0 && M.shown && M.drag == null && M.k !== u.g + k) { M.k = u.g + k; here = { i: u.i, k, t }; store.set('here', here); }
    if (M.shown && M.drag == null && M.stop && (u.i > M.stop.i || (u.i === M.stop.i && t >= M.stop.t))) { M.stop = null; close(); toast('That is your time. Your place is kept.'); return; }
    if (k >= 0 && !M.shown) for (const q of u.d.shots.slice(shotAt(u, t) + 1, shotAt(u, t) + 3)) hiOf(u, q[2]);
    const T = M.hold && !M.tap && inside && k >= 0 && M.drag == null ? u.g + k : -1; if (T !== M.tagged) { M.tagged = T; R.tag.textContent = ''; if (T >= 0) { const q = TAG[u.d.tiles[k][1]]; R.tag.append(el('b', '', q[0]), el('p', '', q[1])); } }
    const wait = M.since && !M.hold && now - M.since > SLOW; R.load.hidden = !wait; if (wait) { const w = now - M.since > 10000 ? 'The connection is slow. The film is still loading.' : 'Loading the film'; if (R.load.textContent !== w) R.load.textContent = w; if (now - Math.max(M.heard, M.since) > DEAD) alive(); }
    const tip = M.quiet ? 'Tap for sound' : M.tap ? 'Tap to start the film' : ''; if (tip !== M.tip) { M.tip = tip; R.tip.textContent = tip; R.tip.hidden = !tip; }
    if (R.root.classList.contains('on')) { layStrip(); const x = s / films[M.f].s; R.mark.style.left = x * 100 + '%'; if (Math.floor(s) !== M.sec) { M.sec = Math.floor(s); const r = refAt(u, t); R.bar.setAttribute('aria-valuemax', Math.round(films[M.f].s)); R.bar.setAttribute('aria-valuenow', M.sec); R.bar.setAttribute('aria-valuetext', `${u.title}, ${r}`); } if (M.drag != null) { R.ref.textContent = refAt(u, t); const w = R.ref.offsetWidth / 2, full = R.bar.offsetWidth; R.ref.style.left = clamp(x * full, w, full - w) + 'px'; } }
    if (M.shown && !M.nextV && after(M.f, 1) > 0 && films[M.f].s - s < 45 && v.film === M.f) { const n = M.nextV = R.vids.find(q => q !== v); n.muted = !!M.quiet; fill(n, M.f + 1); }
  }
  const refAt = (u, t) => { if (!u.d) return u.ref; const B = u.d.beats; let b = 0; while (b + 1 < B.length && end(B[b]) + .35 < t) b++; return B[b][0]; };
  const toggle = () => { if (M.hold) { M.hold = false; stale(M.v) ? go(M.f, now_()) : run(); } else { M.hold = true; M.v.pause(); } look(); };
  function look() { const p = !M.hold; R.go.firstChild.firstChild.setAttribute('d', p ? PAUSE : PLAY); R.go.setAttribute('aria-label', p ? 'Pause' : 'Play'); R.root.classList.toggle('still', !p); }
  function wake() { if (!M || M.closing) return; R.root.classList.add('on'); clearTimeout(wake.t); wake.t = setTimeout(() => { if (M && (M.drag != null || M.tap)) return wake(); R.root.classList.remove('on'); }, FADE); }
  function sleep() { clearTimeout(wake.t); R.root.classList.remove('on'); }
  function step_(d) {
    const s = now_(), { u, t } = locate(M.f, s), a = s - t; if (!u.d) return go(M.f, s + d * 8); const S = u.d.shots, i = shotAt(u, t) + d; M.soft = true;
    const L = films[M.f].units, j = spot.get(u.id)[1]; if (S[i]) return jumpTo(Math.max(begin(M.f), L[j][1] + S[i][0] + .05)); if (L[j + d]) return jumpTo(d > 0 ? L[j + 1][1] + .05 : L[j][1] - 1.5);
    const n = after(M.f, d); if (n < 0) return d > 0 ? finale() : jumpTo(begin(M.f)); const q = films[n].units[films[n].units.length - 1]; go(n, d > 0 ? begin(n) : q[1] + q[2] - 2);
  }
  const jumpTo = s => { go(M.f, s); cover(M.want); };

  /* ---------- the strip of paintings ---------- */
  function strip0() { M.strip = 0; M.sec = -1; }
  function layStrip() { // one cell for every few minutes of film, a gap where one episode ends and the next begins
    if (M.strip === 2 || (M.strip === 1 && frame % 8)) return; const w = R.bar.clientWidth, h = R.bar.clientHeight, d = Math.min(2, devicePixelRatio || 1), g = R.sx, F = films[M.f]; if (!w) return; if (R.strip.width !== Math.round(w * d) || !M.strip) { R.strip.width = Math.round(w * d); R.strip.height = Math.round(h * d); } let all = true;
    const n = Math.max(6, Math.round(w / (h * 1.5))), cw = R.strip.width / n, ch = R.strip.height; g.imageSmoothingQuality = 'high';
    for (let i = 0; i < n; i++) { const { u, t } = locate(M.f, (i + .5) / n * F.s), im = midOf(u), k = picAt(u, t); if (!im || !u.d) all = false; const s = source(u, 30), r = rect(u, k), tw = s[3] / r.n, th = s[4] / ROWS, sw = Math.min(tw, th * cw / ch); g.drawImage(s[0], s[1] + r.c * tw + (tw - sw) / 2, s[2] + r.r * th, sw, th, Math.floor(i * cw), 0, Math.ceil(cw), ch); }
    for (const [, at] of F.units.slice(1)) g.clearRect(Math.round(at / F.s * R.strip.width) - d, 0, 2 * d, ch); M.strip = all ? 2 : 1;
  }

  /* ---------- touch, mouse, keys ---------- */
  function hand(o) {
    const P = new Map(); let g = null; const film = (x, y) => M.g.rot ? [y, innerWidth - x] : [x, y];
    const drag = e => { const b = o.bar.getBoundingClientRect(), q = M.g.rot ? (e.clientY - b.top) / b.height : (e.clientX - b.left) / b.width; M.drag = clamp(q, 0, .9995) * films[M.f].s; const { u, t } = locate(M.f, M.drag), k = u.g + picAt(u, t); if (k !== M.dk) { M.dk = k; cover(M.drag); } };
    let onButton = false; o.root.addEventListener('click', e => { if (M && M.quiet && !M.closing) loud(); if (e.detail && !onButton) e.stopPropagation(); }, true); // the tap that wakes the controls must not also press one
    o.root.addEventListener('pointerdown', e => {
      onButton = !!e.target.closest('button'); if (!M || M.closing || (onButton && e.pointerType === 'mouse')) return; if (!onButton) o.root.setPointerCapture(e.pointerId); P.set(e.pointerId, [e.clientX, e.clientY]); if (P.size === 2) { const [a, b] = [...P.values()]; g = { pinch: Math.hypot(a[0] - b[0], a[1] - b[1]) }; return; }
      if (e.target.closest('.mv-s')) { M.dk = -1; M.v.pause(); o.root.classList.add('drag'); wake(); g = { bar: true }; drag(e); return; } g = { x: e.clientX, y: e.clientY, t: performance.now(), d: 0, touch: e.pointerType !== 'mouse', button: onButton };
    });
    o.root.addEventListener('pointermove', e => {
      if (!M || M.closing) return; if (e.pointerType === 'mouse' && (e.movementX || e.movementY)) wake(); if (!g || !P.has(e.pointerId)) return; P.set(e.pointerId, [e.clientX, e.clientY]);
      if (g.pinch) { if (P.size > 1) { const [a, b] = [...P.values()]; if (Math.hypot(a[0] - b[0], a[1] - b[1]) / g.pinch < .8) { g = null; close(); } } return; } if (g.bar) return drag(e);
      const dx = e.clientX - g.x, dy = e.clientY - g.y; if (Math.hypot(dx, dy) > 10) { g.moved = true; onButton = false; } if (!g.touch || !g.moved) return; const a = film(g.x, g.y), b = film(e.clientX, e.clientY), fd = b[1] - a[1]; // down for the phone, or down for the film that lies along it
      const way = Math.max(0, dy, fd); g.d = way; const [mx, my] = fd > dy ? [-way, 0] : [0, way]; o.f.style.transform = `translate(${mx}px,${my}px) ${M.g.base} scale(${1 - Math.min(.3, way / 1400)})`; o.bg.style.opacity = 1 - Math.min(.7, way / 420);
      if (way > 12) document.body.classList.remove('mv');
    });
    const up = e => {
      if (!P.delete(e.pointerId) || !g || !M || M.closing) return; const q = g; if (P.size) return; g = null; if (q.pinch) return;
      if (q.bar) { o.root.classList.remove('drag'); const s = M.drag; M.drag = null; go(M.f, s); wake(); return; }
      if (q.touch && q.moved) { if (e.type === 'pointerup' && (q.d > 90 || q.d / (performance.now() - q.t) > .55 && q.d > 36)) return close(); const from = o.f.style.transform; o.f.style.transform = M.g.base; o.bg.style.opacity = 1; const m = M; glide(o.f, { transform: [from, M.g.base] }, 240).finished.then(x => { x.cancel(); if (M === m && !m.closing) document.body.classList.add('mv'); }, () => { }); return; }
      if (e.type !== 'pointerup' || q.moved || q.button || M.quiet) return; // while silent, a tap only brings the sound
      if (!q.touch) { if (performance.now() - M.born < 700) return; // the second half of a double click on Watch
        toggle(); wake(); } else o.root.classList.contains('on') && !M.tap ? sleep() : M.tap ? (run(), look(), sleep()) : wake();
    };
    for (const n of ['touchmove', 'gesturestart']) o.root.addEventListener(n, e => e.preventDefault(), { passive: false }); // no scrolling, no bounce, no page zoom
    o.root.addEventListener('pointerup', up); o.root.addEventListener('pointercancel', up); o.root.addEventListener('contextmenu', e => e.preventDefault()); o.root.addEventListener('focusin', e => { if (e.target !== o.root && e.target.matches(':focus-visible')) wake(); });
  }
  addEventListener('keydown', e => {
    if (!M) return; e.stopImmediatePropagation(); if (M.closing || e.ctrlKey || e.metaKey || e.altKey) return; const k = e.key; if (M.quiet && k !== 'Escape' && k !== 'Tab') { e.preventDefault(); return loud(); }
    if (k === 'Escape') { e.preventDefault(); close(); } else if (k === ' ' && e.target.tagName !== 'BUTTON') { e.preventDefault(); if (!e.repeat) toggle(); wake(); } else if (k === 'ArrowRight' || k === 'ArrowLeft') { e.preventDefault(); M.soft = false; go(M.f, now_() + (k === 'ArrowRight' ? 10 : -10)); wake(); }
    else if (k === 'ArrowUp' || k === 'ArrowDown' || k === 'PageUp' || k === 'PageDown' || k === 'Home' || k === 'End') { e.preventDefault(); const L = films[M.f].units, z = L[L.length - 1], to = k === 'Home' ? begin(M.f) : k === 'End' ? z[1] + z[2] - 3 : now_() + { ArrowUp: 10, ArrowDown: -10, PageUp: 60, PageDown: -60 }[k]; go(M.f, to); cover(M.want); wake(); } else if (k === 'Tab') wake();
  }, true);
  document.addEventListener('fullscreenchange', () => { if (M && M.fs && !document.fullscreenElement) close(); });
  document.addEventListener('visibilitychange', () => { if (document.hidden && M && !M.closing && !M.hold) toggle(); });
  function turned() { // only the turn itself opens or ends a film, so leaving it while the phone is still sideways is final
    const s = innerWidth > innerHeight; if (s === side) return; side = s; if (!phone()) return;
    if (!s) { if (M && M.turned) close(); } else if (M) M.turned = true; else if (mode === 'walk' && !scene && !lift && !sheetOn && $('pair').hidden && pos.u && !pos.u.blank && can(pos.u)) open(pos.u, pos.t);
  }
  // An iPhone lets a player sound without a tap (when the phone is turned) only if it was loaded during an earlier tap: do that with the empty players once
  const bless = () => { if (M) return; const V = document.querySelectorAll('.mv-f video'); if (!V.length) return; removeEventListener('pointerup', bless, true); V.forEach(v => { if (!v.currentSrc && !v.firstElementChild) v.load(); }); };
  addEventListener('pointerup', bless, true);
  on('ready', () => { room(); list().catch(() => { }); addEventListener('resize', () => { if (M) { if (!M.closing) fitRoom(); still(); } offer(); clearTimeout(turned.t); turned.t = setTimeout(turned, 90); }); });
  on('place', offer); on('playing', offer); addEventListener('online', () => { tries = 0; again = 0; offer(); });
  return [open, close, can, () => M && { film: M.f, second: now_(), frame: M.v.shownAt, shown: M.shown, want: M.want, closing: !!M.closing, u: M.u, v: M.v, next: M.nextV, hold: M.hold, quiet: M.quiet, stalls: M.stalls }];
})();
