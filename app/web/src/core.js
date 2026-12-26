'use strict';
const $ = id => document.getElementById(id);
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; };
const clamp = (x, a, b) => Math.max(a, Math.min(b, x)), lerp = (a, b, t) => a + (b - a) * t, ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches, AR = 320 / 134, ROWS = 10, num = n => n.toLocaleString('en-US');
const store = { get(k, d) { try { return JSON.parse(localStorage.getItem('emmaus.' + k)) ?? d; } catch { return d; } }, set(k, v) { try { localStorage.setItem('emmaus.' + k, JSON.stringify(v)); } catch { } } };
const cv = $('c'), cx = cv.getContext('2d', { alpha: false });
const PANELS = {}; // name -> function that opens that panel; the name is the data-m of its button in #nav
const hooks = {}, on = (k, f) => (hooks[k] = hooks[k] || []).push(f), tell = (k, ...a) => { for (const f of hooks[k] || []) f(...a); }; // see CONTRACTS.md
let W = 0, H = 0, D = 1, big = false, X, U = [], micro, dirty = true, frame = 0;
const dur = s => { const m = Math.round(s / 60); return m < 60 ? `${m} min` : `${Math.floor(m / 60)} h ${m % 60 ? m % 60 + ' min' : ''}`.trim(); };
