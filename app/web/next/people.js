'use strict';
/* People: a wall of faces, and one person's life. */
const People = (() => {
  let made = false, lives = null, cur = null;
  const load = () => lives ? Promise.resolve(lives) : json('lives.json').then(j => lives = j.people);
  function wall() { if (made) return; made = true; for (const p of X.people) { const q = UI.people[p.id]; if (!q) continue; const b = el('button'), im = new Image(); im.loading = 'lazy'; im.alt = ''; im.src = `next/p/${p.id}.webp`; b.append(im, el('span', '', p.name.replace(/, .*$/, ''))); b.onclick = () => go('person', { p: p.id }); $('pgrid').append(b); } }
  const list = (a, b) => a === b ? a : `${a} to ${b}`;
  async function show(id) {
    const p = X.people.find(q => q.id === id), q = UI.people[id]; if (!p) return; cur = id; const name = p.name.replace(/, .*$/, ''); dress($('pimg'), `next/p/${id}.webp`, byId.get(q.u), q.k); $('pn').textContent = name; $('pn').style.setProperty('--ns', Math.min(27, 142 / name.length) + 'vw'); $('pwt').textContent = `Walk with ${name}`; $('ps').textContent = `${num(p.t.length)} paintings`; $('pl').textContent = ''; $('psc').scrollTop = 0; tint(q.c); scroll_();
    let L; try { [L] = [(await load())[id], await Land.words()]; } catch { note('The scenes could not be loaded. Check the connection.'); return; } if (cur !== id) return;
    const stops = Land.life(id), places = new Set(stops.map(s => s.place)); const f = stops[0], z = stops[stops.length - 1]; $('ps').textContent = `${num(p.t.length)} paintings` + (places.size > 1 ? ` and ${places.size} places, from ${Land.the(f.place)} to ${Land.the(z.place)}.` : f ? `, in ${Land.the(f.place)}.` : '.'); $('pw').hidden = !stops.length;
    const seen = new Set(), eye = new IntersectionObserver(E => { for (const e of E) if (e.isIntersecting) { eye.unobserve(e.target); e.target.wear(); } }, { root: null, rootMargin: '300px' });
    for (const [u_, t0, k, t, ref] of L) { if (seen.has(u_)) continue; seen.add(u_); const u = byId.get(u_); if (!u) continue; const b = el('button'), i = el('i'); b.append(i, el('b', '', u.title), el('small', '', ref.replace(/:.*$/, ''))); i.wear = () => wear(i, u, k); b.onclick = () => openMoment(u, Math.max(0, t)); $('pl').append(b); eye.observe(i); }
  }
  const scroll_ = () => { const y = $('psc').scrollTop; $('pimg').style.transform = RM ? '' : `translateY(${-y * .28}px) scale(${1 + Math.max(0, -y) / 600})`; }; $('psc').addEventListener('scroll', scroll_, { passive: true });
  $('pw').onclick = () => go('land', { life: cur }); $('pc').onclick = () => go('canvas', { p: cur }); $('pback').onclick = () => history.state && history.state.v === 'person' ? history.back() : go('people');
  return { wall, show, load, get cur() { return cur; } };
})();
