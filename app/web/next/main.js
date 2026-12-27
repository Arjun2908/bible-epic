'use strict';
/* The views, the way back, Find, and the start. */
let view = null; const VIEWS = { home: Home, land: Land, people: { show: () => People.wall(), hide() { } }, person: { show: o => People.show(o.p), hide() { } } };
const TAB = { home: 'home', land: 'land', people: 'people', person: 'people' };
function put(v, o = {}) {
  const a = view && $(view), b = $(v), same = view === v; if (view && !same) { VIEWS[view].hide(); a.classList.add('out'); const w = view; setTimeout(() => { if (view !== w) a.hidden = true; }, 380); } if (!same) { b.hidden = false; b.classList.add('out'); void b.offsetWidth; b.classList.remove('out'); b.style.zIndex = 2; if (a) a.style.zIndex = 1; } view = v;
  for (const t of document.querySelectorAll('#tabs button')) t.dataset.v === TAB[v] ? t.setAttribute('aria-current', 'page') : t.removeAttribute('aria-current'); if (v === 'land' || v === 'people') tint([34, 26, 17]); VIEWS[v].show(o); $('tabs').classList.remove('away');
}
function go(v, o = {}) { if (v === 'canvas') { location.href = new URL('./', document.baseURI).href; return; } const s = { v, o }; if (view === v && JSON.stringify(o) === JSON.stringify((history.state || {}).o)) { if (v === 'people') $('pscroll').scrollTo({ top: 0, behavior: 'smooth' }); return; } history.pushState(s, ''); put(v, o); }
function openMoment(u, t, o) { Home.quiet(); history.pushState({ v: view, o: (history.state || {}).o || {}, m: 1 }, ''); $('tabs').classList.add('away'); Moment.open(u, t, o); }
Moment.closed = u => { $('tabs').classList.remove('away'); if (view === 'home') Home.to(u); else if (view === 'person') tint(UI.people[People.cur].c); else tint([34, 26, 17]); };
addEventListener('popstate', e => { const s = e.state || { v: 'home', o: {} }; if (!$('sheet').hidden) shutSheet(); if (Moment.on && !s.m) { Moment.close(); if (s.v === view) return; } if (s.v !== view || !s.m) put(s.v, s.o); });
for (const b of document.querySelectorAll('#tabs button')) b.onclick = () => go(b.dataset.v);

let back = null; function sheet(t, fill) { back = document.activeElement; $('sht').textContent = t; $('shc').textContent = ''; $('sheet').hidden = false; $('shc').scrollTop = 0; fill($('shc')); $('sht').focus({ preventScroll: true }); }
function shutSheet() { $('sheet').hidden = true; if (back && back.isConnected) back.focus({ preventScroll: true }); } $('shx').onclick = shutSheet; $('sheet').addEventListener('click', e => { if (e.target === $('sheet')) shutSheet(); }); addEventListener('keydown', e => { if (e.key === 'Escape' && !$('sheet').hidden) { shutSheet(); e.stopImmediatePropagation(); } }, true);
$('hfind').onclick = () => sheet('Find', c => {
  const q = el('input'), L = el('div'); q.type = 'search'; q.placeholder = 'David, Exodus 14, Bethlehem'; q.setAttribute('aria-label', 'Find a person, a chapter or a place'); q.autocomplete = 'off'; q.enterKeyHint = 'search'; c.append(q, L); const norm = s => s.toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  const row = (t, s, f, im) => { const b = el('button', 'r'), i = el('i'), x = el('div'); x.append(el('b', '', t), el('small', '', s)); b.append(i, x); b.onclick = () => { shutSheet(); f(); }; L.append(b); im(i); };
  const list = () => { L.textContent = ''; const w = norm(q.value); let n = 0; if (w) for (const p of X.people) if (UI.people[p.id] && norm(p.name).includes(w) && n < 5) { n++; row(p.name, `${num(p.t.length)} paintings`, () => go('person', { p: p.id }), i => i.style.backgroundImage = `url(next/p/${p.id}.webp)`); }
    const ch = w.match(/^(.*[a-z]) (\d+)( \d+)?$/), has = u => { if (norm(u.title).includes(w) || norm(u.ref).includes(w)) return true; if (!ch) return false; for (const r of u.ref.split(';')) { const m = r.trim().match(/^(\d? ?[A-Za-z ]+?) (\d+)(?::[\d, -]+)?(?:-(\d+))?/); if (m && norm(m[1]).startsWith(ch[1]) && +ch[2] >= +m[2] && +ch[2] <= +(r.includes(':') ? m[2] : m[3] || m[2])) return true; } return false; };
    for (const u of U) if ((!w || has(u)) && n < (w ? 40 : 14)) { n++; row(u.title, u.ref, () => { if (view !== 'home') go('home'); Home.to(u); }, i => { i.style.backgroundImage = `url(next/c/${u.id}.webp)`; i.style.backgroundPosition = '50% 18%'; }); } if (!n) L.append(el('p', '', 'Nothing by that name. Try a book and chapter, such as Luke 2.')); };
  q.oninput = list; list(); if (matchMedia('(pointer:fine)').matches) q.focus();
});

(async () => {
  try { [X, UI, LOOK] = await Promise.all([json('index.json'), json('next/ui.json'), json('next/look.json').then(j => { const o = {}; for (const k in j) o[k] = Uint8Array.from(atob(j[k]), c => c.charCodeAt(0)); return o; })]); } catch { note('Emmaus could not be loaded. Check the connection and open this again.'); $('note').hidden = false; clearTimeout(noteT); return; }
  let g = 0; X.parts.forEach((p, pi) => p.u.forEach(a => { const u = { i: U.length, id: a[0], p: pi, title: a[1], ref: a[2], N: a[3], s: a[4], dat: [a[5], a[6]], mid: [a[7], a[8]], g }; g += a[3]; if (a[4] >= 0 && UI.units[a[0]]) { U.push(u); byId.set(u.id, u); } })); X.people.forEach(p => { let s = 0; p.t = p.t.map(d => s += d); });
  $('hrib').setAttribute('aria-valuemax', U.length); for (const f of later) f(); await Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 1500))]); history.replaceState({ v: 'home', o: {} }, ''); put('home'); await Home.start(); Home.show(); Moment.films().catch(() => { }); document.documentElement.dataset.ready = 1;
})();
