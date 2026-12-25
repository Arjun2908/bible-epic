#!/usr/bin/env python3
"""Builds episodes/s08e03d/episode.json. Run from the repo root."""
import json, sys, os, re
sys.dont_write_bytecode = True; sys.path[:0] = ['pipeline', 'episodes/s08e03d']; import bsb
from cast import C, B, STYLE
from scenes import S
U = 's08e03d'; F = f'episodes/{U}/episode.json'; old = json.load(open(F)) if os.path.exists(F) else {}
J = 'JS'
SP = {('MAT',8):{6:['CE'],7:[J],8:['CE'],9:['CE'],10:[J],11:[J],12:[J],13:[J]},
      ('LUK',7):{13:[J],14:[J,J],16:['PE','PE'],19:['JB'],20:['DJ'],22:[J],23:[J],39:['SI'],40:[J,'SI'],41:[J],42:[J],43:['SI',J],44:[J],45:[J],46:[J],47:[J],48:[J],49:['GU'],50:[J]}}
beats = []; open_q = False
for b, c, x, y in (('MAT',8,5,13),('LUK',7,11,23),('LUK',7,36,50)):
    for v in range(x, y + 1):
        t = bsb.verses(b, c, v, v); sp = list(SP[(b, c)].get(v, [])); segs = []; inq = open_q; cur = sp.pop(0) if inq else None
        for p in re.split('([“”])', t):
            if p == '“': inq = True; cur = sp.pop(0)
            elif p == '”': inq = False
            elif p.strip(): segs.append({'sp': cur if inq else 'N', 'text': p.strip()})
        open_q = inq; assert not sp, (c, v, sp)
        assert ' '.join(s['text'] for s in segs).split() == re.sub('[“”]', ' ', t).split(), (c, v)
        beats.append({'id': f'{b.lower()}{c}_{v:02d}', 'ref': {'book': b, 'ch': c, 'v': [v, v]}, 'segs': segs})
assert not open_q
def sheet(i, key, extra): return dict(id=i, verses='-', tag='REF', refs=[], prompt="Character reference sheet of {%s}: a full-body front view standing and a head-and-shoulders portrait, side by side, calm expression, plain warm-grey background. One person only, shown twice. Empty hands. No halo. %s {SHEETBG}. The skin is the same colour in both views." % (key, extra))
stills = [sheet('REF-CENTURION-CAPERNAUM', 'CENT', 'No helmet, no weapon, no shield, no beard.'), sheet('REF-WIDOW-NAIN', 'WIDOW', ''), sheet('REF-SIMON-PHARISEE', 'SIMON_P', 'No staff, no scroll.'),
          sheet('REF-WOMAN-WHO-LOVED', 'WOMAN', 'A mature adult woman, not a girl. Her shawl lies back on her shoulders so that her long loose hair is seen. No jewellery.')]
clips = []; TAIL = " Keep the oil-painting look and the same faces. No new people or objects appear."
BK = {'C': 'Matthew 8', 'N': 'Luke 7', 'J': 'Luke 7', 'P': 'Luke 7'}
def clip_prompt(m, fl, refs):
    q = 'Animate this painting. ' + m
    if 'f' in fl: q += ' His lips barely part: his mouth never opens wide and no teeth show. No one looks at the viewer.'
    if 'JESUS' in refs: q += " Jesus's cream mantle hangs still against his body and does not lift or spread, and his eyes stay natural dark brown."
    if i[0] == 'P': q += ' The lamps and the light stay exactly as they are painted.'
    else: q += ' The sky and the light are a still painting and do not change from the first frame to the last.'
    return q + ' Camera holds perfectly steady: no zoom, no push-in, no pull-back.' + TAIL
for i, tag, refs, p, m, fl in S:
    stills.append(dict(id=i, verses=f'{BK[i[0]]}:{int(i[1:3])}', tag=tag, refs=refs, prompt=p))
    clips.append({'id': 'V-' + i, 'from': i, 'duration': 6, 'prompt': clip_prompt(m, fl, refs)})
SELECTS = dict(old.get('selects', {})); RETAKES = {}
if os.path.exists(f'episodes/{U}/fixes.py'): exec(open(f'episodes/{U}/fixes.py').read())
for i, m in RETAKES.items():
    c = next(c for c in clips if c['from'] == i); c['id'] = 'V-' + i + 'r'; c['prompt'] = clip_prompt(m, '', next(s for s in stills if s['id'] == i)['refs'])
assert len({s['id'] for s in stills}) == len(stills)
for s in stills:
    for k in re.findall(r'\{(\w+)\}', s['prompt']):
        assert k in C or k in B, (s['id'], k)
        if k in C and s['tag'] != 'REF': assert k in s['refs'], (s['id'], k)
    assert not s['refs'] or all('{' + r + '}' in s['prompt'] for r in s['refs']), s['id']
for k, t in B.items(): assert '{' not in t, k
NOTES = [
 "Text: Matthew 8:5-13, Luke 7:11-23 and 7:36-50, the verses of the season 8 spine, each complete, one beat per verse, cut from the BSB by program. Speakers: N narrator; JS Jesus; CE the centurion; PE the people of Nain; JB John the Baptist; DJ his disciples; SI Simon the Pharisee; GU the guests. No slips found.",
 "Order: the healing of the centurion's servant is told from Matthew, then Luke 7 follows in Luke's own order; how the Gospels' orders relate is not claimed. In Luke 7:3-6 the centurion speaks through elders and friends: Matthew's telling is shown as Matthew gives it and the difference is not resolved.",
 "Ids: C = Matthew 8, N = Nain, J = John's question, P = the Pharisee's house, then verse and letter; clips V-<still id> (r = retake). Tags T text, I inferred, D dramatized, REF sheet (not in the film).",
 "New sheets: REF-CENTURION-CAPERNAUM (Matthew 8 only), REF-WIDOW-NAIN, REF-SIMON-PHARISEE, REF-WOMAN-WHO-LOVED. The woman is not named in Luke and is neither Mary Magdalene (8:2) nor Mary of Bethany (John 12): do not reuse this sheet for them. What her sins were is not said and not hinted at. The servant and the widow's son are blocks SERV and YOUNG. Jesus, Peter, John and John the Baptist are the sheets of s08e01a, s08e02b and s08e02a; Abraham, Isaac and Jacob (8:11) are the old-age sheets of Genesis.",
 "The centurion's kit is I (Galilee was ruled by Herod Antipas; whether he served Rome or Herod is not said). 8:11-12 are painted as something spoken of. 7:12 BSB 'coffin' is painted as an open bier (I: the man sits up at a word); the body is only a covered shape. 7:19 John is in prison from Luke 3:20 and Matthew 11:2 (I). 7:21 no light effects at the healings. 7:36 reclining on the left side with the feet away from the table is I and explains 'behind Him at His feet'. 7:44-46 what Simon did not do is shown by unused things: a dry basin, a folded towel, a closed flask.",
]
ep = dict(id=U, title='Such Great Faith', passage='Matthew 8:5-13; Luke 7:11-23, 36-50', translation='BSB', takes=3, style=STYLE, characters=C, blocks=B, beats=beats, stills=stills, clips=clips, shots=[], selects=SELECTS, cues=[],
  card_title='Such Great Faith', card_notes=['Every spoken word is Scripture: Matthew 8:5–13; Luke 7:11–23, 36–50.', 'The imagery is artistic interpretation.'],
  voices={'JS': 'am_adam 1', 'CE': 'bm_daniel', 'PE': 'am_eric', 'JB': 'am_onyx', 'DJ': 'am_liam', 'SI': 'am_echo -2', 'GU': 'am_michael'}, notes=NOTES)
json.dump(ep, open(F, 'w'), indent=1, ensure_ascii=False)
print(len(stills), 'stills', len(clips), 'clips', sum(len(s['text'].split()) for b in beats for s in b['segs']), 'words')
