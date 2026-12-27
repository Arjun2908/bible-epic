'use strict';
/* ---------- panels ---------- */
let sheetOn = null;
function openSheet(name, title, low) { tell('sheet', name); sheetOn = name; const s = $('sheet'); s.hidden = false; s.classList.toggle('low', !!low); $('sh').textContent = title; const b = $('sb'); b.textContent = ''; b.scrollTop = 0; setHome(false); tab(name === 'person' ? 'people' : name.startsWith('land') ? 'land' : PANELS[name] ? name : 'canvas'); return b; } // the menu marks the panel that is open, whichever way led to it
function closeSheet(quiet) { if (!sheetOn) return; const was = sheetOn; tell('sheet', null); sheetOn = null; $('sheet').hidden = true; if (!quiet) { glow(null); if (arcs) arcs.off = true; mode = 'canvas'; tab('canvas'); if (was === 'about' || was === 'scenes') { overview(); setHome(true); } } } // these two are opened from the start screen, so they lead back to it
function tab(m) { for (const b of $('nav').children) b.dataset.m === m ? b.setAttribute('aria-current', 'page') : b.removeAttribute('aria-current'); }
function setHome(on) { homeOn = on; $('home').hidden = !on; $('shr').hidden = !on; dirty = true; }
function overview(ms) { setArea('full'); flyTo(whole_(), ms || 900); }
const overview2 = () => { setArea('top'); flyTo(whole_(), 900); };
let tt; function toast(t) { const o = $('toast'); o.textContent = t; o.hidden = false; announce(t); clearTimeout(tt); tt = setTimeout(() => o.hidden = true, Math.max(3600, t.length * 75)); }
