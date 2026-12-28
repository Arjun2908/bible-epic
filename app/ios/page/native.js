'use strict';
/* The page inside the iPhone app. PageServer.swift adds this file after the page's own; the website does not have it.
   The page stays the one that knows. It tells the app where its floating controls are and what is in its sheet; the app draws them in glass,
   and a touch there comes back as a click on the page's own button.
   To the app: ready, face, sheet, at, tick, shelf. From the app: iphone.click(), tap(), type(), choose(), shut(), tab(), wake(), meet(), join(). */
const iphone = (() => {
  const door = window.webkit && window.webkit.messageHandlers && window.webkit.messageHandlers.emmaus; if (!door) return null;
  const send = (what, more) => door.postMessage({ do: what, ...more });
  const keep = el('button', 'round'); keep.id = 'hkeep'; keep.setAttribute('aria-label', 'Keep on this phone'); keep.onclick = () => send('shelf'); $('htog').after(keep);

  /* ---------- the controls: [id, kind, the system's symbol] ---------- */
  const SETS = {
    home: [['htog', 'round', 'person.2'], ['hkeep', 'round', 'arrow.down.circle'], ['hgo', 'solid', 'play.fill'], ['hfilm', 'pill', '']],
    canvas: [['cecho', 'pill', 'point.topleft.down.to.point.bottomright.curvepath'], ['cchip', 'chip', 'xmark']],
    land: [['lback', 'round', 'chevron.left'], ['lname', 'name', 'chevron.down']], people: [], person: [['pback', 'round', 'chevron.left']],
    moment: [['mx', 'round', 'chevron.down'], ['mf', 'pill', 'arrow.up.left.and.arrow.down.right'], ['mecho', 'gold', 'point.topleft.down.to.point.bottomright.curvepath'], ['mb', 'side', 'chevron.left'], ['mp', 'play', 'play.fill'], ['mn', 'side', 'chevron.right'], ['mmore', 'round', 'eye']],
    cine: [['cx', 'round', 'xmark'], ['cb', 'round', 'chevron.left'], ['cp', 'play', 'play.fill'], ['cn', 'round', 'chevron.right']], echo: [['ex', 'round', 'xmark'], ['eb', 'side', 'chevron.left'], ['et', 'title', ''], ['en', 'side', 'chevron.right']],
  };
  const MID = new Set(['mb', 'mp', 'mn', 'mmore', 'mecho', 'cb', 'cp', 'cn']); // these step aside while someone looks around in the filmstrip
  let kept = {}; window.filmAt = q => kept[q.id]; // films that are on this phone
  window.turnPhone = on => send('turn', { on }); window.ribbonTick = () => { if (Moment.on) send('tick'); };
  const M = $('moment'), seen = e => !e.closest('[hidden]') && getComputedStyle(e).display !== 'none';
  let last = '', busy = false, reader = false;
  function face() {
    busy = false; if (!view) return; const s = Moment.on ? Moment.state : null, cine = !!s && s.cine && !Echo.on; let set = Welcome.on ? null : Echo.on ? 'echo' : cine ? 'cine' : s ? 'moment' : view;
    if ((set === 'moment' && M.style.transform) || (cine && !reader && !M.classList.contains('ctl')) || (set === 'home' && $('home').classList.contains('drag'))) set = null; // a page that is being drawn down takes its buttons along by letting them go
    const items = []; if (set) for (const [id, kind, icon] of SETS[set]) {
      const e = $(id); if (!e || !seen(e) || (MID.has(id) && (M.classList.contains('peek') || M.classList.contains('hint')))) continue; const r = e.getBoundingClientRect(); if (r.width < 2) continue; let sym = icon, text = e.tagName === 'H1' || kind === 'pill' || kind === 'solid' || kind === 'chip' || kind === 'name' ? e.textContent.trim() : '';
      if (id === 'mp' || id === 'cp') sym = s.want ? 'pause.fill' : 'play.fill'; if (id === 'lname' && $('lch').style.display === 'none') sym = '';
      items.push({ id, kind, icon: sym, text, label: e.getAttribute('aria-label') || text, x: Math.round(r.x * 2) / 2, y: Math.round(r.y * 2) / 2, w: Math.round(r.width * 2) / 2, h: Math.round(r.height * 2) / 2 });
    }
    const f = JSON.stringify({ tab: TAB[view], bar: !Moment.on && !Echo.on && !Welcome.on, cine, awake: !!s && s.want, items, note: $('note').hidden ? '' : $('note').textContent }); if (f !== last) { last = f; send('face', { face: f }); }
  }
  const soon = () => { if (!busy) { busy = true; setTimeout(face, 40); } }; let late = 0;
  new MutationObserver(L => { for (const m of L) if (!(m.target.closest && m.target.closest('#vw,#covers,#shc'))) { soon(); clearTimeout(late); late = setTimeout(soon, 450); return; } }).observe(document.body, { subtree: true, childList: true, attributes: true, attributeFilter: ['hidden', 'class', 'aria-label', 'href'] });
  new MutationObserver(soon).observe(M, { attributes: true, attributeFilter: ['style'] }); document.addEventListener('visibilitychange', () => { if (document.hidden) Moment.sleep(); }); addEventListener('resize', () => { soon(); setTimeout(soon, 500); });

  /* ---------- a sheet, told as a list ---------- */
  const no = new Map(), of = new WeakMap(); let count = 0; const reg = e => { if (!of.has(e)) { of.set(e, ++count); no.set(count, new WeakRef(e)); } return of.get(e); }, find = n => { const r = no.get(n); return r && r.deref(); };
  const pic = e => { if (!e) return ''; if (e.dataset.pic) return e.dataset.pic; const m = (e.getAttribute('src') || e.style.backgroundImage || '').match(/art\/[^")]+/); return m ? m[0] : ''; }, tx = e => e ? e.textContent.trim() : '';
  function list(c) {
    const out = []; for (const e of c.children) {
      const k = e.classList, t = e.tagName, add = (kind, more) => out.push({ kind, n: reg(e), ...more });
      if (t === 'P') add('text', { text: tx(e), style: e.className }); else if (t === 'H3') add('head', { text: tx(e) });
      else if (t === 'INPUT') add('search', { text: e.value, hint: e.placeholder });
      else if (k.contains('r')) { const s = e.querySelector('small'); add('row', { text: tx(e.querySelector('b')), bits: [...s.childNodes].map(q => ({ text: q.textContent, on: q.nodeName === 'MARK' })), pic: pic(e.querySelector('i')), on: e.hasAttribute('aria-current') }); }
      else if (k.contains('faces')) add('faces', { some: [...e.children].map(b => ({ text: tx(b), n: reg(b), pic: pic(b.querySelector('img')) })) });
      else if (k.contains('seg')) add('seg', { some: [...e.children].map(b => ({ text: tx(b), n: reg(b), on: b.getAttribute('aria-pressed') === 'true' })), off: tx(e.previousElementSibling) === 'Stop after' });
      else if (k.contains('sw')) add('switch', { text: tx(e.querySelector('b')), hint: tx(e.querySelector('small')), on: e.getAttribute('aria-checked') === 'true' });
      else if (k.contains('nums')) add('nums', { some: [...e.children].map(d => ({ text: tx(d.querySelector('span')), hint: tx(d.querySelector('small')), n: reg(d) })) });
      else if (k.contains('meter')) add('meter', { part: parseFloat(e.firstChild.style.width) / 100 || 0 });
      else if (k.contains('step')) { const s = e.querySelector('select'); if (s) out.push({ kind: 'select', n: reg(s), text: tx(e.querySelector('label')), value: s.value, some: [...s.options].map(o => ({ text: o.textContent, n: reg(o), value: o.value })) }); else { const [a, z] = e.querySelectorAll('button'); add('step', { text: tx(e.querySelector('span')), value: tx(e.querySelector('output')), some: [{ text: '−', n: reg(a) }, { text: '+', n: reg(z) }] }); } }
      else if (k.contains('acts')) add('acts', { some: [...e.children].map(b => ({ text: tx(b), n: reg(b), on: b.classList.contains('solid') })) });
      else if (k.contains('text')) add('verses', { some: [...e.querySelectorAll('p')].map(p => ({ hint: tx(p.querySelector('sup')), text: [...p.childNodes].filter(q => q.nodeName !== 'SUP').map(q => q.textContent).join('').trim(), n: reg(p) })) });
      else if (t === 'BUTTON') add('acts', { some: [{ text: tx(e), n: reg(e), on: false }] }); else out.push(...list(e));
    } return out;
  }
  let told = '', due = 0; const sheets = () => { due = 0; const h = $('sheet').hidden, s = h ? '' : JSON.stringify({ title: tx($('sht')), ground: (document.documentElement.style.getPropertyValue('--t').match(/\d+/g) || [27, 21, 14]).map(Number), rows: list($('shc')) }); if (s !== told) { told = s; send('sheet', { sheet: s }); } };
  new MutationObserver(() => { if (!due) due = setTimeout(sheets, 30); }).observe($('sheet'), { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ['hidden', 'aria-pressed', 'aria-checked', 'style', 'data-pic'] });

  /* ---------- where the story is, so that the voice can go on when the phone is locked ---------- */
  const nr = new Map(); let place = ''; const where = () => { const s = Moment.on && Moment.state; if (!s || !s.u) { if (place) { place = ''; send('at', { on: false }); } return; } if (document.hidden) return; if (!nr.size) ALL.forEach((u, i) => nr.set(u.id, i)); const p = [nr.get(s.u), Math.round(s.t * 5) / 5, s.want, s.stopAt && [nr.get(U[s.stopAt.i].id), s.stopAt.t]], j = JSON.stringify(p); if (j !== place) { place = j; send('at', { i: p[0], t: s.t, on: p[2], until: p[3] }); } }; setInterval(where, 300); new MutationObserver(where).observe($('mp'), { attributes: true, attributeFilter: ['aria-label'] }); // Play and Pause are told at once: the phone may be locked in the next moment
  let cover = ''; new MutationObserver(() => { const c = $('hrib').getAttribute('aria-valuenow'); if (cover && c !== cover) send('tick'); cover = c; }).observe($('hrib'), { attributes: true, attributeFilter: ['aria-valuenow'] });

  const up = setInterval(() => { if (document.documentElement.dataset.ready) { clearInterval(up); send('ready'); soon(); } }, 50);
  return {
    click: id => { const e = $(id); if (e) e.click(); }, go: v => { if (Moment.on || Echo.on) return; if (v === 'find') $('hfind').click(); else go(v); },
    tap: n => { const e = find(n); if (e) e.click(); }, type: t => { const q = $('shc').querySelector('input'); if (q) { q.value = t; q.dispatchEvent(new Event('input')); } }, choose: (n, v) => { const s = find(n); if (s) { s.value = v; told = ''; sheets(); } }, shut: () => shutSheet(),
    tab: h => { document.documentElement.style.setProperty('--tab', h + 'px'); dispatchEvent(new Event('resize')); },
    wake: (i, t, on) => { const u = ALL[i]; if (!u || u.blank) return; if (!Moment.on) openMoment(u, t, { play: on }); else if (on) Moment.travel(u, t); else Moment.stay(u, t); },
    // the app's voice is speaking. Answers with the second at which the film stands ready, or null if it cannot; join() lets it run
    meet: (i, t) => { const u = ALL[i]; if (!u || u.blank) return null; if (!Moment.on) openMoment(u, t, { play: false }); return new Promise(r => { setTimeout(() => r(null), 15000); Moment.meet(u, t, x => { if (x === 'part') { send('part'); r(null); } else r(x); }); }); },
    films: m => { kept = m; },
    join: () => Moment.join(),
    reader: on => { reader = window.keepControls = on; soon(); }, // VoiceOver: buttons that go away by themselves would be lost
    get state() { return { view, moment: Moment.on ? Moment.state : null, verse: $('vrt').textContent }; },
  };
})();
