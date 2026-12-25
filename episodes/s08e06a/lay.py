#!/usr/bin/env python3
"""Lay an episode's shots under its narration from a short cut list, so nobody types times by hand.
Hand-made layout of s08e06a (word by word), used instead of pipeline/autoshots.py.
usage: python episodes/s08e06a/lay.py episodes/s08e06a/episode.json   (after narrate.py; reads episodes/<id>/cuts.json, writes "shots" and "cues" to episode.json and shots.json)
cuts.json: {"cuts": [["<beat id>", "<words where the picture changes, '' = start of the beat, '+1.2' = seconds after its last word>", "<still id>", "<motion words used when the still has no clip left>"], ...],
            "end_card": 7, "cues": {...}, "max": {"<still id>": seconds a clip may run before the same picture is held}}
The words must stand in the beat exactly as spoken. Cuts come 0.25 s before the word."""
import sys, os, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); p = sys.argv[1]
ep = json.load(open(p, encoding='utf-8')); D = os.path.dirname(os.path.abspath(p)); cl = json.load(open(D + '/cuts.json', encoding='utf-8'))
tl = {b['id']: b for b in json.load(open(os.path.join(ROOT, 'out', ep['id'], 'narr', 'timeline.json')))['beats']}
def when(beat, words):
    b = tl[beat]
    if words == '': return b['start'] - 0.35
    if words.startswith('+'): return b['end'] + float(words)
    for s in b['segs']:
        i = s['text'].find(words)
        if i >= 0: return s['start'] + (s['end'] - s['start']) * i / len(s['text']) - 0.25
    raise SystemExit(f'words not found in {beat}: {words!r}')
rows = [(max(0.0, round(when(b, w), 2)), a, m) for b, w, a, m in cl['cuts']]; rows[0] = (0.0,) + rows[0][1:]
last = max(b['end'] for b in tl.values()) + cl.get('tail', 3.0); shots = []
for i, (t, a, m) in enumerate(rows):
    e = rows[i + 1][0] if i + 1 < len(rows) else round(last, 2)
    if e - t < 1.0: print(f'WARNING very short: {a} {t}-{e}')
    if e - t > 10: print(f'TOO LONG: {a} {t}-{e}')
    shots.append(dict(t0=t, t1=e, art=a, action='', motion=m))
shots.append(dict(t0=round(last, 2), t1=round(last + cl.get('end_card', 7), 2), art='END', action='End card', motion='fade'))
used = {s['art'] for s in shots}; print('not used:', [s['id'] for s in ep['stills'] if s['id'] not in used and s.get('tag') != 'REF' and not s['id'].startswith('REF')])
for c in ep['clips']:
    if c['from'] in cl.get('max', {}): c['cut'] = cl['max'][c['from']]
cues = {}
for k, v in cl.get('cues', {}).items(): cues[k] = [round(when(*x), 2) for x in v] if isinstance(v[0], list) else round(when(*v), 2)
ep['shots'], ep['cues'] = shots, cues; json.dump(ep, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False); json.dump(dict(shots=shots, cues=cues), open(D + '/shots.json', 'w'), indent=0)
print(len(shots), 'shots, total', shots[-1]['t1'], 's; longest', max((round(s['t1'] - s['t0'], 1), s['art']) for s in shots[:-1]))
