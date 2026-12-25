#!/usr/bin/env python3
"""Lays the shots of s08e06d under the recorded narration (narr/timeline.json) and writes them, the music cues and the cut points into episode.json.
Run after build_episode.py (which leaves the shots empty). A shot starts where its words start: (still, first words shown)."""
import json, os
D = 'episodes/s08e06d'; ep = json.load(open(f'{D}/episode.json')); tl = json.load(open(f'{D}/narr/timeline.json'))['beats']
PLAN = {
 '24_01': [('A01a', ''), ('A01b', 'to point out')], '24_02': [('A02a', ''), ('A02b', 'not one stone')], '24_03': [('A03a', ''), ('A03b', 'Tell us')], '24_04': [('A04a', '')], '24_05': [('A05a', '')],
 '24_06': [('A06a', ''), ('A06b', 'but see to it')], '24_07': [('A07a', ''), ('A07b', 'There will be'), ('A07c', 'in various places')], '24_08': [('A08a', '')], '24_09': [('A09a', ''), ('A09b', 'and you will be hated')],
 '24_10': [('A10a', '')], '24_11': [('A11a', '')], '24_12': [('A12a', '')], '24_13': [('A13a', '')], '24_14': [('A14a', ''), ('A14b', 'as a testimony')],
 '24_29': [('B29a', ''), ('B29b', 'and the moon'), ('B29c', 'and the powers')], '24_30': [('B30a', ''), ('B30b', 'and all the tribes'), ('B30c', 'They will see')], '24_31': [('B31a', ''), ('B31b', 'and they will gather')],
 '24_32': [('B32a', ''), ('B32b', 'As soon as')], '24_33': [('B33a', '')], '24_34': [('B34a', '')], '24_35': [('B35a', '')], '24_36': [('B36a', ''), ('B36b', 'not even the angels')], '24_37': [('B37a', '')],
 '24_38': [('B38a', ''), ('B38b', 'up to the day')], '24_39': [('B39a', '')], '24_40': [('B40a', ''), ('B40b', 'one will be taken')], '24_41': [('B41a', ''), ('B41b', 'one will be taken')], '24_42': [('B42a', '')],
 '25_01': [('C01a', '')], '25_02': [('C02a', '')], '25_03': [('C03a', '')], '25_04': [('C04a', '')], '25_05': [('C05a', '')], '25_06': [('C06a', '')], '25_07': [('C07a', '')], '25_08': [('C08a', '')],
 '25_09': [('C04a', ''), ('C09a', 'Instead')], '25_10': [('C10a', ''), ('C10b', 'the bridegroom arrived'), ('C10c', 'and the door was shut')], '25_11': [('C11a', '')], '25_12': [('C12a', '')], '25_13': [('C13a', '')],
 '25_31': [('D31a', '')], '25_32': [('D32a', ''), ('D32b', 'as a shepherd')], '25_33': [('D33a', '')], '25_34': [('D34a', ''), ('D34b', 'inherit')], '25_35': [('D35a', ''), ('D35b', 'I was thirsty'), ('D35c', 'I was a stranger')],
 '25_36': [('D36a', ''), ('D36b', 'I was sick'), ('D36c', 'I was in prison')], '25_37': [('D37a', '')], '25_38': [('D38a', '')], '25_39': [('D39a', '')], '25_40': [('D40a', ''), ('D40b', 'whatever you did')],
 '25_41': [('D41a', ''), ('D41b', 'into the eternal fire')], '25_42': [('D42a', '')], '25_43': [('D43a', ''), ('D43b', 'I was sick')], '25_44': [('D44a', ''), ('D45b', 'or a stranger')], '25_45': [('D45a', '')], '25_46': [('D46a', ''), ('D46b', 'but the righteous')]}
CUT = {'V-A10a': 4, 'V-B30b': 4.2, 'V-C04a': 4, 'V-D40b': 4.2, 'V-C11a': 2.2}      # seconds of a clip that may be used (see the notes)
def when(b, words):
    for s in b['segs']:
        i = s['text'].find(words)
        if i >= 0: return s['start'] + (s['end'] - s['start']) * i / len(s['text']) - 0.12
    raise SystemExit((b['id'], words))
marks = []
for b in tl:
    k = b['id'][4:]
    for n, (art, w) in enumerate(PLAN[k]): marks.append((0.0 if not marks else round((b['start'] - 0.4) if not w else when(b, w), 2), art, b['id']))
end = tl[-1]['end'] + 0.5; marks += [(round(end, 2), 'D46c', 'after the last word'), (round(end + 5.0, 2), 'END', 'end card')]; total = round(end + 12.0, 2)
MOT = ['slow push-in', 'pull back', 'slow push-in', 'pan', 'tilt up', 'pull back']; nocl = 0; shots = []; clipd = {c['from'] for c in ep['clips']}
for (t, art, act), nx in zip(marks, [m[0] for m in marks[1:]] + [total]):
    m = 'hold'
    if art not in clipd: m = MOT[nocl % len(MOT)]; nocl += 1
    if art in ('D33a', 'C02a', 'B29a'): m = 'slow push-in'        # nothing may leave the frame
    shots.append({"t0": t, "t1": nx, "art": art, "action": act, "motion": m})
ep['shots'] = shots; ep['cues'] = {"tension": [212.0, 240.5], "swell": [255.7, 262.0], "strike": 240.55, "resolve": round(tl[-1]['segs'][0]['end'] - 2.2, 2)}
for c in ep['clips']:
    if c['id'] in CUT: c['cut'] = CUT[c['id']]
json.dump(ep, open(f'{D}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
d = sorted((s['t1'] - s['t0'], s['art']) for s in shots); print(len(shots), 'shots', 'shortest', d[:4], 'longest', d[-6:], 'total', total)
print('unused:', {s['id'] for s in ep['stills']} - {s['art'] for s in shots}); print([ (s['t0'],s['art']) for s in shots if s['art'] in('C10c','C12a','D31a')])
