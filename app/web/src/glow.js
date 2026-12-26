'use strict';
/* ---------- glow: a set of paintings lit on a dark canvas ---------- */
function glow(list) { if (!list) { if (hl) hl.off = true; dirty = true; return; } const by = new Map(); for (const g of list) { const u = unitAt(g); let a = by.get(u.i); if (!a) by.set(u.i, a = []); a.push(g - u.g); } hl = { by, list }; dirty = true; }
