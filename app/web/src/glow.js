'use strict';
/* ---------- glow: a set of paintings lit on a dark canvas ---------- */
function glow(list) { // hl.runs: for each episode its lit paintings, joined where they are neighbours: [row, first, end, paintings in the row, ...]
  dirty = true; wake(); if (!list) { if (hl) hl.off = true; return; } const by = new Map(), runs = new Map();
  for (const g of list) { const u = unitAt(g); let a = by.get(u.i); if (!a) by.set(u.i, a = []); a.push(g - u.g); }
  for (const [i, L] of by) { const u = U[i], R = [], S = [...L].sort((a, b) => a - b); let last = -2, row = -1; for (const k of S) { if (k === last) continue; const r = rowOf(u, k), a = rowStart(u, r); if (k === last + 1 && r === row) R[R.length - 2]++; else R.push(r, k - a, k - a + 1, rowStart(u, r + 1) - a); last = k; row = r; } runs.set(i, R); }
  hl = { by, list, runs };
}
