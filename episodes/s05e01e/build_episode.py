#!/usr/bin/env python3
"""Builds episodes/s05e01e/episode.json (1 Samuel 13-14). Run from the repo root."""
import json, sys, os, re
sys.path[:0] = ['pipeline', 'episodes/s05e01e']; import bsb
from cast import C, B, P
import scenes_a, scenes_b
S = scenes_a.S
F = 'episodes/s05e01e/episode.json'; old = json.load(open(F)) if os.path.exists(F) else {}
# ---- beats: one per verse, narrator outside the double quotation marks
SP = {(13,3):['SA'],(13,4):['PE'],(13,9):['SA'],(13,11):['SM','SA'],(13,12):['SA'],(13,13):['SM','SM'],(13,14):['SM'],(13,19):['PH'],
 (14,1):['JO'],(14,6):['JO'],(14,7):['AB'],(14,8):['JO','JO'],(14,9):['JO'],(14,10):['JO'],(14,11):['PH'],(14,12):['PH','JO','JO'],(14,17):['SA'],(14,18):['SA'],(14,19):['SA'],
 (14,24):['SA'],(14,28):['SO'],(14,29):['JO','JO'],(14,30):['JO'],(14,33):['SO','SA','SA'],(14,34):['SA'],(14,36):['SA','PE','AH'],(14,37):['SA'],(14,38):['SA'],(14,39):['SA'],
 (14,40):['SA','PE'],(14,41):['SA'],(14,42):['SA'],(14,43):['SA','JO'],(14,44):['SA'],(14,45):['PE']}
beats = []; open_q = False
for c, n in ((13, 23), (14, 52)):
    for v in range(1, n + 1):
        t = bsb.verses('1SA', c, v, v); sp = list(SP.get((c, v), [])); segs = []
        parts = re.split('([“”])', t); inq = open_q; cur = sp.pop(0) if inq else None
        for p in parts:
            if p == '“':
                inq = True; cur = sp.pop(0)
            elif p == '”': inq = False
            elif p.strip(): segs.append({'sp': cur if inq else 'N', 'text': p.strip()})
        open_q = inq; assert not sp, (c, v, sp)
        assert ' '.join(s['text'] for s in segs).split() == re.sub('[“”]', ' ', t).split(), (c, v)
        beats.append({'id': f'b{c}_{v:02d}', 'ref': {'book': '1SA', 'ch': c, 'v': [v, v]}, 'segs': segs})
assert not open_q
# ---- sheets
def sheet(i, key, extra): return dict(id=i, verses='-', tag='REF', refs=[], prompt="Character reference sheet of {%s}: a full-body front view standing and a head-and-shoulders portrait, side by side, calm expression, plain warm-grey background. One person only, shown twice. Empty hands. No halo. %s {SHEETBG}. The skin is the same colour in both views." % (key, extra))
stills = [sheet('REF-JONATHAN', 'JONATHAN', 'No crown, no cloak, no spear.'), sheet('REF-ARMOR-BEARER', 'BEARER', 'No sword, no spear, no helmet.'), sheet('REF-AHIJAH', 'AHIJAH', 'No jewels, no breastpiece, no gold, no staff.'),
          sheet('REF-MERAB', 'MERAB', 'A mature adult woman, not a girl. No crown.'), sheet('REF-MICHAL', 'MICHAL', 'A mature adult woman, not a girl. No crown.')]
clips = []; SELECTS = dict(old.get('selects', {}))
TAIL = " Keep the oil-painting look and the same faces. No new people or objects appear."
for i, tag, refs, p, m, fl in S:
    ch = 13 if i[0] == 'A' else 14
    stills.append(dict(id=i, verses=f'{ch}:{int(i[1:3])}', tag=tag, refs=refs, prompt=p))
    q = 'Animate this painting. ' + m
    if 'f' in fl: q += ' His lips barely part: his mouth never opens wide and no teeth show.' if 'SAUL' in refs or refs else ' Lips barely part: no mouth opens wide.'
    if 'SAUL' in refs: q += " The king's red mantle hangs still against his body: it does not blow, lift, spread or open like a cape, and his armour and gold circlet do not change."
    if 'SAMUEL_OLD' in refs: q += ' His blue robe and long white hair hang still.'
    q += ' The air stays clear: no dust, no mist and no new smoke.' + ('' if 'c' in fl else ' Camera holds perfectly steady: no zoom, no push-in, no pull-back.') + TAIL
    clips.append({'id': 'V-' + i, 'from': i, 'duration': 8 if 'd' in fl else 6, 'prompt': q})
exec(open('episodes/s05e01e/fixes.py').read()) if os.path.exists('episodes/s05e01e/fixes.py') else None
for i, (m, *d) in RETAKES.items():      # retake: replaces the clip of the same still, new id
    c = next(c for c in clips if c['from'] == i); o = next(x[4] for x in S if x[0] == i)
    c['id'] = 'V-' + i + (d[0] if d else 'r'); c['prompt'] = 'Animate this painting. ' + m + (' The air stays clear: no dust, no mist and no smoke. Camera holds perfectly steady: no zoom, no push-in, no pull-back.' + TAIL if m[-1] == '.' else '')
assert len({s['id'] for s in stills}) == len(stills)
for s in stills:
    for k in re.findall(r'\{(\w+)\}', s['prompt']): assert k in C or k in B, (s['id'], k)
    for k in re.findall(r'\{(\w+)\}', s['prompt']):
        if k in C and s['tag'] != 'REF': assert k in s['refs'], (s['id'], k)
for k, t in B.items(): assert '{' not in t, k
NOTES = [
 "Text: 1 Samuel 13:1-23 and 14:1-52 in full, no verse skipped or abridged (one beat per verse), cut from the BSB by program. Speakers: N narrator; SA Saul; JO Jonathan; AB his armor-bearer; SM Samuel; AH Ahijah; PE the people; PH the Philistines; SO a soldier. Read verse by verse; no slips found.",
 "Still ids: A = chapter 13, B = chapter 14, then verse and letter; clips are V-<still id> (an r at the end marks a retake). Tags: T from the text, I inferred, D dramatized, REF character sheet (not in the film, no clip).",
 "New sheets: REF-JONATHAN, REF-ARMOR-BEARER (chapter 14 only; not named), REF-AHIJAH, REF-MERAB, REF-MICHAL. Abner (14:50 only) is REF-ABNER of s05e02a; at the roll call of 14:17 the text names no officer, so an unnamed unarmed old man counts (his sword would contradict 13:22). Saul is the pilot's REF-SAUL from here on: with a grown son who fights he cannot be the young man of chapters 9-12; how 13:1 (thirty years old; forty-two years) is counted is not resolved. Samuel is REF-SAMUEL-OLD (s05e01c), the ark REF-ARK (s05e01b).",
 "13:3 and 14:13-14: no blow, body or blood is shown. 13:8 the seven pebbles are D. 13:9 the offering is a fire on the altar; the animal is seen alive only. What exactly Saul's wrong was is left to Samuel's words. 13:14 the man after God's own heart is a distant shepherd from behind, not named (I). 13:19-22 only Saul and Jonathan have a sword or spear; the troops carry clubs, slings and farm tools; the armor-bearer carries a shield.",
 "14:3 the ephod is a plain white linen over-garment (I; compare 22:18). 14:18 follows the BSB ('the ark of God'); the Greek has 'the ephod'. 14:15 the earthquake has no light or figure. 14:32 the eating with blood is hunger in the dusk without gore. 14:41-42 the look of Urim and Thummim is unknown: two plain small stones and a closed linen pouch (I). 14:47 the enemies are seen in flight only; the Edomites are red-haired from Genesis 25:25 (I). 14:49-51 Ahinoam, Ishvi, Malchishua, Kish, Ner and Abiel are description blocks; the family is painted as portraits.",
]
ep = dict(id='s05e01e', title="Jonathan's Faith and Saul's Oath", passage='1 Samuel 13-14', translation='BSB', takes=3, style=P['style'], characters=C, blocks=B, beats=beats, stills=stills, clips=clips, shots=[], selects=SELECTS, cues=[],
  card_title="Saul and Jonathan", card_notes=['Every spoken word is Scripture: 1 Samuel 13:1–14:52, complete.', 'The imagery is artistic interpretation.'],
  voices={'SA': 'bm_lewis', 'JO': 'am_puck -1', 'AB': 'am_liam', 'SM': 'am_michael -1', 'AH': 'am_adam', 'PE': 'am_eric', 'PH': 'am_fenrir', 'SO': 'am_echo'}, notes=NOTES)
json.dump(ep, open(F, 'w'), indent=1, ensure_ascii=False)
print(len(stills), 'stills', len(clips), 'clips', sum(c['duration'] for c in clips), 's', sum(len(s['text'].split()) for b in beats for s in b['segs']), 'words')
