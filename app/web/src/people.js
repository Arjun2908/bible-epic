'use strict';
function people() { glow(null); mode = 'canvas'; const b = openSheet('people', 'Walk with someone'); b.append(el('p', '', 'Choose a person. Only the paintings they stand in will light up, and you can follow their life from the first to the last.')); const g = el('div', 'pg'); X.people.forEach((p, i) => { if (!p.t.length) return; const x = el('button'); x.append(facePic(p.faces[0], 72), p.name); x.onclick = () => person(i); g.append(x); }); b.append(g); }
// walk only through the paintings of one person, from the first one at or after painting g; back = {label, go}
function walkAs(i, g, back) {
  const p = X.people[i], set = new Set(p.t), at = tileOf(p.t.find(n => n >= g) ?? p.t[0]); glow(p.t);
  walkWith = { set, name: p.name, has2: u => hl && !u.blank && p.t.some(n => n >= u.g && n < u.g + u.N), first: (u, d) => { const a = p.t.filter(n => n >= u.g && n < u.g + u.N); return (d > 0 ? a[0] : a[a.length - 1]) - u.g; } }; enter(at.u, at.k, { keep: true, play: true, back });
}
function person(i, back) { // back: where the user came from, if that was not the list of people
  if (landOn) Land.close(); const sc = scene, st = pos.t; if (scene) leaveScene(); if (mode === 'walk') { if (!back && pos.u) { const { u, t } = pos, k = u.blank ? pos.k : u.d ? u.d.shots[Math.max(0, pos.shot)][2] : 0, w = walkWith, b = backTo; back = { label: u.title, go: () => { closeSheet(true); if (sc) { enterScene(sc); if (st > sc.a) { pos.t = st; seekScene(); } return; } walkWith = w; if (w) glow([...w.set]); enter(u, k, { t: u.blank ? null : t, keep: !!w, back: b }); } }; } leave(); }
  const p = X.people[i], me = p.name.split(',')[0], again = () => person(i, back); tab('people'); const b = openSheet('person', p.name, true);
  if (back) { const x = el('button', 'pbk'), s = $('bk').querySelector('svg').cloneNode(true); x.append(s); x.setAttribute('aria-label', 'Back to ' + back.label); x.title = back.label; x.onclick = () => { closeSheet(true); glow(null); back.go(); }; b.append(x); }
  b.append(Land.card(i, () => ({ label: me, go: again })));
  const A = tileOf(p.t[0]), Z = tileOf(p.t[p.t.length - 1]), r = el('div', 'row'), go = el('button', 'p', 'Walk with ' + me), all = el('button', 'q', 'All people'); go.onclick = () => walkAs(i, 0, { label: me, go: again }); all.onclick = people; r.append(go, all); b.append(r);
  const road = el('p', 'nt', 'The line on the map joins the places in the order in which they come into this life. It is not the real road.'); road.hidden = true; Land.words().then(() => { const w = Land.lives[i]; road.hidden = !w || w.first.length < 2; }, () => { }); b.append(el('p', 'pin', `In ${num(p.t.length)} paintings, from “${A.u.title}” to “${Z.u.title}”.`)); if (p.faces.length > 1) { const s = el('div', 'st'); for (const f of p.faces) s.append(facePic(f, 84)); b.append(s); } b.append(road);
  glow(p.t); overview2();
}
PANELS.people = people;
// Escape leads where the arrow beside the name leads
addEventListener('keydown', e => { if (e.key !== 'Escape' || sheetOn !== 'person' || !$('pair').hidden) return; const b = document.querySelector('.pbk'); if (b) { e.preventDefault(); e.stopImmediatePropagation(); b.click(); } }, true);
