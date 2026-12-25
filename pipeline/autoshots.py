#!/usr/bin/env python3
"""Lay an episode's stills under its narration automatically and write `shots` and `cues` into episode.json.
usage: autoshots.py EPISODE.json     (needs out/<id>/narr/timeline.json from narrate.py; run the gate afterwards)
Reads episodes/<id>/layout.json:
  "letters": {"A": "bmat18_", "D": "bluk9_"}   a still id is letter(s) + verse number + letter (A03b); it goes under beat bmat18_03
  "beat_of": {"A01b": "bmat18_02"}             exceptions, or the whole mapping for ids that do not carry the verse (stills with a "verses" field, as in season 1, need neither)
  "weight": {"E30b": 0.7}                      relative screen time inside its beat (default 1)
  "cut": {"A58a": 4}                           only the first 4 seconds of this still's clip are good (assemble.py then uses at most those, or the painting)
  "cues": {"tension": ["E30a", "E33a"], "swell": ["E27a", "E28a"], "strike": "E33a", "resolve": "E33b"}   still ids, turned into the start times of their shots
Rules: every still is used once, in the order of the file; a still that would stay longer than MAX seconds is followed by a second, closer view of the same picture."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); MAX = 8.0; END = 6.5
path = sys.argv[1]; ep = json.load(open(path, encoding='utf-8')); D = os.path.dirname(os.path.abspath(path))
tl = json.load(open(os.path.join(ROOT, 'out', ep['id'], 'narr', 'timeline.json'))); lay = json.load(open(D + '/layout.json'))
order = [b['id'] for b in tl['beats']]; under = {b: [] for b in order}
for s in ep['stills']:
    i = s['id']
    if s.get('tag') == 'REF' or i.startswith('REF-'): continue
    b = lay.get('beat_of', {}).get(i)
    if not b and s.get('verses') and not lay.get('letters'):                      # '4:12', 'v14-15', '5:3-5': the beat that holds the first verse named
        m = re.match(r'(?:(\d+):|v)?(\d+)', str(s['verses'])); ch, v = m[1] and int(m[1]), int(m[2])
        b = next((x['id'] for x in ep['beats'] if (ch is None or x['ref']['ch'] == ch) and x['ref']['v'][0] <= v <= x['ref']['v'][1]), None); assert b, ('no beat for still', i, s['verses'])
    if not b:
        m = re.fullmatch(r'([A-Z]+)(\d+)([a-z]?)', i); assert m and m[1] in lay['letters'], ('no beat for still', i)
        b = f"{lay['letters'][m[1]]}{int(m[2]):02d}"
    assert b in under, ('unknown beat', i, b); under[b].append(i)
starts = [0.0] + [b['start'] - 0.3 for b in tl['beats'][1:]] + [tl['total']]     # the picture changes just before the voice starts
groups = []                                                                       # a beat without a picture keeps the pictures of the beat before it
for k, b in enumerate(order):
    if under[b] or not groups: groups.append([starts[k], starts[k + 1], list(under[b])])
    else: groups[-1][1] = starts[k + 1]
assert groups[0][2], 'the first beat has no picture'
W = lay.get('weight', {}); prompt = {s['id']: s['prompt'] for s in ep['stills']}; shots = []; at = {}
for t0, t1, ids in groups:
    tot = sum(W.get(i, 1) for i in ids); t = t0
    for i in ids:
        d = (t1 - t0) * W.get(i, 1) / tot; at[i] = round(t, 2)
        parts = [d] if d <= MAX else [d * 0.55, d * 0.45] if d <= 2 * MAX else None
        assert parts, ('one picture for', round(d, 1), 'seconds', i)
        for n, p in enumerate(parts):
            shots.append({"t0": round(t, 2), "t1": round(t + p, 2), "art": i, "action": re.sub(r'[{}]', '', prompt[i])[:90], "motion": 'slow push-in' if n == 0 else 'slow push-in, crop'}); t += p
for a, b in zip(shots, shots[1:]): b['t0'] = a['t1']
end = shots[-1]['t1']; shots.append({"t0": end, "t1": round(end + END, 2), "art": "END", "action": "End card", "motion": "fade"})
for c in ep.get('clips', []):
    c.pop('cut', None)
    if c['from'] in lay.get('cut', {}): c['cut'] = lay['cut'][c['from']]
ep['shots'] = shots; c = lay.get('cues', {}); T = lambda v: [at[x] for x in v] if isinstance(v, list) else at[v]
ep['cues'] = {k: T(v) for k, v in c.items()}
json.dump(ep, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
ds = [s['t1'] - s['t0'] for s in shots[:-1]]
print(f"{len(shots)} shots, {end / 60:.1f} min, shortest {min(ds):.1f} s, longest {max(ds):.1f} s, average {sum(ds) / len(ds):.1f} s")
for s in shots:
    if s['t1'] - s['t0'] < 2.2: print('  short:', s['art'], round(s['t1'] - s['t0'], 1), 's')
