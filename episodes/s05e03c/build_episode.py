#!/usr/bin/env python3
"""Builds episodes/s05e03c/episode.json (2 Samuel 4-6). Run from the repo root. Clip retakes and extra stills go in retakes.py."""
import json, sys, os, re
sys.path.insert(0, 'episodes/s05e03c')
import kit, scenes_a, scenes_b
from cast import C, B, VOICES, L
from beats import BEATS
P = 'episodes/s05e03c/episode.json'; old = json.load(open(P)) if os.path.exists(P) else {}
st, cl = kit.STILLS, kit.CLIPS
try: import retakes; retakes.apply(st, cl, kit)
except ImportError: pass
ids = [s['id'] for s in st]; assert len(ids) == len(set(ids)), [i for i in ids if ids.count(i) > 1]
for s in st:
    for t in re.findall(r'\{(\w+)\}', s['prompt']): assert t in C or t in B, (s['id'], t)
    for r in s['refs']: assert r in C and '{%s}' % r in s['prompt'] or s['tag'] == 'REF', (s['id'], r)
for k in list(B):                     # blocks that are not used are dropped; nested blocks are not allowed
    assert '{' not in B[k], k
    if not any('{%s}' % k in s['prompt'] for s in st): del B[k]
notes = json.load(open('episodes/s05e03c/notes.json'))
ep = dict(id='s05e03c', title='David the King, part 3 of 5: Jerusalem and the ark', passage='2 Samuel 4–6; 1 Chronicles 11:6; 14:12; 15:2, 12–16; 16:7–10, 23–24, 31–34, 36', translation='Berean Standard Bible',
  takes=3, style=L('s05e03a')['style'], characters=C, blocks=B, voices=VOICES, beats=BEATS, stills=st, clips=cl, shots=[], selects=old.get('selects', {}), cues=[],
  card_title='The Ark Comes Home', card_notes=['Every spoken word is Scripture: 2 Samuel 4:1–6:23, with verses from 1 Chronicles 11 and 14–16.', 'The imagery is artistic interpretation.'], notes=notes)
json.dump(ep, open(P, 'w'), indent=1, ensure_ascii=False)
print(len(st), 'stills', len(cl), 'clips', sum(c['duration'] for c in cl), 's')
