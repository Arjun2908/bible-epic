#!/usr/bin/env python3
"""Lay an episode's stills under its narration automatically and write `shots` and `cues` into episode.json.
usage: autoshots.py EPISODE.json     (needs out/<id>/narr/timeline.json from narrate.py; run the gate afterwards)
Reads episodes/<id>/layout.json:
  "letters": {"A": "bmat18_", "D": "bluk9_"}   a still id is letter(s) + verse number + letter (A03b); it goes under beat bmat18_03
  "beat_of": {"A01b": "bmat18_02"}             exceptions, or the whole mapping for ids that do not carry the verse (stills with a "verses" field, as in season 1, need neither)
  "weight": {"E30b": 0.7}                      relative screen time inside its beat (default 1)
  "cut": {"A58a": 4}                           only the first 4 seconds of this still's clip are good (assemble.py then uses at most those, or the painting)
  "min_shot": 3.6                              for units with more pictures than words can carry: leaves pictures out until the shots of each beat average this many seconds
  "again": {"b3_16": ["A14a"]}                 earlier pictures of the same unit shown once more at the end of this beat (for a long verse with one picture)
  "skip": ["A11b"]                            pictures left out, for example where a short verse has more pictures than time
  "motion": {"A01a": "tilt up", "A02a": ["pan", "eyes"]}   camera words for a picture (a list: first view, second view, ...); see move_for() in assemble.py. Paintings units rotate the moves by themselves
  "max": 6                                     longest single view in seconds (default 8; 6 in a paintings unit)
  "anchor": false                              switches off the word timing below
  "cues": {"tension": ["E30a", "E33a"], "swell": ["E27a", "E28a"], "strike": "E33a", "resolve": "E33b"}   still ids (or "END", the end card), turned into the start times of their shots
Rules: every still is used once (unless min_shot leaves it out), in the order of the file; a still that would stay longer than MAX seconds is followed by a second view of the same picture (the painting, pulling back).
Word timing: a still whose prompt opens with words of its verse before a colon ("And pitched his tent: on a grassy hilltop ...") starts when those words are spoken, as long as every shot of the beat keeps at least 2.4 s; otherwise the beat is shared out evenly."""
import json, os, re, sys, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import art_mode
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); END = 6.5
path = sys.argv[1]; ep = json.load(open(path, encoding='utf-8')); D = os.path.dirname(os.path.abspath(path))
tl = json.load(open(os.path.join(ROOT, 'out', ep['id'], 'narr', 'timeline.json'))); lay = json.load(open(D + '/layout.json'))
PAINT = bool(os.environ.get('DEPTH')) or art_mode.mode(ep['id']) == 'paintings'; MAX = lay.get('max', 6.0 if PAINT else 8.0)
MOVES = [('slow push-in', 'pan'), ('pan left', 'pull back'), ('pull back', 'slow push-in'), ('pan', 'slow push-in'), ('slow push-in', 'pan left'), ('crop', 'pull back'), ('pan left', 'slow push-in'), ('pull back', 'pan')]      # paintings units: the camera carries the picture, so no two pictures in a row move alike
order = [b['id'] for b in tl['beats']]; under = {b: [] for b in order}
for s in ep['stills']:
    i = s['id']
    if s.get('tag') == 'REF' or i.startswith('REF-') or i in lay.get('skip', []): continue
    b = lay.get('beat_of', {}).get(i)
    if not b and s.get('verses') and not lay.get('letters'):                      # '4:12', 'v14-15', '5:3-5': the beat that holds the first verse named
        m = re.match(r'(?:(\d+):|v)?(\d+)', str(s['verses'])); ch, v = m[1] and int(m[1]), int(m[2])
        b = next((x['id'] for x in ep['beats'] if (ch is None or x['ref']['ch'] == ch) and x['ref']['v'][0] <= v <= x['ref']['v'][1]), None); assert b, ('no beat for still', i, s['verses'])
    if not b:
        m = re.fullmatch(r'([A-Z]+)(\d+)([a-z]?)', i); assert m and m[1] in lay['letters'], ('no beat for still', i)
        b = f"{lay['letters'][m[1]]}{int(m[2]):02d}"
    assert b in under, ('unknown beat', i, b); under[b].append(i)
if lay.get('sort'): under = {b: sorted(v) for b, v in under.items()}      # borrowed and new pictures of a verse in the order of their ids
for b, more in lay.get('again', {}).items(): under[b] += more
starts = [0.0] + [b['start'] - 0.3 for b in tl['beats'][1:]] + [tl['total']]     # the picture changes just before the voice starts
groups = []                                                                       # a beat without a picture keeps the pictures of the beat before it
for k, b in enumerate(order):
    if under[b] or not groups: groups.append([starts[k], starts[k + 1], list(under[b])])
    else: groups[-1][1] = starts[k + 1]
assert groups[0][2], 'the first beat has no picture'
MIN = lay.get('min_shot'); keep = {x for v in lay.get('cues', {}).values() for x in (v if isinstance(v, list) else [v])}; tag = {s['id']: s.get('tag', 'T') for s in ep['stills']}; skipped = []
for g in groups if MIN else []:      # too many pictures for the words: leave out dramatized ones first, then inferred ones, then the later ones, until the shots of the beat average MIN seconds
    while len(g[2]) > 1 and (g[1] - g[0]) / len(g[2]) < MIN:
        x = max((i for i in g[2][1:] if i not in keep), key=lambda i: ('TID'.find(tag[i]), g[2].index(i) % 2, g[2].index(i)), default=None)
        if x is None: break
        g[2].remove(x); skipped.append(x)
if skipped: print('left out for pace:', *skipped)
nth = 0; W = lay.get('weight', {}); prompt = {s['id']: s['prompt'] for s in ep['stills']}; shots = []; at = {}
words = lambda s: re.findall(r"[a-z]+", re.sub(r"[’']", '', s.lower()))
def anchors(ids, t0, t1):       # start times inside one beat, taken from the words each prompt quotes; None = share out evenly
    if lay.get('anchor') is False or len(ids) < 2 or any(i in W for i in ids): return None
    b = [x for x in tl['beats'] if t0 - 0.01 <= x['start'] - 0.3 < t1 - 0.4 or (t0 == 0 and x is tl['beats'][0])]
    said = []                                                # (word, time) of everything spoken while these pictures are up
    for x in b:
        for s in x['segs']:
            n = max(len(s['text']), 1)
            for m in re.finditer(r"[A-Za-z’']+", s['text']): said.append((''.join(words(m[0])), s['start'] + (s['end'] - s['start']) * m.start() / n))
    st = {}; last = 0
    for k, i in enumerate(ids[1:], 1):
        head = re.sub(r'\{\w+\}\.?', '', prompt[i]).split(':')[0]; w = words(head) if ':' in prompt[i] else []
        if not 3 <= len(w) <= 45: continue
        m = difflib.SequenceMatcher(None, [x[0] for x in said], w, autojunk=False).find_longest_match(last, len(said), 0, len(w))
        if m.size >= 3 and m.b <= 3: st[k] = said[max(m.a - m.b, last)][1] - 0.25; last = m.a + 1
    if not st: return None
    knots = {0: t0, len(ids): t1, **st}; ks = sorted(knots); out = [0.0] * (len(ids) + 1)
    for a, z in zip(ks, ks[1:]):
        for k in range(a, z + 1): out[k] = knots[a] + (knots[z] - knots[a]) * (k - a) / (z - a)
    return out if all(2.4 <= z - a <= 2 * MAX for a, z in zip(out, out[1:])) else None
synced = 0
for t0, t1, ids in groups:
    tot = sum(W.get(i, 1) for i in ids); t = t0; an = anchors(ids, t0, t1); synced += an is not None
    for k, i in enumerate(ids):
        d = an[k + 1] - an[k] if an else (t1 - t0) * W.get(i, 1) / tot; at.setdefault(i, round(t, 2))
        parts = [d] if d <= MAX else [d * 0.55, d * 0.45] if d <= 1.8 * MAX else [d / 2] * 2 if d <= 2 * MAX else [d / 3] * 3 if d <= 3 * MAX else [d / 4] * 4 if d <= 4 * MAX else None
        assert parts, ('one picture for', round(d, 1), 'seconds', i)
        mv = lay.get('motion', {}).get(i); mv = [mv] if isinstance(mv, str) else list(mv or []); dm = (*MOVES[nth % len(MOVES)], 'pull back') if PAINT else ('slow push-in', 'pull back', 'pan'); nth += 1
        for n, p in enumerate(parts):
            shots.append({"t0": round(t, 2), "t1": round(t + p, 2), "art": i, "action": re.sub(r'[{}]', '', prompt[i])[:90], "motion": mv[n] if n < len(mv) else dm[n % len(dm)]}); t += p
for a, b in zip(shots, shots[1:]): b['t0'] = a['t1']
end = at['END'] = shots[-1]['t1']; shots.append({"t0": end, "t1": round(end + END, 2), "art": "END", "action": "End card", "motion": "fade"})
for c in ep.get('clips', []):
    if not str(c.get('prompt', '')).startswith('(borrowed'): c.pop('cut', None)
    if c['from'] in lay.get('cut', {}): c['cut'] = lay['cut'][c['from']]
ep['shots'] = shots; c = lay.get('cues', {}); T = lambda v: [at[x] for x in v] if isinstance(v, list) else None if v is None else at[v]
ep['cues'] = {k: T(v) for k, v in c.items()}
json.dump(ep, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
ds = [s['t1'] - s['t0'] for s in shots[:-1]]
print(f"{len(shots)} shots, {end / 60:.1f} min, shortest {min(ds):.1f} s, longest {max(ds):.1f} s, average {sum(ds) / len(ds):.1f} s, {synced} beats timed by their words")
for s in shots:
    if s['t1'] - s['t0'] < 2.2: print('  short:', s['art'], round(s['t1'] - s['t0'], 1), 's')
