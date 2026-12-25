#!/usr/bin/env python3
"""Builds episodes/s04e04c/episode.json (Ruth 4). Run from the repo root. Lite unit: 720p clips. RUTH and NAOMI are read from s04e04a, BOAZ from s04e04b (a WAITING line is printed until those files exist)."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's04e04c'; w = L('s03e05d'); C = {}
def take(key, unit, stand):
    try: C[key] = next(v for k, v in L(unit)['characters'].items() if k == key)
    except (OSError, StopIteration): C[key] = stand; print('WAITING:', key, 'from', unit)
take('RUTH', 's04e04a', {"name": "Ruth", "ref": "refs/REF-RUTH.jpg", "voice": "", "desc": "Ruth"})
take('NAOMI', 's04e04a', {"name": "Naomi", "ref": "refs/REF-NAOMI.jpg", "voice": "", "desc": "Naomi"})
take('BOAZ', 's04e04b', {"name": "Boaz", "ref": "refs/REF-BOAZ.jpg", "voice": "am_onyx", "desc": "Boaz"})
C['KINSMAN'] = {"name": "the kinsman-redeemer", "ref": "refs/REF-KINSMAN-REDEEMER.jpg", "voice": "am_liam",
  "desc": "the kinsman-redeemer, a well-fed Israelite landowner of about fifty-five, short and round-shouldered, with sun-browned, warm olive-brown Near Eastern skin, a round, soft, cautious face with full cheeks, a broad, fleshy, curved nose, thick dark brows and quick, almost black eyes, curly black-and-grey hair under a small, wound, cream wool head cloth and a full, curly, black-and-grey beard cut round, wearing an ankle-length tunic of pale green wool with a wide yellow-brown sash, a neat brown mantle over one shoulder and leather sandals"}
B = {k: w['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'NOSMILE']}
B.update({
 "GATEB": "the open square inside the town gate of Bethlehem: a plain, wide, square gateway with a flat timber lintel in a thick, rough wall of brown field stones, no arch, low stone benches along the wall and trodden earth on the ground",
 "GATEBG": "Behind there is only the rough town wall of brown field stones, out of focus",
 "ELDERS": "old and ageing Israelite men with olive-brown skin and grey or white beards, in ankle-length wool tunics and mantles of brown, grey, cream, dull blue and dull red, with plain wool head cloths",
 "TOWN": "townspeople of Bethlehem, Israelite men with dark beards and women with plain linen head scarves, in simple wool clothes of brown, cream, grey, dull red and dull blue",
 "WOMEN": "neighbour women of Bethlehem, Israelite women between thirty and seventy with olive-brown skin and plain linen head scarves, in ankle-length, long-sleeved wool dresses of dull red, brown, grey-blue and ochre",
 "ROOMB": "a plain, clean room in a stone house of Bethlehem with whitewashed walls, mats on the floor and warm daylight from an open doorway on the left; no pictures, no writing, no glass",
 "ROOMBG": "Behind there is only a plain whitewashed wall in warm daylight, out of focus",
 "FIELD": "a stubble field of ripe barley on gentle brown hills below a small stone town",
 "BABYB": "a small, healthy newborn boy with dark hair, wrapped from the neck down in plain cream wool cloth",
 "REMEMBER": "Remembered from long ago, in soft light, with the edges of the picture fading into haze",
 "STANDER": "a dignified Israelite landowner of the old days with a dark beard in a plain wool tunic and mantle",
})
VO = {"BO": C['BOAZ'].get('voice') or 'am_onyx', "KR": "am_liam", "EL": "bm_daniel", "WO": "bf_alice"}
R_ = 'RUT'
SP = {(R_, 4, 1): 'BO', (R_, 4, 2): 'BO', (R_, 4, 3): 'BO', (R_, 4, 4): ['BO', 'KR'], (R_, 4, 5): 'BO', (R_, 4, 6): 'KR', (R_, 4, 8): 'KR', (R_, 4, 9): 'BO', (R_, 4, 10): 'BO', (R_, 4, 11): 'EL', (R_, 4, 12): 'EL', (R_, 4, 14): 'WO', (R_, 4, 15): 'WO', (R_, 4, 17): 'WO'}
n = beats([(R_, 4, 1, 22)], SP)
_reuse = []
def R(v, unit, still, tag='T'):       # a picture (and its clip) of another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [k['id'] for k in e['clips'] if k['from'] == still][-1:] or [None]
    m = sum(1 for k in _reuse if k['v'] == v); _reuse.append({"id": f"R{v:02d}{'abcdef'[m]}", "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people', 5: 'five people'}
def M(i, prompt, motion, k=None, tag='T'):      # k people: the count is said to the video model; k=0 nobody
    if motion: motion += (f" Exactly {NUM[k]} from beginning to end; nobody enters the picture." if k else " Nobody enters the picture." if k is None else " No person appears.") + " Nobody turns to look at the viewer." + FROZEN
    S(i, prompt, motion, tag)
SHUT = " All lips stay closed."
exec(open(f'episodes/{ID}/pictures.py').read())
NOTES = [
 "Text: Ruth 4:1-22, complete, one beat per verse, cut from the BSB by program. Read verse by verse; no slips found. Lite unit (art_mode), clips at 720p.",
 "Speakers: N narrator, BO Boaz, KR the kinsman-redeemer, EL the elders and all the people at the gate, WO the women of Bethlehem.",
 "Still ids: A, then verse and letter; clips V-<still id>; R ids are borrowed pictures ('reuse'): Rachel and Leah (Genesis 30-31), Tamar with her newborn son (Genesis 38), Nahshon (Numbers 2), Jesse and David (1 Samuel 16-17, pilot).",
 "New sheet: REF-KINSMAN-REDEEMER (this chapter only). The text does not give his name ('my friend'), so none is given; he is painted as a cautious, ordinary man, not as a villain. RUTH and NAOMI are the sheets of s04e04a, BOAZ that of s04e04b.",
 "4:2 ten elders are counted in one picture. 4:7-8 one sandal is taken off and handed over. 4:13 the marriage is a couple in a doorway; the rest is spoken and not pictured. 4:16 Naomi with the child on her lap; the child is wrapped. 4:18-22 the men of the line whose looks no unit has designed (Hezron, Ram, Amminadab, Salmon) are hands, footsteps and backs, not faces (I); whether the list leaves out generations is not discussed.",
]
finish(ID, "Boaz Redeems Ruth, the Line of David", 'Ruth 4', C, B, VO, NOTES, ['Every spoken word is Scripture: Ruth 4, complete.', 'The imagery is artistic interpretation.'], w['style'].replace('The time of Moses in the desert, more than three thousand years ago', 'Bethlehem in the time of the judges, more than three thousand years ago'), 2)
J_ = json.load(open(f'episodes/{ID}/episode.json')); J_['reuse'] = _reuse; assert 'time of the judges' in J_['style']; json.dump(J_, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
cnt = {}
for s in author._stills:
    m = re.fullmatch(r'A(\d+)[a-z]', s['id'])
    if m: cnt[int(m[1])] = cnt.get(int(m[1]), 0) + 1
for k in _reuse: cnt[k['v']] = cnt.get(k['v'], 0) + 1
for b in author._beats:
    d = sum(len(s['text'].split()) for s in b['segs']) * .42 + .9; v = b['ref']['v'][0]
    if d / max(cnt.get(v, 0), 1) > 11: print('LONG', v, round(d / max(cnt.get(v, 0), 1), 1))
