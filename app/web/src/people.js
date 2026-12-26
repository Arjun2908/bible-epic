'use strict';
function people() { glow(null); mode = 'canvas'; const b = openSheet('people', 'Walk with someone'); b.append(el('p', '', 'Choose a person. Only the paintings they stand in will light up, and you can follow their life from the first to the last.')); const g = el('div', 'pg'); X.people.forEach((p, i) => { if (!p.t.length) return; const x = el('button'); x.append(facePic(p.faces[0], 72), p.name); x.onclick = () => person(i); g.append(x); }); b.append(g); }
function person(i) {
  if (scene) leaveScene(); if (mode === 'walk') leave(); const p = X.people[i]; tab('people'); const b = openSheet('person', p.name, true); if (p.faces.length > 1) { const s = el('div', 'st'); for (const f of p.faces) s.append(facePic(f, 84)); b.append(s); }
  const A = tileOf(p.t[0]), Z = tileOf(p.t[p.t.length - 1]); b.append(el('p', '', `In ${num(p.t.length)} paintings, from “${A.u.title}” to “${Z.u.title}”.`)); const r = el('div', 'row'), go = el('button', 'p', 'Walk with ' + p.name.split(',')[0]), all = el('button', 'q', 'Everyone');
  go.onclick = () => { const set = new Set(p.t); walkWith = { set, name: p.name, has2: u => hl && !u.blank && p.t.some(g => g >= u.g && g < u.g + u.N), first: (u, d) => { const a = p.t.filter(g => g >= u.g && g < u.g + u.N); return (d > 0 ? a[0] : a[a.length - 1]) - u.g; } }; enter(A.u, A.k, { keep: true, play: true }); }; all.onclick = people; r.append(go, all); b.append(r); glow(p.t); overview2();
}
PANELS.people = people;
